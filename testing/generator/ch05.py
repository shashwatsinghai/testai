from common import *
from registry import link
import sqlite3

text=raw(5);ids=json.loads((ROOT/'generator/ch05_image_ids.json').read_text());sections=[]
def section(sid,title):
    s={'section_id':sid,'title':title,'questions':[]};sections.append(s);return s
def add(s,num,start,end,steps,final,pages,suffix=None,flags=None,figures=None,numerical=False):
    a,b=span(text,start,end);q=record(5,s['section_id'],num,a,b,steps,final,pages=pages,suffix=suffix,flags=flags,figures=figures,numerical=numerical)
    s['questions'].append(q);return q
def task(s,num,start,end,answer,pages):return add(s,str(num),start,end,[answer],answer,pages)

s=section('think','Think It Over')
add(s,'—','Why do suspended','\ny\nHow is evaporation', ['Muddy water is a suspension; its larger, heavier particles settle. Milk is a colloid whose dispersed particles do not settle.'],'Suspended mud settles, whereas colloidal particles in milk remain dispersed.',[1],suffix='1')
add(s,'—','How is evaporation','\ny\nWhy do you see', [],'',[1],suffix='2',flags=['uncertain'])
add(s,'—','Why do you see bright','\n\nExploring Mixtures', ['Particles in the air scatter sunlight and make its path visible.'],'The rays are visible because of the Tyndall effect.',[1],suffix='3')

