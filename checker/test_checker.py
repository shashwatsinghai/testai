"""Negative checks created independently of generated chapter outputs."""
import copy
import hashlib
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from validate import ROOT, coverage, validate_schema, semantic_check, atomic_json, registry_check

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

if __name__=='__main__': unittest.main()
