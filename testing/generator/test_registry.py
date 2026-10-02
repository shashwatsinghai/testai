"""Meaningful reuse/integrity checks using an isolated temporary registry."""
import io,json,sqlite3,tempfile,unittest
from pathlib import Path
from PIL import Image,ImageDraw
import registry

class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.original=registry.ROOT;registry.ROOT=Path(self.tmp.name);(registry.ROOT/'db').mkdir()
        db=sqlite3.connect(registry.ROOT/'db/image_registry.db')
        db.executescript('CREATE TABLE images(image_id TEXT PRIMARY KEY,sha256 TEXT UNIQUE,phash TEXT,spec_hash TEXT UNIQUE,kind TEXT,source TEXT,chapter INTEGER,page INTEGER,question_id TEXT,path TEXT UNIQUE,spec_json TEXT,created_at TEXT,status TEXT);CREATE TABLE image_links(image_id TEXT,chapter INTEGER,question_id TEXT,role TEXT,PRIMARY KEY(image_id,question_id,role));CREATE TABLE extraction_occurrences(chapter INTEGER,page INTEGER,figure TEXT,bbox_json TEXT,image_id TEXT,PRIMARY KEY(chapter,page,figure));');db.close()
    def tearDown(self):registry.ROOT=self.original;self.tmp.cleanup()
    def raster(self):
        im=Image.new('RGB',(150,100),'white');d=ImageDraw.Draw(im);d.rectangle((30,20,100,80),fill='navy');return im
    def test_exact_and_perceptual_reuse_and_links(self):
        im=self.raster();buf=io.BytesIO();im.save(buf,format='PNG')
        one=registry.register(buf.getvalue(),im,ch=5,page=1,figure='a',qids=['q1'],bbox=[0,0,150,100])
        two=registry.register(buf.getvalue(),im,ch=6,page=1,figure='b',qids=['q2'],bbox=[0,0,150,100]);self.assertEqual(one,two)
        im2=im.copy();im2.putpixel((149,99),(250,250,250));b2=io.BytesIO();im2.save(b2,format='PNG')
        three=registry.register(b2.getvalue(),im2,ch=6,page=2,figure='c',qids=['q3'],bbox=[0,0,150,100]);self.assertEqual(one,three)
        db=registry.connection();self.assertEqual(db.execute('select count(*) from images').fetchone()[0],1);self.assertEqual(db.execute('select count(*) from image_links').fetchone()[0],3);db.close()
    def test_canonical_spec_reuses_deterministic_svg(self):
        spec={'type':'line','series':[{'x':[0,1,2],'y':[0,1,4]}],'axes':{'x':'Time (s)','y':'Distance (m)'}}
        first=registry.graph(6,'q1',spec);second=registry.graph(6,'q2',dict(reversed(list(spec.items()))));self.assertEqual(first,second)
        db=registry.connection();row=db.execute('select path,source,spec_hash from images').fetchone();self.assertTrue(row[0].endswith('.svg'));self.assertEqual(row[1],'generated');self.assertTrue(row[2]);self.assertEqual(db.execute('select count(*) from image_links').fetchone()[0],2);db.close()
    def test_retired_link_keeps_history_and_other_active_uses(self):
        im=self.raster();buf=io.BytesIO();im.save(buf,format='PNG')
        iid=registry.register(buf.getvalue(),im,ch=8,page=1,figure='a',qids=['wrong','right'],bbox=[0,0,150,100])
        registry.link(iid,8,'wrong','solution')
        registry.retire_link(iid,8,'wrong','question','Source anchor collision corrected.')
        db=registry.connection()
        self.assertEqual(registry.active_question_links(db,'wrong'),[])
        self.assertEqual(registry.active_question_links(db,'right'),[iid])
        self.assertEqual(db.execute('SELECT count(*) FROM image_links').fetchone()[0],3)
        self.assertEqual(db.execute('SELECT count(*) FROM retired_image_links').fetchone()[0],1)
        self.assertEqual(db.execute('SELECT count(*) FROM images').fetchone()[0],1)
        db.close()
    def test_unknown_link_cannot_be_retired(self):
        with self.assertRaisesRegex(ValueError,'existing link'):
            registry.retire_link('missing',8,'wrong','question','Missing row.')
        db=registry.connection()
        self.assertEqual(db.execute('SELECT count(*) FROM retired_image_links').fetchone()[0],0)
        db.close()
if __name__=='__main__':unittest.main()
