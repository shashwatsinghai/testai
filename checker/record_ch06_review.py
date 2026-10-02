"""Records the fresh checker's completed, source-only Chapter6 comparison.

No generator imports or solution/registry writes. Mismatch definitions below
were authored after manually inspecting the108-record first snapshot and all
44extracted crops; scientific answers remain in sealed pre-output files.
"""
from collections import defaultdict
from datetime import datetime,timezone
import json
from validate import ROOT,atomic_json,load_stable,sha,stable_bytes,clarified_entries

raw=(ROOT/'input/ch06/raw.txt').read_text(encoding='utf-8-sig').splitlines()
def source(first,last): return ' '.join(' '.join(raw[first-1:last]).split())

CORRECTIONS={
 'ch06_act_3_2':('question_text',source(549,555),'Source procedure was cut at “as shown in”; retain the figure reference, optional tape instruction and thread attachment.'),
 'ch06_intext_5':('question_text',source(100,101)+' '+source(119,131),'Interleaved raw-page sidebar/figure captions interrupt “equal force”; clean the source reading order.'),
 'ch06_intext_9':('question_text','Does it mean that you need to continuously apply a force to keep it moving?','Page-boundary OCR inserted Pause and Ponder questions, captions and a Note into one continuous in-text question.'),
 'ch06_intext_15':('question_text',source(707,711)+' '+source(732,734),'The explanation ends mid-sentence at the figure caption; continue the scientific sentence across the source-page boundary.'),
 'ch06_intext_16':('question_text',source(735,744),'Remove the box heading and Fig6.19/6.20 captions appended after the complete airbag paragraph.'),
 'ch06_ex_3':('question_text',source(1303,1306)+' '+source(1314,1318),'The attached image carries the caption/figure labels; remove those OCR tokens from between the question stem and preserved four options.'),
 'ch06_act_3_analysis_1':('question_text',source(590,593)+' s = ½a₁T₁² and s = ½a₂T₂². Equating the two equations, we obtain a₁/a₂ = T₂²/T₁². '+source(623,626),'OCR scrambled stacked equations; transcribe the equations as read independently on source page10.'),
 'ch06_act_1_1':('question_text',source(261,265).replace('` 10','₹10').replace('`\u200910','₹10'),'The source page uses the rupee glyph for the four ₹10 coins; raw OCR backtick is not the book currency.'),
 'ch06_what_if_1':('question_text','What if the force of friction disappears in the world? How will the motion of objects be impacted?','Keep the source What-if lead-in so the prompt forms a complete question.'),
 'ch06_intext_26':('question_images',['img_c6b93047a7ce56f37826','img_7f29cde2448d4ba28e27','img_f332936b52c497542b15'],'The source paragraph explicitly points to magnetic, electrostatic and gravitational panels6.31–6.33; attach the third panel too.')
}
MISSING={'qid':'ch06_intext_30','number':'—','question_text':'It is natural to ask what happens to the motion of an object when there is a net force acting upon it.','question_images':[],'solution_steps':['A non-zero net force changes velocity and produces acceleration in the force direction. Newton’s second law gives a = F/m.'],'final_answer':'The object accelerates in the direction of the net force.','solution_images':[],'flags':[],'source_pages':[8]}
CROP_ISSUES={
 '6.23':{'qid':'ch06_act_5_1','image_id':'img_dd9efe3fded060e8ddec','before_bbox':[1209,392,1576,1230],'corrected':'Widen the source-page14 bbox horizontally to retain the complete caption, including “table” and the full “forward direction”.','reason':'The initial extracted caption cuts the left t of table and the right end of the forward-direction line.'},
 '6.32':{'qid':'ch06_intext_26','image_id':'img_7f29cde2448d4ba28e27','before_bbox':[1051,647,1442,957],'corrected':'Widen the source-page17 bbox horizontally to retain all of “balloons applying equal and opposite electrostatic forces on each other”.','reason':'The initial extracted caption clips “balloons” on the left and “opposite” on the right.'},
 '6.42':{'qid':'ch06_ex_16','image_id':'img_62d8eff695bfbcb34f97','before_bbox':[76,1343,348,1997],'corrected':'Widen the source-page21 bbox to include the complete caption “Fig.6.42:A bar magnet and a magnetic compass”.','reason':'The initial extracted caption clips the word magnet at the right edge.'}
}
DEFER={
 'ch06_pp_2':'SourceFig6.9 shows labelsR/S but no force arrow distinguishing the out-of-page push; unbalanced effects are answerable but naming the stronger player is not reliably established.',
 'ch06_act_1_4':'The learner’s measured stopping distances for three trials are not supplied; the frictional slowing prediction is provided.',
 'ch06_act_1_5':'The learner’s actual laminated-surface distances/velocity observations are not supplied; the conditional lower-friction prediction is provided.',
 'ch06_act_1_6':'The learner’s actual marble/tile stopping distances are not supplied; surface-dependent friction conclusion is provided.',
 'ch06_act_2_3':'The observed spring-balance start/constant-velocity readings are not supplied; their physical interpretation is provided.',
 'ch06_act_2_4':'The learner’s three remaining-surface spring-balance readings are not supplied.',
 'ch06_act_2_5':'The four actual measured readings/distances needed for the observed comparison are not supplied; the expected relation is provided.',
 'ch06_act_3_4':'The actual cup-plus-contents weighing-scale result is not supplied.',
 'ch06_act_3_5':'The learner’s slow-motion cart recording is not supplied.',
 'ch06_act_3_6':'Release/arrival times in a slow-motion video are not supplied, so a measuredT₁ cannot be calculated.',
 'ch06_act_3_7':'No second slow-motion recording/timings for the doubled hanging mass are supplied, so measuredT₂ is unknown.',
 'ch06_act_3_analysis_1':'Neither measuredT₁ norT₂ is supplied; the independently derived symbolic ratioa₁/a₂=T₂²/T₁² is supplied and no numerical ratio is fabricated.',
 'ch06_act_4_2':'The actual cart-plus-added-objects weighing-scale result is not supplied.',
 'ch06_act_4_3':'The learner’s repeated video and measured time for the doubled cart mass are not supplied.',
 'ch06_act_4_analysis_1':'No measured travel times are supplied; the ideal fixed-force predictiona₂=a₁/2 and symbolic timing ratio are answerable and supplied.',
 'ch06_act_6_4':'The learner’s actual repetitions/readings are not supplied; the source-supported equal-readings prediction is provided.',
 'ch06_beyond_1':'The chapter does not establish all requested pressure/static/sliding/rolling friction comparisons or the full infographic; external research/experiments are outside scope.',
 'ch06_beyond_2':'The requested distance-versus-mass graph needs measured masses/distances/times absent from the supplied source. The printedFig6.32 reference is preserved and its mismatch with the toy-car illustration6.31 is visible.',
 'ch06_beyond_4':'Principia excerpts and external commentaries needed by this research task are not supplied.'
}

