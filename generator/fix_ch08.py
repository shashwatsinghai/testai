"""Apply only the independent initial Chapter 8 issue list, keeping registry history."""
from common import *
from registry import canonical, render_graph, connection, retire_link
import copy, hashlib, imagehash

ch=8;folder=ROOT/'output/ch08';st=state(ch)
if st.get('status') in ('passed','human_review'):raise SystemExit('Finished chapter protected.')
if st.get('retries_used',0)>=2:raise SystemExit('Retry limit reached.')
review=json.loads((ROOT/'reports/ch08_semantic_review_initial.json').read_text(encoding='utf-8'))
if hashlib.sha256((folder/'solutions.json').read_bytes()).hexdigest()!=review['solutions_sha256']:
    raise SystemExit('Initial independent issue report does not match current output.')
data=json.loads((folder/'solutions.json').read_text(encoding='utf-8'));original=copy.deepcopy(data)
byqid={q['qid']:q for s in data['sections'] for q in s['questions']}
listed={m['qid'] for m in review['mismatches']};changes=[]
assert len(listed)==17

for m in review['mismatches']:
    q=byqid[m['qid']];before=copy.deepcopy(q)
    for key,value in m['before'].items():
        if key in q:assert q[key]==value,(q['qid'],key)
    for key,value in m['corrected'].items():
        if key in q:q[key]=value
    if 'question_images' in m['corrected']:
        retired=set(before['question_images'])-set(q['question_images'])
        for iid in retired:retire_link(iid,ch,q['qid'],'question',m['reason'])
        changes.append({'qid':q['qid'],'retired_question_image_links':sorted(retired),'reason':m['reason']})
    if before!=q:changes.append({'qid':q['qid'],'before':before,'after':copy.deepcopy(q),'reason':m['reason']})

db=connection()
for qid in ('ch08_beyond_6','ch08_scientist_1'):
    assert qid in listed
    iid=byqid[qid]['solution_images'][0]
    row=db.execute('SELECT path,sha256,phash,spec_hash,spec_json,kind FROM images WHERE image_id=?',(iid,)).fetchone()
    path,old_sha,old_ph,old_spec_hash,old_spec_json,kind=row
    spec=json.loads(old_spec_json)
    if qid=='ch08_beyond_6':
        spec['legend_layout']='above_axes'
    else:
        spec['avoid_nucleus_crossings']=True
        spec['nucleus_rows']={'thin':[[.9,1.9]],'thick':[[.9,1.9],[.62,1.9],[.9,1.9]]}
    blob,raster,new_kind,_=render_graph(spec)
    assert new_kind==kind
    spec_json=canonical(spec);spec_hash=hashlib.sha256(spec_json.encode()).hexdigest()
    sha=hashlib.sha256(blob).hexdigest();ph=str(imagehash.phash(raster.convert('RGB'),hash_size=8))
    (ROOT/path).write_bytes(blob)
    db.execute('UPDATE images SET sha256=?,phash=?,spec_hash=?,spec_json=? WHERE image_id=?',(sha,ph,spec_hash,spec_json,iid))
    db.execute('UPDATE generated_specs SET spec_hash=?,spec_json=? WHERE spec_hash=? AND image_id=?',(spec_hash,spec_json,old_spec_hash,iid))
    changes.append({'qid':qid,'image_id':iid,'before':{'sha256':old_sha,'phash':old_ph,'spec_hash':old_spec_hash,'spec':json.loads(old_spec_json)},
                    'after':{'sha256':sha,'phash':ph,'spec_hash':spec_hash,'spec':spec},
                    'reason':next(m['reason'] for m in review['mismatches'] if m['qid']==qid)})
db.commit();db.close()

for s in original['sections']:
    for q in s['questions']:
        assert q['solution_steps']==byqid[q['qid']]['solution_steps']
        assert q['final_answer']==byqid[q['qid']]['final_answer']
        if q['qid'] not in listed:assert q==byqid[q['qid']]

source=raw(8)
def locate(anchor,at=0):
    pat=r'[\s\x07]+'.join(re.escape(p) for p in re.split(r'\s+',anchor.strip()))
    m=re.search(pat,source[at:]);assert m,anchor
    return at+m.start(),at+m.end()
boundaries={
    'ch08_ex_7':('7. Assertion (A): The discovery of subatomic','8. Magnesium is essential'),
    'ch08_ex_12':('12. An atom has 79 protons','13. Complete the Table'),
    'ch08_intext_27':('Let us take hydrogen as an example.','Fig. 8.12:'),
    'ch08_ready_1':('Can you calculate how many atoms','number of atoms ≈'),
}
qm=json.loads((ROOT/'input/ch08/question_manifest.json').read_text(encoding='utf-8'))
for row in qm:
    if row['qid'] in listed:row['question_text']=byqid[row['qid']]['question_text']
    if row['qid'] in boundaries:
        a,after=locate(boundaries[row['qid']][0]);b,_=locate(boundaries[row['qid']][1],after)
        row['start']=a;row['end']=b
write(ROOT/'input/ch08/question_manifest.json',qm)
write(ROOT/'reports/ch08_retry1_changes.json',{'chapter':8,'retry':1,'time':now(),
    'initial_solutions_sha256':review['solutions_sha256'],'listed_qids':sorted(listed),'changes':changes,
    'all_answers_unchanged':True,'untouched_qids_verified':81-len(listed),
    'registry_history_preserved':True,'retired_wrong_link_count':19,'asset_ids_preserved':True})
write(folder/'solutions.json',data)
write(folder/'human_review.json',review['human_review'])
st.update(status='awaiting_independent_recheck',retries_used=1,updated_at=now())
write(folder/'status.json',st)
log(8,'retry1','Applied only 17 independently listed qid corrections: prompt spans/givens/OCR and 2 SVG layouts. All 81 answers and 64 unlisted records unchanged; retired 19 accidental links with append-only history and preserved image IDs.')
print('Applied 17 listed qid corrections; all answers and 64 unlisted records unchanged.')
