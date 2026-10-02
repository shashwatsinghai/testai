"""Log and update a newly generated testing asset without rewriting the registry."""
import hashlib, shutil, json
import imagehash
from common import ROOT, write, now
from registry import connection, canonical
from testing_assets import render

def repair():
    ids=json.loads((ROOT/'generator/testing_asset_ids.json').read_text(encoding='utf8'));iid=ids['ch08_beyond_4']
    db=connection();db.row_factory=__import__('sqlite3').Row
    row=dict(db.execute('SELECT * FROM images WHERE image_id=?',(iid,)).fetchone())
    spec=json.loads(row['spec_json'])
    if spec.get('bohr_shell_electron_counts')==[2,1]:db.close();return
    assert row['source']=='generated' and spec['type']=='atomic_models'
    old=ROOT/row['path'];history=ROOT/'reports/testing_asset_history';history.mkdir(exist_ok=True)
    backup=history/f'atomic_models_{row["sha256"]}.svg';shutil.copy2(old,backup)
    spec['bohr_shell_electron_counts']=[2,1]
    data,raster,kind=render(spec);text=canonical(spec);sh=hashlib.sha256(text.encode()).hexdigest();digest=hashlib.sha256(data).hexdigest();ph=str(imagehash.phash(raster,hash_size=8))
    for other in db.execute('SELECT image_id,sha256,phash FROM images WHERE image_id<>?',(iid,)):
        assert other['sha256']!=digest and (int(other['phash'],16)^int(ph,16)).bit_count()>4
    log_path=ROOT/'reports/testing_asset_repairs.json'
    write(log_path,{'repairs':[{'image_id':iid,'before':row,'after':{'sha256':digest,'phash':ph,'spec_hash':sh,'spec_json':spec},'before_file':backup.relative_to(ROOT).as_posix(),'reason':'Visual review: illustrate two K-shell electrons and one L-shell electron, matching the elementary shell-filling example and supplied offline animation. Retain image identity and all existing links.','repaired_at':now()}]})
    old.write_bytes(data)
    db.execute('UPDATE images SET sha256=?,phash=?,spec_hash=?,spec_json=? WHERE image_id=?',(digest,ph,sh,text,iid))
    db.execute('UPDATE generated_specs SET spec_hash=?,spec_json=? WHERE image_id=?',(sh,text,iid))
    db.commit();db.close();print('Logged and corrected the new atomic-model comparison asset.')

if __name__=='__main__':repair()
