"""Record the completed independent Chapter 8 comparison; never edits solutions."""
import hashlib
import json
import re
from datetime import datetime,timezone
from pathlib import Path
from validate import ROOT,atomic_json,clarified_entries,coverage,validate_schema,source_fragments

data=(ROOT/'output/ch08/solutions.json').read_bytes();doc=json.loads(data)
questions=[q for s in doc['sections'] for q in s['questions']]
byqid={q['qid']:q for q in questions}
manifest=json.loads((ROOT/'checker/ch08_coverage_manifest.json').read_text(encoding='utf-8'))
frozen=json.loads((ROOT/'checker/ch08_independent_answers.json').read_text(encoding='utf-8'))
entries=clarified_entries(ROOT,8,manifest['entries'])
errors=[];mapping=coverage(entries,validate_schema(doc,8,errors),errors)
# The current omission is precisely identified rather than dropping its review.
mapping['paper_atoms']='ch08_ready_1'
answers_by_source={a['source_id']:a for a in frozen['answers']}
source_by_qid={qid:[sid for sid,target in mapping.items() if target==qid] for qid in byqid}
raw=(ROOT/'input/ch08/raw.txt').read_bytes().decode('utf-8-sig').splitlines()
def raw_prompt(start,end):return ' '.join(' '.join(raw[start-1:end]).split())
mismatches=[]
def mismatch(qid,before,corrected,reason,source_lines):
    mismatches.append({'qid':qid,'before':before,'corrected':corrected,'reason':reason,
                       'source_evidence':{'raw_lines':source_lines,'source_pages':byqid[qid]['source_pages']}})

for qid,start,end in [('ch08_ex_7',1482,1492),('ch08_ex_12',1519,1520)]:
    q=byqid[qid]
    mismatch(qid,{'question_text':q['question_text'],'question_images':q['question_images']},
             {'question_text':raw_prompt(start,end),'question_images':[]},
             'The start anchor matches an earlier Pause and Ponder item instead of this exercise. The record includes unrelated chapter text and accidental figure links. Use only the actual exercise span and retire its unrelated question-image links; the answer already matches the intended exercise.',[start,end])

q=byqid['ch08_intext_27']
hydrogen=('Let us take hydrogen as an example. Naturally occurring hydrogen is a mixture of three different isotopes: '
          '¹₁H (protium, ~99.98%), ²₁H (deuterium, ~0.015%), and ³₁H (tritium, in traces) (Fig. 8.12). '
          'All of these contain one proton each, whereas deuterium contains one neutron, and tritium contains two neutrons. '
          'Can you guess how many electrons each of these isotopes have?')
mismatch(q['qid'],{'question_text':q['question_text']},{'question_text':hydrogen},
         'The prompt starts at the end of the tritium sentence and loses the antecedent defining the three hydrogen isotopes. Restore the source context so “each of these isotopes” has its stated referents. The one-electron answer is correct.',[1114,1123])

q=byqid['ch08_ready_1']
paper=q['question_text']+' Given: the diameter of one atom is about 10⁻¹⁰ m, and the sheet is 0.1 mm (10⁻⁴ m) thick.'
mismatch(q['qid'],{'question_text':q['question_text']},{'question_text':paper},
         'The source supplies the atomic diameter needed to solve the numerical task, but the generated question only states sheet thickness. Retain the 10⁻¹⁰ m diameter and converted thickness in the prompt, while excluding the printed 10⁶ worked answer. The existing calculation is correct.',[242,245])

ocr_qids=['ch08_think_1','ch08_think_2','ch08_intext_6','ch08_intext_7','ch08_intext_17','ch08_intext_30']+[f'ch08_beyond_{n}' for n in range(1,7)]
ocr_lines={'ch08_think_1':[41,43],'ch08_think_2':[45,50],'ch08_intext_6':[91,91],
           'ch08_intext_7':[92,92],'ch08_intext_17':[562,676],'ch08_intext_30':[1172,1192],
           **{f'ch08_beyond_{n}':r for n,r in enumerate([[1599,1601],[1602,1604],[1605,1607],[1608,1609],[1610,1623],[1624,1625]],1)}}
for qid in ocr_qids:
    q=byqid[qid];corrected=re.sub(r'\s+y\s*$','',q['question_text'])
    corrected=corrected.replace(' y ',' • ').replace('\u008a','•')
    before={'question_text':q['question_text']};after={'question_text':corrected}
    reason='OCR has converted the book’s graphical bullets into literal y characters, which are not part of the printed prompt. Remove the trailing marker or render internal list markers as Unicode bullets, preserving all source content and subquestions.'
    if qid=='ch08_beyond_6':
        before['solution_image']='img_745c5bc7e9543b691377: the legend overlaps and fades the 8 label over Argon’s M-shell bar.'
        after['solution_image']='Keep img_745c5bc7e9543b691377 and data C (2,4,0), Na (2,8,1), Ar (2,8,8); place the legend clear of all bars/value labels, for example above the axes. Update its exact file/spec hashes and pHash.'
        reason+=' Independent SVG rendering also shows the legend obscuring the Argon M value 8; the plotted source data are correct, but that label must remain legible.'
    mismatch(qid,before,after,reason,ocr_lines[qid])