s=section('intext','In-text questions and prompts')
add(s,'—','Have you ever wondered how sweet','\nMany such', ['Crystallization obtains sugar crystals from a concentrated solution. Separation of blood components supports medical tests.'],'Separation methods are used in sugar production and blood testing.',[1],suffix='1')
add(s,'—','Is the mixture of oil and','\nActivity 5.1', ['Oil and water do not mix and form separate layers. Sand and water, muddy water, smoke and fog are other heterogeneous mixtures.'],'Oil and water is heterogeneous; other examples are sand and water, muddy water, smoke and fog.',[2],suffix='2')
add(s,'—','These are indeed different types of mixtures.','\n5.2 Solutions', ['Salt in water is a homogeneous solution; chalk in water is a suspension; milk in water is a colloid.'],'The mixtures differ in particle size, settling and light scattering.',[3],suffix='3')
add(s,'—','In what proportion are a solute','\n5.2.1', ['The proportions can vary; concentration expresses the amount of solute in a given amount of solvent or solution.'],'Yes; express proportions quantitatively as concentration.',[3],suffix='4')
add(s,'—','If they do not do so, what is likely to happen?','\nToo little', ['Too little pesticide may not protect crops; too much may damage crops, soil and the environment.'],'An incorrect pesticide concentration can be ineffective or harmful.',[3],suffix='5')
add(s,'—','Can you think of other such examples?','\nThe right', ['A 0.9% m/v saline solution contains 0.9 g sodium chloride per 100 mL of solution.'],'Hospital saline requires a specified concentration.',[3,5],suffix='6')
add(s,'—','Collect some commercial packaged products','\nGrade 8', ['Record the concentration and whether it is expressed as % m/m, % m/v or % v/v.'],'Use the product label to record its stated concentration.',[3,4],suffix='7',flags=['uncertain'],figures=['5.4'])
add(s,'—','Why do we mention the\ntemperature?',' This is because', ['The solubility of solids in liquids generally increases with temperature; gas solubility generally decreases.'],'Solubility depends on temperature.',[5],suffix='8')
add(s,'—','What do you think will happen if you make a saturated solution',' Let us find out!', ['On cooling, solubility generally decreases and excess dissolved solid separates as crystals.'],'Crystals of the excess solute form.',[6],suffix='9')
add(s,'—','When we allow a solvent to evaporate','\nWhile experimenting', ['Vaporise the solvent and cool its vapour in a condenser.'],'Use distillation to recover the solvent.',[9],suffix='10')
add(s,'—','How can we separate the two miscible liquids?','\n5.3.2', ['Use distillation when their boiling points differ sufficiently. Cool and collect the lower-boiling liquid vapour; ordinary evaporation does not collect both liquids.'],'Separate acetone and water by distillation.',[9,10],suffix='11')
add(s,'—','Have you ever observed what happens when a drop of water','\nActivity 5.5', ['Water carries the ink pigments through the paper; different colours may spread at different rates.'],'The ink spreads and may separate into different colours.',[11],suffix='12')
add(s,'—','Will\nwater work as a solvent in every case?',' In some cases', ['Some pigments require alcohol or a mixture of solvents.'],'No; choose a suitable solvent for the pigments.',[11],suffix='13')
add(s,'—','Have you noticed what\nhappens when water falls into a container that has oil?',' The oil', ['Oil and water are immiscible.'],'They form separate layers.',[12],suffix='14')
add(s,'—','How can you separate the components of a mixture of two immiscible','\nLet us try', ['Allow the liquids to form layers in a separating funnel; drain and collect each layer separately.'],'Use a separating funnel.',[12],suffix='15')
add(s,'—','Can you think of any heterogeneous mixtures with a gas','\nGas particles', ['Smoke contains solid particles in air; fog contains tiny water droplets in air.'],'Smoke, fog and dust in air.',[12],suffix='16')
add(s,'—','Can you think of any other\nmixtures where sublimation','\nIs it possible', ['Naphthalene sublimes on heating, whereas sand does not.'],'A mixture of naphthalene and sand can be separated by sublimation.',[13],suffix='17')
add(s,'—','Is it possible to dissolve one metal in another?','\nMetals do not', ['Melted metals can mix at high temperatures; the mixture solidifies as an alloy.'],'Yes, molten metals can mix to form alloys.',[13],suffix='18')
add(s,'—','If you take a saturated',' As per Fig.', ['At 60 °C, 287 g of B is dissolved in 100 g water; at 40 °C, only 241 g remains dissolved.','Mass deposited = 287 − 241 = 46 g.'],'46 g of compound B separates as solid.',[6],suffix='19',figures=['5.6'],numerical=True)
add(s,'—','How can we separate mud from water?','\nIf you leave', ['Let heavier particles settle, then filter. For finer particles, use centrifugation or add alum, let clumps settle and decant/filter.'],'Sedimentation and filtration; coagulation or centrifugation for finer particles.',[14],suffix='20')
add(s,'—','If the muddy\nwater is still not clear','\nIn such cases', ['Fine particles can be removed by centrifugation or by coagulation followed by sedimentation and filtration.'],'Use centrifugation and/or coagulation.',[14],suffix='21')
add(s,'—','Do you feel as if you\nare being pulled outwards?',' A similar force', ['The spinning game gives an apparent outward pull; this idea is used in centrifugation.'],'An outward pull is felt while spinning.',[14],suffix='22')
add(s,'—','What is this called in your\nlocal language?','\nFig. 5.18', [],'', [14],suffix='23',flags=['uncertain'])
add(s,'—','Can you think of any other coagulation\nprocesses','\nThe formation', ['Lemon juice or vinegar coagulates milk proteins to form paneer.'],'Making paneer from milk is an example of coagulation.',[15],suffix='24')
add(s,'—','If the components of blood','\nBlood is neither', ['The chapter classifies blood as a colloid: it is neither a solution nor a true suspension.'],'Blood is a colloid.',[15,16],suffix='25')
add(s,'—','Do you know your blood group? Find out!','\n(a)', [],'', [16],suffix='26',flags=['uncertain'])
add(s,'—','How are they different from solutions','\nSolutions,', ['Solutions: particles < 1 nm; no Tyndall effect. Colloids: particles 1–1000 nm; scatter light but do not settle. Suspensions: particles > 1000 nm; visible and settle.'],'Colloids include milk, tomato sauce and ice cream.',[16],suffix='27')
add(s,'—','What happened to the thin beam of laser','\nYou might', ['A: beam path not visible. B and C: beam path visible because particles scatter light.'],'Only the suspension and colloid reveal the beam path.',[16],suffix='28')
add(s,'—','Have you ever observed light scattering by particles',' The scattering', ['Sunlight through gaps in leaves or a small hole and sports-stadium floodlights are visible because air particles scatter light.'],'These are examples of the Tyndall effect.',[16,17],suffix='29')
add(s,'—','We use various properties, such as size','\nDo you know', ['Several dissolved ingredients cannot all be separated by one simple method; different properties and suitable techniques are needed.'],'A single simple separation method will not recover all ingredients separately.',[18],suffix='30')
add(s,'—','Do you know that separation happens in nature',' For example', ['Kidneys remove wastes from blood; sewage treatment uses sedimentation, coagulation and filtration.'],'Separation also occurs in the body and in environmental treatment.',[18],suffix='31')
add(s,'—','Find out more about such simple','\nBridging Science', [],'', [15],suffix='32',flags=['uncertain'],figures=['5.20'])
add(s,'—','the dust and smoke particles in the air. You might have also','\nScattering of light', ['A sunbeam passing through dust or smoke in a dark room becomes visible.'],'Sunlight scattered by dust in a dark room.',[17],suffix='33',figures=['5.24'])
add(s,'—','You can make an emulsion','\nThreads of Curiosity', ['Mix and shake cooking oil with water containing a few drops of soap solution.'],'An emulsion forms on thorough mixing and shaking.',[17],suffix='34')

