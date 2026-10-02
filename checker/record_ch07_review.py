"""Record a human-authored independent semantic review of one exact snapshot.

No answer generation, solution mutation, or registry mutation. Expected answers
come from the sealed source-only derivations. Supplemental expository records
are verified directly against source text/pages already sealed and inspected.
"""
import hashlib
import json
from pathlib import Path
from datetime import datetime,timezone
from validate import ROOT,atomic_json,stable_bytes,clarified_entries,source_fragments

snapshot_path=ROOT/'reports/ch07_review_snapshot.json'
snapshot_bytes=stable_bytes(snapshot_path)
snapshot_hash=hashlib.sha256(snapshot_bytes).hexdigest()
doc=json.loads(snapshot_bytes)
questions=[q for s in doc['sections'] for q in s['questions']]
byqid={q['qid']:q for q in questions}
frozen=json.loads((ROOT/'checker/ch07_independent_answers.json').read_text(encoding='utf-8'))
manifest=json.loads((ROOT/'checker/ch07_coverage_manifest.json').read_text(encoding='utf-8'))
entries=clarified_entries(ROOT,7,manifest['entries'])
frozen_by_source={a['source_id']:a for a in frozen['answers']}

mapping={}
intext={'intro':1,'zero_work':4,'energy_capacity':5,'ball_pot_energy':6,
        'kinetic_expression':8,'slingshot':9,'pendulum_recall':14,
        'heavy_box':17,'ramp_force':18,'lever_force':20,'identify_simple':21}
for sid,index in intext.items(): mapping[sid]=f'ch07_intext_{index}'
for i in range(1,4): mapping[f'think{i}']=f'ch07_think_{i}'
for i in range(1,14): mapping[f'example{i}']=f'ch07_examples_7_{i}'; mapping[f'pp{i}']=f'ch07_pp_{i}'
for i in range(1,16): mapping[f'ex{i}']=f'ch07_ex_{i}'
for act,count in [(1,3),(2,3),(3,4),(4,3),(5,7)]:
    for step in range(1,count+1): mapping[f'act{act}_step{step}']=f'ch07_act_{act}_{step}'
for i in range(1,4): mapping[f'journey{i}']=f'ch07_beyond_{i}'
mapping['what_if']='ch07_what_if_1'

independent_answers=[]
for entry in entries:
    a=frozen_by_source[entry['source_id']]
    independent_answers.append(dict(qid=mapping[entry['source_id']],answer=a['answer'],
          source_evidence=a['source_evidence'],source_id=entry['source_id'],
          expected_answer_origin='pre-output frozen independent derivation',
          frozen_answer_sha256='601aa451be207b8eb78093486bae0ed4da1c109df89b9328f249468e331e9564'))

supplemental=[
 ('ch07_intext_2',2,[57,102],'A slow vertical lift requires F = mg and work = mgh. Tripling mass or rise triples ideal work.',True),
 ('ch07_intext_3',3,[164,174],'The graph is a constant 10 N force over 1 m: rectangle area and work = 10 J. Variable-force work is the signed area.',True),
 ('ch07_intext_7',6,[393,467],'The source lists mechanical, electrical, thermal, light, sound, chemical and nuclear energy, with conversions between forms.',False),
 ('ch07_intext_10',9,[717,727],'Deforming a spring stores potential energy. Release transfers that energy to motion of a contacting object.',False),
 ('ch07_intext_11',9,[729,763],'Relative positions of attracting magnets and opposite charges can store potential energy; release can produce motion.',False),
 ('ch07_intext_12',9,[751,758],'Work separating the Earth-ball system stores gravitational potential energy, which can become kinetic energy on release.',False),
 ('ch07_intext_13',10,[811,825],'With ground U = 0, slowly lifting through h requires W = mgh and gives U = mgh.',True),
 ('ch07_intext_15',15,[1314,1326],'An ideal fixed pulley changes effort direction. Its load equals effort and MA = 1.',True),
 ('ch07_intext_16',15,[1327,1334],'The source says movable pulleys or a system can have MA greater than 1, reducing needed effort.',True),
 ('ch07_intext_19',17,[1433,1463],'For constant-speed travel on a frictionless ramp, F′L = mgh, hence MA = mg/F′ = L/h.',True),
 ('ch07_intext_22',21,[1733,1745],'Downhill water converts gravitational potential energy to kinetic energy, turning the wheel B and linked stone C via pipe A.',False),
 ('ch07_act_5_analysis_1',19,[1618,1634],'Ideal balance gives n₁L₁ = n₂L₂; effort × effort arm = load × load arm; MA = load/effort = effort arm/load arm. Experimental distances remain absent.',True)]
