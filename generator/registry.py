from pathlib import Path
from datetime import datetime, timezone
import hashlib, io, json, sqlite3
import imagehash
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
def canonical(spec):return json.dumps(spec,sort_keys=True,separators=(',',':'),ensure_ascii=False)
def connection():
    db=sqlite3.connect(ROOT/'db/image_registry.db',timeout=30)
    db.execute('PRAGMA foreign_keys=ON')
    db.execute('CREATE TABLE IF NOT EXISTS generated_specs (spec_hash TEXT PRIMARY KEY, image_id TEXT NOT NULL REFERENCES images(image_id), spec_json TEXT NOT NULL)')
    return db
def register(data, raster, *, ch,page,figure,qids,kind='question_figure',source='extracted',spec=None,bbox=None,role='question'):
    sha=hashlib.sha256(data).hexdigest();ph=str(imagehash.phash(raster.convert('RGB'),hash_size=8))
    spec_s=canonical(spec) if spec is not None else None
    sh=hashlib.sha256(spec_s.encode()).hexdigest() if spec_s else None
    db=connection();row=db.execute('SELECT image_id,path FROM images WHERE sha256=?',(sha,)).fetchone()
    if not row and sh:row=db.execute('SELECT i.image_id,i.path FROM images i JOIN generated_specs s USING(image_id) WHERE s.spec_hash=?',(sh,)).fetchone()
    if not row:
        for iid,old,path in db.execute('SELECT image_id,phash,path FROM images'):
            if (int(ph,16)^int(old,16)).bit_count()<=4:
                row=(iid,path);break
    if row:iid,path=row
    else:
        iid=f'img_{sha[:20]}'
        ext='svg' if source=='generated' else 'png'
        safe=figure.replace('.','_').replace(' ','_')
        path=f'images/{source}/ch{ch:02d}_p{page or 0:02d}_{safe}_{sha[:8]}.{ext}'
        dest=ROOT/path;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
        db.execute('INSERT INTO images VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)',(iid,sha,ph,sh,kind,source,ch,page,qids[0],path,spec_s,datetime.now(timezone.utc).isoformat(),'registered'))
    for qid in qids:db.execute('INSERT OR IGNORE INTO image_links VALUES (?,?,?,?)',(iid,ch,qid,role))
    if sh:db.execute('INSERT OR IGNORE INTO generated_specs VALUES (?,?,?)',(sh,iid,spec_s))
    if source=='extracted':db.execute('INSERT OR IGNORE INTO extraction_occurrences VALUES (?,?,?,?,?)',(ch,page,figure,json.dumps(bbox),iid))
    db.commit();db.close();return iid
def crop(ch,page,figure,bbox,qids,role='question'):
    im=Image.open(ROOT/f'input/ch{ch:02d}/pages/p{page:02d}.png').convert('RGB')
    bounds=tuple(round(v*(im.width if i%2==0 else im.height)) for i,v in enumerate(bbox))
    raster=im.crop(bounds);out=io.BytesIO();raster.save(out,format='PNG',optimize=True)
    return register(out.getvalue(),raster,ch=ch,page=page,figure=figure,qids=qids,bbox=list(bounds),role=role)
def link(iid,ch,qid,role):
    db=connection();db.execute('INSERT OR IGNORE INTO image_links VALUES (?,?,?,?)',(iid,ch,qid,role));db.commit();db.close()
def graph(ch,qid,spec):
    sh=hashlib.sha256(canonical(spec).encode()).hexdigest();db=connection()
    row=db.execute('SELECT image_id FROM generated_specs WHERE spec_hash=?',(sh,)).fetchone();db.close()
    if row:link(row[0],ch,qid,'solution');return row[0]
    import matplotlib
    matplotlib.use('Agg');matplotlib.rcParams['svg.hashsalt']='science-solutions-v1'
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(figsize=(6,4),layout='constrained')
    diagram=spec.get('type')=='balanced_lever'
    if diagram:
        from matplotlib.patches import Polygon
        ax.plot([-2.35,1.35],[0,0],color='#1e3a5f',linewidth=7,solid_capstyle='round')
        ax.add_patch(Polygon([[-.22,-.55],[.22,-.55],[0,-.04]],facecolor='#cbd5e1',edgecolor='#334155'))
        for person in spec['loads']:
            x=person['position']
            ax.annotate('',xy=(x,.04),xytext=(x,.85),arrowprops={'arrowstyle':'->','lw':2,'color':'#b91c1c'})
            ax.text(x,1.03,person['label'],ha='center',va='bottom',fontsize=12)
            ax.plot(x,0,'o',color='#1e3a5f',markersize=7)
        for arm in spec['arms']:
            ax.annotate('',xy=(arm['end'],-.85),xytext=(arm['start'],-.85),arrowprops={'arrowstyle':'<->','lw':1.5,'color':'#334155'})
            ax.text((arm['start']+arm['end'])/2,-1.04,arm['label'],ha='center',fontsize=12)
        ax.text(0,-.64,'Fulcrum',ha='center',fontsize=11)
        ax.text(-.5,1.6,spec['balance'],ha='center',fontsize=13)
        ax.set(xlim=(-2.75,1.8),ylim=(-1.35,1.95));ax.axis('off')
    else:
        for series in spec['series']:ax.plot(series['x'],series['y'],marker='o',label=series.get('label'))
        ax.set_xlabel(spec['axes']['x']);ax.set_ylabel(spec['axes']['y']);ax.grid(True,alpha=.25)
        if any(s.get('label') for s in spec['series']):ax.legend()
    svg=io.BytesIO();png=io.BytesIO();fig.savefig(svg,format='svg',metadata={'Date':None});fig.savefig(png,format='png',dpi=150);plt.close(fig)
    return register(svg.getvalue(),Image.open(png),ch=ch,page=None,figure='lever' if diagram else 'graph',qids=[qid],kind='solution_diagram' if diagram else 'solution_graph',source='generated',spec=spec,role='solution')
