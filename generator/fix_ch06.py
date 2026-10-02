"""Apply only the independent first-pass issue list, recording before and after."""
from common import *
from registry import link
import copy,hashlib,sqlite3,io,imagehash
from PIL import Image
ch=6;folder=ROOT/'output/ch06';st=state(ch)
if st.get('status') in ('passed','human_review'):raise SystemExit('Finished chapter protected.')
if st.get('retries_used',0)>=2:raise SystemExit('Retry limit reached.')
requests=json.loads((ROOT/'reports/ch06_requested_fixes.json').read_text(encoding='utf-8'))
data=json.loads((folder/'solutions.json').read_text(encoding='utf-8'));original=copy.deepcopy(data)
if hashlib.sha256((folder/'solutions.json').read_bytes()).hexdigest()!=requests['solutions_sha256']:raise SystemExit('Issue report does not match the current snapshot.')
byqid={q['qid']:q for s in data['sections'] for q in s['questions']};listed={m['qid'] for m in requests['mismatches']};changes=[]
for m in requests['mismatches']:
    correction=m['corrected']
    if 'crop_requirement' in correction:continue
    if m['before'] is None:
        q=copy.deepcopy(correction);next(s for s in data['sections'] if s['section_id']=='intext')['questions'].append(q);byqid[q['qid']]=q
        changes.append({'qid':q['qid'],'before':None,'after':copy.deepcopy(q),'reason':m['reason']});continue
    q=byqid[m['qid']];before=copy.deepcopy(q)
    for key,value in m['before'].items():assert q[key]==value,(q['qid'],key)
    q.update(correction);changes.append({'qid':q['qid'],'before':before,'after':copy.deepcopy(q),'reason':m['reason']})
for iid in byqid['ch06_intext_26']['question_images']:link(iid,6,'ch06_intext_26','question')
db=sqlite3.connect(ROOT/'db/image_registry.db');manifest=json.loads((ROOT/'input/ch06/figure_manifest.json').read_text(encoding='utf-8'))
boxes={'6.23':[.714,.180,.970,.564],'6.32':[.609,.297,.918,.439],'6.42':[.035,.616,.225,.916]}
for item in manifest:
    if item['figure'] not in boxes:continue
    iid=item['image_id'];before=dict(zip(['path','sha256','phash'],db.execute('SELECT path,sha256,phash FROM images WHERE image_id=?',(iid,)).fetchone()))
    im=Image.open(ROOT/f"input/ch06/pages/p{item['page']:02d}.png").convert('RGB');box=boxes[item['figure']];bounds=[round(v*(im.width if i%2==0 else im.height)) for i,v in enumerate(box)];im=im.crop(bounds)
    out=io.BytesIO();im.save(out,format='PNG',optimize=True);blob=out.getvalue();sha=hashlib.sha256(blob).hexdigest();ph=str(imagehash.phash(im));(ROOT/before['path']).write_bytes(blob)
    db.execute('UPDATE images SET sha256=?,phash=? WHERE image_id=?',(sha,ph,iid));db.execute('UPDATE extraction_occurrences SET bbox_json=? WHERE chapter=6 AND figure=?',(json.dumps(bounds),item['figure']));item['bbox_normalized']=box
    owner=next(m for m in requests['mismatches'] if m['corrected'].get('figure')==item['figure'])
    changes.append({'qid':owner['qid'],'figure':item['figure'],'image_id':iid,'before':before,'after':{'sha256':sha,'phash':ph,'bbox':bounds},'reason':owner['reason']})
db.commit();db.close();write(ROOT/'input/ch06/figure_manifest.json',manifest)
for s in original['sections']:
    for q in s['questions']:
        if q['qid'] not in listed:assert q==byqid[q['qid']]
qm=json.loads((ROOT/'input/ch06/question_manifest.json').read_text(encoding='utf-8'))
for row in qm:
    if row['qid'] in listed:row['question_text']=byqid[row['qid']]['question_text']
a,b=span(raw(6),'It is natural to ask','Newton’s second')
qm.append({'section_id':'intext','number':'—','qid':'ch06_intext_30','question_text':byqid['ch06_intext_30']['question_text'],'source_pages':[8],'start':a,'end':b,'figures':[],'numerical_or_graph':False});write(ROOT/'input/ch06/question_manifest.json',qm)
write(ROOT/'reports/ch06_retry1_changes.json',{'chapter':6,'retry':1,'time':now(),'listed_qids':sorted(listed),'changes':changes,'untouched_qids_verified':sum(q['qid'] not in listed for s in original['sections'] for q in s['questions'])})
write(folder/'solutions.json',data)
review=json.loads((ROOT/'reports/ch06_semantic_review.json').read_text(encoding='utf-8'));write(folder/'human_review.json',review['human_review'])
st.update(status='ready_for_check',retries_used=1,question_count=109,completed_questions=109,updated_at=now());write(folder/'status.json',st)
log(6,'retry1','Applied only14listed transcription/image fixes; added omitted intext30; all numerical answers unchanged. Preserved every unlisted qid.')
print('Applied listed fixes; submitted chapter6 retry1 with109questions.')
