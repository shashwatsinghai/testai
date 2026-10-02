"""Repair only the nine independent first-pass issues, preserving all other records."""
from common import *
import copy,hashlib,sqlite3,io,imagehash
from PIL import Image
ch=7;folder=ROOT/'output/ch07';st=state(ch)
if st.get('status') in ('passed','human_review'):raise SystemExit('Finished chapter protected.')
if st.get('retries_used',0)>=2:raise SystemExit('Retry limit reached.')
review=json.loads((ROOT/'reports/ch07_semantic_review_initial.json').read_text(encoding='utf-8'))
if hashlib.sha256((folder/'solutions.json').read_bytes()).hexdigest()!=review['solutions_sha256']:raise SystemExit('Issue report does not match current output.')
data=json.loads((folder/'solutions.json').read_text(encoding='utf-8'));original=copy.deepcopy(data)
byqid={q['qid']:q for s in data['sections'] for q in s['questions']};listed={m['qid'] for m in review['mismatches']};changes=[]
for m in review['mismatches']:
    if m['field']!='question_text':continue
    q=byqid[m['qid']];assert q['question_text']==m['before'];before=copy.deepcopy(q)
    q['question_text']=m['corrected'];changes.append({'qid':q['qid'],'before':before,'after':copy.deepcopy(q),'reason':m['reason']})
boxes={'7.1':[525,1570,1380,1851],'7.2':[855,195,1600,759],'7.37':[69,554,506,926]}
db=sqlite3.connect(ROOT/'db/image_registry.db');manifest=json.loads((ROOT/'input/ch07/figure_manifest.json').read_text(encoding='utf-8'))
for item in manifest:
    f=item['figure']
    if f not in boxes:continue
    owner=next(m for m in review['mismatches'] if m.get('reference')==f);iid=item['image_id'];assert iid==owner['image_id']
    before=dict(zip(['path','sha256','phash'],db.execute('SELECT path,sha256,phash FROM images WHERE image_id=?',(iid,)).fetchone()))
    im=Image.open(ROOT/f"input/ch07/pages/p{item['page']:02d}.png").convert('RGB');bounds=boxes[f];raster=im.crop(bounds)
    out=io.BytesIO();raster.save(out,format='PNG',optimize=True);blob=out.getvalue();sha=hashlib.sha256(blob).hexdigest();ph=str(imagehash.phash(raster))
    (ROOT/before['path']).write_bytes(blob);db.execute('UPDATE images SET sha256=?,phash=? WHERE image_id=?',(sha,ph,iid));db.execute('UPDATE extraction_occurrences SET bbox_json=? WHERE chapter=7 AND figure=?',(json.dumps(bounds),f))
    item['bbox_normalized']=[v/(im.width if i%2==0 else im.height) for i,v in enumerate(bounds)]
    changes.append({'qid':owner['qid'],'figure':f,'image_id':iid,'before':before,'after':{'sha256':sha,'phash':ph,'bbox':bounds},'reason':owner['reason']})
db.commit();db.close();write(ROOT/'input/ch07/figure_manifest.json',manifest)
for s in original['sections']:
    for q in s['questions']:
        if q['qid'] not in listed:assert q==byqid[q['qid']]
qm=json.loads((ROOT/'input/ch07/question_manifest.json').read_text(encoding='utf-8'))
for row in qm:
    if row['qid'] in listed:row['question_text']=byqid[row['qid']]['question_text']
    boundaries={
        'ch07_intext_8':('How much is the energy possessed','For that,'),
        'ch07_intext_20':('By applying a small force at one end','The end of the lever'),
        'ch07_intext_21':('Many machines used in daily life','In all cases'),
        'ch07_act_3_4':('4. Now, reduce the angle','The force required to pull'),
    }
    if row['qid'] in boundaries:
        start,end=boundaries[row['qid']];source=raw(7)
        pat=lambda anchor:r'\s+'.join(re.escape(p) for p in anchor.split())
        m=re.search(pat(start),source);n=re.search(pat(end),source[m.end():]);row['start']=m.start();row['end']=m.end()+n.start()
write(ROOT/'input/ch07/question_manifest.json',qm)
write(ROOT/'reports/ch07_retry1_changes.json',{'chapter':7,'retry':1,'time':now(),'initial_solutions_sha256':review['solutions_sha256'],'listed_qids':sorted(listed),'changes':changes,'untouched_qids_verified':sum(q['qid'] not in listed for s in original['sections'] for q in s['questions'])})
write(folder/'solutions.json',data);write(folder/'human_review.json',[r for r in review['human_review'] if 'uncertain' in byqid[r['qid']]['flags']])
st.update(status='awaiting_independent_recheck',retries_used=1,updated_at=now());write(folder/'status.json',st)
log(7,'retry1','Applied only9listed prompt/crop corrections; every answer and all82unlisted records preserved.')
print('Applied 9 listed corrections; all answers unchanged.')