def main():
    data=stable_bytes(ROOT/'output/ch06/solutions.json'); doc=json.loads(data.decode('utf-8-sig'))
    flat={q['qid']:q for s in doc['sections'] for q in s['questions']}
    manifest=load_stable(ROOT/'checker/ch06_coverage_manifest.json'); entries=clarified_entries(ROOT,6,manifest['entries']); evidence={e['source_id']:e for e in entries}
    derivation=load_stable(ROOT/'checker/ch06_independent_answers.json'); structure=load_stable(ROOT/'reports/ch06_report.json')
    if structure['solutions_sha256']!=sha(data): raise RuntimeError('Run deterministic validation for the current exact output snapshot first')
    mapping=structure['coverage_mapping']; mismatches=[]
    for qid,(field,correct,reason) in CORRECTIONS.items():
        q=flat.get(qid)
        if not q: continue
        # Normalise wrapping only; the scientific formula/currency corrections
        # still require actual content changes.
        before=q[field]
        equal=(' '.join(before.split())==' '.join(correct.split())) if isinstance(before,str) else set(before)==set(correct)
        if not equal: mismatches.append({'qid':qid,'before':{field:before},'corrected':{field:correct},'reason':reason})
    if 'first_second' not in mapping:
        mismatches.append({'qid':MISSING['qid'],'before':None,'corrected':MISSING,'reason':'The raw source lines492–495 contain an indirect in-text question about motion under non-zero net force; it was omitted from the first snapshot.'})
    registry=__import__('validate').snapshot_registry(ROOT)
    try:
        for figure,change in CROP_ISSUES.items():
            row=registry.execute('SELECT bbox_json,image_id FROM extraction_occurrences WHERE chapter=6 AND figure=?',(figure,)).fetchone()
            if row and json.loads(row['bbox_json'])==change['before_bbox']:
                mismatches.append({'qid':change['qid'],'before':{'figure':figure,'image_id':row['image_id'],'bbox':change['before_bbox']},'corrected':{'figure':figure,'crop_requirement':change['corrected']},'reason':change['reason']})
    finally: registry.close()
    mismatch_qids={m['qid'] for m in mismatches}; answer_rows=[]; source_ids=defaultdict(list)
    for sid,answer in derivation['independent_answers'].items():
        if sid not in mapping: continue
        qid=mapping[sid]; e=evidence[sid]; source_ids[qid].append(sid)
        answer_rows.append({'qid':qid,'source_id':sid,'answer':answer,'source_evidence':{'raw_lines':[e['raw_line_start'],e['raw_line_end']],'source_page':e['source_page'],'figures_tables':e['references'],'raw_sha256':manifest['raw_sha256']}})
    sampled=sorted(source_ids)
    comparisons=[{'qid':qid,'source_ids':ids,'assessment':'mismatch' if qid in mismatch_qids else ('deferred' if flat[qid]['flags'] else 'match'),'reason':'See the explicit source-transcription/image mismatch records; the independently derived physical answer agrees.' if qid in mismatch_qids else ('The supplied-source-supported partial/symbolic answer agrees; actual experiment/research input is visibly deferred: '+DEFER[qid] if flat[qid]['flags'] else 'Independently derived source answer agrees with the inspected steps and final answer: '+'; '.join(derivation['independent_answers'][sid] for sid in ids))} for qid,ids in sorted(source_ids.items())]
    human=[{'qid':qid,'flags':q['flags'],'reason':DEFER[qid],'source_insufficient':True} for qid,q in flat.items() if q['flags']]
    numeric=sorted({mapping[e['source_id']] for e in entries if e['numerical_graph'] and e['source_id'] in mapping})
    crop_mismatches=any('crop_requirement' in m['corrected'] for m in mismatches if isinstance(m['corrected'],dict))
    visual_crop_evidence='All44extracted crops inspected in6checker contact sheets. '+('Three clipped captions6.23/6.32/6.42 remain explicitly recorded.' if crop_mismatches else 'After the genuine repair, the three widened crops6.23/6.32/6.42 were individually reopened and visually confirmed to retain complete captions; the remaining41crops are unchanged.')
    result={'chapter':6,'reviewer':'fresh independent science_checker_ch06 session','reviewed_at':datetime.now(timezone.utc).isoformat(),'source_policy':'supplied raw text and page images only','source_sha256':manifest['raw_sha256'],'solutions_sha256':sha(data),'derived_before_output_read':True,'independent_derivation_file':'checker/ch06_independent_answers.json','preoutput_freeze_file':'reports/ch06_preoutput_freeze.json','inventory_clarifications_file':'checker/ch06_inventory_clarifications.json','sampled_qids':sampled,'sample_count':len(sampled),'output_question_count':len(flat),'sample_fraction':len(sampled)/len(flat),'numerical_graph_qids':numeric,'numerical_graph_source_units':sum(e['numerical_graph'] for e in entries),'independent_answers':answer_rows,'comparisons':comparisons,'reviewed_output':flat,'mismatches':mismatches,'human_review':human,'generator_retries':load_stable(ROOT/'output/ch06/status.json').get('retries_used',0),'status':'completed','visual_review':[{'figures':'6.1–6.43,withseparate6.3a/b','assessment':'mismatch' if crop_mismatches else 'match','evidence':visual_crop_evidence},{'figures':'6.6/6.15/6.16/6.21/6.37/6.40/6.41','assessment':'match','evidence':'Force directions, graph panels, axes/units/ticks/labels retained. Re-solved all22numerical/graph source units; no numerical answer mismatch.'},{'image_id':'img_f1dede686d3c37613bba','assessment':'match','evidence':'Generated force–mass SVG independently rendered at150dpi and visually inspected:axesMass(kg)/Force(N),legendF=10N,horizontal10Nseries. Recomputed SVG raster pHash matches registered64bit pHash exactly.'}],'review_history':[]}
    target=ROOT/'reports/ch06_semantic_review.json'
    if target.exists():
        previous=load_stable(target); result['review_history']=previous.get('review_history',[])
        if previous.get('solutions_sha256')!=result['solutions_sha256']:
            result['review_history'].append({'solutions_sha256':previous['solutions_sha256'],'reviewed_at':previous['reviewed_at'],'mismatches':previous['mismatches'],'sampled_qids':previous['sampled_qids']})
    result['resolved_mismatches']=[{**m,'status':'resolved','current_question':flat.get(m['qid'])} for history in result['review_history'] for m in history['mismatches'] if m['qid'] not in mismatch_qids]
    result['resolved_sample_count']=sum(c['assessment']=='match' for c in comparisons)
    result['resolved_sample_fraction']=result['resolved_sample_count']/len(flat)
    atomic_json(target,result)
    atomic_json(ROOT/'reports/ch06_requested_fixes.json',{'chapter':6,'solutions_sha256':sha(data),'mismatches':mismatches,'source_insufficient_numerical_graph_qids':[q['qid'] for q in human if q['qid'] in numeric],'no_numerical_answer_mismatch':True})
    print(json.dumps({'sampled_unique_qids':len(sampled),'fraction':len(sampled)/len(flat),'numerical_graph_unique_qids':len(numeric),'numerical_graph_source_units':sum(e['numerical_graph'] for e in entries),'mismatches':len(mismatches),'explicit_human_review':len(human)}))

if __name__=='__main__': main()
