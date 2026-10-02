"""Independent registry-read-only contact views for Chapter6 visual inspection."""
import json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from validate import ROOT,snapshot_registry,render_svg_for_phash
import io

c=snapshot_registry(ROOT)
occ=[dict(r) for r in c.execute('SELECT o.*,i.path FROM extraction_occurrences o JOIN images i USING(image_id) WHERE o.chapter=6 ORDER BY o.page,o.figure')]
generated=[dict(r) for r in c.execute("SELECT * FROM images WHERE chapter=6 AND source='generated'")]
c.close()
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',24)
for start in range(0,len(occ),8):
    sheet=Image.new('RGB',(1440,2040),'#e5e8ed'); draw=ImageDraw.Draw(sheet)
    for i,row in enumerate(occ[start:start+8]):
        x=(i%2)*720;y=(i//2)*510
        draw.text((x+15,y+8),f"Figure {row['figure']} — source p{row['page']:02d}",font=font,fill='black')
        with Image.open(ROOT/row['path']) as original:
            im=original.convert('RGB');im.thumbnail((700,460))
            sheet.paste(im,(x+(720-im.width)//2,y+45+(460-im.height)//2))
    sheet.save(ROOT/f'reports/ch06_checker_contact_{start//8+1:02d}.png')
for row in generated:
    data=render_svg_for_phash(ROOT/row['path'])
    (ROOT/f'reports/ch06_checker_generated_{row["image_id"]}.png').write_bytes(data)
print(json.dumps({'extracted_contact_images':len(occ),'contact_sheets':(len(occ)+7)//8,'generated_svgs_rendered':len(generated)}))