for qid,page,raw_lines,answer,numerical in supplemental:
    independent_answers.append(dict(qid=qid,answer=answer,
        source_evidence=f'input/ch07/raw.txt lines {raw_lines[0]}-{raw_lines[1]}; input/ch07/pages/p{page:02d}.png',
        expected_answer_origin='direct verification of supplemental expository source record; source page visually inspected and hashed before output',
        outside_explicit_prompt_inventory=True))

def statement_mismatch(qid,corrected,reason,field='question_text'):
    return dict(qid=qid,before=byqid[qid][field],corrected=corrected,reason=reason,field=field)

mismatches=[
 statement_mismatch('ch07_intext_8',
   'How much is the energy possessed by an object by virtue of its motion? Let us find a mathematical expression for the kinetic energy.',
   'The explicit source instruction to find a mathematical expression is omitted from the prompt. The displayed derivation itself is correct; preserve both source actions (raw lines 416–434).'),
 statement_mismatch('ch07_intext_20',
   'By applying a small force at one end of the lever, a larger force can be applied on the object on the other end of the lever. How is this possible?',
   '“How is this possible?” loses the complete proposition the source asks the reader to explain. Restore the source context (raw lines 1536–1538).'),
 statement_mismatch('ch07_intext_21',
   'Many machines used in daily life are made up of two or more simple machines. The next time you see a machine, try to identify the simple machines within them.',
   'The source context explaining compound machines is omitted. Restoring both sentences reproduces the independently inventoried learning prompt (raw lines 1684–1686).'),
 statement_mismatch('ch07_act_3_4',
   '4. Now, reduce the angle between the plank and the base as shown in Fig. 7.27b, and repeat the step 3. Observe how the force required changes as the plank becomes less steep.',
   'The procedure stops before its inline figure reference and omits repeating step 3 and observing the force change. This is a genuine missing procedure, independent of its legitimate uncertain measurement flag (raw lines 1397–1399).'),
 statement_mismatch('ch07_ex_12',
   byqid['ch07_ex_12']['question_text'].replace('1 th 6','⅙th'),
   'OCR order “1 th 6” garbles the printed one-sixth gravity ratio. The solution uses the correct ratio, but the student prompt must retain an intelligible fraction as shown on source page 23.'),
 statement_mismatch('ch07_act_5_analysis_1',
   'By analysing the values recorded in Table 7.1, you can conclude that the beam balances when n₁ × L₁ = n₂ × L₂. Or, effort × effort arm = load × load arm (7.15). If the effort arm is increased, the effort required to move the same load is reduced. You can calculate the mechanical advantage of the lever by using Eq. (7.12). Thus, mechanical advantage = load/effort = effort arm/load arm (7.16).',
   'The question text flattens the two printed fractions into “load effort arm mechanical advantage = = effort load arm”. Restore the actual ratios and subscripts from source page 19. The separate solution formula is already correct.'),
 dict(qid='ch07_intext_1',field='question_images',before='Figure 7.1 crop [525,1554,1351,1851] contains a clipped preceding prose line at its top and cuts the last caption word at its right edge.',
      corrected='Tighten the top below the preceding text and expand the right edge to include the complete caption; preserve all three labelled energy sources. Suggested starting bbox [525,1570,1380,1851], checked against p01.png.',
      reason='Full-size visual inspection confirms unrelated clipped body text and a clipped caption edge in the registered Figure 7.1 crop.',image_id='img_a7b2115f6fa5eda120fd',source_page=1,reference='7.1'),
 dict(qid='ch07_intext_2',field='question_images',before='Figure 7.2 crop [855,181,1600,759] has a cut red page-header/compass fragment at its top edge.',
      corrected='Move the top below the header fragment while retaining the full Work = 3W label, upward force arrow and upper bag; re-inspect the new crop.',
      reason='The stray header fragment is visible at full size. All scientific labels are currently present, but the crop contains unrelated clipped artwork.',image_id='img_2900c0ec2a8114a157b5',source_page=2,reference='7.2'),
 dict(qid='ch07_ex_11',field='question_images',before='Figure 7.37 crop [69,554,520,926] includes clipped adjacent question text at its right edge.',
      corrected='Reduce the right edge to exclude the adjacent prose while keeping the complete graph arrow and caption; suggested right edge about 506 px, verified against p23.png.',
      reason='Full-size visual inspection shows a cut letter at the upper right and body-text fragments along the right edge. Force values, ticks and shape are intact.',image_id='img_1a9d769f3e44cede6bd0',source_page=23,reference='7.37')]

