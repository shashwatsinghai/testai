"""Chapter 8 source-inventory, illustration and pre-output evidence negatives."""
import copy
import hashlib
import json
import tempfile
import unittest
import sqlite3
from pathlib import Path
from validate import ROOT, atomic_json, canon_ref, clarified_entries, coverage, registry_check, semantic_check, source_fragments, validate_schema

class Chapter8CheckerTests(unittest.TestCase):
    def fixture(self):
        entries=clarified_entries(ROOT,8,json.loads((ROOT/'checker/ch08_coverage_manifest.json').read_text(encoding='utf-8'))['entries'])
        sections={}
        for e in entries:
            sid=e['section_id']
            q={'qid':e.get('expected_qid',f'ch08_{sid}_{e["source_id"]}'),'number':e['number'],
               'question_text':source_fragments(e),'question_images':[],
               'solution_steps':['Fixture answer'],'final_answer':'Fixture answer','solution_images':[],
               'flags':['image_required'] if e['references'] or e['source_id']=='ex8' else [],
               'source_pages':[e['source_page']]}
            sections.setdefault(sid,{'section_id':sid,'title':sid,'questions':[]})['questions'].append(q)
        return entries,{'chapter':8,'subject':'Science','sections':list(sections.values()),'important_points':[]}

    def check_coverage(self,entries,doc):
        errors=[]
        mapping=coverage(entries,validate_schema(doc,8,errors),errors)
        return mapping,errors

    def test_all_source_entries_and_eighteen_pause_questions_map(self):
        entries,doc=self.fixture();mapping,errors=self.check_coverage(entries,doc)
        self.assertEqual(len(mapping),73)
        self.assertEqual(errors,[])

    def test_last_pause_number_cannot_be_truncated_to_previous_chapter_length(self):
        entries,doc=self.fixture()
        section=next(s for s in doc['sections'] if s['section_id']=='pp')
        section['questions']=section['questions'][:13]
        _,errors=self.check_coverage(entries,doc)
        self.assertTrue(any(e['code']=='number_sequence' for e in errors))
        self.assertTrue(any(e['code']=='coverage_missing' and e['source_id']=='pp18' for e in errors))

    def test_embedded_add_valency_column_task_cannot_be_omitted(self):
        entries,doc=self.fixture()
        for section in doc['sections']:
            section['questions']=[q for q in section['questions'] if q['qid']!='ch08_intext_valency_column']
        _,errors=self.check_coverage(entries,doc)
        self.assertTrue(any(e['code']=='coverage_missing' and e['source_id']=='valency_column' for e in errors))

    def test_original_mass_number_exercise_number_cannot_be_changed(self):
        entries,doc=self.fixture()
        q=next(q for s in doc['sections'] for q in s['questions'] if q['qid']=='ch08_ex_11')
        q['number']='70'
        _,errors=self.check_coverage(entries,doc)
        self.assertTrue(any(e['code']=='original_number' and e['qid']=='ch08_ex_11' for e in errors))

    def test_magnesium_illustrate_request_requires_answer_asset(self):
        entries,doc=self.fixture()
        q=next(q for s in doc['sections'] for q in s['questions'] if q['qid']=='ch08_ex_8')
        q['flags']=[]
        _,errors=self.check_coverage(entries,doc)
        self.assertTrue(any(e['code']=='answer_diagram_missing' and e['qid']==q['qid'] for e in errors))

    def test_bar_graph_requires_answer_asset(self):
        entries,doc=self.fixture()
        q=next(q for s in doc['sections'] for q in s['questions'] if q['qid']=='ch08_beyond_beyond6')
        q['flags']=[];q['question_images']=['img_table']
        _,errors=self.check_coverage(entries,doc)
        self.assertTrue(any(e['code']=='answer_diagram_missing' and e['qid']==q['qid'] for e in errors))

    def test_source_electron_diagram_reference_cannot_be_dropped(self):
        entries,doc=self.fixture()
        q=next(q for s in doc['sections'] for q in s['questions'] if q['qid']=='ch08_ex_9')
        q['flags']=[]
        _,errors=self.check_coverage(entries,doc)
        self.assertTrue(any(e['code']=='reference_image_missing' and e['qid']==q['qid'] for e in errors))

    def test_documentary_nested_prompt_omission_fails_coverage(self):
        entries,doc=self.fixture()
        q=next(q for s in doc['sections'] for q in s['questions'] if q['qid']=='ch08_beyond_beyond5')
        q['question_text']='Watch a film or documentary about the structure of the atom and write a report.'
        _,errors=self.check_coverage(entries,doc)
        self.assertTrue(any(e['code']=='coverage_missing' and e['source_id']=='beyond5' for e in errors))

    def test_visually_printed_unicode_isotope_number_change_fails(self):
        entries,doc=self.fixture()
        q=next(q for s in doc['sections'] for q in s['questions'] if q['qid']=='ch08_pp_14')
        q['question_text']=q['question_text'].replace('¹⁹₉F','¹⁹₈F')
        _,errors=self.check_coverage(entries,doc)
        self.assertTrue(any(e['code']=='source_isotope_missing' and e['qid']==q['qid'] for e in errors))

    def test_unnumbered_table_reference_retains_exact_identity(self):
        self.assertEqual(canon_ref('ex3_table'),'ex3_table')
        self.assertEqual(canon_ref('Table 8.5'),'table8.5')

    def test_retirement_audit_does_not_hide_a_still_referenced_image(self):
        from PIL import Image
        import imagehash
        with tempfile.TemporaryDirectory(dir=ROOT/'checker') as directory:
            root=Path(directory);(root/'db').mkdir();folder=root/'images/generated';folder.mkdir(parents=True)
            asset=folder/'fixture.png';im=Image.new('RGB',(24,24),'red');im.save(asset)
            c=sqlite3.connect(root/'db/image_registry.db')
            c.execute('CREATE TABLE images (image_id,sha256,phash,spec_hash,kind,source,chapter,page,question_id,path,spec_json,created_at,status)')
            c.execute('CREATE TABLE image_links (image_id,chapter,question_id,role)')
            c.execute('CREATE TABLE extraction_occurrences (chapter,page,figure,bbox_json,image_id)')
            c.execute('CREATE TABLE retired_image_links (image_id,question_id,role,chapter,reason,retired_at)')
            c.execute('INSERT INTO images VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)',('img_fixture',hashlib.sha256(asset.read_bytes()).hexdigest(),str(imagehash.phash(im)),None,'question_figure','fixture',8,None,'ch08_fixture','images/generated/fixture.png',None,'test','ready'))
            c.executemany('INSERT INTO image_links VALUES (?,?,?,?)',[('img_fixture',8,'ch08_fixture','question'),('img_fixture',8,'ch08_kept','question')])
            c.execute('INSERT INTO retired_image_links VALUES (?,?,?,?,?,?)',('img_fixture','ch08_fixture','question',8,'Wrong original attachment','2026-10-02T08:00:00+00:00'))
            c.commit();c.close()
            questions=[{'qid':'ch08_fixture','question_images':[],'solution_images':[],'flags':[]},{'qid':'ch08_kept','question_images':['img_fixture'],'solution_images':[],'flags':[]}]
            errors=[];stats=registry_check(root,8,questions,{},[],errors)
            self.assertEqual(errors,[])
            self.assertEqual(stats['registry_links'],1)
            self.assertEqual(stats['registry_links_retained_including_retired'],2)
            questions[0]['question_images']=['img_fixture']
            errors=[];registry_check(root,8,questions,{},[],errors)
            self.assertTrue(any(e['code']=='missing_image_link' and e['qid']=='ch08_fixture' for e in errors))
            c=sqlite3.connect(root/'db/image_registry.db');c.execute("INSERT INTO retired_image_links VALUES ('img_absent','ch08_fixture','question',8,'Broken identity','bad-time')");c.commit();c.close()
            errors=[];registry_check(root,8,questions,{},[],errors)
            codes={e['code'] for e in errors}
            self.assertIn('retired_link_orphan',codes)
            self.assertIn('retired_link_time',codes)

    def proof_fixture(self,root):
        source=root/'input/ch08/pages';source.mkdir(parents=True)
        raw=b'Source-only Chapter 8 fixture.';(source.parent/'raw.txt').write_bytes(raw)
        page=source/'p01.png';page.write_bytes(b'Visual source fixture bytes')
        frozen={}
        for name in ('ch08_coverage_manifest.json','ch08_independent_answers.json'):
            path=root/'checker'/name;path.parent.mkdir(exist_ok=True)
            path.write_bytes(b'{"independent":true}')
            frozen['checker/'+name]=hashlib.sha256(path.read_bytes()).hexdigest()
        proof={'chapter':8,'derived_before_output_read':True,'output_existed_at_freeze':False,
               'raw_sha256':hashlib.sha256(raw).hexdigest(),'frozen_files':frozen,
               'page_sha256':{'input/ch08/pages/p01.png':hashlib.sha256(page.read_bytes()).hexdigest()}}
        report={'chapter':8,'reviewer':'independent fixture','source_policy':'supplied raw text and page images only',
                'source_sha256':hashlib.sha256(raw).hexdigest(),'solutions_sha256':'snapshot',
                'derived_before_output_read':True,'sampled_qids':[],'numerical_graph_qids':[],
                'independent_answers':[],'comparisons':[],'mismatches':[],'human_review':[],'status':'completed'}
        atomic_json(root/'reports/ch08_semantic_review.json',report)
        return proof,page

    def proof_errors(self,root,proof):
        atomic_json(root/'reports/ch08_preoutput_freeze.json',proof)
        errors=[];semantic_check(root,8,'snapshot',[],{},[],errors)
        return {e['code'] for e in errors}

    def test_chapter8_full_freeze_fixture_is_accepted(self):
        with tempfile.TemporaryDirectory(dir=ROOT/'checker') as directory:
            root=Path(directory);proof,_=self.proof_fixture(root)
            self.assertEqual(self.proof_errors(root,proof),set())

    def test_missing_page_seal_cannot_prove_all_page_inspection(self):
        with tempfile.TemporaryDirectory(dir=ROOT/'checker') as directory:
            root=Path(directory);proof,_=self.proof_fixture(root);proof['page_sha256']={}
            self.assertIn('semantic_page_freeze_incomplete',self.proof_errors(root,proof))

    def test_independent_derivation_tampering_is_rejected(self):
        with tempfile.TemporaryDirectory(dir=ROOT/'checker') as directory:
            root=Path(directory);proof,_=self.proof_fixture(root)
            (root/'checker/ch08_independent_answers.json').write_bytes(b'Changed after freeze')
            self.assertIn('semantic_freeze_changed',self.proof_errors(root,proof))

    def test_page_tampering_is_rejected(self):
        with tempfile.TemporaryDirectory(dir=ROOT/'checker') as directory:
            root=Path(directory);proof,page=self.proof_fixture(root);page.write_bytes(b'Changed source page')
            self.assertIn('semantic_page_source_changed',self.proof_errors(root,proof))

    def test_output_present_at_freeze_is_rejected(self):
        with tempfile.TemporaryDirectory(dir=ROOT/'checker') as directory:
            root=Path(directory);proof,_=self.proof_fixture(root);proof['output_existed_at_freeze']=True
            self.assertIn('semantic_preoutput_unproved',self.proof_errors(root,proof))

    def test_missing_raw_source_seal_is_rejected(self):
        with tempfile.TemporaryDirectory(dir=ROOT/'checker') as directory:
            root=Path(directory);proof,_=self.proof_fixture(root);proof.pop('raw_sha256')
            self.assertIn('semantic_raw_freeze_invalid',self.proof_errors(root,proof))

if __name__=='__main__':unittest.main()
