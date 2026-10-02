"""Independent source-only Chapter 6 inventory and pre-output derivations.

This script deliberately has no output/ or generator/ reads. The line ranges,
question interpretations and calculations were authored from raw.txt and pages.
"""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
raw_bytes = (ROOT/'input/ch06/raw.txt').read_bytes()
raw = raw_bytes.decode('utf-8-sig')
lines = raw.splitlines(keepends=True)
offsets = [0]
for line in lines: offsets.append(offsets[-1] + len(line))
entries = []
answers = {}

def add(sid, section, number, first, last, page, answer, refs=(), numeric=False, prompt=None, qid=None):
    text = raw[offsets[first-1]:offsets[last]].strip()
    entry = {'source_id':sid,'section_id':section,'number':number,
             'raw_line_start':first,'raw_line_end':last,
             'raw_char_start':offsets[first-1],'raw_char_end':offsets[last],
             'source_page':page,'printed_page':93+page,'source_text':text,
             'references':list(refs),'numerical_graph':numeric}
    if prompt: entry['prompt_text'] = prompt
    if qid: entry['expected_qid'] = qid
    entries.append(entry)
    answers[sid] = answer

add('intro','intext','—',7,9,1,'A net force causes a change in velocity; motion at a constant velocity needs no continuing net force. The force has magnitude and direction.')
add('think1','think','—',29,37,1,'Water exerts an equal opposite forward force on the paddle/canoe when pushed backwards. A harder push increases the forward force and acceleration, making the canoe speed up.',qid='ch06_think_1')
add('think2','think','—',39,48,1,'With equal paddle force the empty canoe has smaller mass, hence larger acceleration F/m and gains speed faster under comparable conditions.',qid='ch06_think_2')
add('force_direction','intext','—',59,61,2,'A force must specify direction as well as magnitude and unit; its effect changes if its magnitude or direction changes.')
add('measure_force','intext','—',77,80,2,'Use a spring balance. Its reading measures the magnitude of force applied at its free end; weight is the gravitational force exerted by Earth.',refs=['6.2'])
add('multiple_forces','intext','—',95,99,2,'The effect depends on net force. Equal opposite forces on the floating ball balance: gravity downward and buoyancy upward.',refs=['6.3'])
add('tug_war','intext','—',100,101,2,'Personal play experience is not supplied; conceptually equal opposite pulls leave the rope stationary and unequal pulls move it toward the stronger pull.',refs=['6.4'])
add('example1','example','1',144,146,3,'(a) Both forces point right:10+6=16 N right. (b)10 N right−6 N left=4 N right. (c)10 N left−6 N right=4 N left.',refs=['6.6'],numeric=True)
add('box_start','intext','—',189,194,4,'An applied force does not necessarily move the box: friction balances a small push. The box moves once the push exceeds the opposing friction.',refs=['6.10'])
add('pp1','pp','1',230,233,4,'Upward applied force from the weightlifter and downward gravitational force act on the barbell. They balance when it is held steady.',refs=['6.8'],qid='ch06_pp_1')
add('pp2','pp','2',234,239,4,'The forces are unbalanced when the arms start tilting. Source-insufficient winner identification: the static Fig6.9 marks R/S but does not show which force points out of the page; preserve uncertainty about which player is stronger.',refs=['6.9'],qid='ch06_pp_2')
add('continuing_force','intext','—',222,256,4,'In real surfaces a continued applied force can counter friction and maintain velocity. Without friction no continuing force is needed; a net force is needed to change velocity.',refs=['6.10'],prompt='Does it mean that you need to continuously apply a force to keep it moving?')
add('recall_friction','intext','—',257,259,5,'The source recalls an earlier activity demonstrating that friction depends on the nature of surfaces in contact; the learner’s personal participation is not known.')

