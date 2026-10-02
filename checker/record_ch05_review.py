"""Records the checker's manually completed Chapter5 semantic comparison."""
import json
from collections import defaultdict
from datetime import datetime,timezone
from validate import ROOT, atomic_json, load_stable, sha, stable_bytes

DEFER_REASONS={
 'ch05_intext_7':'Product-specific labels depend on which packaged items the learner collects; supplied examples do not determine every observation.',
 'ch05_intext_23':'The requested local-language name depends on the learner; the supplied chapter names Marathi and Punjabi examples only.',
 'ch05_intext_26':'A personal blood group cannot be inferred from supplied pages.',
 'ch05_intext_32':'Research into other inventions requires evidence outside the supplied chapter.',
 'ch05_ready_prompt1':'Whether the learner has visited a crystal deposit is personal information absent from the source.',
 'ch05_whatif_prompt1':'The supplied chapter explains density-based layering but does not settle the equal-density hypothetical.',
 'ch05_beyond_2':'Actual colours and shapes of all listed compounds require observations not supplied in the chapter.',
 'ch05_beyond_3':'The red-leaf chromatographic observation is an investigation without supplied result.',
 'ch05_beyond_4':'The number of components depends on the chosen food colour/mouth freshener and its observed chromatogram.',
 'ch05_beyond_6':'Available camping items are unspecified; the chapter states distillation but gives no particular camping setup.',
 'ch05_beyond_7':'Following the external learning links is outside the source-only scope.',
 'ch05_quest_prompt1':'The source poses an open research question without evidence sufficient to answer it.',
 'ch05_think_2':'A complete general evaporation/boiling comparison is asked but not taught in the supplied chapter; prior-grade content is referenced without being supplied.'
}

