"""Negative checks created independently of generated chapter outputs."""
import copy
import hashlib
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from validate import ROOT, coverage, validate_schema, semantic_check, atomic_json, registry_check, source_fragments, clarified_entries

class CheckerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entries=json.loads((ROOT/'checker/ch05_coverage_manifest.json').read_text(encoding='utf-8'))['entries']
        sections={}
        for e in cls.entries:
            sid=e['section_id']
            qid=e.get('expected_qid',f'ch05_{sid}_{e["source_id"]}')
            q={'qid':qid,'number':e['number'],'question_text':e['source_text'],'question_images':[],'solution_steps':['Fixture answer'], 'final_answer':'Fixture answer','solution_images':[],'flags':['image_required'] if e['references'] or e['source_id'] in ('ex5','ex8') else [],'source_pages':[e['source_page']]}
            sections.setdefault(sid,{'section_id':sid,'title':sid,'questions':[]})['questions'].append(q)
        cls.doc={'chapter':5,'subject':'Science','sections':list(sections.values()),'important_points':[]}

    def flattened(self,doc):
        errors=[]; flat=validate_schema(doc,5,errors); return flat,errors

    def test_exact_schema_rejects_extra_keys(self):
        doc=copy.deepcopy(self.doc); doc['generator_note']='not allowed'
        _,errors=self.flattened(doc)
        self.assertTrue(any(e['code']=='schema_top' for e in errors))

    def test_independent_inventory_fully_maps_fixture(self):
        flat,errors=self.flattened(self.doc); mapping=coverage(self.entries,flat,errors)
        self.assertEqual(len(mapping),121)
        self.assertEqual(errors,[])

    def test_procedural_task_omission_is_not_silently_accepted(self):
        doc=copy.deepcopy(self.doc)
        section=next(s for s in doc['sections'] if s['section_id']=='act_1')
        section['questions']=[q for q in section['questions'] if q['number']!='2']
        flat,errors=self.flattened(doc); coverage(self.entries,flat,errors)
        self.assertTrue(any(e['code']=='coverage_missing' and e['source_id']=='act1_2' for e in errors))

    def test_original_number_change_fails(self):
        doc=copy.deepcopy(self.doc); section=next(s for s in doc['sections'] if s['section_id']=='ex'); section['questions'][3]['number']='four'
        flat,errors=self.flattened(doc); coverage(self.entries,flat,errors)
        self.assertTrue(any(e['code']=='original_number' for e in errors))

    def test_empty_unflagged_answer_fails(self):
        doc=copy.deepcopy(self.doc); q=doc['sections'][0]['questions'][0]; q['solution_steps']=[]; q['final_answer']=''
        _,errors=self.flattened(doc)
        self.assertTrue(any(e['code']=='empty_solution' for e in errors))

    def test_no_semantic_evidence_cannot_pass(self):
        with tempfile.TemporaryDirectory(dir=ROOT/'checker') as directory:
            errors=[]; semantic_check(Path(directory),5,'abc',[],{},[],errors)
            self.assertEqual(errors[0]['code'],'semantic_pending')

    def test_atomic_json_roundtrip(self):
        with tempfile.TemporaryDirectory(dir=ROOT/'checker') as directory:
            p=Path(directory)/'report.json'; atomic_json(p,{'value':'unicode °C'}); atomic_json(p,{'value':2})
            self.assertEqual(json.loads(p.read_text(encoding='utf-8')),{'value':2})
            self.assertEqual(list(Path(directory).glob('*.tmp')),[])

    def test_registry_ids_and_real_hash_provenance_negatives(self):
        from PIL import Image,ImageDraw
        import imagehash
        with tempfile.TemporaryDirectory(dir=ROOT/'checker') as directory:
            root=Path(directory); (root/'db').mkdir(); folder=root/'images/extracted'; folder.mkdir(parents=True)
            im=Image.new('RGB',(64,64),'white'); draw=ImageDraw.Draw(im); draw.rectangle((5,8,35,41),fill='black'); draw.line((4,60,60,4),fill='red',width=3)
            a=folder/'a.png'; b=folder/'b.png'; orphan=folder/'orphan.png'
            im.save(a,compress_level=0); im.save(b,compress_level=9); im.save(orphan)
            phash=str(imagehash.phash(im))
            c=sqlite3.connect(root/'db/image_registry.db')
            c.execute('CREATE TABLE images (image_id,sha256,phash,spec_hash,kind,source,chapter,page,question_id,path,spec_json,created_at,status)')
            c.execute('CREATE TABLE image_links (image_id,chapter,question_id,role)')
            c.execute('CREATE TABLE extraction_occurrences (chapter,page,figure,bbox_json,image_id)')
            for image_id,path in [('img_a',a),('img_b',b)]:
                c.execute('INSERT INTO images VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)',(image_id,hashlib.sha256(path.read_bytes()).hexdigest(),phash,'same_spec','question_figure','extracted',5,1,'ch05_fixture',str(path.relative_to(root)),None,'test','ready'))
                c.execute('INSERT INTO image_links VALUES (?,?,?,?)',(image_id,5,'ch05_fixture','question'))
            c.commit(); c.close()
            q={'qid':'ch05_fixture','question_images':['img_a','img_b'],'solution_images':[],'flags':[]}
            errors=[]; registry_check(root,5,[q],{},[],errors)
            codes={e['code'] for e in errors}
            self.assertNotIn('unregistered_image',codes)
            self.assertNotIn('orphan_link',codes)
            self.assertIn('near_duplicate_phash',codes)
            self.assertIn('duplicate_spec_hash',codes)
            self.assertIn('occurrence_missing',codes)
            self.assertIn('orphan_image_file',codes)

    def chapter6_fixture(self):
        entries=clarified_entries(ROOT,6,json.loads((ROOT/'checker/ch06_coverage_manifest.json').read_text(encoding='utf-8'))['entries'])
        sections={}
        for e in entries:
            sid=e['section_id']; qid=e.get('expected_qid',f'ch06_{sid}_{e["source_id"]}')
            q={'qid':qid,'number':e['number'],'question_text':source_fragments(e),'question_images':[],
               'solution_steps':['Fixture answer'],'final_answer':'Fixture answer','solution_images':[],
               'flags':['image_required'] if e['references'] else (['uncertain'] if e['source_id']=='beyond1' else []),'source_pages':[e['source_page']]}
            sections.setdefault(sid,{'section_id':sid,'title':sid,'questions':[]})['questions'].append(q)
        return entries,{'chapter':6,'subject':'Science','sections':list(sections.values()),'important_points':[]}

    def test_chapter6_independent_inventory_and_number_sequences(self):
        entries,doc=self.chapter6_fixture(); errors=[]
        flat=validate_schema(doc,6,errors); mapping=coverage(entries,flat,errors)
        self.assertEqual(len(mapping),104)
        self.assertEqual(errors,[])

    def test_chapter6_final_balloon_activity_cannot_be_omitted(self):
        entries,doc=self.chapter6_fixture()
        section=next(s for s in doc['sections'] if s['section_id']=='act_7')
        section['questions']=[q for q in section['questions'] if q['number']!='5']
        errors=[]; coverage(entries,validate_schema(doc,6,errors),errors)
        self.assertTrue(any(e['code']=='coverage_missing' and e['source_id']=='act7_5' for e in errors))

    def test_chapter6_option_marker_must_be_preserved(self):
        entries,doc=self.chapter6_fixture()
        q=next(q for s in doc['sections'] for q in s['questions'] if q['qid']=='ch06_ex_5')
        q['question_text']=q['question_text'].replace('(iv)','')
        errors=[]; coverage(entries,validate_schema(doc,6,errors),errors)
        self.assertTrue(any(e['code']=='subpart_marker_missing' and e['qid']==q['qid'] for e in errors))

    def test_chapter6_force_mass_plot_requires_solution_asset_or_flag(self):
        entries,doc=self.chapter6_fixture()
        q=next(q for s in doc['sections'] for q in s['questions'] if q['qid']=='ch06_ex_10')
        q['flags']=[]
        errors=[]; coverage(entries,validate_schema(doc,6,errors),errors)
        self.assertTrue(any(e['code']=='answer_diagram_missing' and e['qid']==q['qid'] for e in errors))

    def numerical_deferral_fixture(self,root):
        raw=b'Independent source fixture: measured timing not supplied.'
        folder=root/'input/ch05';folder.mkdir(parents=True);(folder/'raw.txt').write_bytes(raw)
        qids=[f'ch05_fixture_{i}' for i in range(4)]
        questions=[{'qid':qid,'flags':['uncertain'] if i==3 else []} for i,qid in enumerate(qids)]
        report={'chapter':5,'reviewer':'independent fixture','source_policy':'supplied raw text and page images only','source_sha256':hashlib.sha256(raw).hexdigest(),'solutions_sha256':'snapshot','derived_before_output_read':True,'sampled_qids':qids,'numerical_graph_qids':[qids[3]],'independent_answers':[{'qid':qid,'answer':'Measured time is not supplied.' if i==3 else 'Independently solved answer.','source_evidence':{'raw_lines':[1,1]}} for i,qid in enumerate(qids)],'comparisons':[{'qid':qid,'assessment':'deferred' if i==3 else 'match','reason':'The actual measured time is absent.' if i==3 else 'Independently solved and compared.'} for i,qid in enumerate(qids)],'mismatches':[],'human_review':[{'qid':qids[3],'reason':'Measured timing needed for a numerical ratio is absent from the supplied fixture.','source_insufficient':True}],'generator_retries':0,'status':'completed'}
        entries=[{'source_id':'numerical','numerical_graph':True}];mapping={'numerical':qids[3]}
        return questions,report,entries,mapping

    def test_missing_numerical_data_can_be_deferred_without_artificial_retries(self):
        with tempfile.TemporaryDirectory(dir=ROOT/'checker') as directory:
            root=Path(directory);questions,report,entries,mapping=self.numerical_deferral_fixture(root)
            atomic_json(root/'reports/ch05_semantic_review.json',report)
            errors=[];semantic_check(root,5,'snapshot',questions,mapping,entries,errors)
            self.assertEqual(errors,[])

    def test_solvable_numerical_mismatch_cannot_be_hidden_by_uncertain(self):
        with tempfile.TemporaryDirectory(dir=ROOT/'checker') as directory:
            root=Path(directory);questions,report,entries,mapping=self.numerical_deferral_fixture(root)
            qid=questions[3]['qid']
            report['independent_answers'][3]['answer']='2 N / 0.1 kg =20m/s²; all data are supplied.'
            report['comparisons'][3]={'qid':qid,'assessment':'mismatch','reason':'The solvable acceleration is20m/s², not10m/s².'}
            report['mismatches']=[{'qid':qid,'before':'10m/s²','corrected':'20m/s²','reason':'F/m was calculated incorrectly despite supplied data.'}]
            atomic_json(root/'reports/ch05_semantic_review.json',report)
            errors=[];semantic_check(root,5,'snapshot',questions,mapping,entries,errors)
            self.assertTrue(any(e['code']=='semantic_mismatch' and e['qid']==qid for e in errors))

if __name__=='__main__': unittest.main()