s=section('act_1','Activity 5.1: Let us experiment — Group activity')
answers=['Prepare beaker A with common salt dissolved in 50 mL water.','Prepare beaker B with chalk powder stirred in 50 mL water.','Prepare beaker C with a few drops of milk mixed in 50 mL water.','A: particles not visible; B: particles visible; C: individual colloidal particles not visible.','A: light path not visible; B and C: light path visible due to scattering.','Chalk particles in B settle; salt in A and milk particles in C do not settle.','B leaves chalk residue; A and C leave no residue on ordinary filter paper.','A is a solution; B is a suspension; C is a colloid.']
starts=['1.\t Group A:','2.\t Group B:','3.\t Group C:','4.\t Are','5.\t Direct','6.\t Predict','7.\t Set up','8.\t Based']
ends=starts[1:6]+['\nFig. 5.1:',starts[7],'\nThese are indeed']
for n,(a,b,ans) in enumerate(zip(starts,ends,answers),1):task(s,n,a,b,ans,[2] if n<7 else [3])

s=section('examples','Worked examples')
for n,start,final,steps,page in [
('5.1','Example 5.1:', '10% m/m',['Mass of solution = 10 + 90 = 100 g.','% m/m = (10/100) × 100 = 10%.'],4),
('5.2','Example 5.2:', '5% m/v',['% m/v = (5 g/100 mL) × 100 = 5% m/v.'],4),
('5.3','Example 5.3:', '1% v/v',['% v/v = (1 mL/100 mL) × 100 = 1%.'],5)]:
    add(s,n,start,'\nAnswer:',steps,final,[page],numerical=True)