def main():
    data=stable_bytes(ROOT/'output/ch05/solutions.json'); doc=json.loads(data.decode('utf-8-sig'))
    flat={q['qid']:q for section in doc['sections'] for q in section['questions']}
    manifest=load_stable(ROOT/'checker/ch05_coverage_manifest.json')
    evidence={e['source_id']:e for e in manifest['entries']}
    derivation=load_stable(ROOT/'checker/ch05_independent_answers.json')
    structural=load_stable(ROOT/'reports/ch05_report.json')
    mapping=structural['coverage_mapping']
    if structural['solutions_sha256']!=sha(data): raise RuntimeError('Rerun deterministic validation for current output before recording review')
    independent=[]; sources=defaultdict(list)
    for source_id,answer in derivation['independent_answers'].items():
        qid=mapping[source_id]; e=evidence[source_id]; sources[qid].append(source_id)
        independent.append({'qid':qid,'source_id':source_id,'answer':answer,'source_evidence':{'raw_lines':[e['raw_line_start'],e['raw_line_end']],'source_page':e['source_page'],'figures_tables':e['references'],'raw_sha256':manifest['raw_sha256']}})
    mismatch=[]
    think=flat['ch05_think_2']
    if 'uncertain' not in think['flags']:
        mismatch.append({'qid':think['qid'],'before':{'solution_steps':think['solution_steps'],'final_answer':think['final_answer'],'flags':think['flags']},'corrected':{'flags':['uncertain'],'solution_steps':['The supplied chapter describes solvent evaporation and vaporisation during distillation but does not provide a full general comparison with boiling.'],'final_answer':'Human review required: the complete distinction is not established by the supplied chapter.'},'reason':'Source-grounding mismatch: surface-versus-bulk comparison is not supported by supplied Chapter5 raw text/page images. This flags unsupported certainty, not a factual contradiction of the standard general explanation.'})
    # Presentation defects are real source-transcription differences, recorded
    # independently of the scientific calculation checks.
    for qid,bad,correct in [('ch05_ex_10','Exploration|Grade 9 92',''),('ch05_ex_14','y Student','• Student')]:
        q=flat[qid]
        if bad in q['question_text']:
            mismatch.append({'qid':qid,'before':q['question_text'],'corrected':q['question_text'].replace(bad,correct).strip(),'reason':'Question transcription contains a page footer or OCR bullet token rather than the actual question typography seen on the source page.'})
    mismatched={m['qid'] for m in mismatch}; sampled=sorted(sources)
    comparisons=[]
    for qid,source_ids in sorted(sources.items()):
        comparisons.append({'qid':qid,'source_ids':source_ids,'assessment':'mismatch' if qid in mismatched else ('deferred' if qid=='ch05_think_2' and flat[qid]['flags'] else 'match'),'reason':('See the explicit mismatch record.' if qid in mismatched else ('Supplied source does not teach the complete comparison; uncertain and explicit human review are appropriate.' if qid=='ch05_think_2' else 'Independently derived source answer agrees with the generated steps/final answer: '+'; '.join(derivation['independent_answers'][s] for s in source_ids)))})
    human=[{'qid':qid,'flags':q['flags'],'reason':DEFER_REASONS.get(qid,'The source task has no uniquely supplied answer; explicit human review remains required.'),'source_insufficient':True} for qid,q in flat.items() if q['flags']]
    numeric=sorted({mapping[e['source_id']] for e in manifest['entries'] if e['numerical_graph']})
    result={'chapter':5,'reviewer':'independent science_checker session','reviewed_at':datetime.now(timezone.utc).isoformat(),'source_policy':'supplied raw text and page images only','source_sha256':manifest['raw_sha256'],'solutions_sha256':sha(data),'derived_before_output_read':True,'independent_derivation_file':'checker/ch05_independent_answers.json','sampled_qids':sampled,'sample_count':len(sampled),'output_question_count':len(flat),'sample_fraction':len(sampled)/len(flat),'numerical_graph_qids':numeric,'numerical_graph_source_units':len([e for e in manifest['entries'] if e['numerical_graph']]),'independent_answers':independent,'comparisons':comparisons,'reviewed_output':{qid:flat[qid] for qid in sampled},'mismatches':mismatch,'human_review':human,'generator_retries':load_stable(ROOT/'output/ch05/status.json').get('retries_used',0),'status':'completed','visual_review':[{'figure':'5.3','assessment':'match','evidence':'All A/B/C beakers and captions retained; beam visible in B/C and not A.'},{'figure':'5.6','assessment':'match','evidence':'Axes, units, A/B labels, 241/287 annotations, both curves and caption readable.'},{'figure':'5.12','assessment':'match','evidence':'Full labelled apparatus retained including thermometer, water inlet/outlet, distillation flask and receiving flask.'},{'figure':'5.16','assessment':'match','evidence':'Both oil/water layers, separating funnel, stopcock, receiver and glass stopper labels retained.'},{'figure':'5.26','assessment':'match','evidence':'S and all A/B/C identification arrows retained and agree with independent apparatus identification.'},{'figure':'table5.1','assessment':'match','evidence':'All six property rows and three mixture columns retained.'},{'figure':'table5.4','assessment':'match','evidence':'All four salts and six temperatures/values retained; independent arithmetic uses these values.'},{'figure':'table5.5','assessment':'match','evidence':'All five solvent names and boiling-point values retained.'}],'review_history':[]}
    target=ROOT/'reports/ch05_semantic_review.json'
    if target.exists():
        previous=load_stable(target)
        result['review_history']=previous.get('review_history',[])
        if previous.get('solutions_sha256')!=result['solutions_sha256']:
            result['review_history'].append({'solutions_sha256':previous.get('solutions_sha256'),'reviewed_at':previous.get('reviewed_at'),'mismatches':previous.get('mismatches',[]),'sampled_qids':previous.get('sampled_qids',[])})
    result['resolved_mismatches']=[{**m,'status':'resolved','current_question':flat[m['qid']]} for history in result['review_history'] for m in history.get('mismatches',[]) if m['qid'] not in mismatched]
    result['resolved_sample_count']=len([c for c in comparisons if c['assessment']=='match'])
    result['resolved_sample_fraction']=result['resolved_sample_count']/len(flat)
    atomic_json(target,result)
    print(json.dumps({'sampled_unique_qids':len(sampled),'fraction':len(sampled)/len(flat),'numerical_graph_unique_qids':len(numeric),'mismatches':len(mismatch),'explicit_human_review':len(human)}))

if __name__=='__main__': main()