activity = {
1:[(261,265,5,'Collect four ₹10 coins, a strong rubber band, adhesive tape and level horizontal surfaces of different materials; a level surface avoids slope effects.'),
   (266,267,5,'Secure the four stacked coins with adhesive tape so the same stack can be compared on all surfaces.'),
   (268,271,5,'Mark the held ends A/B and backward stretch point C so the starting geometry and stretch can be reproduced.'),
   (283,290,5,'Release from C; after losing rubber-band contact friction slows the coins to rest. Measure distance from C and repeat twice; no measured distance is supplied.'),
   (291,295,5,'Repeat with identical A/B/C distances on laminate. The source predicts farther travel and slower slowing when friction is less; actual distances require measurement.'),
   (296,299,5,'Repeat on polished marble/tile. Lower friction makes slowing more gradual and travel farther. Friction depends on the surfaces in contact.')],
2:[(349,349,6,'Collect a spring balance and wooden block.'),
   (350,352,6,'Zero the horizontally held spring balance and attach the same wooden block; use a surface from Activity6.1.'),
   (355,362,6,'At the start of motion the reading approximates limiting friction. With constant velocity net force is zero, so the spring force equals opposing sliding friction.'),
   (363,363,6,'Repeat the same pulling measurement on the remaining three surfaces.'),
   (364,367,6,'Smaller spring-balance reading corresponds to smaller friction and larger travel; larger reading corresponds to larger friction and shorter travel. Numerical readings are not supplied.')],
3:[(543,548,9,'Collect the four bearing wheels, two pencils, cardboard box, cup, pipe/pulley, thread, coins and weighing scale for a teacher-led cart experiment.'),
   (549,555,9,'Build the cart with pencil axles and wheels and attach the pulling thread to its front.'),
   (556,561,9,'Mark the cart start line, run the thread over the pipe and attach the cup; gravity on the cup pulls the cart.'),
   (562,563,9,'Measure the combined cup/object mass on the weighing scale; no mass reading is supplied.'),
   (564,566,9,'Record the released cart in slow motion until it reaches the pipe so travel time can be measured.'),
   (585,587,10,'Read release and arrival times in the slow-motion video and subtract to obtain T₁; no video or timings are supplied.'),
   (588,589,10,'Double the hanging cup/object mass and repeat to obtain T₂. With fixed cart mass, larger force gives larger acceleration; actual T₂ requires observation.')],
4:[(636,637,10,'Repeat Activity6.3 with constant cup/object mass but double cart mass.'),
   (638,639,10,'Measure the cart plus added objects; the actual measured mass is not supplied.'),
   (640,640,10,'Record and time the doubled-mass cart using steps5/6 of Activity6.3; actual time is not supplied.')],
5:[(905,905,14,'Choose a wheeled chair and a large heavy table for the activity.'),
   (906,910,14,'With feet clear of the floor push the table forward. The table pushes the seated person/chair backward.'),
   (911,913,14,'Pull the table toward you. The table exerts opposite force on you so the chair moves toward the table.')],
6:[(987,987,15,'Take two identical spring balances.'),
   (988,990,15,'Connect their hooks horizontally and fix/hold the other end of one balance.'),
   (991,993,15,'For stationary connected balances the two scale readings are equal because they transmit equal opposite forces.'),
   (994,996,15,'Repeat with varied applied force; the source states that both readings remain equal each time. The actual individual readings are not supplied.')],
7:[(1054,1055,16,'Collect a balloon, straw, tape, long thread and two wall hooks.'),
   (1056,1056,16,'Inflate the balloon and tie its neck temporarily.'),
   (1057,1059,16,'Tape the straw to the balloon with one end towards the balloon neck.'),
   (1060,1061,16,'Thread the straw and tie the thread taut between the wall hooks.'),
   (1062,1063,16,'Untie the neck; balloon/straw move opposite the direction of escaping air because the expelled air exerts an equal opposite force.')]
}
activity_refs={(1,3):['6.12'],(1,4):['6.12'],(2,2):['6.14'],(2,3):['6.14'],(3,2):['6.17'],(3,3):['6.17'],(5,2):['6.23'],(5,3):['6.23'],(6,2):['6.26'],(7,3):['6.29'],(7,4):['6.29'],(7,5):['6.29']}
for act, steps in activity.items():
    for n,(first,last,page,answer) in enumerate(steps,1):
        add(f'act{act}_{n}',f'act_{act}',str(n),first,last,page,answer,refs=activity_refs.get((act,n),()),qid=f'ch06_act_{act}_{n}')

