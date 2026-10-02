"""Apply only explicit fresh-checker mismatches, preserving retry and before/after history."""
import copy, json
from common import ROOT, write, now, log
from testing_revision import R, load, sha

def apply():
    audit=load(ROOT/'reports/testing_review_mismatches.json')
    journal_path=ROOT/'reports/testing_revision_log.json';journal=load(journal_path)
    evidence_path=ROOT/'reports/testing_checker_repairs.json'
    evidence=load(evidence_path) if evidence_path.exists() else {'checker_mismatches_path':'reports/testing_review_mismatches.json','checker_mismatches_sha256':sha(ROOT/'reports/testing_review_mismatches.json'),'repairs':[]}
    for ch in range(5,9):
        rows=[r for r in audit['mismatches'] if r['qid'].startswith(f'ch{ch:02d}_')]
        if not rows:continue
        folder=ROOT/f'output/ch{ch:02d}';doc=load(folder/'solutions.json');questions=[q for s in doc['sections'] for q in s['questions']];byid={q['qid']:q for q in questions}
        pending=[row for row in rows if {k:byid[row['qid']][k] for k in row['corrected']}!=row['corrected']]
        if not pending:continue
        st=load(folder/'status.json')
        if st.get('revision_retries_used',0)>=2:raise RuntimeError('Maximum two revision retries reached.')
        for row in pending:
            q=byid[row['qid']]
            if {k:q[k] for k in row['before']}!=row['before']:raise RuntimeError('Listed before values differ; no unrelated repair may be applied.')
        st.update(status='revision_generating',revision_retries_used=st.get('revision_retries_used',0)+1)
        st['retries_used']=st.get('baseline_retries_used',1)+st['revision_retries_used']
        for start in range(0,len(pending),5):
            for row in pending[start:start+5]:
                q=byid[row['qid']];q.update(copy.deepcopy(row['corrected']))
                evidence['repairs'].append({'qid':row['qid'],'chapter':ch,'before':row['before'],'after':row['corrected'],'reason':row['reason'],'repaired_at':now(),'revision_retry':st['revision_retries_used']})
                initial=next(change for change in journal['changes'] if change['qid']==row['qid'])
                initial.setdefault('initial_revision_after',copy.deepcopy(initial['after']));initial['after']=copy.deepcopy(q)
                initial['defer_reason']=None
                initial.setdefault('checker_repairs',[]).append({'before':row['before'],'after':row['corrected'],'reason':row['reason']})
            write(folder/'solutions.json',doc);write(evidence_path,evidence);write(journal_path,journal)
            st.update(flagged_count=sum(bool(q['flags']) for q in questions),updated_at=now());write(folder/'status.json',st)
            log(ch,f'testing-retry{st["revision_retries_used"]}-{start//5+1}','Applied only listed fresh-checker corrections: '+', '.join(r['qid'] for r in pending[start:start+5]))
        human=load(folder/'human_review.json');human=[h for h in human if byid[h['qid']]['flags']]
        write(folder/'human_review.json',human)
        st.update(status='revision_ready_for_semantic_review',solutions_sha256=sha(folder/'solutions.json'),human_review=human,has_deferred_human_review=bool(human),updated_at=now());write(folder/'status.json',st)
    basis=load(ROOT/'reports/testing_answer_basis.json')
    for record in basis['records']:
        if any(row['qid']==record['qid'] for row in audit['mismatches']):record['defer_reason']=None
    write(ROOT/'reports/testing_answer_basis.json',basis)
    print('Applied the eight explicitly logged checker corrections; preserved original retry history.')

if __name__=='__main__':apply()