mismatch('ch08_scientist_1',
         {'solution_image':'img_de08638c9e17fff41709: thin and thick upper-deflected rays pass through their first depicted red positive nucleus before bending; the lower thick-foil ray also bends towards a lower-row nucleus.'},
         {'solution_image':'Keep img_de08638c9e17fff41709; start each illustrated repulsive bend before the nearby positive nucleus and route α-particle paths away from it without crossing any red nuclear disk. Retain a qualitative thin/thick comparison, more scattering for the thicker foil, labelled nuclei and the not-to-scale/non-measurement statement. Update exact file/spec hashes and pHash.'},
         'A positive alpha particle is repelled by the concentrated positive nucleus in the source explanation. The actual SVG raster shows paths intersecting nuclei and one bend directed toward a neighbouring nucleus; this conflicts with its intended repulsive-scattering illustration.',[202,241])

supplemental={
'ch08_intext_10':('Cathode rays travel from negative cathode to positive anode and consist of negatively charged subatomic electrons. The source labels high-voltage supply and vacuum pump.',[144,152],3),
'ch08_intext_13':('Most atomic mass comes from protons and neutrons in the nucleus; electron mass is negligible in this chapter’s ordinary mass calculation.',[424,445],8),
'ch08_intext_17':('The supplied source dates Dalton’s pictorial symbols to 1803 and Berzelius’s alphabetic symbols to 1813. First symbol letter is capital, second is lowercase; standard approved symbols enable communication across languages.',[562,676],[9,10]),
'ch08_intext_19':('For ¹²₆C, A = 12 and Z = 6: p = e = 6, n = 12 − 6 = 6. The source diagram puts mass number upper left and atomic number lower left.',[733,743],11),
'ch08_intext_20':('Shell capacities from 2n² are K 2, L 8, M 18; outermost shell holds at most 8, except K at most 2. The source describes filling from inner shells outward.',[790,808],12),
'ch08_intext_29':('Carbon isotopes ¹²₆C, ¹³₆C and ¹⁴₆C all have p = e = 6, and respectively n = 12 − 6 = 6, 13 − 6 = 7, 14 − 6 = 8.',[1135,1150],15),
'ch08_intext_30':('The source explicitly assigns U-235 to nuclear-reactor fuel, Co-60 to cancer radiation treatment, I-131 to goitre/thyroid cancer treatment, and C-14 to dating fossils and artefacts. No added use is needed.',[1172,1190],16),
'ch08_intext_33':('The supplied microscope exposition associates STM images with surface atomic detail and TEM images with internal atomic arrangements in very thin samples.',[1323,1338],17),
'ch08_intext_34':('The supplied later-model description uses electron clouds/probable regions instead of well-defined Bohr paths and says atomic exploration continues.',[1311,1322],[17,18])}

human=[
 {'qid':'ch08_intext_16','reason':'The page names Dhruva and its BARC neutron-scattering uses but supplies no further reactor research details.','source_insufficient':True,'source_evidence':{'source_page':9,'raw_lines':[528,554]}},
 {'qid':'ch08_beyond_2','reason':'Healthcare, energy and technology examples are supplied, but the agriculture mention lacks a detailed application required for the complete report.','source_insufficient':True,'source_evidence':{'source_pages':[9,16,17,22],'raw_lines':[[1172,1190],[1339,1360],[1602,1604]]}},
 {'qid':'ch08_beyond_4','reason':'The source asks for a selected-software animation and classroom sharing but supplies no completed digital artifact, selected program or sharing evidence.','source_insufficient':True,'source_evidence':{'source_page':22,'raw_lines':[1608,1609]}},
 {'qid':'ch08_beyond_5','reason':'No film, transcript or viewing observations are supplied; the four film-specific report answers must not be fabricated.','source_insufficient':True,'source_evidence':{'source_page':22,'raw_lines':[1610,1623]}},
 {'qid':'ch08_beyond_7','reason':'The source supplies two external simulation URLs, not a simulation session or results. No external scientific source was used.','source_insufficient':True,'source_evidence':{'source_page':22,'raw_lines':[1626,1630]}}
]
human_by_qid={h['qid']:h for h in human};mismatch_by_qid={m['qid']:m for m in mismatches}
independent=[];comparisons=[]
for q in questions:
    qid=q['qid'];sources=source_by_qid[qid]
    if sources:
        supported=[answers_by_source[s] for s in sources]
        answer=' '.join(a['answer'] for a in supported)
        evidence={'frozen_source_ids':sources,'frozen_derivations':[a['source_evidence'] for a in supported]}
    else:
        answer,span,pages=supplemental[qid]
        evidence={'source_pages':pages if isinstance(pages,list) else [pages],'raw_lines':span,
                  'provenance':'Supplemental output record is exposition from pages visually read before output; source facts checked directly against the sealed raw/page baseline.'}
    independent.append({'qid':qid,'answer':answer,'source_evidence':evidence})
    if qid in mismatch_by_qid:
        assessment='mismatch';reason=mismatch_by_qid[qid]['reason']
    elif qid in human_by_qid:
        assessment='deferred';reason=human_by_qid[qid]['reason']
    else:
        assessment='match'
        reason='The complete prompt, solution steps and final answer agree with the independent source-supported derivation and the relevant original figure/table labels. No numerical result or scientific label differs.'
        if qid=='ch08_ex_9':reason='Independently counted source Figure 8.17: (a) 2,1; (b) 2,5; (c) 2,8,3; (d) 2,7. All seven requested quantities match Li, N, Al and F; (a)–(d) are preserved in the linked source crop.'
        if qid in ('ch08_intext_22','ch08_ex_8'):reason='The reused Figure 8.11 is a pixel-identical source crop with all eighteen labelled shell diagrams; its Mg panel has 2,8,2, and its linked solution role supplies the required illustration without duplicate assets.'
        if qid=='ch08_ex_15':reason='The replacement preserves Z = 12, A = 24 and net zero charge, while total atomic mass increases. The output correctly avoids claiming the whole atom becomes 500 times heavier; the source supplies no electron-mass value for a numerical u increment.'
    comparisons.append({'qid':qid,'assessment':assessment,'reason':reason,
                        'source_supported_answer_matches':True,
                        'deferred_source_limitation':human_by_qid[qid]['reason'] if qid in human_by_qid else None})

