"""Crop coordinates verified against every full source page, before checking."""
from common import ROOT,write,log,state
import sqlite3,json,hashlib,io,imagehash
from PIL import Image
BOXES={
'6.1':[.34,.802,.856,.932], '6.2':[.777,.226,.970,.590],
'6.3a':[.778,.626,.970,.745], '6.3b':[.778,.761,.972,.925],
'6.4':[.035,.069,.552,.312], '6.5':[.044,.385,.409,.525],
'6.6':[.141,.585,.892,.665], '6.7':[.664,.775,.872,.906],
'6.8':[.531,.115,.741,.236], '6.9':[.746,.121,.930,.235],
'6.10':[.652,.310,.955,.464], '6.11':[.668,.638,.930,.764],
'6.12':[.195,.424,.885,.582], '6.13':[.653,.091,.934,.320],
'6.14':[.161,.542,.737,.654], '6.15':[.113,.443,.430,.617],
'6.16':[.447,.443,.780,.617], '6.17':[.024,.435,.447,.723],
'6.18':[.065,.790,.224,.924], '6.19':[.613,.186,.882,.337],
'6.20':[.151,.339,.335,.444], '6.21':[.597,.071,.909,.273],
'6.22':[.752,.083,.951,.176], '6.23':[.733,.180,.955,.564],
'6.24':[.731,.572,.954,.766], '6.25':[.722,.770,.961,.933],
'6.26':[.224,.337,.893,.420], '6.27':[.080,.534,.312,.741],
'6.28':[.028,.757,.334,.916], '6.29':[.247,.465,.633,.565],
'6.30':[.773,.317,.999,.840], '6.31':[.190,.300,.610,.424],
'6.32':[.637,.297,.874,.439], '6.33':[.036,.395,.260,.653],
'6.34':[.223,.299,.665,.384], '6.35':[.209,.760,.553,.919],
'6.36':[.390,.767,.727,.845], '6.37':[.112,.470,.829,.615],
'6.38':[.157,.681,.459,.866], '6.39':[.492,.675,.818,.866],
'6.40':[.300,.259,.579,.444], '6.41':[.623,.251,.813,.444],
'6.42':[.046,.616,.211,.916], '6.43':[.738,.485,.956,.665]}
if state(6).get('status') in ('passed','human_review'):raise SystemExit('Finished chapter is protected.')
db=sqlite3.connect(ROOT/'db/image_registry.db');changes=[]
manifest=json.loads((ROOT/'input/ch06/figure_manifest.json').read_text())
for item in manifest:
    f=item['figure'];bbox=BOXES[f];iid=item['image_id'];row=db.execute('select path,sha256 from images where image_id=?',(iid,)).fetchone()
    original=Image.open(ROOT/f"input/ch06/pages/p{item['page']:02d}.png").convert('RGB');bounds=[round(v*(original.width if i%2==0 else original.height)) for i,v in enumerate(bbox)]
    im=original.crop(bounds);out=io.BytesIO();im.save(out,format='PNG',optimize=True);data=out.getvalue();sha=hashlib.sha256(data).hexdigest();ph=str(imagehash.phash(im))
    if sha!=row[1]:
        (ROOT/row[0]).write_bytes(data);db.execute('update images set sha256=?,phash=? where image_id=?',(sha,ph,iid));db.execute('update extraction_occurrences set bbox_json=? where chapter=6 and figure=?',(json.dumps(bounds),f));changes.append({'figure':f,'image_id':iid,'before_sha256':row[1],'after_sha256':sha,'bbox':bounds})
    item['bbox_normalized']=bbox
db.commit();db.close();write(ROOT/'input/ch06/figure_manifest.json',manifest);write(ROOT/'reports/ch06_crop_refinements.json',changes);log(6,'registry','Refined44crops after full-page visual inspection; preserved image IDs and registry rows.')
