"""Apply exactly the independently logged Chapter5 issues; leave all other qids intact."""
from common import *
import copy,hashlib
folder=ROOT/'output/ch05';data=json.loads((folder/'solutions.json').read_text(encoding='utf-8'));original=copy.deepcopy(data)
st=state(5)
if st.get('status')=='passed':raise SystemExit('Passed chapter is protected.')
if st.get('retries_used',0)>=2:raise SystemExit('Retry limit reached; explicit human review required.')
review=json.loads((ROOT/'reports/ch05_semantic_review.json').read_text(encoding='utf-8'))
listed={item['qid'] for item in review['mismatches']}
targets={'ch05_think_2','ch05_ex_10','ch05_ex_14'}
if listed!=targets:raise SystemExit(f'Issue list differs: {listed}')
patches=[]
for s in data['sections']:
    for q in s['questions']:
        if q['qid'] not in targets:continue
        before=copy.deepcopy(q)
        if q['qid']=='ch05_think_2':q.update(solution_steps=[],final_answer='',flags=['uncertain'])
        if q['qid']=='ch05_ex_10':q['question_text']=re.sub(r'\s*Exploration\|Grade 9\s*92\s*$','',q['question_text'])
        if q['qid']=='ch05_ex_14':q['question_text']=q['question_text'].replace('y Student','• Student')
        patches.append({'qid':q['qid'],'before':before,'after':copy.deepcopy(q),'reason':next(m['reason'] for m in review['mismatches'] if m['qid']==q['qid'])})
for old_s,new_s in zip(original['sections'],data['sections']):
    for old,new in zip(old_s['questions'],new_s['questions']):
        if old['qid'] not in targets:assert old==new
write(ROOT/'reports/ch05_retry1_changes.json',{'chapter':5,'retry':1,'time':now(),'changes':patches,'untouched_qids_verified':114})
write(folder/'solutions.json',data)
hr=json.loads((folder/'human_review.json').read_text(encoding='utf-8'))
hr.append({'qid':'ch05_think_2','flags':['uncertain'],'reason':'Supplied chapter refers to earlier learning but does not explain the general distinction between evaporation and boiling; additional authorised source is needed.'})
write(folder/'human_review.json',hr)
st.update(status='ready_for_check',retries_used=1,flagged_count=13,updated_at=now());write(folder/'status.json',st)
log(5,'retry1','Changed only ch05_think_2, ch05_ex_10 and ch05_ex_14 from independent mismatch log; preserved114otherqids.');print('Corrected3listedqids; resubmitted retry1.')
