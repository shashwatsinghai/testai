"""Checker-authored Chapter 5 source inventory. Never imports generator files."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# (source id, section, original number, first/last raw line, figure/table needs)
# Lines are independently read from supplied raw.txt, not generator annotations.
ITEMS = []
def add(key, section, number, a, b, refs=(), numerical=False):
    ITEMS.append((key, section, number, a, b, refs, numerical))

add('intro1','intext','—',5,6)
add('intro2','intext','—',6,7)
for n,a,b in [(1,22,25),(2,27,28),(3,30,35)]: add(f'think{n}','think','—',a,b)
add('intext1','intext','—',52,54,('5.2',))
for n,a,b in [(1,59,61),(2,62,64),(3,65,67),(4,68,77),(5,78,87),(6,91,94),(7,111,112),(8,113,114)]:
    add(f'act1_{n}','act_1',str(n),a,b,('5.3',) if n==5 else ())
add('intext2','intext','—',115,116)
add('intext3','intext','—',122,123)
add('intext4','intext','—',132,134)
add('intext5','intext','—',137,137)
add('intext6','intext','—',151,152,('5.4',))
for n,a,b in [(1,207,208),(2,247,248),(3,298,300)]: add(f'example{n}','examples',f'5.{n}',a,b,(),True)
for n,a,b in [(1,328,329),(2,330,333),(3,334,336)]: add(f'pp{n}','pp',str(n),a,b,(),True)
add('intext7','intext','—',339,343)
add('act2_predict','act_2','—',409,411,('5.6',),True)
for n,a,b in [('i',413,414),('ii',415,416),('iii',417,423)]: add(f'act2_{n}','act_2',f'({n})',a,b,('5.6',),True)
add('act2_cooling','act_2','—',424,425)
add('intext8','intext','—',428,431,('5.6',),True)
for n,a,b in [(1,457,459),(2,462,469),(3,473,478),(4,479,482),(5,483,489),(6,490,492)]:
    add(f'act3_{n}','act_3',str(n),a,b,('5.8',) if n>=3 else ())
add('act3_try1','act_3','1',541,542)
add('act3_try2','act_3','2',543,543)
add('act3_crystals','act_3','—',544,544)
add('scientist1','scientist','—',549,552)
add('pp4','pp','4',554,556,('5.6',),True)
add('pp5','pp','5',557,558)
add('act4','act_4','—',561,562,('5.9',))
add('intext9','intext','—',571,580,('5.10',))
add('intext10','intext','—',585,588)
add('intext11','intext','—',589,593)
add('intext12','intext','—',703,707)
for n,a,b in [(1,709,712),(2,713,714),(3,715,717),(4,718,723),(5,724,726),(6,727,729)]:
    add(f'act5_{n}','act_5',str(n),a,b,('5.15',) if n in (1,2,4) else ())
add('intext13','intext','—',736,739)
add('pp6','pp','6',740,746)
add('intext14','intext','—',780,782)
add('intext15','intext','—',785,786)
for n,a,b in [(1,789,791),(2,792,793),(3,794,798),(4,799,801),(5,802,803),(6,804,805),(7,806,806)]:
    add(f'act6_{n}','act_6',str(n),a,b,('5.16',) if n==3 else ())
add('intext16','intext','—',808,809)
add('intext17','intext','—',836,841)
for n,a,b in [(1,847,849),(2,850,851),(3,852,853),(4,854,855),(5,856,856),(6,857,858),(7,859,861)]:
    add(f'act7_{n}','act_7',str(n),a,b,('5.17',) if n==3 else ())
add('intext18','intext','—',871,873)
add('intext19','intext','—',874,874)
add('pp7','pp','7',899,901)
add('pp8','pp','8',902,903)
add('intext20','intext','—',917,917)
add('intext21','intext','—',918,924)
add('intext22','intext','—',927,930,('5.18',))
add('intext23','intext','—',946,953)
add('intext24','intext','—',958,970,('5.20',))
add('act8','act_8','—',979,985)
add('intext25','intext','—',999,1000)
add('intext26','intext','—',1005,1007)
add('intext27','intext','—',1050,1050)
add('intext28','intext','—',1053,1056)
add('intext29','intext','—',1072,1073)
add('intext30','intext','—',1079,1080)
add('intext31','intext','—',1092,1094,('5.24',))
add('intext32','intext','—',1112,1113)
add('pp9','pp','9',1115,1117)
add('pp10','pp','10',1118,1118)
add('act9','act_9','—',1120,1139,('table5.1',))
add('intext33','intext','—',1145,1148)
add('intext34','intext','—',1149,1150)
for n,a,b in [(1,1192,1199),(2,1200,1213),(3,1214,1247),(4,1252,1258),(5,1259,1262),(6,1263,1272),(7,1273,1288),(8,1289,1292),(9,1293,1294),(10,1295,1297),(11,1301,1309),(12,1310,1311),(13,1312,1359),(14,1360,1367),(15,1372,1389)]:
    refs={3:('table5.2',),5:(),7:('table5.3',),8:(),11:('5.25',),13:('table5.4',),15:('5.26','table5.5')}.get(n,())
    add(f'ex{n}','ex',str(n),a,b,refs,n in (4,5,8,12,13,14,15))
for n,a,b in [(1,1390,1393),(2,1394,1396),(3,1397,1398),(4,1399,1401),(5,1402,1404),(6,1405,1407),(7,1408,1415)]: add(f'beyond{n}','beyond','—',a,b)
add('quest1','quest','—',1429,1429)

# Answers derived before any solutions.json was read, including every calculation,
# graph task and diagram/table-identification exercise.
ANSWERS = {
 'think1':'Muddy water is a suspension with large particles that settle; milk is a colloid whose small dispersed particles do not settle over time.',
 'think2':'The supplied chapter asks this comparison but does not teach a complete general distinction between evaporation and boiling. It explains removal of solvent by evaporation and vaporisation at boiling points during distillation. Mark unsupported surface/bulk or temperature comparisons uncertain unless evidence is found on supplied pages.',
 'think3':'Dust and other colloidal/suspended particles in air scatter sunlight and reveal the beam: Tyndall effect.',
 'example1':'10/(10+90) × 100 = 10% m/m.',
 'example2':'5/100 × 100 = 5% m/v.',
 'example3':'1/100 × 100 = 1% v/v.',
 'pp1':'(4/100) × 300 = 12 g zinc oxide.',
 'pp2':'Concentrate = 2 × 15 = 30 mL; 30/150 × 100 = 20% v/v.',
 'pp3':'Use 5 mL glacial acetic acid and enough water to make total solution volume 100 mL (5% v/v); do not assert adding 100 mL water.',
 'act2_predict':'B dissolves more than A at every temperature shown on Figure 5.6.',
 'act2_i':'Less than (A rises from about 38 at 20 °C to about 56 at 60 °C).',
 'act2_ii':'Less than (B rises from about 200 at 20 °C to 287 at 60 °C).',
 'act2_iii':'B; A. Curve B rises more steeply.',
 'act2_cooling':'Solubility falls on cooling and excess solute separates as crystals.',
 'intext8':'287 − 241 = 46 g B separates as solid/crystals per 100 g water when cooled 60→40 °C.',
 'pp4':'B deposits more. For equal solution masses compare deposited fraction (s80−s60)/(100+s80). Approximate graph values: A=(66−56)/166≈0.060; B=(360−287)/460≈0.159. A steeper curve alone is insufficient without acknowledging equal solution mass, but result is B.',
 'pp5':'Slower evaporation allows larger well-shaped crystals; faster evaporation gives smaller crystals.',
 'scientist1':'Divide identical hot saturated solution into two equal portions, cool one rapidly in ice-cold water and the other slowly at room temperature, keep other conditions equal, filter/dry and compare crystal size and shape; source predicts smaller less well-formed crystals under rapid cooling.',
 'act4':'Evaporate water from seawater until saturation, then further evaporation produces salt crystals; seawater→saturated solution→salt crystals.',
 'pp6':'(i) True: evaporation leaves salt; distillation recovers water and leaves salt. (ii) False: boiling points must differ, simple distillation works for sufficient difference. (iii) False: solvent below sample spot. (iv) False: evaporation vaporises solvent; crystallization forms pure ordered solid from saturated solution.',
 'pp7':'Liquids are immiscible and do not mix; different densities make separate layers, denser liquid beneath.',
 'pp8':'Yes. Sublimation is solid→vapour without liquid; evaporation is liquid→vapour.',
 'pp9':'Clouds are colloids: tiny water droplets/ice particles dispersed in air scatter light and remain dispersed.',
 'pp10':'Suspended smoke and dust scatter light, producing haze.',
 'act1_1':'Prepare A with one spatula salt and 50 mL water; salt dissolves to make a homogeneous solution.',
 'act1_2':'Prepare B with one spatula chalk powder and 50 mL water; chalk does not dissolve and makes a suspension.',
 'act1_3':'Prepare C with a few drops milk and 50 mL water; diluted milk is colloidal.',
 'act1_4':'Salt particles in A invisible; chalk particles in B visible; milk particles in C invisible to naked eye.',
 'act1_5':'Beam path invisible in A; B and C scatter light and show the beam; adult supervision and never look directly into laser.',
 'act1_6':'B chalk settles; A solution and C colloid do not settle over this time.',
 'act1_7':'Chalk in B leaves residue; dissolved salt A and colloidal milk C pass ordinary filter paper.',
 'act1_8':'Different types: A solution, B suspension, C colloid.',
 'act9':'Solution: homogeneous, <1 nm, invisible solute, not separated by ordinary filtration, no settling, no Tyndall. Suspension: heterogeneous, >1000 nm, visible particles, filterable, settles, Tyndall. Colloid: heterogeneous though uniform-looking, 1–1000 nm, particles not visible naked eye, not ordinary-filterable, no settling, Tyndall.',
 'ex1':'Option (iv). Muddy water, milk and blood heterogeneous; brass homogeneous. Smoke cannot be homogeneous; vinegar homogeneous; milk colloid heterogeneous.',
 'ex2':'Option (iii): a and c (air+dust and starch+water) scatter light. Copper sulfate+water and acetone+water are true solutions and do not show Tyndall effect.',
 'ex3':'Solution: <1 nm, evenly distributed, does not settle, transparent, cannot ordinary-filter; salt solution/brass. Suspension: large >1000 nm, settles, scatters, filterable, heterogeneous; sand in water/mud. Colloid: 1–1000 nm, evenly distributed, does not settle, scatters, heterogeneous, cannot ordinary-filter; milk/smoke/butter.',
 'ex4':'Total 75+420+5=500 g. Sugar=15% m/m, flour=84% m/m, sodium hydrogencarbonate=1% m/m. Copper=0.70×120=84 g; zinc=36 g.',
 'ex5':'Oil density 910 g/1000 mL=0.91 g/mL. Oil and water form separate layers, oil upper. Separating funnel drains lower water first and collects oil separately; draw labelled funnel, oil, water, stopcock and receiver.',
 'ex6':'Option (iii): A true, R false. Solution particles are <1 nm rather than >100 nm and do not scatter visible light sufficiently.',
 'ex7':'Mud/water: sedimentation and decantation/filtration, or coagulation/centrifugation for fine particles. Plasma/blood: centrifugation. Naphthalene/sand: sublimation. Chalk/salt: dissolve salt in water, filter chalk, evaporate/crystallize salt. Salt/water: evaporation/crystallization for salt or distillation for recovered water. Oil/water: separating funnel. Flower pigments: chromatography with suitable solvent.',
 'ex8':'Simple distillation: boiling point difference=90−60=30 °C (above chapter minimum 25 °C); A distils first. Label heated distillation flask, thermometer, condenser inlet/outlet, receiving flask.',
 'ex9':'Evaporation: remove solvent to recover dissolved solid when solvent unnecessary. Crystallization: pure solid crystals/purify soluble solid. Distillation: heat then condense vapour to recover solvent or separate miscible liquids with sufficiently different boiling points.',
 'ex10':'If blood were a true suspension its particles would settle and cease remaining evenly dispersed for transport. Dispersed phase blood cells; dispersion medium plasma.',
 'ex11':'Figure sequence 1→3→2: sublimation removes naphthalene; dissolve salt in water then filtration removes sand; evaporation recovers salt.',
 'ex12':'Acetone boils at 56 °C and water at 100 °C: difference44 °C permits simple distillation, acetone vaporises and condenses first.',
 'ex13':'(i)62×50/100=31 g KNO3. (ii)KCl crystals form as cooling lowers solubility, from54 g/100 g water at80 °C toward35–37.4 g/100 g at25 °C (25 °C exact value absent; interpolation≈36.2 if explicitly approximate). (iii)10→80 °C changes: KNO3 +146, NaCl+1, KCl+19, NH4Cl+42 g/100 g water; order KNO3>NH4Cl>KCl>NaCl. NH4Cl unchanged30→40 and NaCl60→80; do not claim strictly increases at every step.',
 'ex14':'A=20/(20+80)×100=20% m/m; B=20/(20+100)×100≈16.67%; C=30/(30+80)×100≈27.27%. C most concentrated.',
 'ex15':'S=simple distillation; A=distillation flask, B=water condenser, C=conical receiving flask. Table5.5: water/acetone44 °C yes; water/salt yes recover water; acetone/alcohol22 °C no for shown simple apparatus; sand/salt no; alcohol/chloroform17 °C no; alcohol/benzene2 °C no. Thus(a),(b).',
}

def main():
    raw = ROOT/'input/ch05/raw.txt'
    content=raw.read_bytes().decode('utf-8-sig')
    lines=content.splitlines(keepends=True)
    offsets=[0]
    for line in lines: offsets.append(offsets[-1]+len(line))
    page_starts={1:1}
    for i,line in enumerate(lines[:-1],1):
        if line.strip() in ('Exploring Mixtures and their Separation','Exploration|Grade 9') and lines[i].strip().isdigit():
            printed=int(lines[i].strip())
            if 73<=printed<=93: page_starts[printed-71]=i
    entries=[]
    for key,section,number,a,b,refs,numerical in ITEMS:
        pages=[p for p,start in page_starts.items() if start<=a]
        page=max(pages)
        text=''.join(lines[a-1:b]).strip()
        entry={'source_id':key,'section_id':section,'number':number,'raw_line_start':a,'raw_line_end':b,'raw_char_start':offsets[a-1],'raw_char_end':offsets[b],'source_page':page,'printed_page':page+71,'source_text':text,'references':list(refs),'numerical_graph':numerical}
        if section=='think': entry['expected_qid']=f'ch05_think_{key.removeprefix("think")}'
        elif section in ('pp','ex'): entry['expected_qid']=f'ch05_{section}_{number}'
        elif section=='examples': entry['expected_qid']='ch05_examples_'+number.replace('.','_')
        elif section.startswith('act_') and number.isdigit() and not key.startswith('act3_try'): entry['expected_qid']=f'ch05_{section}_{number}'
        entries.append(entry)
    manifest={'chapter':5,'authored_by':'independent checker source review','raw_sha256':hashlib.sha256(raw.read_bytes()).hexdigest(),'raw_span_unit':'Unicode code-point offsets in utf-8-sig decoded source, end exclusive; lines one based inclusive','entries':entries,'excluded_nonprompts':['Section headings and explanatory prose are not new questions.','Meet a Scientist biography contains no task.','At a Glance statements are summary points, not questions.'],'source_image_inspections':['p06.png: graph axes and B/A curves','p08.png: salt-manufacturing flow and crystal prompt','p21.png: Fig5.25 sequences and Table5.4','p22.png: Fig5.26 labels, Table5.5 and Journey Beyond topology']}
    illustrations={}
    for line_number,line in enumerate(lines,1):
        match=re.match(r'\s*(Fig\.?|Table)\s*(5\.\d+)',line)
        if match:
            ref=('table' if match.group(1)=='Table' else '')+match.group(2)
            page=max(p for p,start in page_starts.items() if start<=line_number)
            illustrations.setdefault(ref,{'reference':ref,'source_page':page,'raw_line':line_number,'raw_char_start':offsets[line_number-1],'raw_char_end':offsets[line_number]})
    manifest['source_illustrations']=list(illustrations.values())
    target=ROOT/'checker/ch05_coverage_manifest.json'
    target.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    answers={'chapter':5,'derived_before_output_read':True,'source_sha256':manifest['raw_sha256'],'independent_answers':ANSWERS,'numerical_graph_source_ids':[e['source_id'] for e in entries if e['numerical_graph']],'review_status':'awaiting_output_comparison'}
    (ROOT/'checker/ch05_independent_answers.json').write_text(json.dumps(answers,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'Independent source inventory: {len(entries)} prompts; {len(ANSWERS)} pre-derived answers; {sum(e["numerical_graph"] for e in entries)} numerical/graph tasks.')

if __name__=='__main__': main()
