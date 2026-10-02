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
    db.execute('CREATE TABLE IF NOT EXISTS retired_image_links (image_id TEXT NOT NULL REFERENCES images(image_id), question_id TEXT NOT NULL, role TEXT NOT NULL CHECK(role IN (\'question\',\'solution\')), chapter INTEGER NOT NULL, reason TEXT NOT NULL, retired_at TEXT NOT NULL, PRIMARY KEY(image_id,question_id,role))')
    return db
def register(data, raster, *, ch,page,figure,qids,kind='question_figure',source='extracted',spec=None,bbox=None,role='question',question_chapter=None):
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
    for qid in qids:db.execute('INSERT OR IGNORE INTO image_links VALUES (?,?,?,?)',(iid,question_chapter or ch,qid,role))
    if sh:db.execute('INSERT OR IGNORE INTO generated_specs VALUES (?,?,?)',(sh,iid,spec_s))
    if source=='extracted':db.execute('INSERT OR IGNORE INTO extraction_occurrences VALUES (?,?,?,?,?)',(ch,page,figure,json.dumps(bbox),iid))
    db.commit();db.close();return iid
def crop(ch,page,figure,bbox,qids,role='question',question_chapter=None):
    im=Image.open(ROOT/f'input/ch{ch:02d}/pages/p{page:02d}.png').convert('RGB')
    bounds=tuple(round(v*(im.width if i%2==0 else im.height)) for i,v in enumerate(bbox))
    raster=im.crop(bounds);out=io.BytesIO();raster.save(out,format='PNG',optimize=True)
    return register(out.getvalue(),raster,ch=ch,page=page,figure=figure,qids=qids,bbox=list(bounds),role=role,question_chapter=question_chapter)
def link(iid,ch,qid,role):
    db=connection();db.execute('INSERT OR IGNORE INTO image_links VALUES (?,?,?,?)',(iid,ch,qid,role));db.commit();db.close()

def active_question_links(db,qid):
    return [r[0] for r in db.execute("SELECT l.image_id FROM image_links l WHERE l.question_id=? AND l.role='question' AND NOT EXISTS (SELECT 1 FROM retired_image_links r WHERE r.image_id=l.image_id AND r.question_id=l.question_id AND r.role=l.role)",(qid,))]

def retire_link(iid,ch,qid,role,reason):
    db=connection()
    if not db.execute('SELECT 1 FROM image_links WHERE image_id=? AND chapter=? AND question_id=? AND role=?',(iid,ch,qid,role)).fetchone():
        db.close();raise ValueError('Only an existing link can be retired.')
    db.execute('INSERT OR IGNORE INTO retired_image_links VALUES (?,?,?,?,?,?)',(iid,qid,role,ch,reason,datetime.now(timezone.utc).isoformat()))
    db.commit();db.close()

def graph(ch,qid,spec):
    sh=hashlib.sha256(canonical(spec).encode()).hexdigest();db=connection()
    row=db.execute('SELECT image_id FROM generated_specs WHERE spec_hash=?',(sh,)).fetchone();db.close()
    if row:link(row[0],ch,qid,'solution');return row[0]
    blob,raster,kind,figure=render_graph(spec)
    return register(blob,raster,ch=ch,page=None,figure=figure,qids=[qid],kind=kind,source='generated',spec=spec,role='solution')