add('whatif','whatif','—',305,312,5,'With friction absent, moving objects retain constant velocity unless another net force acts. Walking/pushing the ground would fail because the feet would slip instead of obtaining forward friction.')
add('friction_check','intext','—',343,347,6,'Compare spring-balance readings while pulling the same block on different surfaces; the reading approximates friction and is lower on surfaces where the coin stack travels farther.',refs=['6.14'])
add('scientist1','scientist','—',380,385,7,'On the imagined frictionless horizontal floor the released object continues with constant velocity after leaving the rubber band, and does not come to rest unless another net force acts.')
add('galileo','intext','—',393,404,7,'A force is not required to maintain constant velocity when all impediments are removed; Galileo’s thought experiment gives indefinite motion on a horizontal plane.')
add('example2','example','2',438,441,8,'The applied forward force balances backward friction, giving zero net force; the moving box continues at constant velocity.')
add('example3','example','3',447,448,8,'Zero net force means acceleration zero. At rest position is constant and velocity0, so both graphs are horizontal (v=0). With nonzero constant velocity position–time is a straight inclined line and velocity–time is horizontal at the constant velocity.',refs=['6.15','6.16'],numeric=True)
add('pp3','pp','3',480,480,8,'Constant velocity means zero acceleration and therefore zero net force.',qid='ch06_pp_3')
add('pp4','pp','4',481,487,8,'(i) and(ii) are possible. A nonzero constant acceleration in(iii) is incompatible with zero net force; the acceleration must be zero.',qid='ch06_pp_4')
add('pp5','pp','5',488,490,8,'For a moving box, an added forward push equal to backward friction makes horizontal net force zero; upward normal and downward weight also balance.',qid='ch06_pp_5')
add('first_second','intext','—',492,495,8,'A nonzero net force changes velocity and produces acceleration; the second law quantifies it as a=F/m.')
add('force_acceleration','intext','—',520,523,9,'Acceleration is in the net-force direction and its magnitude is proportional to net force for fixed mass: a=F/m.')
add('scientist2','scientist','—',524,534,9,'Apply different hanging cup weights to the same cart on the same surface; use video times for the same travel distance from rest to compare accelerations a=2s/T².')
add('act3_analysis','act_3','—',590,626,10,'From s=½a₁T₁²=½a₂T₂², a₁/a₂=T₂²/T₁². At fixed cart mass greater applied force produces greater acceleration. Numerical times are absent.',numeric=True,prompt='Using the values of the time measured, let us do some analysis. For both cases, the cart starts with zero velocity u = 0 and travels the same distance s. If a1 and a2 are the accelerations in the two cases respectively, using kinematic equation, we obtain')
add('scientist3','scientist','—',627,631,10,'Keep the hanging cup mass/force constant while varying cart mass, then compare accelerations from videos. Greater mass gives smaller acceleration for the same net force.')
add('act4_analysis','act_4','—',641,645,10,'For the same travel distance a_old/a_new=T_new²/T_old². Under the source ideal constant-force approximation doubling cart mass halves acceleration, so a_new/a_old=½. Actual timing ratio may differ because friction/measurement errors; no timings are supplied.',numeric=True)
add('one_newton','intext','—',714,720,11,'A100g mass has m=0.100kg; its weight is0.100×9.8=0.98N≈1N. Holding it still requires approximately1N upward.',numeric=True)
add('coconut','intext','—',750,755,12,'Personal experience is unknown; the source explains that a coconut stopping from high speed in a very short time has large acceleration magnitude, so the ground exerts a large force that cracks its shell.',refs=['6.20'])
add('example4','example','4',756,758,12,'Total barbell mass=10+10+10=30kg. Weight=30×9.8=294N down; the steady upward applied force is294N.',refs=['6.8'],numeric=True)
add('example5','example','5',764,767,12,'(i)50N is balanced by50N friction:net force0 and displacement0m. (ii)net force55−50=5N; a=5/25=0.2m/s²; s=½×0.2×2²=0.4m forward.',numeric=True)
add('example6','example','6',838,845,13,'Fig6.21 slopes:(10−0)/5=+2m/s² from0–5s,0 from5–10s,(0−10)/5=−2m/s² from10–15s. Multiplying1500kg gives3000N east,0N net force,3000N west.',refs=['6.21'],numeric=True)
add('pp6','pp','6',873,874,13,'The constant velocity implies acceleration0, hence net force0N despite100g mass.',numeric=True,qid='ch06_pp_6')
add('pp7','pp','7',875,877,13,'The larger-mass child requires a larger force for identical acceleration because F=ma.',qid='ch06_pp_7')
add('pp8','pp','8',878,879,13,'Bubble wrap/hay lengthens the stopping time for a collision. For the same velocity change that reduces acceleration magnitude and impact force.',qid='ch06_pp_8')
add('interacting_objects','intext','—',898,903,14,'Forces arise through interactions:when the foot pushes the ball, the ball exerts an equal opposite force on the foot. The forces act on different objects.',refs=['6.22'])
add('act5_conclusion','act_5','—',914,917,14,'When a person pushes/pulls the table, the table applies an opposite force to the person, so the freely rolling chair moves in the opposite direction to the force applied to the table.',refs=['6.23'])
add('bicycle','intext','—',918,923,14,'Push the ground backwards with the feet; the ground applies an opposite forward force to the feet, moving the person and bicycle forward.',refs=['6.24'])
add('walking','intext','—',924,929,14,'During walking the feet push backward against the ground; forward friction from the ground pushes the person forward.',refs=['6.25'])
add('equal_forces_measure','intext','—',983,985,15,'Connect two identical spring balances and pull their free ends in opposite directions; their equal readings show equal force magnitudes.',refs=['6.26'])
add('act6_conclusion','act_6','—',998,1001,15,'Equal scale readings indicate that the opposite forces the balances apply to one another are equal in magnitude.',refs=['6.26'])
add('canoe','intext','—',1018,1026,15,'The canoeist pushes water backward; the water pushes the paddle/canoe forward equally. Forces are on different objects and do not cancel each other; harder paddling increases forward force.',refs=['6.28'])
add('rocket_braking','intext','—',1078,1082,16,'If the exhaust is fired in the direction of rocket motion, the gas exerts an opposite force on the rocket and slows it down.',refs=['6.30'])
add('pp9','pp','9',1109,1110,17,'The pipe exerts force on water to issue it forward; water exerts an equal opposite recoil force on the pipe/fireperson, making it hard to hold.',qid='ch06_pp_9')
add('pp10','pp','10',1111,1113,17,'Expel gas using engines/thrusters. Gas in one direction produces equal opposite force on the spacecraft, changing its velocity even where gravity is negligible.',qid='ch06_pp_10')
add('third_contact','intext','—',1115,1118,17,'Newton’s third law applies to contact and noncontact forces in these mechanical examples:magnetic,electrostatic and gravitational interactions each have equal opposite force pairs.',refs=['6.31','6.32','6.33'])
add('example7','example','7',1124,1127,17,'Equal force magnitudes cause different acceleration magnitudes:a=F/m. Earth’s enormous mass makes its acceleration too small to notice compared with the fruit.',refs=['6.33'])
add('example8','example','8',1144,1146,17,'Bullet acceleration=2/0.1=20m/s². Gun recoil acceleration=2/5=0.4m/s² in the opposite direction.',numeric=True)
add('system_laws','intext','—',1197,1200,18,'Newton’s laws can be applied to connected objects considered as one system, using external net force and total mass.')
add('system_acceleration','intext','—',1201,1207,18,'The taut-string boxes share a=F/(m₁+m₂). Internal tension cancels for the combined system; weight and normal balance vertically.',refs=['6.34','6.35'],numeric=True)

