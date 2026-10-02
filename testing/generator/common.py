from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import json, os, re, time, uuid
ROOT=Path(__file__).resolve().parents[1]
def now():return datetime.now(ZoneInfo('Asia/Kolkata')).isoformat()
def write(path,data):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix(path.suffix+'.'+uuid.uuid4().hex+'.tmp');tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    for attempt in range(40):
        try:os.replace(tmp,path);break
        except PermissionError:
            if attempt==39:raise
            time.sleep(.1)
def log(ch,batch,message):
    with (ROOT/'reports/run_log.md').open('a',encoding='utf-8') as f:f.write(f'- {now()} | chapter {ch} | batch {batch} | {message}\n')
def state(ch):
    p=ROOT/f'output/ch{ch:02d}/status.json';return json.loads(p.read_text(encoding='utf-8')) if p.exists() else {}
def raw(ch):return (ROOT/f'input/ch{ch:02d}/raw.txt').read_text(encoding='utf-8')
def span(text,start,end=None,start_at=0):
    def locate(anchor,at):
        pos=text.find(anchor,at)
        if pos>=0:return pos,pos+len(anchor)
        pattern=r'\s+'.join(re.escape(part) for part in re.split(r'\s+',anchor.strip()))
        match=re.search(pattern,text[at:])
        if not match:raise ValueError(f'Source anchor missing: {anchor!r}')
        return at+match.start(),at+match.end()
    a,after=locate(start,start_at);b=locate(end,after)[0] if end else after
    return a,b
def clean(text):return re.sub(r'\s+',' ',text.replace('\x08','')).strip()
def record(ch,section,num,a,b,steps,final,flags=None,qimages=None,simages=None,suffix=None,pages=None,figures=None,numerical=False):
    text=raw(ch)
    qid=f'ch{ch:02d}_{section}_{suffix or num.replace(".","_")}'
    return {'qid':qid,'number':num,'question_text':clean(text[a:b]),'question_images':qimages or [],'solution_steps':steps,'final_answer':final,'solution_images':simages or [],'flags':flags or [],'source_pages':pages or [],'_source':{'start':a,'end':b,'figures':figures or [],'numerical_or_graph':numerical}}
def publish_batches(ch,sections,points,submit=False):
    if state(ch).get('status') in ('passed','human_review'):raise RuntimeError('Finished chapter is protected.')
    folder=ROOT/f'output/ch{ch:02d}';questions=[q for s in sections for q in s['questions']]
    manifest=[];done=0
    for s in sections:
        for q in s['questions']:
            manifest.append({'section_id':s['section_id'],'number':q['number'],'qid':q['qid'],'question_text':q['question_text'],'source_pages':q['source_pages'],**q.pop('_source')})
    saved=state(ch).get('completed_questions',0)
    checkpoint=folder/'solutions.json'
    if saved and checkpoint.exists():
        previous=json.loads(checkpoint.read_text(encoding='utf-8'))
        old=[q for s in previous['sections'] for q in s['questions']]
        if old!=questions[:len(old)]:raise RuntimeError('Existing checkpoint differs; use the listed-qid repair workflow, not a full overwrite.')
        saved=len(old)
    else:saved=0
    write(ROOT/f'input/ch{ch:02d}/question_manifest.json',manifest)
    for done in range(saved+5,len(questions)+5,5):
        limit=min(done,len(questions));remaining=limit;partial=[]
        for s in sections:
            take=min(remaining,len(s['questions']));remaining-=take
            if take:partial.append({**s,'questions':s['questions'][:take]})
        write(folder/'solutions.json',{'chapter':ch,'subject':'Science','sections':partial,'important_points':points})
        flagged=[{'qid':q['qid'],'flags':q['flags'],'reason':q['final_answer'] or 'Requires a real observation or data not supplied by the chapter.'} for q in questions[:limit] if q['flags']]
        write(folder/'human_review.json',[f for f in flagged if 'uncertain' in f['flags']])
        write(folder/'pending_images.json',[f for f in flagged if 'image_required' in f['flags']])
        write(folder/'status.json',{'chapter':ch,'status':'generating','completed_questions':limit,'question_count':len(questions),'flagged_count':len(flagged),'retries_used':state(ch).get('retries_used',0),'updated_at':now()})
        log(ch,(limit+4)//5,f'Checkpoint: {limit}/{len(questions)} questions; {len(flagged)} flagged.')
    if submit:
        st=state(ch);st.update(status='ready_for_check',updated_at=now());write(folder/'status.json',st);log(ch,'complete','Chapter complete; submitted to independent checker.')
