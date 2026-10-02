from common import ROOT,write
import sqlite3
db=sqlite3.connect(f'file:{(ROOT/"db/image_registry.db").as_posix()}?mode=ro',uri=True)
db.row_factory=sqlite3.Row
write(ROOT/'images/index.json',{r['image_id']:{'path':r['path'],'kind':r['kind'],'source':r['source'],'chapter':r['chapter'],'sha256':r['sha256']} for r in db.execute('select image_id,path,kind,source,chapter,sha256 from images order by image_id')})
print('Exported image-ID lookup with relative paths.')
