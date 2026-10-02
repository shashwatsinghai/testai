"""Deterministic, registered scientific assets for the user-authorized revision."""
import hashlib, io
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams['svg.hashsalt']='science-testing-v1'
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyBboxPatch, Circle
from PIL import Image
from registry import ROOT, canonical, connection, register, link, crop
from common import write
import shutil

def render(spec):
    kind='solution_diagram'
    fig,ax=plt.subplots(figsize=(8,5),layout='constrained')
    ax.set_xlim(0,10);ax.set_ylim(0,7);ax.axis('off')
    t=spec['type']
    if t=='camp_distillation':
        ax.add_patch(Rectangle((2.1,1.1),5.5,1.15,facecolor='#dbeafe',edgecolor='none'))
        ax.plot([2.1,2.1,7.6,7.6],[4.9,1.1,1.1,4.9],lw=3,color='#334155')
        ax.add_patch(Rectangle((4.1,1.1),1.4,.9,facecolor='#94a3b8'))
        ax.plot([4.15,4.3,5.3,5.45],[3.0,2.0,2.0,3.0],lw=3,color='#334155')
        ax.plot([2.0,4.8,7.7],[4.9,4.2,4.9],lw=4,color='#475569')
        ax.add_patch(Polygon([[3.9,4.65],[4.5,5.3],[5.5,5.3],[5.8,4.7]],facecolor='#a5f3fc',edgecolor='#0891b2'))
        for x in [3.0,6.7]:
            ax.annotate('',xy=(x,4.5),xytext=(x,2.5),arrowprops={'arrowstyle':'->','color':'#0891b2','lw':2})
        ax.annotate('',xy=(4.8,3.05),xytext=(4.8,4.05),arrowprops={'arrowstyle':'->','color':'#2563eb','lw':2})
        ax.annotate('Cool, inverted lid',xy=(6.0,4.5),xytext=(7.0,5.9),arrowprops={'arrowstyle':'->'},ha='center',fontsize=11)
        ax.text(4.9,5.55,'Ice / cold water',ha='center',fontsize=11)
        ax.text(2.3,2.85,'Steam',fontsize=11)
        ax.annotate('Collected distilled water',xy=(4.8,2.25),xytext=(7.55,3.5),arrowprops={'arrowstyle':'->'},ha='center',fontsize=10)
        ax.annotate('Impure water',xy=(3.2,1.65),xytext=(.8,.8),arrowprops={'arrowstyle':'->'},fontsize=11)
        ax.text(4.8,.45,'Heat gently from below',ha='center',fontsize=11,color='#b45309')
        ax.set_title('Camping water distillation — schematic',fontsize=15,pad=18)
        ax.text(5,6.5,'The collecting cup is raised above the impure water.',ha='center',fontsize=10)
    elif t=='friction_infographic':
        items=[('PRESSING HARDER','For the same dry surfaces, greater normal force\ngenerally gives greater friction.'),('JUST BEFORE SLIDING','Limiting static friction is generally greater\nthan sliding friction.'),('ROLLING','Rolling resistance is usually much smaller\nthan sliding friction: wheels reduce effort.')]
        for i,(title,body) in enumerate(items):
            y=4.8-i*1.8
            ax.add_patch(FancyBboxPatch((.55,y),8.9,1.5,boxstyle='round,pad=.12',facecolor=['#e0f2fe','#fef3c7','#dcfce7'][i],edgecolor='#64748b'))
            ax.text(.9,y+1.0,title,fontsize=12,weight='bold',color='#0f172a')
            ax.text(.9,y+.45,body,fontsize=12,color='#334155',va='center')
        ax.set_title('Friction in everyday life',fontsize=17,pad=15)
        ax.text(5,.2,'Comparisons apply to similar surfaces and load; no measured data are shown.',ha='center',fontsize=9)
    elif t=='distance_mass_template':
        ax.axis('on');ax.set_xlim(0,1);ax.set_ylim(0,1)
        ax.set_xlabel('Total mass of each car / kg',fontsize=12)
        ax.set_ylabel('Distance travelled before stopping / m',fontsize=12)
        ax.set_xticks([]);ax.set_yticks([])
        ax.text(.5,.6,'GRAPH TEMPLATE\nPlot the measured pairs (mass, distance).',ha='center',fontsize=15)
        ax.text(.5,.38,'Choose scales after collecting readings.\nNo experimental points or trend line are invented.',ha='center',fontsize=11,color='#475569')
        ax.set_title('Toy-car experiment: distance versus mass',fontsize=15,pad=14)
        kind='solution_graph'
    elif t=='atomic_models':
        ax.set_ylim(0,6)
        for index,title in enumerate(['DALTON','THOMSON','RUTHERFORD','BOHR']):
            x=1.3+index*2.5
            if index==0:
                ax.add_patch(Circle((x,3.4),.8,facecolor='#64748b'));caption='Solid sphere\n(historical model)'
            elif index==1:
                ax.add_patch(Circle((x,3.4),.8,facecolor='#fecaca',edgecolor='#be123c'))
                for dx,dy in [(-.35,.3),(.35,.25),(0,-.4)]:ax.add_patch(Circle((x+dx,3.4+dy),.12,facecolor='#2563eb'))
                caption='Electrons embedded\nin positive charge'
            else:
                ax.add_patch(Circle((x,3.4),.14,facecolor='#be123c'))
                radii=[.75] if index==2 else [.45,.85]
                for radius in radii:ax.add_patch(Circle((x,3.4),radius,fill=False,edgecolor='#64748b',lw=1.5))
                electron_positions=[(-.6,.45),(.6,-.45)] if index==2 else [(-.45,0),(.45,0),(.68,-.51)]
                for dx,dy in electron_positions:ax.add_patch(Circle((x+dx,3.4+dy),.10,facecolor='#2563eb'))
                if index==3:
                    caption='Allowed energy levels\n(fixed shells)'
                else:caption='Small positive nucleus;\nmostly empty space'
            ax.text(x,5.1,title,ha='center',weight='bold',fontsize=12)
            ax.text(x,1.8,caption,ha='center',fontsize=10)
        ax.set_title('Development of atomic models',fontsize=16,pad=15)
        ax.text(5,.8,'Historical schematics, not to scale; blue dots represent electrons.',ha='center',fontsize=10)
    else:raise ValueError(t)
    svg=io.BytesIO();png=io.BytesIO()
    fig.savefig(svg,format='svg',metadata={'Date':None,'Creator':'Science testing deterministic renderer'})
    fig.savefig(png,format='png',dpi=150);plt.close(fig)
    return svg.getvalue(),Image.open(io.BytesIO(png.getvalue())).convert('RGB'),kind