s=section('pp','Pause and Ponder')
pp=[
('1.\t A common','2.\t Your mother',['Mass of zinc oxide = (4/100) × 300 g = 12 g.'],'12 g of zinc oxide.',[5],True),
('2.\t Your mother','3.\t Vinegar',['Concentrate volume = 2 × 15 = 30 mL.','% v/v = (30/150) × 100 = 20%.'],'20% v/v.',[5],True),
('3.\t Vinegar','\nPause and Ponder',['For 100 mL vinegar, take 5 mL glacial acetic acid and add water to make a total solution volume of 100 mL.'],'5 mL acetic acid per 100 mL of final solution.',[5],True),
('4.\t Refer','5.\t Will',['The solubility curve of B falls much more from 80 °C to 60 °C. Its precipitated fraction is greater even for equal initial solution masses.'],'Compound B deposits more solid.',[8],True),
('5.\t Will','\nPause and Ponder',['Faster evaporation gives smaller crystals; slower evaporation gives particles more time to form larger crystals.'],'Slower evaporation gives larger crystals.',[8],False),
('6.\t State','\nPause and Ponder',['(i) True: salt remains after evaporation or distillation.','(ii) False: ordinary distillation needs a sufficiently different boiling point.','(iii) False: the solvent level must be below the sample spot.','(iv) False: evaporation removes solvent; crystallization forms pure crystals.'],'(i) True; (ii), (iii), (iv) False.',[11],False),
('7.\t Why','8.\t Is','Immiscible liquids do not mix and separate according to their densities.','They remain as separate layers because they are immiscible.',[13],False),
('8.\t Is','\n\nExploring','Sublimation is solid → vapour directly; evaporation is liquid → vapour.','Yes; sublimation starts from a solid, evaporation from a liquid.',[13],False),
('9.\t Clouds','10.\t Why','Tiny water droplets or ice crystals are dispersed in air.','Clouds are colloidal mixtures.',[17],False),
('10.\t Why','\nPause and Ponder','Smoke and dust particles scatter light.','The Tyndall effect makes the air appear hazy.',[17],False)]
for n,(a,b,steps,final,pages,num) in enumerate(pp,1):add(s,str(n),a,b,[steps] if isinstance(steps,str) else steps,final,pages,numerical=num)

s=section('act_2','Activity 5.2: Let us represent solubility graphically')
add(s,'—','Based on the information from the above graph','\nObserve Fig.', ['Curve B lies above curve A at the temperatures shown.'],'Compound B dissolves more in the same amount of water.',[6],suffix='prompt1',figures=['5.6'],numerical=True)
add(s,'—','Observe Fig. 5.6 and fill','\nWhat do you think',['Both solubility curves rise with temperature; B rises more steeply.'],'(i) Less than; (ii) less than; (iii) B, A.',[6],suffix='prompt2',figures=['5.6'],numerical=True)

