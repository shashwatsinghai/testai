"""Refine original registered crops after full-resolution visual inspection."""
from common import ROOT,write,log,state
import sqlite3,json,hashlib,io,imagehash
from PIL import Image
BOXES={
'5.1':[.685,.088,.92,.283],'5.2':[.678,.290,.92,.488],
'5.3':[.475,.495,.932,.930],'5.4':[.765,.140,.97,.885],
'5.5':[.172,.167,.297,.444],'5.6':[.143,.207,.744,.477],
'5.7':[.025,.07,.22,.452],'5.8':[.015,.43,.56,.942],
'5.9':[.237,.585,.652,.667],'5.10':[.13,.713,.531,.899],
'5.11':[.082,.371,.37,.543],'5.12':[.032,.557,.931,.919],
'5.13':[.596,.21,.925,.41],'5.14':[.139,.566,.945,.900],
'5.15':[.016,.345,.535,.576],'5.16':[.543,.322,.928,.617],
'5.17':[.032,.18,.447,.525],'5.18':[.699,.565,.939,.724],
'5.19':[.15,.65,.639,.864],'5.20':[.525,.125,.878,.291],
'5.21':[.035,.347,.492,.732],'5.22':[.598,.109,.929,.369],
'5.23':[.537,.401,.956,.585],'5.24':[.023,.091,.360,.276],
'table5.1':[.088,.698,.888,.911],'table5.2':[.225,.713,.893,.936],
'table5.3':[.112,.487,.775,.773],'5.25':[.115,.159,.892,.341],
'table5.4':[.222,.428,.895,.633],'5.26':[.634,.092,.958,.30],
'table5.5':[.111,.282,.776,.361]}
if state(5).get('status') in ('passed','human_review'):raise SystemExit('Finished chapter is protected.')
db=sqlite3.connect(ROOT/'db/image_registry.db');changes=[]
manifest=json.loads((ROOT/'input/ch05/figure_manifest.json').read_text())
for item in manifest:
    f=item['figure'];bbox=BOXES[f];iid=item['image_id'];row=db.execute('select path,sha256 from images where image_id=?',(iid,)).fetchone()
    im=Image.open(ROOT/f"input/ch05/pages/p{item['page']:02d}.png").convert('RGB');bounds=[round(v*(im.width if i%2==0 else im.height)) for i,v in enumerate(bbox)];im=im.crop(bounds);out=io.BytesIO();im.save(out,format='PNG',optimize=True);data=out.getvalue();sha=hashlib.sha256(data).hexdigest();ph=str(imagehash.phash(im))
    if sha!=row[1]:
        (ROOT/row[0]).write_bytes(data);db.execute('update images set sha256=?,phash=? where image_id=?',(sha,ph,iid));db.execute('update extraction_occurrences set bbox_json=? where chapter=5 and figure=?',(json.dumps(bounds),f));changes.append({'figure':f,'image_id':iid,'before_sha256':row[1],'after_sha256':sha,'bbox':bounds})
    item['bbox_normalized']=bbox
db.commit();db.close();write(ROOT/'input/ch05/figure_manifest.json',manifest);write(ROOT/'reports/ch05_crop_refinements.json',changes);log(5,'registry','Refined crops from full-page visual inspection before solutions; preserved registry rows and image IDs.')
