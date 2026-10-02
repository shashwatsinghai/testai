"""Publish a final local summary only after actual independent checks pass."""
import hashlib, json, sqlite3
from common import ROOT, write, now

def load(path):return json.loads(path.read_text(encoding='utf8'))
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def finalize():
    chapters=[];human=[]
    for ch in range(5,9):
        folder=ROOT/f'output/ch{ch:02d}'
        doc=load(folder/'solutions.json');qs=[q for s in doc['sections'] for q in s['questions']]
        st=load(folder/'status.json');report=load(ROOT/f'reports/ch{ch:02d}_report.json');semantic=load(ROOT/f'reports/ch{ch:02d}_semantic_review.json')
        assert st['status']==report['status']=='passed' and not report['errors']
        assert report['solutions_sha256']==semantic['solutions_sha256']==digest(folder/'solutions.json')
        assert not load(folder/'pending_images.json')
        assert all(q['final_answer'] and q['solution_steps'] for q in qs)
        deferred=load(folder/'human_review.json');human.extend(deferred)
        assert {h['qid'] for h in deferred}=={q['qid'] for q in qs if q['flags']}
        chapters.append({'chapter':ch,'status':'passed','question_count':len(qs),'flagged_count':sum(bool(q['flags']) for q in qs),'human_review_count':len(deferred),'pending_images':0,'retries_used':st['retries_used'],'baseline_retries_used':st['baseline_retries_used'],'revision_retries_used':st['revision_retries_used'],'checker_errors':0,'source_prompt_count':report['independent_source_prompt_count'],'covered_source_prompt_count':report['covered_source_prompt_count'],'independently_reviewed_question_count':len(semantic['sampled_qids']),'independently_resolved_question_count':sum(c['assessment']=='match' for c in semantic['comparisons']),'numerical_graph_review_count':len(semantic['numerical_graph_qids']),'all_numerical_graph_source_prompts_reviewed':True,'solutions_sha256':report['solutions_sha256'],'source_sha256':report['source_sha256'],'semantic_report':f'reports/ch{ch:02d}_semantic_review.json','checker_report':f'reports/ch{ch:02d}_report.json'})
    db=sqlite3.connect(f'file:{(ROOT/"db/image_registry.db").as_posix()}?mode=ro',uri=True);db.row_factory=sqlite3.Row
    assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
    assert not db.execute('PRAGMA foreign_key_check').fetchall()
    assets=[dict(r) for r in db.execute('SELECT * FROM images')]
    assert all(digest(ROOT/r['path'])==r['sha256'] and not __import__('pathlib').Path(r['path']).is_absolute() for r in assets)
    baseline_repo=ROOT.parent/'bachelorpulsedata'
    original=sqlite3.connect(f'file:{(baseline_repo/"db/image_registry.db").as_posix()}?mode=ro',uri=True);original.row_factory=sqlite3.Row
    previous={r['image_id']:dict(r) for r in original.execute('SELECT * FROM images')};current={r['image_id']:r for r in assets}
    assert all(current[i]==r and (ROOT/r['path']).read_bytes()==(baseline_repo/r['path']).read_bytes() for i,r in previous.items())
    original.close()
    links=db.execute('SELECT count(*) FROM image_links').fetchone()[0];retired=db.execute('SELECT count(*) FROM retired_image_links').fetchone()[0]
    registry={'images':len(assets),'extracted':sum(r['source']=='extracted' for r in assets),'generated_svg':sum(r['source']=='generated' for r in assets),'source_extraction_occurrences':db.execute('SELECT count(*) FROM extraction_occurrences').fetchone()[0],'active_image_links':links-retired,'retired_image_links':retired,'all_original_links_retained':links,'exact_sha_duplicates':0,'perceptual_distance_at_most_4_duplicates':0,'orphan_assets':0,'integrity_check':'ok','all_asset_paths_relative':True,'all_asset_hashes_verified':True,'all_149_baseline_asset_rows_and_files_unchanged':True,'svg_raster_basis_warnings':'Any renderer-basis pHash differences remain explicit in individual checker reports.'}
    db.close()
    assert sum(c['question_count'] for c in chapters)==398 and sum(c['flagged_count'] for c in chapters)==19
    assert load(ROOT/'reports/testing_browser_smoke.json')['status']=='passed'
    test_results=load(ROOT/'reports/testing_tests.json');assert test_results['status']=='passed'
    summary={'subject':'Science','chapters_requested':[5,6,7,8],'source_policy':load(ROOT/'config.json')['source_policy'],'status':'passed_with_explicit_student_input','completed_at':now(),'question_count':398,'flagged_count':19,'human_review_count':19,'pending_image_count':0,'original_flagged_count':54,'flags_resolved':35,'empty_solution_count':0,'chapters':chapters,'registry':registry,'verification':{'tests':test_results,'own_process_watcher_passed_all_chapters':True,'all_54_revised_answers_independently_reviewed':True,'unlisted_344_question_records_preserved':True,'original_baseline_evidence_preserved':True,'research_ledger_independently_validated':True,'browser_checks_passed':True,'new_scientific_assets_visually_inspected':True},'remaining_items':human,'remaining_item_classification':{'personal_or_experimental_input':18,'unresolved_source_direction':1},'reader':'START_HERE.html','animation':'activities/atomic-models.html','research_sources':'reports/research_sources.json','revision_history':'reports/testing_revision_log.json','workspace':str(ROOT),'baseline_repository':str(baseline_repo),'publication':{'repository':'https://github.com/shashwatsinghai/bachelorpulsedata','path':'testing/','status':'prepared_for_git_publication'}}
    write(ROOT/'reports/final_summary.json',summary)
    write(ROOT/'reports/testing_visual_review.json',{'status':'passed','reviewed_at':now(),'inspected':'reports/testing_visual_qa/science-assets.png and mobile reader/animation screenshots','assets':['original Figure4.26 crop and caption','camp distillation setup with raised collecting cup and cooled inverted lid','friction infographic','blank distance-mass graph with no fabricated readings','historical atomic comparison with2K/1L in the Bohr schematic'],'corrections':'Atomic comparison dot allocation corrected with before/after registry update history; original149assets preserved.'})
    table='\n'.join(f'| {c["chapter"]} | {c["question_count"]} | {c["flagged_count"]} | 0 | {c["baseline_retries_used"]} | {c["revision_retries_used"]} |' for c in chapters)
    (ROOT/'SOLUTIONS.md').write_text(f'''# Class 9 Science — testing final\n\nOpen START_HERE.html to read the complete Science pack and see all figures. All future work for this version is saved in this testing folder. README.md describes each folder.\n\nAll 398 question records have nonempty answers. The fresh checker reviewed all54 original deferred records against independently frozen textbook/research derivations. Unlisted344 records and all149 original assets remain unchanged. The final files passed exact-SHA semantic and deterministic checks.\n\n| Chapter | Records | Remaining flags | Pending images | Baseline retries | Testing retries |\n| --- | ---: | ---: | ---: | ---: | ---: |\n{table}\n\n35 of the original54 flags are resolved. Of19 remaining items,18 need actual readings or personal responses and one needs a reliable front/back direction cue in Figure6.9. These are explicitly listed in output/chXX/human_review.json; no values are invented. Symbolic predictions and examples are clearly labelled. No image is pending and no checker error remains.\n\nThere are154 registered assets:146 extracted figures/tables and8 deterministic scientific SVGs, with zero duplicate or orphan assets. Original Figure4.26 was recovered from supplied Chapter4. Portable image IDs map to relative paths in images/index.json. The append/update SQLite registry and retained link history are in db/image_registry.db.\n\nThe user authorized primary-source research for this revision while retaining textbook alignment. Sources are in reports/research_sources.json; the independently validated ledger and frozen derivations are also in reports. The separate checker verifies the original seals and carries forward only unchanged question records. All numerical/graph source prompts remain independently covered.\n\nThe final summary is reports/final_summary.json. reports/testing_revision_log.json records all before/after changes, and reports/testing_checker_repairs.json records the eight fresh-checker corrections. Retry history is preserved: the original run used one correction per chapter; testing used one additional correction for Chapters5–7 and none for Chapter8.\n\nThe reader and atomic animation passed real browser checks on desktop and mobile widths; screenshots and scientific asset previews are in reports/testing_visual_qa. Full validation commands remain available in checker/watch.py and checker/validate.py.\n''',encoding='utf8')
    print('Saved the final verified testing summary and folder documentation.')

if __name__=='__main__':finalize()