exercises=[
(1289,1291,19,'Friction has magnitude F opposite to the applied horizontal force, because constant velocity means net force0.'),
(1292,1302,19,'(i)remain the same;(ii)increase;(iii)decrease while the ball is moving in its original direction.'),
(1303,1318,19,'(i)P experiences net force5−4=1N; Q has zero net force because its velocity is constant.'),
(1323,1328,20,'Forward force=95×200=19000N; backward force=5×200=1000N; net force=18000N forward.'),
(1329,1338,20,'(iv)Acceleration acts in the force direction and is proportional to net force for fixed mass.'),
(1339,1361,20,'(iii)ObjectC alone has curved position–time graph/changing slope and therefore changing velocity. A,D have constant straight-line slopes; B is at rest.'),
(1362,1364,20,'Yes,the boat moves backward:the sailor pushes it backward and it pushes the sailor forward with equal opposite force.'),
(1367,1368,20,'The soft mat/sand increases stopping time, reducing acceleration magnitude and impact force on the athlete.'),
(1372,1378,21,'(iv)The collision forces exerted by loaded and empty carts on each other are equal in magnitude and opposite in direction.'),
(1379,1381,21,'SourceFig6.40:(m,a)=(1kg,10m/s²),(2,5),(4,2.5),(5,2). Each product ma=10N. Plot force on vertical axis and mass on horizontal axis:horizontal line F=10N.'),
(1404,1406,21,'SourceFig6.41 passes(0s,10m/s),(4s,20m/s),(8s,30m/s). a=(30−10)/8=2.5m/s²; F=10×2.5=25N along motion.'),
(1407,1410,21,'50g=0.05kg;50cm=0.5m. a=(v²−u²)/(2s)=(0−100²)/(2×0.5)=−10000m/s². F=0.05×(−10000)=−500N;stopping magnitude500N opposite motion.'),
(1411,1414,21,'Initial speed0 for a penalty ball;108km/h=30m/s. a=F/m=800/0.4=2000m/s²; t=(30−0)/2000=0.015s.'),
(1415,1419,21,'Opposing net force=7+3=10N; a=−10/2=−5m/s². 0²=10²+2(−5)s gives s=10m.'),
(1420,1425,21,'m₁=F/a₁,m₂=F/a₂. Combined acceleration=F/(F/a₁+F/a₂)=a₁a₂/(a₁+a₂).'),
(1426,1431,21,'The needle is free to move and has much smaller mass;equal magnetic force gives it greater acceleration.The larger/held bar magnet has very small or balanced motion. Third-law equality does not imply equal acceleration.')
]
ex_refs={3:['6.36'],6:['6.37'],7:['6.38'],8:['6.39'],10:['6.40'],11:['6.41'],16:['6.42']}
numeric_ex={1,3,4,6,10,11,12,13,14,15}
for n,(first,last,page,answer) in enumerate(exercises,1):
    prompt=None
    if n==3:
        prompt=' '.join((lines[1302:1306]+lines[1313:1318])).strip()
    if n==6: prompt=' '.join(lines[1338:1344]).strip()
    add(f'ex{n}','ex',str(n),first,last,page,answer,ex_refs.get(n,()),n in numeric_ex,prompt,qid=f'ch06_ex_{n}')