def render_graph(spec):
    """Render a canonical answer specification without registering or relinking it."""
    import matplotlib
    matplotlib.use('Agg');matplotlib.rcParams['svg.hashsalt']='science-solutions-v1'
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(figsize=(6,4),layout='constrained')
    chart_type=spec.get('type')
    diagram=chart_type in ('balanced_lever','thick_foil')
    if chart_type=='balanced_lever':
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
    elif chart_type=='grouped_bar':
        import numpy as np
        x=np.arange(len(spec['categories']));width=.24
        colours=['#2563eb','#d97706','#059669']
        for i,series in enumerate(spec['series']):
            bars=ax.bar(x+(i-(len(spec['series'])-1)/2)*width,series['values'],width,
                        label=series['label'],color=colours[i%len(colours)],edgecolor='#172554',linewidth=.5)
            ax.bar_label(bars,padding=3,fontsize=10)
        ax.set_xticks(x,spec['categories'])
        ax.set_xlabel(spec['axes']['x']);ax.set_ylabel(spec['axes']['y'])
        ax.set_yticks(range(0,9));ax.set_ylim(0,10.4)
        if spec.get('legend_layout')=='above_axes':
            ax.legend(loc='lower center',bbox_to_anchor=(.5,1.01),ncol=3,fontsize=9,frameon=False)
            ax.set_title(spec['title'],fontsize=12,pad=36)
        else:
            ax.legend(loc='upper right',fontsize=9);ax.set_title(spec['title'],fontsize=12)
        ax.set_axisbelow(True);ax.grid(axis='y',alpha=.2)
    elif chart_type=='thick_foil':
        from matplotlib.patches import Circle, Rectangle
        fig.set_size_inches(8,5)
        ax.set(xlim=(0,10),ylim=(-.6,7.8));ax.axis('off')
        def ray(points,colour):
            xs,ys=zip(*points)
            ax.plot(xs,ys,color=colour,lw=1.8)
            ax.annotate('',xy=points[-1],xytext=points[-2],arrowprops={'arrowstyle':'->','color':colour,'lw':1.8})
        for bottom,columns,title in [(4,1,'Thin foil'),(.6,3,'Thicker foil')]:
            ax.text(.2,bottom+2.6,title,fontsize=12,fontweight='bold')
            ax.add_patch(Rectangle((4,bottom-.1),columns*.4+.25,2.25,facecolor='#e2e8f0',edgecolor='#94a3b8'))
            for column in range(columns):
                row_offsets=spec.get('nucleus_rows',{}).get('thin' if columns==1 else 'thick')
                rows=row_offsets[column] if row_offsets else [.25,.97,1.69]
                for row in rows:
                    ax.add_patch(Circle((4.3+column*.4,bottom+row),.09,facecolor='#be123c'))
            ax.text(4.4,bottom-.45,'Positive nuclei',fontsize=9,ha='center')
            ax.text(.2,bottom+1.25,'Incident α',fontsize=10)
            first_bend=3.6 if spec.get('avoid_nucleus_crossings') else 4.18
            second_bend=4.15 if spec.get('avoid_nucleus_crossings') else 4.6
            if columns==1:
                ray([(1.65,bottom+1.6),(8.8,bottom+1.6)],'#2563eb')
                ray([(1.65,bottom+.98),(first_bend,bottom+.98),(8.8,bottom+2.05)],'#2563eb')
                ray([(1.65,bottom+.55),(8.8,bottom+.55)],'#2563eb')
            else:
                ray([(1.65,bottom+1.6),(8.8,bottom+1.6)],'#2563eb')
                ray([(1.65,bottom+.98),(first_bend,bottom+.98),(7.4,bottom+2.3)],'#2563eb')
                ray([(1.65,bottom+.55),(second_bend,bottom+.55),(7.4,bottom-.1)],'#2563eb')
            ax.text(7.05,bottom+.95,'Deflected paths',fontsize=9)
        ax.text(.2,7.55,'Greater thickness increases the chance of an encounter with a nucleus.',fontsize=11)
        ax.text(.2,-.5,'Qualitative schematic; not to scale. Paths are illustrative, not measured counts.',fontsize=10)
    else:
        for series in spec['series']:ax.plot(series['x'],series['y'],marker='o',label=series.get('label'))
        ax.set_xlabel(spec['axes']['x']);ax.set_ylabel(spec['axes']['y']);ax.grid(True,alpha=.25)
        if any(s.get('label') for s in spec['series']):ax.legend()
    svg=io.BytesIO();png=io.BytesIO();fig.savefig(svg,format='svg',metadata={'Date':None});fig.savefig(png,format='png',dpi=150);plt.close(fig)
    figure='lever' if chart_type=='balanced_lever' else 'thick_foil' if chart_type=='thick_foil' else 'graph'
    return svg.getvalue(),Image.open(png),'solution_diagram' if diagram else 'solution_graph',figure