def generated(ch,qid,spec):
    sh=hashlib.sha256(canonical(spec).encode('utf8')).hexdigest()
    db=connection();old=db.execute('SELECT image_id FROM generated_specs WHERE spec_hash=?',(sh,)).fetchone();db.close()
    if old:link(old[0],ch,qid,'solution');return old[0]
    data,raster,kind=render(spec)
    return register(data,raster,ch=ch,page=None,figure=spec['type'],qids=[qid],kind=kind,source='generated',spec=spec,role='solution')

def create():
    # Only the supplied page containing the named cross-chapter reference is normalized.
    reference=ROOT/'input/reference_ch04/9_sci_ch4_step1_pg20_img.png'
    page=ROOT/'input/ch04/pages/p20.png';page.parent.mkdir(parents=True,exist_ok=True)
    if not page.exists():shutil.copy2(reference,page)
    write(ROOT/'input/ch04/source_manifest.json',{'chapter':4,'scope':'Only source page needed for Figure 4.26; not a new solutions chapter.','pages':[{'page':20,'printed_page':67,'path':'input/ch04/pages/p20.png','sha256':hashlib.sha256(page.read_bytes()).hexdigest(),'original_filename':reference.name}]})
    ids={}
    ids['ch07_pp_9']=crop(4,20,'4.26',[.757,.777,.948,.902],['ch07_pp_9'],question_chapter=7)
    for ch,qid,spec in [
        (5,'ch05_beyond_6',{'type':'camp_distillation','collecting_cup_above_source':True,'lid':'inverted_and_cooled'}),
        (6,'ch06_beyond_1',{'type':'friction_infographic','scope':'same_dry_surfaces_and_load','comparison':'limiting_static_vs_sliding_vs_rolling'}),
        (6,'ch06_beyond_2',{'type':'distance_mass_template','data':[],'axes':{'x':'total mass / kg','y':'distance / m'},'measured_data_required':True}),
        (8,'ch08_beyond_4',{'type':'atomic_models','models':['Dalton','Thomson','Rutherford','Bohr'],'not_to_scale':True,'bohr_shell_electron_counts':[2,1]})
    ]:ids[qid]=generated(ch,qid,spec)
    write(ROOT/'generator/testing_asset_ids.json',ids)
    return ids

if __name__=='__main__':print(create())