add('beyond1','beyond','—',1443,1450,22,'Source-insufficient research task:the supplied chapter states friction depends on surfaces but does not establish all three requested pressing-force/static-versus-sliding/rolling comparisons. Do not invent external facts or a complete infographic.')
add('beyond2','beyond','—',1451,1458,22,'Under matched conditions equal-mass cars receive equal opposite magnetic forces and move oppositely with equal initial acceleration. Actual time/distance measurements and a distance-versus-mass plot are not supplied; flag the requested data-dependent graph for review. Preserve the book’s Fig6.32 reference even though it depicts charged balloons.',refs=['6.32'],numeric=True)
add('beyond3','beyond','—',1459,1469,22,'Extra rope turns increase grip/friction and reduce the force needed to hold the bucket. The supplied text says the reduction is not linear; no measured force values are supplied.',refs=['6.43'])
add('beyond4','beyond','—',1470,1474,22,'Source-insufficient external research:Principia excerpts/commentaries are not supplied and cannot be read under the source-only policy.')

figures={1:1,2:2,3:2,4:3,5:3,6:3,7:3,8:4,9:4,10:4,11:4,12:5,13:6,14:6,15:8,16:8,17:9,18:11,19:12,20:12,21:13,22:14,23:14,24:14,25:14,26:15,27:15,28:15,29:16,30:16,31:17,32:17,33:17,34:18,35:18,36:19,37:20,38:20,39:20,40:21,41:21,42:21,43:22}
manifest={'chapter':6,'authored_by':'fresh independent Chapter6 checker source review','raw_sha256':hashlib.sha256(raw_bytes).hexdigest(),'raw_span_unit':'Unicode code-point offsets in utf-8-sig decoded source, end exclusive; lines one based inclusive','entries':entries,'source_illustrations':[{'reference':f'6.{n}','source_page':p} for n,p in figures.items()]}
derivation={'chapter':6,'reviewer':'fresh independent Chapter6 checker','created_at':datetime.now(timezone.utc).isoformat(),'source_policy':'supplied raw text and page images only','source_sha256':manifest['raw_sha256'],'derived_before_output_read':True,'output_not_read':True,'independent_answers':answers,'critical_graph_readings':{'6.6':{'a':'10N right+6N right','b':'10N right/6N left','c':'6N right/10N left'},'6.15':'rest:horizontal position and zero velocity','6.16':'uniform motion:straight position and horizontal nonzero velocity','6.21':[[0,0],[5,10],[10,10],[15,0]],'6.37':{'A':'positive constant slope','B':'horizontal','C':'increasing curve slope','D':'negative constant slope'},'6.40':[[1,10],[2,5],[4,2.5],[5,2]],'6.41':[[0,10],[4,20],[8,30]]},'source_visuals_inspected':['p03.png','p04.png','p08.png','p13.png','p20.png','p21.png','p22.png']}
for path,doc in [(ROOT/'checker/ch06_coverage_manifest.json',manifest),(ROOT/'checker/ch06_independent_answers.json',derivation)]:
    path.write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'source_units':len(entries),'independent_answers_frozen':len(answers),'numerical_graph_units':sum(e['numerical_graph'] for e in entries),'source_figures':len(figures),'output_read':False}))