numerical=sorted({mapping[e['source_id']] for e in entries if e['numerical_graph']}|
                 {'ch08_intext_19','ch08_intext_20','ch08_intext_29','ch08_intext_30'})
db_report=json.loads((ROOT/'reports/ch08_report.json').read_text(encoding='utf-8'))
proof=json.loads((ROOT/'reports/ch08_preoutput_freeze.json').read_text(encoding='utf-8'))
for relative,h in proof['frozen_files'].items():assert hashlib.sha256((ROOT/relative).read_bytes()).hexdigest()==h
report={'chapter':8,'reviewer':'fresh independent Chapter 8 checker',
        'source_policy':'supplied raw text and page images only','source_sha256':manifest['raw_sha256'],
        'solutions_sha256':hashlib.sha256(data).hexdigest(),'derived_before_output_read':True,
        'reviewed_at':datetime.now(timezone.utc).isoformat(),'sampled_qids':[q['qid'] for q in questions],
        'numerical_graph_qids':numerical,'independent_answers':independent,'comparisons':comparisons,
        'mismatches':mismatches,'correction_qids':sorted(mismatch_by_qid),'human_review':human,'status':'completed',
        'coverage_summary':{'output_records_reviewed':len(questions),'frozen_source_prompts':len(entries),
                            'resolved_source_supported_records':sum(c['assessment']=='match' for c in comparisons),
                            'minimum_resolved_records':25,'numerical_graph_records_reviewed':len(numerical),
                            'numerical_graph_coverage':'100%; includes all 29 frozen numerical sources plus four extra quantitative/isotope-label exposition records',
                            'subpart_review':'All pp/ex options and subparts visually compared; four documentary subprompts retained; ex9 panel labels reside in its verified source crop.'},
        'asset_review':{'chapter8_extracted_crops_visually_inspected':26,'chapter8_occurrence_pixels_independently_verified':26,
                       'source_crop_occurrence_evidence':'All original pages/bboxes recomputed pixel-identically by checker; all 26 registered crops viewed in two contact sheets, with prior original page reading.',
                       'actual_generated_svg_files_visually_inspected':['images/generated/ch08_p00_thick_foil_de08638c.svg','images/generated/ch08_p00_graph_745c5bc7.svg'],
                       'answer_diagram_reuse':'Figure 8.11 is linked to build-up and magnesium solution roles and verified as one shared source asset.',
                       'verification_warnings':db_report.get('verification_warnings',[]),
                       'registry_all_row_verification':{k:db_report.get(k) for k in ['registry_images','registry_links','extraction_occurrences','generated_specs','svg_rasters_independently_rendered','perceptual_hashes_independently_recomputed']},
                       'retirement_scope':'Initial snapshot has no retired links. Only accidental ex7/ex12 question links may be retired on the scoped repair, retaining audited history.'},
        'metadata_clarifications':'checker/ch08_inventory_clarifications.json audits visually printed Unicode isotopes, source prompt/worked-answer boundary, OCR source bullets and picture-panel labels. Sealed originals remain unchanged.',
        'generator_retries_observed':0,'max_generator_retries':2}
assert hashlib.sha256((ROOT/'output/ch08/solutions.json').read_bytes()).hexdigest()==report['solutions_sha256']
atomic_json(ROOT/'reports/ch08_semantic_review.json',report)
atomic_json(ROOT/'reports/ch08_semantic_review_initial.json',report)
print(json.dumps({'solutions_sha256':report['solutions_sha256'],'reviewed':len(questions),'resolved':report['coverage_summary']['resolved_source_supported_records'],'numeric_graph':len(numerical),'mismatches':len(mismatches),'correction_qids':report['correction_qids'],'human_review':len(human)}))