s=section('act_3','Activity 5.3: Let us prepare')
starts=['1.\t Collect a sample','2.\t Take 1 g','3.\t Gradually,','4.\t Filter the hot','5.\t Allow','6.\t Filter the crystals']
answers=['Use copper sulfate; common salt is the stated alternative.','Dissolve copper sulfate in 25 mL water while heating in a water bath; the teacher adds the dilute acid.','Add copper sulfate until the hot solution is saturated.','Filter hot to remove insoluble impurities.','Cool slowly and undisturbed to obtain larger, shiny, well-shaped blue copper sulfate crystals.','Filter, rinse with cold water and dry the crystals on a watch glass.']
for n,(a,ans) in enumerate(zip(starts,answers),1):task(s,n,a,starts[n] if n<6 else '\nNote',ans,[7])
s=section('act_3_extra','You may also try')
task(s,1,'1.\t Place 1','2.\t Leave','Place 1–2 mL saturated copper sulfate solution on a small glass plate or lamination sheet.',[8])
add(s,'2','2.\t Leave','\nCrystallization is',['Evaporation of water can leave copper sulfate crystals; a small drop allows crystallization to be observed.'],'Expected: crystals remain after water evaporates.',[8])
s=section('scientist','Think as a Scientist')
add(s,'—','If a hot, saturated solution of copper sulfate','\nHint:', ['Divide the same hot saturated solution into two equal parts. Cool one in ice-cold water and the other slowly at room temperature.','Keep concentration, volume and containers alike; compare crystal size and shape.'],'Rapid cooling should give smaller, less well-formed crystals; slow cooling should give larger, well-shaped crystals.',[8],suffix='prompt1')
s=section('act_4','Activity 5.4: Let us describe a process')
add(s,'—','Observe Fig. 5.9,','\nFig. 5.9:', ['Evaporate water from seawater until the solution becomes saturated; continue slow evaporation to obtain salt crystals.'],'Seawater → saturated solution → salt crystals.',[8],suffix='prompt1',figures=['5.9'])
s=section('ready','Ready to Go Beyond')
add(s,'—','Have you visited a place where large','\nSuch crystals', [],'', [8],suffix='prompt1',flags=['uncertain'],figures=['5.10'])
s=section('act_5','Activity 5.5: Let us investigate')
starts=['1.\t Take a 3 cm','2.\t Mark a spot','3.\t Take enough','4.\t Place the paper','5.\t Observe the paper','6.\t As the water']
answers=['Draw a pencil baseline 2 cm from the bottom of a 3 cm wide chromatographic/filter-paper strip.','Put a small black-ink spot at the centre of the pencil line.','Use a thin layer of water as the solvent.','Dip the lower paper edge in water while keeping the ink spot above the water level.','Water rises and carries ink pigments through the paper.','Different colour spots show that black ink contains different components with different movement rates.']
for n,(a,ans) in enumerate(zip(starts,answers),1):task(s,n,a,starts[n] if n<6 else '\nThis method',ans,[11])
s=section('act_6','Activity 5.6: Let us separate')
starts=['1.\t Pour','2.\t Let it stand','3.\t You will see','4.\t Open the stopcock','5.\t Close','6.\t Collect the next','7.\t Collect the layer']
answers=['Put 5 mL mustard oil and 20 mL water in a 50 mL separating funnel.','Two separate layers form.','Mustard oil is less dense and forms the upper layer; denser water forms the lower layer.','Drain the lower water layer slowly into a separate container.','Close the stopcock before the oil reaches it.','Remove the mixed boundary portion so the collected liquids stay separate.','Open the stopcock again to collect oil separately.']
for n,(a,ans) in enumerate(zip(starts,answers),1):task(s,n,a,starts[n] if n<7 else '\nYou now',ans,[12])
s=section('whatif','What if …')
add(s,'—','two immiscible liquids\nof the same density','\n\nExploration', [],'', [12],suffix='prompt1',flags=['uncertain'])
s=section('act_7','Activity 5.7: Let us explore')
starts=['1.\t Take a spatula','2.\t Take a clean','3.\t Keep this','4.\t Light','5.\t Heat the china','6.\t Observe the inner','7.\t You may find']
answers=['Place the camphor–sand mixture in a dry china dish on a tripod with wire gauze.','Plug the nozzle of a dry glass funnel with cotton.','Invert the funnel over the china dish.','Place the burner below the wire gauze.','Heat the mixture gently.','White camphor deposits are expected on the cooler inner funnel wall.','Camphor deposits on the funnel; sand remains in the dish.']
for n,(a,ans) in enumerate(zip(starts,answers),1):task(s,n,a,starts[n] if n<7 else '\nCamphor, on heating',ans,[13])
s=section('act_8','Activity 5.8: Let us make a model')
add(s,'—','Make your own centrifuge','\nB. Coagulation', ['Use the cardboard disc and thick thread shown; spinning separates heavier suspended particles from the liquid.'],'A muddy-water mixture can demonstrate separation of heavier particles.',[15],suffix='prompt1')
s=section('act_9','Activity 5.9')
add(s,'—','Activity 5.9: Complete','\nFig. 5.24:', ['Solution: homogeneous; < 1 nm; particles invisible; not separated by ordinary filtration; no settling; no Tyndall effect.','Suspension: heterogeneous; > 1000 nm; visible particles; separated by filtration; settles; shows Tyndall effect.','Colloid: heterogeneous; 1–1000 nm; particles invisible individually; not separated by ordinary filtration; no settling; shows Tyndall effect.'],'The completed comparison is given in the three rows above.',[17],suffix='prompt1',figures=['table5.1'])

