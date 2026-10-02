"""Inspect registered Chapter 8 images independently; writes checker QA previews only."""
import io
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from validate import ROOT,render_svg_for_phash,snapshot_registry

db=snapshot_registry(ROOT)
rows=[dict(x) for x in db.execute('SELECT * FROM images') if x['chapter']==8]
occurrences=[dict(x) for x in db.execute('SELECT * FROM extraction_occurrences') if x['chapter']==8]
db.close()
folder=ROOT/'reports/ch08_asset_qa';folder.mkdir(exist_ok=True)
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',19)
byid={r['image_id']:r for r in rows}
for part in range(2):
    subset=occurrences[part*13:(part+1)*13]
    board=Image.new('RGB',(1560,2250),'#eeeeee');draw=ImageDraw.Draw(board)
    for i,o in enumerate(subset):
        row=byid[o['image_id']]
        im=Image.open(ROOT/row['path']).convert('RGB');im.thumbnail((500,405))
        x=(i%3)*520;y=(i//3)*450
        draw.text((x+8,y+7),f'{o["figure"]} | p{o["page"]:02d}',font=font,fill='black')
        board.paste(im,(x+(520-im.width)//2,y+36+(405-im.height)//2))
    board.save(folder/f'extracted_{part+1}.png')
for row in rows:
    if row['source']=='generated':
        rendered=render_svg_for_phash(ROOT/row['path'])
        target=folder/(Path(row['path']).stem+'.png');target.write_bytes(rendered)
        print(row['image_id'],row['path'],target)
print('Contact sheets contain all',len(occurrences),'Chapter 8 source crops.')
