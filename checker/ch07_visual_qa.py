"""Read-only registry snapshot and visual contact sheets for checker inspection."""
import json
import sys
from PIL import Image,ImageDraw
from validate import ROOT,snapshot_registry,render_svg_for_phash
import io

sys.stdout.reconfigure(encoding='utf-8')
c=snapshot_registry(ROOT)
rows=[dict(r) for r in c.execute('SELECT i.image_id,i.path,o.figure,o.page,o.bbox_json FROM extraction_occurrences o JOIN images i USING(image_id) WHERE o.chapter=7 ORDER BY o.page,o.figure')]
generated=[dict(r) for r in c.execute('SELECT * FROM images WHERE chapter=? AND source=?',(7,'generated'))]
c.close()
for index in range(0,len(rows),12):
    batch=rows[index:index+12]
    canvas=Image.new('RGB',(2400,1600),'#eceef1')
    draw=ImageDraw.Draw(canvas)
    for offset,row in enumerate(batch):
        col,slot=offset%4,offset//4
        x,y=col*600,slot*533
        asset=Image.open(ROOT/row['path']).convert('RGB')
        asset.thumbnail((580,485))
        canvas.paste(asset,(x+10,y+35))
        draw.text((x+10,y+8),f"{row['figure']} | p{row['page']:02d} | {row['image_id']}",fill='#111111')
    path=ROOT/f'reports/ch07_crop_contact_{index//12+1}.png'
    canvas.save(path)
for row in generated:
    data=render_svg_for_phash(ROOT/row['path'])
    (ROOT/'reports/ch07_answer_svg_preview.png').write_bytes(data)
print(json.dumps({'extractions':rows,'generated':generated},ensure_ascii=False,indent=2))