s=section('ex','Revise, Reflect, Refine')
starts=['1.\t Which of','2.\t Choose the correct options','3.\t A mixture','4.\t Solve','5.\t The label','6.\t Assertion','7.\t How would','8.\t Two miscible','9.\t Compare','10.\t Blood','11.\t You are','12.\t Why is','13.\t Answer','14.\t Three students','15.\t Examine']
solutions=[
(['Muddy water, milk and blood are heterogeneous; brass is homogeneous.'],'Option (iv).'),
(['Air with dust and starch in water scatter light. Copper sulfate in water and acetone in water are true solutions and do not scatter light.','(i) includes b; (ii) includes b and d; (iv) includes d, so each is incorrect.'],'Option (iii): a and c.'),
(['Solution: small particles < 1 nm, evenly distributed, transparent, no settling, not separated by filtration; examples: salt solution and brass.','Suspension: large particles > 1000 nm, heterogeneous, settles, scatters light, separated by filtration; examples: sand in water and mud.','Colloid: moderate particles 1–1000 nm, evenly dispersed, heterogeneous, no settling, scatters light, not separated by filtration; examples: milk, smoke and butter.'],'Solution, suspension and colloid are classified as above.'),
(['(i) Total mass = 75 + 420 + 5 = 500 g.','Sugar = (75/500) × 100 = 15% m/m; flour = (420/500) × 100 = 84% m/m; sodium hydrogencarbonate = (5/500) × 100 = 1% m/m.','(ii) Copper = 0.70 × 120 = 84 g; zinc = 120 − 84 = 36 g.'],'(i) Sugar 15%, flour 84%, sodium hydrogencarbonate 1% m/m; (ii) copper 84 g, zinc 36 g.'),
(['Oil density = 910 g/1000 mL = 0.91 g/mL; oil is less dense than water and is immiscible with it.','Allow layers to form in a separating funnel; drain water first, then collect oil separately.'],'Oil forms the upper layer; use a separating funnel.'),
(['A is true. R is false: solution particles are smaller than 1 nm and do not produce the Tyndall effect.'],'Option (iii): A is true, R is false.'),
(['Mud: sedimentation/filtration; fine mud: coagulation followed by settling and filtration, because particles are insoluble.','Blood plasma: centrifugation, because components differ in density.','Naphthalene and sand: sublimation, because naphthalene sublimes but sand does not.','Chalk and salt: dissolve salt in water, filter chalk, then evaporate/crystallize the filtrate.','Salt and water: evaporation for salt or distillation to recover water too.','Oil and water: separating funnel; they are immiscible and have different densities.','Flower pigments: paper chromatography; pigments move at different rates.'],'Use the seven methods listed above.'),
(['Boiling-point difference = 90 − 60 = 30 °C, greater than 25 °C.','Heat and condense A first; B remains in the flask. Use the labelled distillation apparatus.'],'Separate A and B by simple distillation.'),
(['Evaporation: removes solvent to recover a dissolved solid; use for common salt when solvent recovery is unnecessary.','Crystallization: obtains pure, well-formed crystals from a saturated solution; use to purify a solid.','Distillation: vaporises and condenses the lower-boiling liquid; use to recover solvent or separate suitably different-boiling miscible liquids.'],'Choose evaporation for solid recovery, crystallization for pure crystals, and distillation for liquid recovery/separation.'),
(['(i) If blood behaved as a true suspension, its particles would settle and would not remain evenly distributed for transport.','(ii) Blood cells form the dispersed phase; plasma is the dispersion medium.'],'(i) Blood components would settle; (ii) dispersed phase: blood cells, dispersion medium: plasma.'),
(['Sublime naphthalene (1). Add water to dissolve salt and filter out sand (3). Evaporate the filtrate to obtain salt (2).'],'Correct sequence: 1 → 3 → 2.'),
(['Acetone boils at 56 °C and water at 100 °C; their boiling points differ by 44 °C.','Acetone vaporises first and is cooled and collected while water remains in the flask.'],'Distillation separates acetone and water because of their sufficiently different boiling points.'),
(['(i) Potassium nitrate needed = (62/100) × 50 = 31 g.','(ii) Potassium chloride crystals separate on cooling because its solubility decreases.','(iii) From 10 °C to 80 °C, solubility increases: KNO₃ 21 → 167 (146 g); NaCl 36 → 37 (1 g); KCl 35 → 54 (19 g); NH₄Cl 24 → 66 (42 g), all per 100 g water.'],'(i) 31 g; (ii) potassium chloride crystallizes; (iii) rise: KNO₃ > NH₄Cl > KCl > NaCl.'),
(['A: (20/(20 + 80)) × 100 = 20% m/m.','B: (20/(20 + 100)) × 100 ≈ 16.67% m/m.','C: (30/(30 + 80)) × 100 ≈ 27.27% m/m.'],'A: 20%; B: 16.67%; C: 27.27% m/m. C is most concentrated.'),
(['(i) S: simple distillation. (ii) A: distillation flask; B: water condenser; C: conical receiving flask.','(iii) Water–acetone: 100 − 56 = 44 °C; water–salt: recover water by distillation.','Acetone–alcohol (22 °C), alcohol–chloroform (17 °C), alcohol–benzene (2 °C) require fractional distillation under the chapter rule. Sand–salt is not a miscible-liquid mixture.'],'(i) Distillation; (ii) A distillation flask, B condenser, C conical flask; (iii) (a) and (b).')]
for n,(a,(steps,final)) in enumerate(zip(starts,solutions),1):
    end=starts[n] if n<15 else '\ny Demonstrate'
    if n==3:end='\nRevise, Reflect, Refine'
    if n==14:end='\n\nExploring Mixtures'
    if n==10:end='\n\nExploration|Grade 9'
    if n==15:end='\nS ................................'
    figs={3:['table5.2'],7:['table5.3'],11:['5.25'],13:['table5.4'],15:['5.26','table5.5']}.get(n,[])
    pages=[19] if n<4 else [20] if n<11 else [21] if n<15 else [22]
    q=add(s,str(n),a,end,steps,final,pages,figures=figs,numerical=n in (4,5,8,13,14,15))
    if n==14:q['question_text']=q['question_text'].replace('y Student','• Student')
    if n in (5,8):
        figure='5.16' if n==5 else '5.12';q['solution_images']=[ids[figure]];link(ids[figure],5,q['qid'],'solution')