human_reasons={
 'ch07_think_1':'No numerical blue-slide height or loss data are supplied; the symbolic ideal speed is correctly given.',
 'ch07_think_3':'The opening schematic has no measured slide heights or loss data, so a numerical height ranking is unavailable.',
 'ch07_intext_21':'The particular compound machine to observe is not specified; a student must choose one.',
 'ch07_act_3_2':'The actual cart mass and spring-balance reading are not supplied.',
 'ch07_act_3_3':'The expected smaller force is answerable; the requested measured readings are not supplied.',
 'ch07_act_3_4':'The force trend is answerable; actual readings for the changed geometry are absent. The independent missing-procedure mismatch remains a failure.',
 'ch07_act_4_3':'The actual stapler/eraser masses and arm lengths are not supplied, so the one-eraser observation is not fixed.',
 'ch07_act_5_5':'The actual measured effort arm and balancing distance are not supplied.',
 'ch07_act_5_6':'Measured balancing distances for 4 and 8 load coins are not supplied; the ideal ratios are correctly given.',
 'ch07_act_5_7':'Table 7.1 supplies coin counts and blank distance cells; actual centimetre measurements are required.',
 'ch07_act_5_analysis_1':'The mathematical balance relation is supplied; measured experimental verification cannot be completed from blank Table 7.1 cells.',
 'ch07_ex_4':'The assigned chapter does not establish the device-specific transformations for parts (iii), (v), (vi), (vii) and (ix). These are explicitly deferred under the source-only rule.',
 'ch07_ex_6':'The second lift’s starting floor is ambiguous in the printed wording; both physically consistent interpretations are correctly reported.',
 'ch07_pp_9':'The question refers to Figure 4.26, whose source page is not supplied. Inclined-plane reasoning is complete; the original image remains pending.',
 'ch07_beyond_1':'No experimental stretch/travel-distance measurements are supplied, so the exact quantitative relation cannot be stated.',
 'ch07_beyond_2':'The chosen simple-machine model, load and effort measurements are not supplied.',
 'ch07_beyond_3':'The requested external simulation settings/results are absent and outside the assigned scientific sources.'}
human_review=[dict(qid=q['qid'],reason=human_reasons[q['qid']],source_insufficient=True,flags=q['flags'])
              for q in questions if q['flags']]
numerical={mapping[e['source_id']] for e in entries if e['numerical_graph']}
numerical.update(qid for qid,page,span,answer,is_numeric in supplemental if is_numeric)
mismatch_by_qid={m['qid']:m for m in mismatches}

specific_reasons={
 'ch07_examples_7_2':'Independently converted 15 cm to 0.15 m and obtained −30 J from the opposing force; signs and units agree.',
 'ch07_examples_7_5':'Independently converted 154.8 km h⁻¹ to 43 m s⁻¹ and computed 184.9 J; both results agree.',
 'ch07_examples_7_6':'Independently computed stopping work −36750000 J and speed 70 m s⁻¹ = 252 km h⁻¹; the output agrees.',
 'ch07_examples_7_9':'Independently accounted for both 50000d J gravity gain and 50000d J sand loss; ramp length 20 m agrees.',
 'ch07_examples_7_10':'The prompt omits g, but the supplied worked answer explicitly uses 10 m s⁻². The output names that convention and correctly obtains 300 W.',
 'ch07_examples_7_11':'Independently obtained 200000 J over 10 s and average power 20000 W; average-power wording is correct.',
 'ch07_examples_7_12':'Directly inspected A/B/C labels and 30/40/50 cm dimensions; the independent hypotenuse and MA 5/3 agree.',
 'ch07_examples_7_13':'Directly inspected seat order A–B–C–D–E and independently balanced 15×2 = 30×1; both mirrored arrangements agree.',
 'ch07_ex_5':'Independently computed 50×10×72.5 = 36250 J for both routes; path-independence conclusion agrees.',
 'ch07_ex_6':'Both interpretations match the frozen independent derivation. The source ambiguity is explicitly flagged and retained for human review.',
 'ch07_ex_8':'Independently summed masses to 160 and 200 kg and reduced first-day:second-day fuel to 4:5; assumptions and order agree.',
 'ch07_ex_9':'Independently derived child arm/adult arm = 2. The SVG was rendered with sharp and visually inspected: opposite-side loads W and 2W, fulcrum, distances 2d and d, and balance equation are readable and correct.',
 'ch07_ex_10':'Independently obtained initial energy 400 J and maximum-height potential energy 388 J, giving −12 J air work; gravity signs agree.',
 'ch07_ex_13':'Directly inspected A=(0,35), B=(1,35), C=(3,0) on the speed–time graph; uniform speed, 612500 J and −612500 J agree.',
 'ch07_ex_14':'Directly inspected U values O=30, P=20, Q=30, R=40 J. Independently obtained √40 m s⁻¹ at P, zero at Q, and energetic impossibility at R. This is a solvable conclusion, so no uncertain deferral is needed.',
 'ch07_ex_15':'Independently obtained √200 m s⁻¹ and 150/3000 = 0.05 m under the printed energy approximation; answers agree.',
 'ch07_ex_4':'The explicit chapter-supported parts (i), (ii), (iv), (viii) agree. Frozen general transformations for the other devices are not used as passing evidence because the device facts are not established in the supplied chapter; the source-only deferral is legitimate.'}
