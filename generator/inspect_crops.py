from common import ROOT
from PIL import Image,ImageDraw
import json,sys
ch=int(sys.argv[1]);rows=json.loads((ROOT/f'input/ch{ch:02d}/figure_manifest.json').read_text())
import sqlite3
db=sqlite3.connect(ROOT/'db/image_registry.db')
canvas=Image.new('RGB',(1500,280*((len(rows)+4)//5)),'#eeeeee');d=ImageDraw.Draw(canvas)
for i,row in enumerate(rows):
    p=db.execute('select path from images where image_id=?',(row['image_id'],)).fetchone()[0]
    im=Image.open(ROOT/p);im.thumbnail((280,245));x=(i%5)*300;y=(i//5)*280
    canvas.paste(im,(x,y+28));d.text((x+3,y+4),f"Page {row['page']} | {row['figure']}",fill='black')
out=ROOT/f'reports/contact_crops_ch{ch:02d}.jpg';canvas.save(out);print(out)