s=section('beyond','The Journey Beyond')
beyond=[
('Demonstrate the Tyndall effect','\ny Make crystals', ['Pass a flashlight beam through a salt solution, a milk–water mixture and a suspension; view from the side.'],'The beam is visible in the colloid and suspension but not in the true solution.',False),
('Make crystals of different compounds','\ny Do red', [],'',True),
('Do red leaves also contain green pigments?','\ny You can try', [],'',True),
('You can try chromatography to find','\ny Design', [],'',True),
('Design an educational game','\ny If you are camping', ['Make mixture cards and separation-method cards. A player matches them and gives the property used, such as solubility or density.'],'Award a point for each correct method and reason.',False),
('If you are camping outdoors','\ny To learn more', [],'',True),
('To learn more about the states of matter','\nTable 5.5:', [],'',True)]
for n,(a,b,steps,final,uncertain) in enumerate(beyond,1):add(s,'—',a,b,steps,final,[22],suffix=str(n),flags=['uncertain'] if uncertain else [])
s=section('quest','The Quest Continues …')
add(s,'—','Can we create artificial blood','\nThe Quest Continues', [],'', [22],suffix='prompt1',flags=['uncertain'])

# Attach every scientific book crop to its related prompt; use many-to-many links.
db=sqlite3.connect(ROOT/'db/image_registry.db')
for s in sections:
    for q in s['questions']:
        linked=[r[0] for r in db.execute("SELECT image_id FROM image_links WHERE question_id=? AND role='question'",(q['qid'],))]
        for f in q['_source']['figures']:
            if ids[f] not in linked:linked.append(ids[f]);link(ids[f],5,q['qid'],'question')
        q['question_images']=linked
db.close()
if __name__=='__main__':
    publish_batches(5,sections,['Mixtures are homogeneous or heterogeneous; solutions, colloids and suspensions differ in particle size and behaviour.','Concentration: % m/m = mass of solute/mass of solution × 100; % m/v = mass of solute/volume of solution × 100; % v/v = volume of solute/volume of solution × 100.','Crystallization obtains pure crystals; distillation recovers liquids using differences in boiling points.','Separating funnels separate immiscible liquids; sublimation separates sublimable solids from non-sublimable solids.','Centrifugation and coagulation separate fine particles; colloids and suspensions show the Tyndall effect.'])
    print(sum(len(s['questions']) for s in sections),'questions saved in batches of five.')
