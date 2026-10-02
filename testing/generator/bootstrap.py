"""Copy only the authorised Science sources and initialise append-only storage."""
from pathlib import Path
import hashlib, json, re, shutil, sqlite3
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT.parent
def main():
    for name in ('generator','checker','images/extracted','images/generated','db','reports','input'):
        (ROOT/name).mkdir(parents=True, exist_ok=True)
    config = {'class':9,'subject':'Science','chapters':[5,6,7,8],
              'math_format':'plain_unicode','source_policy':'supplied raw text and page images only',
              'source_pages':'one-based page-image index; printed-page mapping in input/chXX/source_manifest.json',
              'batch_size':5,'max_retries':2,'phash_bits':64,'phash_near_distance':4,
              'semantic_min_fraction':0.30,'semantic_numerical_and_graph_fraction':1.0,
              'timezone':'Asia/Calcutta','repository':'https://github.com/shashwatsinghai/bachelorpulsedata'}
    path=ROOT/'config.json'
    if not path.exists(): path.write_text(json.dumps(config,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    for ch in config['chapters']:
        status_path=ROOT/f'output/ch{ch:02d}/status.json'
        if status_path.exists() and json.loads(status_path.read_text(encoding='utf-8')).get('status') in ('passed','human_review'):
            continue
        folder=ROOT/f'input/ch{ch:02d}'; (folder/'pages').mkdir(parents=True,exist_ok=True)
        src=SOURCE/f'9_sci_ch{ch}'
        txt=src/f'9_sci_ch{ch}_full_text.txt'
        shutil.copy2(txt,folder/'raw.txt')
        pages=[]
        for image in sorted(src.glob('*.png'),key=lambda p:int(re.search(r'_pg(\d+)_',p.name)[1])):
            page=int(re.search(r'_pg(\d+)_',image.name)[1]); dest=folder/'pages'/f'p{page:02d}.png'
            if not dest.exists(): shutil.copy2(image,dest)
            pages.append({'page':page,'path':dest.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'size':Image.open(dest).size})
        (folder/'source_manifest.json').write_text(json.dumps({'chapter':ch,'raw_sha256':hashlib.sha256(txt.read_bytes()).hexdigest(),'pages':pages},indent=2)+'\n',encoding='utf-8')
        (ROOT/f'output/ch{ch:02d}').mkdir(parents=True,exist_ok=True)
    db=sqlite3.connect(ROOT/'db/image_registry.db')
    db.executescript('''
    PRAGMA foreign_keys=ON;
    CREATE TABLE IF NOT EXISTS images (
      image_id TEXT PRIMARY KEY, sha256 TEXT NOT NULL UNIQUE, phash TEXT NOT NULL,
      spec_hash TEXT UNIQUE, kind TEXT NOT NULL CHECK(kind IN ('question_figure','solution_graph','solution_diagram')),
      source TEXT NOT NULL CHECK(source IN ('extracted','generated')),
      chapter INTEGER NOT NULL, page INTEGER, question_id TEXT NOT NULL,
      path TEXT NOT NULL UNIQUE, spec_json TEXT, created_at TEXT NOT NULL, status TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS image_links (
      image_id TEXT NOT NULL REFERENCES images(image_id), chapter INTEGER NOT NULL,
      question_id TEXT NOT NULL, role TEXT NOT NULL CHECK(role IN ('question','solution')),
      PRIMARY KEY(image_id, question_id, role));
    CREATE TABLE IF NOT EXISTS extraction_occurrences (
      chapter INTEGER NOT NULL,page INTEGER NOT NULL,figure TEXT NOT NULL,bbox_json TEXT NOT NULL,
      image_id TEXT NOT NULL REFERENCES images(image_id),PRIMARY KEY(chapter,page,figure));
    CREATE INDEX IF NOT EXISTS images_chapter ON images(chapter);
    ''')
    db.commit(); db.close()
    print('Initialised image registry; copied only authorised Science chapters 5–8.')

def contact(ch,start=1,count=6):
    imgs=[]
    for p in range(start,start+count):
        f=ROOT/f'input/ch{ch:02d}/pages/p{p:02d}.png'
        if not f.exists(): break
        im=Image.open(f).convert('RGB'); im.thumbnail((550,730))
        tile=Image.new('RGB',(570,765),'#dddddd'); tile.paste(im,((570-im.width)//2,30)); ImageDraw.Draw(tile).text((10,8),f'CH {ch} IMAGE PAGE {p}',fill='black'); imgs.append(tile)
    result=Image.new('RGB',(570*3,765*((len(imgs)+2)//3)),'white')
    for i,im in enumerate(imgs): result.paste(im,((i%3)*570,(i//3)*765))
    out=ROOT/f'reports/contact_ch{ch:02d}_{start:02d}.jpg'; result.save(out,quality=90); print(out)
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--contact',type=int);p.add_argument('--start',type=int,default=1);a=p.parse_args()
    if a.contact:contact(a.contact,a.start)
    else:main()