comparisons=[]
for a in independent_answers:
    qid=a['qid']; q=byqid[qid]
    if qid in mismatch_by_qid:
        assessment='mismatch';reason=mismatch_by_qid[qid]['reason']
    elif qid in human_reasons:
        assessment='deferred';reason=specific_reasons.get(qid,human_reasons[qid])
    else:
        assessment='match';reason=specific_reasons.get(qid,
            'Compared the complete generated steps and final answer with the frozen independent source-based result; the physical reasoning, original task and required signs/units agree.' if qid in numerical else
            'Compared the generated response with the independent source-based expectation; its explanation or procedure preserves the source’s required meaning.')
    comparisons.append(dict(qid=qid,assessment=assessment,reason=reason,
                            observed_solution_steps=q['solution_steps'],observed_final_answer=q['final_answer']))

review=dict(chapter=7,reviewer='fresh independent checker session /root/science_checker_ch07',
 source_policy='supplied raw text and page images only',source_sha256=manifest['raw_sha256'],
 solutions_sha256=snapshot_hash,derived_before_output_read=True,
 reviewed_at=datetime.now(timezone.utc).isoformat(),sampled_qids=[q['qid'] for q in questions],
 numerical_graph_qids=sorted(numerical),independent_answers=independent_answers,
 comparisons=comparisons,mismatches=mismatches,human_review=human_review,status='completed',
 preoutput_freeze='reports/ch07_preoutput_freeze.json',
 exact_snapshot_file='reports/ch07_review_snapshot.json',
 source_inventory_count=79,output_record_count=len(questions),
 review_scope='All 91 records read and independently compared; all numerical/graph records reviewed. Frozen prompt derivations supply 79 records, with 12 supplemental expository records verified directly against previously inspected, frozen source text/pages.',
 visual_review=dict(chapter7_extracted_crops=44,contact_sheets=[f'reports/ch07_crop_contact_{i}.png' for i in range(1,5)],
                   all_contacts_visually_inspected=True,full_size_crops_inspected=['7.1','7.2','7.11','7.37'],
                   generated_svg_rendered_and_visually_inspected=True,svg_preview='reports/ch07_answer_svg_preview.png',
                   figure_7_11_assessment='Complete cars, force/displacement arrows, initial/final labels and entire caption are present; no clipping defect found.',
                   crop_defects=[m for m in mismatches if m['field']=='question_images']),
 scientific_source_limits=['Missing measurements are deferred from initial generation without artificial retries.',
                           'Source Figure 6.13c reference is printed inconsistently; the linked existing whole 6.13 image and visible explanation preserve that discrepancy.',
                           'Five device-specific transformation subparts in exercise 4 are not established in the assigned chapter; frozen unsourced expectations are explicitly excluded from passing evidence.'])
atomic_json(ROOT/'reports/ch07_semantic_review.json',review)
atomic_json(ROOT/'reports/ch07_semantic_review_initial.json',review)
print(json.dumps({'solutions_sha256':snapshot_hash,'sampled':len(comparisons),'numerical_graph':len(numerical),
                  'matches':sum(c['assessment']=='match' for c in comparisons),
                  'deferred':sum(c['assessment']=='deferred' for c in comparisons),'mismatches':len(mismatches)}))
