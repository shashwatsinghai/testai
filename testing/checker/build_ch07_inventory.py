"""Independent Chapter 7 source inventory; reads only assigned raw text/page bytes.

Scientific derivations were authored after direct inspection of all 24 supplied
page images. This script neither imports nor reads generation code or outputs.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import os
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
raw_bytes = (ROOT / 'input/ch07/raw.txt').read_bytes()
raw = raw_bytes.decode('utf-8-sig')
lines = raw.splitlines(keepends=True)
starts = [0]
for line in lines:
    starts.append(starts[-1] + len(line))
entries = []
answers = []

def add(sid, section, number, page, first, last, answer, refs=(), numerical=False,
        prompt=None, insufficient=None, expected=None):
    start, end = starts[first-1], starts[last]
    entry = dict(source_id=sid, section_id=section, number=str(number),
                 source_page=page, raw_line_start=first, raw_line_end=last,
                 raw_char_start=start, raw_char_end=end,
                 source_text=raw[start:end].strip(), references=list(refs),
                 numerical_graph=bool(numerical))
    if prompt:
        entry['prompt_text'] = prompt
    if expected:
        entry['expected_qid'] = expected
    entries.append(entry)
    answers.append(dict(source_id=sid, answer=answer,
                        source_evidence=f'input/ch07/raw.txt lines {first}-{last}; input/ch07/pages/p{page:02d}.png',
                        numerical_graph=bool(numerical),
                        source_insufficient=bool(insufficient),
                        source_insufficiency_evidence=insufficient or ''))

add('intro', 'intext', '—', 1, 5, 9,
    'Work and energy methods track the energy transferred and the change in energy. For appropriate systems they avoid resolving every intermediate force and motion.')
think = [
    (27,32,'Without a labelled height, no numerical speed follows. Starting from rest and neglecting friction, m g h = ½m v², so speed = √(2gh), where h is the vertical drop.', 'The opening illustration has no numerical height or friction/initial-speed data.'),
    (34,40,'For the same vertical drop, equal initial speeds, and negligible friction, the ideal bottom speeds have equal magnitude, independent of mass. Directions need not be equal; friction can change real speeds.', None),
    (42,48,'The greatest vertical drop produces the greatest ideal bottom speed. Slides with equal vertical drop give equal ideal speed, regardless of shape or length. The schematic has no height labels, so it cannot support a numerical ranking.', 'The opening illustration is schematic and gives no measured slide heights or losses.')]
for i,(first,last,answer,insufficient) in enumerate(think,1):
    add(f'think{i}','think','—',1,first,last,answer,['opening slide illustration'],True,insufficient=insufficient,expected=f'ch07_think_{i}')

add('zero_work','intext','—',3,175,181,
    'Work by a force is zero if the force is zero, displacement is zero, or its component along displacement is zero. A stationary rigid wall has zero displacement.',
    prompt='When is work done equal to zero?')
add('energy_capacity','intext','—',5,311,312,
    'Positive work transfers energy to the object and can increase its capacity to do work. Negative work transfers energy away.')
add('ball_pot_energy','intext','—',5,313,320,
    'The thrower supplies kinetic energy by doing work on the ball. Raising the flowerpot does work against gravity and stores gravitational potential energy.',
    prompt='But how did the ball or the pot get their energy?')
add('kinetic_expression','intext','—',6,416,434,
    'For mass m and speed v, kinetic energy K = ½mv². Using F = ma and v² − u² = 2as, W = Fs = ma(v² − u²)/(2a) = ½m(v² − u²). For u = 0, K = W = ½mv².',
    refs=['7.11'],numerical=True,
    prompt='How much is the energy possessed by an object by virtue of its motion? Let us find a mathematical expression for the kinetic energy.')
add('slingshot','intext','—',8,692,700,
    'This is a personal-experience prompt. In a slingshot the work done stretching the band stores elastic potential energy, which transfers to the projectile on release.',
    refs=['7.13'],prompt='Have you ever played with a slingshot (gulel)?')
add('pendulum_recall','intext','—',12,1004,1006,
    'A simple pendulum consists of a bob suspended by a thread from a fixed support. Displacing and releasing the bob produces oscillations; personal prior experience is not specified.')
add('heavy_box','intext','—',16,1368,1370,
    'Use an inclined plane or another suitable simple machine. A smooth longer ramp lowers the force required while increasing the distance over which it acts.',refs=['7.26'])
add('ramp_force','intext','—',16,1374,1376,
    'Yes, for a smooth ramp at steady speed, F = mgh/L is less than mg because L exceeds h. The same useful work mgh is done.',refs=['7.26'],numerical=True)
add('lever_force','intext','—',18,1536,1548,
    'The smaller effort acts through a greater distance, transferring the same ideal work: F₁d₁ = F₂d₂. A longer effort arm also balances a larger load with a smaller effort.',refs=['7.32'],numerical=True,
    prompt='By applying a small force at one end of the lever, a larger force can be applied on the object on the other end of the lever. How is this possible?')
add('identify_simple','intext','—',20,1684,1686,
    'Identify parts by how they work: scissors contain levers, a crane contains pulleys, and a ramp is an inclined plane. Actual observed machines and designs vary.')
add('what_if','whatif','—',20,1703,1714,
    'A device doing useful work indefinitely without an energy supply would deliver unlimited energy from a finite store and violate energy conservation. Friction and other losses make continued useful operation require energy input.')

examples = [
 (4,264,266,'Positive work while lifting: upward force and upward displacement. Negative work while lowering slowly: upward supporting force and downward displacement.',False,()),
 (4,272,274,'Convert 15 cm to 0.15 m. The stopping force opposes displacement, so W = −200 × 0.15 = −30 J.',True,('7.7',)),
 (5,345,347,'At the striker-white collision, the striker does positive work on the white coin and increases its energy; the white coin does negative work on the striker and reduces its energy. At the white-black collision the white coin does positive work on the black coin; the black coin does negative work on the white coin.',False,('7.9',)),
 (7,561,562,'K ∝ v² at fixed mass, so doubling speed gives four times the original kinetic energy.',True,()),
 (7,584,587,'154.8 km h⁻¹ ÷ 3.6 = 43 m s⁻¹. K = ½ × 0.2 × 43² = 184.9 J.',True,()),
 (8,615,620,'Wire work W = −367500 × 100 = −36750000 J. Since final K = 0, ½ × 15000 × v² = 36750000, so v² = 4900 and speed = 70 m s⁻¹ = 252 km h⁻¹, toward the carrier.',True,('7.12',)),
 (11,838,841,'200 g = 0.2 kg. U = mgh = 0.2 × 10 × 10 = 20 J relative to ground.',True,()),
 (13,1054,1055,'From rest and neglecting friction, mgh = ½mv², so bottom speed = √(2gh). Mass and slide shape cancel.',True,()),
 (13,1082,1089,'72 km h⁻¹ = 20 m s⁻¹; initial K = 2000000 J. For ramp distance d, h = d/2, gravitational energy gained = 50000d J and energy transferred to sand = 50000d J. Thus 2000000 = 100000d and d = 20 m.',True,('7.21',)),
 (14,1221,1222,'Average lifting power = mgh/t = 75 × g × 2/5 = 30g W. With the source worked answer convention g = 10 m s⁻², this is 300 W, and work is 1500 J. The prompt itself omits a numerical g.',True,()),
 (14,1228,1230,'72 km h⁻¹ = 20 m s⁻¹. Work = ΔK = ½ × 1000 × 20² = 200000 J. Average power = 200000/10 = 20000 W = 20 kW, neglecting losses.',True,()),
 (17,1468,1470,'The ramp length is √(30² + 40²) = 50 cm. Ideal MA = L/h = 50/30 = 5/3 ≈ 1.67, dimensionless.',True,('7.29',)),
 (19,1645,1648,'Balance requires m₁L₁ = m₂L₂. The 15 kg child must sit at the 2 m seat and the 30 kg child at the opposite 1 m seat: 15 kg at A with 30 kg at D, or 15 kg at E with 30 kg at B.',True,('7.34',))]
for i,(page,first,last,answer,numerical,refs) in enumerate(examples,1):
    add(f'example{i}','examples',f'7.{i}',page,first,last,answer,refs,numerical,expected=None)

pps = [
 (4,283,285,'No mechanical work on the held barbell: its displacement is zero, hence W = 0, despite muscular energy expenditure.',False,('6.8',)),
 (4,286,287,'Negative. Friction is opposite the coins’ displacement and reduces their kinetic energy.',False,('6.13c',)),
 (6,390,391,'Chemical energy supplied by muscles appears as kinetic energy while accelerating and as thermal energy and sound through friction, air resistance and body processes. At steady speed on a flat road kinetic energy stays constant while the supplied energy compensates losses.',False,()),
 (8,687,688,'½m vA² = ½(4m) vB² gives vA² = 4vB²; speed ratio vA:vB = 2:1.',True,()),
 (8,689,689,'No, if its mass and speed remain constant: K = ½mv² has no position dependence.',False,()),
 (11,844,846,'At fixed horizontal height, U = mgh stays unchanged. Gradually raising it vertically increases height and thus U by mgΔh.',False,()),
 (14,1186,1189,'Just before impact, take ground U = 0. From v² = 2gh, K = ½m(2gh) = mgh, so mechanical energy K + U = mgh.',True,('7.19',)),
 (14,1190,1198,'A is a crest: higher U and lower K than the following trough B. At B, U is lower and K higher. Climbing to C converts K to U; C is a lower crest than A. Friction and air resistance transfer mechanical energy to thermal energy, so later crests C, D and E must be lower if the ball is to continue moving.',False,('7.22',)),
 (17,1481,1482,'A longer winding route gives the same height gain over a longer distance. Smaller force is needed on a gentle slope, while ideal useful work remains mgh.',False,('4.26',)),
 (17,1483,1485,'An inclined route increases the path for the same rise, reducing the component of weight that must be overcome along the climb. The ideal gravitational work remains mgh; the body’s grip and posture also affect comfort.',False,('7.30',)),
 (20,1690,1691,'The spoon acts as a lever about the can rim: a relatively long effort arm and short load arm amplify force at the lid, so less effort is needed.',False,('7.35',)),
 (20,1692,1694,'Bringing the object nearer the fulcrum shortens the load arm. For the same effort torque the cutting force increases, since effort × effort arm = load × load arm.',False,()),
 (20,1695,1699,'Friction and other resistive forces do negative work and transfer mechanical energy to heat and sound. Useful work also removes stored energy. Without replacement input, real machines exhaust the available mechanical energy and stop; total energy remains conserved.',False,())]
for i,(page,first,last,answer,numerical,refs) in enumerate(pps,1):
    add(f'pp{i}','pp',i,page,first,last,answer,refs,numerical,expected=f'ch07_pp_{i}')

activities = [
 (1,1,10,795,796,'Gather a heavy ball and a large container of loose sand. No measured mass or dimensions are supplied.',False,None,()),
 (1,2,10,797,799,'Dropping from about 1 m generally creates a depression. Gravitational potential energy changes to kinetic energy, which does work displacing the sand. Actual depth must be measured; no depth is supplied.',False,None,('7.17',)),
 (1,3,10,800,804,'Repeat the drop at 2 m in separated positions and compare measured depths. Drops from greater height normally make deeper depressions. The 1 m drop is expected shallowest; both stated 2 m drops should be similar if conditions match. Do not invent a third height or numerical depths.',False,'Only 1 m and 2 m are specified, followed by repeating the 2 m step. No depression measurements are supplied.',('7.17',)),
 (2,1,12,1008,1009,'Suspend a bob by a light thread from a fixed support so it swings freely as a simple pendulum.',False,None,()),
 (2,2,12,1010,1014,'Place a white sheet behind the bob and mark a horizontal line above its resting position to compare equal heights on either side.',False,None,('7.20',)),
 (2,3,12,1015,1020,'Release at P without a push. In the first swings it should rise almost to the same marked height on the opposite side. Ideal K + U is conserved; real friction and air resistance make the amplitude gradually smaller. Exact observed heights are not supplied.',False,None,('7.20',)),
 (3,1,16,1378,1384,'Prepare the approximately 1.5 m smooth plank, cart and spring balance, and a raised surface about 0.5 m above the floor.',False,None,()),
 (3,2,16,1385,1390,'Lift slowly and steadily and read the balance. This is the cart weight mg, in newtons; no cart mass or measured force is supplied.',True,'The cart mass and actual balance reading are absent.',()),
 (3,3,16,1391,1396,'Pull steadily up the smooth ramp. Expected reading F = mgh/L is smaller than mg; for the stated approximate 1.5 m length and 0.5 m rise, ideal F ≈ mg/3. The numerical force needs the actual mass/reading.',True,'The measured spring-balance readings and cart mass are absent.',('7.27',)),
 (3,4,16,1397,1399,'Make the ramp less steep and repeat. The ideal effort decreases when the same height is reached over a longer ramp; record actual readings. No new length, angle or measured force is given.',True,'The shallower ramp geometry and measured force are absent.',('7.27',)),
 (4,1,18,1517,1518,'Gather a 30 cm ruler, pencil, 2–3 erasers and stapler or similar load.',False,None,()),
 (4,2,18,1519,1521,'Put the pencil under the ruler near one end as the fulcrum and the stapler on the nearby end, giving a short load arm.',False,None,('7.31',)),
 (4,3,18,1522,1523,'Place one eraser at the other end; add another if the stapler does not lift. A long effort arm can let a lighter eraser exert enough torque to lift a heavier stapler. Whether one eraser suffices depends on actual masses and arm lengths.',False,'Actual masses and distances are absent, so the yes/no observation for one eraser is not uniquely determined.',('7.31',)),
 (5,1,18,1552,1554,'Gather a ruler 50 cm or longer, string, two paper cups, adhesive or thread and identical coins.',False,None,()),
 (5,2,18,1555,1558,'Tie the string at the ruler midpoint and hang it freely from a stand or hook. The string support is the fulcrum and the ruler is the beam.',False,None,('7.33',)),
 (5,3,18,1559,1562,'Attach cups to both ends and adjust suspension points until the empty beam is horizontal. This establishes a balanced reference before adding coins.',False,None,('7.33',)),
 (5,4,19,1592,1593,'One identical coin in each pan balances at equal effective arms once the empty apparatus is balanced: n₁L₁ = n₂L₂.',True,None,()),
 (5,5,19,1594,1596,'With one effort coin and two load coins, ideal coin-only balance gives L₂ = L₁/2. Measure the actual distance; a numerical cm result is unavailable without L₁ and apparatus corrections.',True,'No measured L₁ or L₂ is printed. Cup mass and suspension adjustments can affect real measurements.',()),
 (5,6,19,1597,1598,'Repeat for 4 and 8 load coins. In the simplified ideal balance model with one effort coin, L₂ = L₁/4 and L₁/8 respectively. Actual cm distances must be observed.',True,'The measured effort arm and distances for 4 and 8 coins are absent.',()),
 (5,7,19,1599,1600,'Complete rows for load counts 1, 2, 4, 8, with effort count 1. Record measured L₁ and L₂ in cm. The ideal relation is L₂ = L₁/n₂; Table 7.1 prints blank distance cells, so do not label illustrative values as observed results.',True,'Table 7.1 supplies coin counts but blank distance cells; actual measurements are required.',('Table 7.1',))]
for act,step,page,first,last,answer,numerical,insufficient,refs in activities:
    add(f'act{act}_step{step}',f'act{act}',step,page,first,last,answer,refs,numerical,insufficient=insufficient)

exercises = [
 (21,1718,1725,'(i) False: displacement is needed. (ii) True for the upward lifting force. (iii) True. (iv) False: a motionless stretched band has elastic potential energy, not kinetic energy. (v) True.',False,(),None),
 (22,1764,1772,'(i) force; displacement. (ii) 1. (iii) ½mv². (iv) mgh. (v) rate.',False,(),None),
 (22,1773,1778,'Correct statements: (iii) and (iv). At the highest point speed and kinetic energy are zero, but gravity mg and downward acceleration g remain nonzero; potential energy is greatest along that flight.',False,(),None),
 (22,1779,1784,'(i) fuel chemical energy → mechanical/kinetic and gravitational potential energy, with heat losses; at steady uphill speed kinetic energy stays constant. (ii) elastic potential → mechanical. (iii) light → chemical. (iv) gravitational potential → kinetic. (v) chemical → heat and light. (vi) chemical → heat, light, sound and kinetic. (vii) sound → electrical. (viii) electrical → light and heat. (ix) light/solar → electrical.',False,(),None),
 (22,1785,1795,'Both routes give ΔU = 50 × 10 × 72.5 = 36250 J. Gravitational potential-energy gain depends on mass, gravity and vertical height change, not the path.',True,(),None),
 (22,1796,1799,'If comparing ground-to-10th with ground-to-20th at twice the time, height and work double and average power stays equal: W₂/W₁ = 2 and P₂/P₁ = 1. If “then raises” literally means the second stage is 10th-to-20th, the height increment is the same as stage one, work is equal and double time gives half power. The starting floor of the second comparison is ambiguous.',True,(),'The second lift is described as “then raises ... to the 20th floor” without explicitly saying whether it starts from ground or the 10th floor.'),
 (22,1800,1804,'Ideal raising work is mgh, determined by flag mass/weight, gravity and height gain. Raising speed does not change ideal work for equal endpoints. Doubling the raising speed halves time and doubles average power. Real friction and acceleration can add work.',True,(),None),
 (22,1805,1811,'Total masses are 160 kg and 200 kg. At equal speed from rest and equal conversion assumptions fuel energy ∝ ½Mv², so first-day:second-day fuel = 160:200 = 4:5.',True,(),None),
 (23,1815,1819,'For balance Wchild Lchild = Wadult Ladult. Since Wadult = 2Wchild, Lchild = 2Ladult on opposite sides. An answer diagram must show the fulcrum between them, adult at d and child at 2d.',True,(),None),
 (23,1820,1824,'(i) Gravity does negative work during ascent and positive work during descent. (ii) Initial K = ½ × 2 × 20² = 400 J; at maximum height K = 0 and U = 2 × 10 × 19.4 = 388 J. Work by air resistance = Δ(K + U) = 388 − 400 = −12 J.',True,(),None),
 (23,1825,1831,'Read Fig. 7.37 vertices (0 m,0 N),(1 m,50 N),(3 m,50 N),(4 m,0 N). Work = ½×1×50 + 2×50 + ½×1×50 = 150 J. Initial speed = √(2×180/10) = 6 m s⁻¹. Final K = 330 J; final speed = √66 ≈ 8.124 m s⁻¹. Force is nonnegative everywhere, so there is no negative acceleration, even on the descending force segment.',True,('7.37',),None),
 (23,1832,1838,'For equal initial speed, h = u²/(2g). With lunar gravity g/6, lunar height is 6 × 8 = 48 m, neglecting resistance and treating gravity constant.',True,(),None),
 (23,1839,1848,'Fig. 7.38 is speed versus time: A=(0 s,35 m s⁻¹), B=(1 s,35 m s⁻¹), C=(3 s,0). (i) A to B has constant speed 35 m s⁻¹. (ii) KA = ½×1000×35² = 612500 J. (iii) Braking work B to C = −612500 J. (iv) Energy becomes mainly thermal energy in brakes, tyres and surroundings, with some sound.',True,('7.38',),None),
 (23,1849,1852,'Read Fig. 7.39: UO = 30 J, UP = 20 J, UQ = 30 J and UR = 40 J. Total mechanical energy is 30 J. KP = 10 J, so speed at P = √(2×10/0.5) = √40 ≈ 6.325 m s⁻¹; at Q speed = 0. R cannot be reached from the stated initial condition because it would require K = −10 J. No real velocity exists there without added energy. The sign of velocity is not determined by the energy graph alone; the calculated positive values are speeds.',True,('7.39',),None),
 (23,1853,1861,'(i) From rest, v = √(2gh) = √200 ≈ 14.142 m s⁻¹ downward. (ii) Available falling energy = mgh = 1.5×10×10 = 150 J. Under the specified assumption all this energy makes the depression, d = 150/3000 = 0.05 m = 5 cm. If gravity during penetration is retained, (3000 − 15)d = 150 yields 0.05025 m; 5 cm is the stated approximation.',True,(),None)]
for i,(page,first,last,answer,numerical,refs,insufficient) in enumerate(exercises,1):
    add(f'ex{i}','ex',i,page,first,last,answer,refs,numerical,insufficient=insufficient,expected=f'ch07_ex_{i}')

add('journey1','journey','—',24,1898,1908,
    'Assemble the pen-barrel/refill, cap, band and safety-pin arrangement as printed. Vary stretch and measure distance under comparable conditions. More stretch normally stores more elastic potential energy and yields greater launch speed/distance; the source supplies no measurements or exact proportional law.',
    refs=['7.40'],numerical=True,insufficient='No experimental stretch, launch angle or distance data are supplied.')
add('journey2','journey','—',24,1909,1917,
    'Construct a lever, pulley or inclined-plane model, lift a small load, measure load and effort in the same force unit, and compute MA = load/effort. Report the actual measured values; numerical MA is unavailable from the chapter alone.',
    numerical=True,insufficient='The model design, dimensions, load and measured effort are not supplied.')
add('journey3','journey','—',24,1918,1923,
    'Explore the named energy, pendulum and spring simulations by changing mass, height and friction one at a time. At equal height U ∝ mass; at equal speed K ∝ mass. Greater height increases gravitational energy. Friction transfers mechanical energy into thermal energy while total energy is conserved. Particular simulation observations depend on settings.',
    insufficient='No chosen simulation settings or observed results are supplied.')

illustration_pages = {
 1:1,2:2,3:2,4:3,5:3,6:3,7:4,8:5,9:5,10:6,11:6,12:8,13:8,
 14:9,15:9,16:9,17:10,18:10,19:11,20:12,21:13,22:14,23:15,24:15,
 25:15,26:16,27:16,28:17,29:17,30:17,31:18,32:18,33:18,34:19,35:20,
 36:21,37:23,38:23,39:23,40:24}
source_illustrations = [dict(reference=f'7.{number}',source_page=page) for number,page in illustration_pages.items()]
source_illustrations += [dict(reference='table7.1',source_page=19),dict(reference='table7.2',source_page=20)]
page_hashes = {str(path.relative_to(ROOT)).replace('\\','/'):hashlib.sha256(path.read_bytes()).hexdigest()
               for path in sorted((ROOT/'input/ch07/pages').glob('*.png'))}
timestamp = datetime.now(timezone.utc).isoformat()
manifest = dict(chapter=7, reviewer='fresh independent checker session /root/science_checker_ch07',
                source_policy='supplied raw text and page images only',
                raw_sha256=hashlib.sha256(raw_bytes).hexdigest(), source_page_hashes=page_hashes,
                source_pages_visually_inspected=list(range(1,25)), frozen_at=timestamp,
                entries=entries, source_illustrations=source_illustrations,
                source_non_task_boxes=[
                    dict(label='Meet a Scientist: James Prescott Joule',page=5,raw_lines=[367,386],reason='Historical explanatory text; no task.'),
                    dict(label='Meet a Scientist: James Watt',page=15,raw_lines=[1345,1354],reason='Historical explanatory text; no task.'),
                    dict(label='The Quest Continues',page=24,raw_lines=[1928,1933],reason='Explanatory dark-energy paragraph; no question or action.')])
derivations = dict(chapter=7, reviewer=manifest['reviewer'], source_policy=manifest['source_policy'],
                   source_sha256=manifest['raw_sha256'], derived_before_output_read=True,
                   frozen_at=timestamp, answers=answers,
                   graph_readings={
                       '7.37':{'page':23,'axes':['Displacement (m)','Force (N)'],'vertices':[[0,0],[1,50],[3,50],[4,0]]},
                       '7.38':{'page':23,'axes':['Time (s)','Speed (m s⁻¹)'],'A':[0,35],'B':[1,35],'C':[3,0]},
                       '7.39':{'page':23,'axes':['Displacement (m)','Potential Energy (J)'],'O_J':30,'P_J':20,'Q_J':30,'R_J':40},
                       '7.34':{'page':19,'fulcrum':'C','left_seats':['A','B'],'right_seats':['D','E'],'AC_EC_m':2,'BC_DC_m':1},
                       '7.29':{'page':17,'AB_cm':30,'BC_cm':40,'AC_cm':50},
                       'Table 7.1':{'page':19,'headers':['n₁','L₁ (cm)','n₂','L₂ (cm)'],'printed_coin_pairs':[[1,1],[1,2]],'distance_cells':'blank'}},
                   caveats=['Activity 7.1 repeats the 2 m drop; a 3 m third height is not printed.',
                            'Exercise 6 second starting floor is ambiguous; both readings retained.',
                            'Exercise 14 R is energetically unreachable, which is a solvable finding rather than missing source data.',
                            'Exercise 15 nominal 5 cm result uses the problem’s given energy approximation.'])

def write(relative,data):
    path=ROOT/relative
    path.parent.mkdir(parents=True,exist_ok=True)
    temp=path.with_suffix(path.suffix+'.tmp')
    temp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    os.replace(temp,path)

if (ROOT/'output/ch07/solutions.json').exists():
    raise RuntimeError('Cannot establish pre-output freeze: chapter 7 solutions already exist.')
write('checker/ch07_coverage_manifest.json',manifest)
write('checker/ch07_independent_answers.json',derivations)
frozen_files = {relative:hashlib.sha256((ROOT/relative).read_bytes()).hexdigest()
                for relative in ['checker/ch07_coverage_manifest.json','checker/ch07_independent_answers.json']}
if (ROOT/'output/ch07/solutions.json').exists():
    raise RuntimeError('Output appeared before freeze proof.')
write('reports/ch07_preoutput_freeze.json',dict(chapter=7, frozen_at=timestamp,
      reviewer=manifest['reviewer'], output_existed_at_freeze=False,
      derived_before_output_read=True, frozen_files=frozen_files,
      raw_sha256=manifest['raw_sha256'], page_sha256=page_hashes,
      independent_source_prompt_count=len(entries), numerical_graph_source_count=sum(e['numerical_graph'] for e in entries),
      section_counts=dict(Counter(e['section_id'] for e in entries))))
print(json.dumps({'chapter':7,'source_prompts':len(entries),'numerical_graph':sum(e['numerical_graph'] for e in entries),
                  'section_counts':dict(Counter(e['section_id'] for e in entries)),
                  'frozen_files':frozen_files,'output_absent_at_freeze':True}))
