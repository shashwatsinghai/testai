from common import *
from registry import link,graph
import sqlite3
text=raw(7);ids=json.loads((ROOT/'generator/ch07_image_ids.json').read_text());sections=[]
def section(sid,title):
    s={'section_id':sid,'title':title,'questions':[]};sections.append(s);return s
def offsets(s,num,a,b,steps,final,pages,suffix=None,flags=None,figures=None,numerical=False):
    q=record(7,s['section_id'],num,a,b,steps,final,pages=pages,suffix=suffix,flags=flags,figures=figures,numerical=numerical)
    q['question_text']=re.sub(r'(?:Work, Energy, and Simple Machines\s+\d+|Exploration\|Grade 9\s+\d+)','',q['question_text']).replace('\x07','').strip()
    s['questions'].append(q);return q
def add(s,num,start,end,steps,final,pages,**kwargs):
    def locate(anchor,at):
        pattern=r'[\s\x07]+'.join(re.escape(part) for part in re.split(r'\s+',anchor.strip()))
        m=re.search(pattern,text[at:])
        if not m:raise ValueError(f'Source anchor missing: {anchor!r}')
        return at+m.start(),at+m.end()
    a,after=locate(start,0);b=locate(end,after)[0]
    return offsets(s,num,a,b,steps,final,pages,**kwargs)
def numbered(s,start,end,answers,pages,uncertain=(),numerical=()):
    a,b=span(text,start,end);matches=list(re.finditer(r'(?m)^\s*(\d+)\.[ \t]',text[a:b]))
    for i,m in enumerate(matches):
        n=int(m[1]);begin=a+m.start();finish=a+matches[i+1].start() if i+1<len(matches) else b
        caption=re.search(r'(?m)^Fig\.',text[begin:finish])
        if caption:finish=begin+caption.start()
        steps=answers[n-1];steps=steps if isinstance(steps,list) else [steps]
        offsets(s,str(n),begin,finish,steps,steps[-1],pages.get(n,pages.get('all')),flags=['uncertain'] if n in uncertain else [],numerical=n in numerical)

s=section('think','Think It Over')
add(s,'—','What will be the magnitude','\ny\nWill two',['For release from rest, neglecting friction, mgh = ½mv².','The blue slide’s height is not labelled in the supplied illustration.'],'v = √(2gh); a numerical speed requires the vertical drop h.',[1],suffix='1',flags=['uncertain'],numerical=True)
add(s,'—','Will two children','\ny\nWhich of',['Neglecting friction and releasing both from rest at the same height, mgh = ½mv².','Mass cancels, giving v = √(2gh).'],'Yes; under these conditions both have the same speed at the bottom.',[1],suffix='2',numerical=True)
add(s,'—','Which of the slides','\nThink It Over',['Neglecting friction, the final speed depends on vertical drop, not slide shape.','Equal vertical drops give equal final speeds; a larger drop gives a larger speed. The illustration supplies no height measurements.'],'Compare vertical drops; the source does not establish a unique numerical height ranking.',[1],suffix='3',flags=['uncertain'],numerical=True)

s=section('intext','In-text questions and learning prompts')
items=[
('Is there a simpler','\nIn this chapter',['Use work, energy and power to analyse motion and interactions. Energy is the capacity to do work.'],'Work and energy provide another way to analyse motion.',[1]),
('Consider a wheat bag','\nIf you lift 3',['For a slow lift, the upward force is mg and displacement is h. Work = mgh.','Tripling force or displacement triples work.'],'Work by a constant force equals force × displacement in its direction.',[2]),
('In the graph shown in Fig. 7.4','\n7.1.1',['Work is the area under the force–displacement graph.','Here W = 10 N × 1 m = 10 J.'],'The shaded area represents 10 J of work.',[3]),
('When is work done equal to zero?','\nFrom the definition',['Work is zero when force is zero, displacement is zero, or force is perpendicular to displacement.','Pushing a stationary wall gives no work on the wall; the upward holding force does no work on a box moved horizontally.'],'No displacement in the force’s direction means zero work.',[3]),
('Does this cause the object','\nConsider some everyday',['Positive work increases the object’s energy, giving it capacity to do further work.'],'Yes; positive work transfers energy to the object.',[5]),
('But how did the ball',' The ball gained',['The fielder’s work gives the moving ball energy. Work done raising the pot gives it energy.'],'The ball and pot gain energy through work done on them.',[5]),
('energy can exist in many other forms',' It is possible',['The source lists mechanical, electrical, thermal, light, sound, chemical and nuclear energy.'],'Energy exists in several forms and can change form.',[6]),
('How much is the energy possessed',' It is common',['Work W = Fs. Using F = ma and v² − u² = 2as gives W = ½m(v² − u²).','For u = 0, the gained kinetic energy is ½mv².'],'K = ½mv²; a stationary object has zero kinetic energy.',[6,7]),
('Have you ever played with a slingshot',' In this case',['Stretching the band or bending the bow stores elastic potential energy. On release it transfers energy to the projectile.'],'Stored elastic potential energy changes into kinetic energy.',[8]),
('Similarly, when you apply a force','\nYou need to apply',['Work deforming a spring is stored as potential energy. On release, the spring returns towards its original shape and gives kinetic energy to the contacting object.'],'Deformation stores potential energy in the spring.',[9]),
('Energy can be stored not only','\nFig. 7.15:',['Separating attracting magnets or charges requires work. The system stores energy due to the relative positions; release can convert it into kinetic energy.'],'A system can store potential energy through its arrangement.',[9]),
('Now, consider a ball lying','\nMore generally',['Lifting the ball does work against the Earth’s gravitational attraction. The separated Earth–ball system stores potential energy.'],'The lifted ball has gravitational potential energy relative to the ground.',[9]),
('We can arrive at an expression','\nW\t = force',['For a slow lift, applied force = mg and displacement = h.','Work done = mgh. By the work-energy theorem, this equals the gain in potential energy.'],'U = mgh, with zero potential energy chosen at ground level.',[10]),
('Do you remember experimenting','\nActivity 7.2:',['Use a pendulum and compare the release and return heights. Potential and kinetic energy change into each other during oscillation.'],'A pendulum demonstrates conversion between potential and kinetic energy.',[12]),
('You may have seen a flag','\nMovable pulleys',['A fixed pulley changes the direction of the effort. Effort and load have equal magnitudes in the ideal case.'],'A fixed pulley has mechanical advantage 1.',[15]),
('Movable pulleys or a system','\nReady to Go Beyond',['A movable pulley or pulley system can have mechanical advantage greater than 1, requiring smaller effort for the same load.'],'Pulley systems can reduce the effort needed to lift a load.',[15]),
('But what if the box','\nFig. 7.26:',['Use a smooth inclined plank to raise the box over a longer distance with a smaller force.'],'Use an inclined plane to reduce the lifting effort.',[16]),
('Does this method','\nActivity 7.3:',['Ignoring friction, effort F′ = mgh/L; as ramp length L exceeds height h, F′ < mg.'],'Yes; the smaller force acts over a longer distance.',[16]),
('Let us now find its mechanical advantage.','\nLet the mass',['At constant speed and neglecting friction, F′L = mgh.','MA = load/effort = mg/F′ = L/h.'],'An ideal inclined plane has mechanical advantage L/h.',[17]),
('How is this possible?','\nThe end of the lever',['A smaller effort acts through a larger distance. Work transferred gives F₁d₁ = F₂d₂.','A longer effort arm gives MA = effort arm/load arm.'],'A lever exchanges a larger effort movement for a larger load force.',[18]),
('The next time you see a machine','\nIn all cases',['Identify the lever, pulley or inclined plane components in the actual machine you observe.','The machine to be inspected is not specified in the supplied source.'],'Record the simple machines in your own observed machine.',[20],['uncertain']),
('In the Himalayan region','\nAt a Glance',['Downhill water changes potential energy into kinetic energy. It turns the wheel, which drives the grinding stone.'],'The watermill uses water’s gravitational energy to grind grain.',[21]),
]
for n,item in enumerate(items,1):
    a,b,steps,final,pages,*extra=item
    add(s,'—',a,b,steps,final,pages,suffix=str(n),flags=extra[0] if extra else [],numerical=n in (3,8,13,18,19,20))

s=section('examples','Worked examples')
examples=[
(['The girl applies an upward force while lifting and while slowly lowering the dumbbell.','Upward displacement is along her force; downward displacement is opposite her force.'],'Positive work on lifting; negative work on lowering.',[4]),
(['15 cm = 0.15 m; displacement is opposite the stopping force.','W = 200 × (−0.15) = −30 J.'],'−30 J.',[4]),
(['The striker does positive work on the white coin, increasing its energy; the white coin does negative work on the striker, decreasing its energy.','The white coin does positive work on the black coin; the black coin does negative work on the white coin.'],'Energy passes from the striker to the white coin and then to the black coin.',[5]),
(['K = ½mv². At double speed, K′ = ½m(2v)² = 4K.'],'Four times the original kinetic energy.',[7]),
(['v = 154.8 × 1000/3600 = 43 m s⁻¹.','K = ½ × 0.2 × 43² = 184.9 J.'],'184.9 J.',[7]),
(['The stopping force does work −367500 × 100 = −36750000 J.','½ × 15000 × v² = 36750000; v² = 4900.'],'70 m s⁻¹ = 252 km h⁻¹ towards the carrier.',[8]),
(['200 g = 0.2 kg. U = mgh = 0.2 × 10 × 10 = 20 J.'],'20 J.',[11]),
(['From rest, neglecting friction, mgh = ½mv².','Cancel m to obtain v² = 2gh.'],'v = √(2gh), independent of mass and slide shape.',[13]),
(['72 km h⁻¹ = 20 m s⁻¹; initial K = ½ × 10000 × 20² = 2000000 J.','For distance d, height = d/2. Potential energy gain = 10000 × 10 × d/2 = 50000d J.','Sand does negative work −50000d J. Thus 2000000 = 50000d + 50000d.'],'Minimum ramp length d = 20 m.',[13,14]),
(['Use g = 10 m s⁻² as in the supplied worked answer.','W = mgh = 75 × 10 × 2 = 1500 J; P = W/t = 1500/5.'],'300 W.',[14]),
(['72 km h⁻¹ = 20 m s⁻¹.','Work = ΔK = ½ × 1000 × 20² = 200000 J.','Average power = 200000/10 = 20000 W.'],'Average power = 20000 W = 20 kW.',[14,15]),
(['Ramp length L = √(30² + 40²) = 50 cm.','MA = L/h = 50/30 = 5/3.'],'Mechanical advantage ≈ 1.67.',[17]),
(['Balance requires 15 × 2 = 30 × L, so L = 1 m on the opposite side.'],'Put the 15 kg child at A and the 30 kg child at D; the mirrored arrangement E and B also balances.',[19]),
]
for n,(steps,final,pages) in enumerate(examples,1):
    add(s,f'7.{n}',f'Example 7.{n}:','\nAnswer:',steps,final,pages,numerical=n not in (1,3))

s=section('pp','Pause and Ponder')
pp=[
('1. In the previous chapter','2. Is the work',['The barbell has zero displacement, so W = F × 0.'],'No; work on the stationary barbell is zero.',[4]),
('2. Is the work','\nPause and Ponder',['Friction acts opposite the motion of the coins.','The printed panel reference 6.13c is inconsistent with the supplied Figure 6.13, which contains panels a and b.'],'Negative work.',[4]),
('3. When you pedal','\nPause and Ponder',['Muscular energy becomes kinetic energy of the bicycle and rider. Some mechanical energy is transferred as thermal energy by friction and air resistance.'],'Mainly kinetic energy, with some thermal energy.',[6]),
('4. Two objects A','5. Does the kinetic',['Equal kinetic energy gives ½mvA² = ½(4m)vB², so vA² = 4vB².'],'vA : vB = 2 : 1.',[8]),
('5. Does the kinetic','\nPause and Ponder',['K = ½mv² depends on mass and speed, which are unchanged.'],'No; kinetic energy remains constant.',[8]),
('6. Does the potential','\nPause and Ponder',['U = mgh is constant for horizontal motion at unchanged height.','U increases when the object is raised vertically.'],'Horizontal motion: unchanged; upward motion: increases.',[11]),
('7. Explain','8. You may',[], '',[14]),
('8. You may','\nPause and Ponder',['At high points A and C the ball has more potential energy and less kinetic energy; at low point B it has less potential and more kinetic energy.','Friction and air resistance reduce mechanical energy, so later peaks C, D and E are lower.'],'Potential and kinetic energy interchange; friction lowers successive peaks.',[14]),
('9. Explain why roads','10. To reach',['A gentle, longer slope gives MA = L/h greater than a steep path.','The same height requires less effort over a longer distance. Figure 4.26 is referenced but its source page is not supplied.'],'Winding roads reduce the required uphill force; the original Figure 4.26 is pending.',[17]),
('10. To reach','\nPause and Ponder',['An inclined ladder reduces the required effort but increases the distance travelled for the same height.','The ideal total work against gravity remains mgh.'],'The inclined ladder needs less force over a longer path.',[17]),
('11. Why is it easier','12. Why do you',['The spoon acts as a lever. A long effort arm and short load arm give a large mechanical advantage.'],'The spoon magnifies the force applied to the lid.',[20]),
('12. Why do you','13. Throughout',['Bringing the object closer to the fulcrum shortens the load arm.','MA = effort arm/load arm increases.'],'A larger cutting force acts on the hard object.',[20]),
('13. Throughout','\nPause and Ponder',['Friction and air resistance transfer mechanical energy into other forms. Useful work also transfers energy to the load.','Without continued input, the machine’s available mechanical energy decreases.'],'Real machines slow and stop as their mechanical energy is transferred.',[20]),
]
for n,(a,b,steps,final,pages) in enumerate(pp,1):
    if n==7:
        a='7. For the situation depicted';steps=['At ground level, U = 0. Just before impact, v² = 2gh and K = ½m(2gh) = mgh.'];final='Mechanical energy = K + U = mgh.'
    add(s,str(n),a,b,steps,final,pages,flags=['image_required'] if n==9 else [],numerical=n in (4,7))

s=section('act_1','Activity 7.1: Let us investigate')
numbered(s,'Activity 7.1:','\nYou find that the depression',[
'Take the heavy ball and a loose-sand bed.',
['Drop the ball from about 1 m. Its potential energy changes into kinetic energy; the ball does work on the sand.','Yes; that work creates a depression.'],
['Drop from 2 m and repeat at another place, as printed; no third height is stated.','Expected: the 2 m drops produce deeper depressions than the 1 m drop, because mgh is larger. Exact depths require measurement.']],{'all':[10]})
s=section('act_2','Activity 7.2: Let us experiment')
numbered(s,'Activity 7.2:','\nAt point P, the pendulum',[
'Set up a simple pendulum.',
'Place paper behind the pendulum and draw a horizontal reference line above its rest position.',
['Release the bob from P at the line’s height.','Expected: it almost reaches the same height during the first oscillations. Real friction and air resistance gradually reduce the height.']],{'all':[12]})
s=section('act_3','Activity 7.3: Let us experiment')
numbered(s,'Activity 7.3:','\nThe force required to pull',[
'Set up the approximately 1.5 m plank, cart and spring balance with a platform about 0.5 m high.',
['Lift the cart slowly and steadily; the balance reading equals its weight mg.','The cart’s mass and measured reading are not supplied.'],
['Pull steadily along the incline and compare readings. Expected: the force is smaller than for the vertical lift.','The actual balance readings must be measured.'],
['Make the incline less steep and repeat. Expected: effort decreases while distance increases.','Actual readings are not supplied.']],{'all':[16]},uncertain=(2,3,4))
s=section('act_4','Activity 7.4: Let us investigate')
numbered(s,'Activity 7.4:','\nYou may have noticed',[
'Take the stated 30 cm scale, pencil, erasers and stapler.',
'Place the pencil closer to the stapler end of the scale, making the load arm short.',
['Place an eraser on the longer arm; add another if necessary. A longer effort arm can lift the heavier load.','Whether one eraser lifts this particular stapler requires the actual setup; their weights are not supplied.']],{'all':[18]},uncertain=(3,))
s=section('act_5','Activity 7.5: Let us experiment')
numbered(s,'Activity 7.5:','\nTable 7.1:',[
'Collect the long scale, string, two cups, tape or thread, and identical coins.',
'Suspend the scale at its midpoint so it can swing freely; the midpoint acts as fulcrum.',
'Attach both cups and adjust their hanging points until the unloaded beam is level.',
'With one identical coin in each cup at equal arm lengths, the beam remains horizontal.',
['With 1 coin on the left and 2 on the right, balance requires L₂ = L₁/2.','The actual distance in centimetres must be measured; it is not supplied.'],
['For 4 right coins, L₂ = L₁/4; for 8 right coins, L₂ = L₁/8.','The actual balancing distances are not supplied.'],
['Complete Table 7.1 with your measured L₁ and L₂. For ideal balance with n₁ = 1, the rows satisfy L₂ = L₁/n₂.','No numerical distances can be filled without the measurements.']],{'all':[18],4:[19],5:[19],6:[19],7:[19]},uncertain=(5,6,7),numerical=(4,5,6,7))
s=section('act_5_analysis','Activity 7.5: Analysis')
add(s,'—','By analysing the values','\nHence, by increasing',['Balance requires n₁L₁ = n₂L₂, or effort × effort arm = load × load arm.','MA = load/effort = effort arm/load arm. The actual Table 7.1 distances are blank.'],'The balance relation is n₁L₁ = n₂L₂; measured verification requires your observations.',[19],suffix='1',flags=['uncertain'],numerical=True)

s=section('what_if','What If …')
add(s,'—','it were possible to build a perpetual','\nWhat If',['Useful work transfers energy from the machine to other objects. A machine cannot create energy.','Without further input its stored energy cannot support useful work forever.'],'Such a machine would contradict conservation of energy.',[20],suffix='1')

s=section('ex','Revise, Reflect, Refine')
answers=[
(['(i) False: no displacement gives zero work. (ii) True: the lifting force is along the upward displacement.','(iii) True: work and energy are measured in joules. (iv) False: a stationary stretched band stores elastic potential energy. (v) True.'],'(i) False; (ii) True; (iii) True; (iv) False; (v) True.'),
(['Use W = Fs, 1 J = 1 N × 1 m, K = ½mv², U = mgh and P = W/t.'],'(i) force, displacement; (ii) 1; (iii) ½mv²; (iv) mgh; (v) rate.'),
(['At the highest point, speed is zero, so K = 0; gravitational potential energy is greatest.','Gravity still acts, so force and downward acceleration are not zero.'],'Correct statements: (iii) and (iv).'),
(['(i) Truck: chemical energy of fuel → mechanical energy, including increased potential energy uphill.','(ii) Watch spring: elastic potential → kinetic energy. (iv) Dam water: gravitational potential → kinetic energy. (viii) Bulb: electrical → light energy.','The supplied chapter does not establish the requested transformations for photosynthesis, match burning, firecrackers, a microphone or a solar panel.'],'Source-supported: (i) chemical → mechanical; (ii) elastic potential → kinetic; (iv) potential → kinetic; (viii) electrical → light. Parts (iii), (v), (vi), (vii), (ix) require additional source material.'),
(['U = mgh = 50 × 10 × 72.5 = 36250 J.','Both routes reach the same height.'],'(i) 36250 J; (ii) 36250 J; (iii) gravitational potential energy depends on height, not path.'),
(['Let H be the height of the 10th floor and t the first lift time. E₁ = mgH and P₁ = mgH/t.','If the second lift starts from the ground, its rise is 2H in 2t: E₂ = 2E₁ and P₂ = P₁.','If “then raises” means continuing from the 10th to the 20th floor, its additional rise is H in 2t: E₂ = E₁ and P₂ = P₁/2.'],'The second lift’s starting floor is unspecified. Ground-to-20th interpretation: double energy, same average power; 10th-to-20th: same additional energy, half average power.'),
(['Ignoring losses, work = mgh and depends on flag mass, g and vertical rise h. A fixed pulley changes direction, not the ideal work.','Raising slowly or quickly requires the same work. Double speed halves the time, so P = W/t doubles.'],'Ideal work = mgh; doubling lifting speed doubles power.'),
(['Assuming acceleration from rest on both days, fuel energy equals ½Mv².','Day 1 mass = 60 + 100 = 160 kg; day 2 mass = 60 + 100 + 40 = 200 kg.','Fuel used is proportional to required energy, giving 160/200.'],'Fuel used on first day : second day = 4 : 5.'),
(['Let the child’s weight be W and the adult’s weight be 2W. Balance requires W × child arm = 2W × adult arm.','Place the adult at d and the child at 2d on opposite sides, as in the linked diagram.'],'Child’s distance : adult’s distance = 2 : 1.'),
(['(i) Gravity is opposite upward displacement and along downward displacement.','(ii) Initial K = ½ × 2 × 20² = 400 J. At the highest point, U = 2 × 10 × 19.4 = 388 J.','Work by air resistance = final mechanical energy − initial mechanical energy = 388 − 400 = −12 J.'],'(i) Upward: negative; downward: positive. (ii) −12 J.'),
(['At 0 m, v = √(2K/m) = √(360/10) = 6 m s⁻¹.','Work is graph area: ½ × 1 × 50 + 2 × 50 + ½ × 1 × 50 = 150 J.','At 4 m, K = 180 + 150 = 330 J; v = √(660/10) = √66 ≈ 8.12 m s⁻¹.','The force is never negative; its decrease does not make acceleration negative.'],'(i) 6 m s⁻¹; (ii) √66 ≈ 8.12 m s⁻¹; no negative acceleration.'),
(['At the same launch speed, ½mv² = mgh gives height inversely proportional to g.','Moon gravity is g/6, so height = 6 × 8 m.'],'48 m.'),
(['(i) A–B: uniform speed 35 m s⁻¹.','(ii) K = ½ × 1000 × 35² = 612500 J.','(iii) Braking work = 0 − 612500 = −612500 J.','(iv) The kinetic energy changes mainly into thermal energy through friction.'],'(i) Uniform 35 m s⁻¹; (ii) 612500 J; (iii) −612500 J; (iv) mainly thermal energy.'),
(['At O, total mechanical energy E = 30 J. At P, U = 20 J, so K = 10 J and v = √(2 × 10/0.5) = √40 m s⁻¹.','At Q, U = 30 J, so K = 0 and v = 0.','At R, U = 40 J exceeds the available 30 J. It would require negative kinetic energy, which is impossible.'],'P: 2√10 ≈ 6.32 m s⁻¹; Q: 0 m s⁻¹; R cannot be reached without additional energy.'),
(['(i) mgh = ½mv², giving v = √(2 × 10 × 10) = √200 m s⁻¹.','(ii) The energy available for the stated depression model is mgh = 1.5 × 10 × 10 = 150 J.','Using all this energy for work against the average resistance: 3000d = 150, so d = 0.05 m.'],'(i) 10√2 ≈ 14.14 m s⁻¹; (ii) 0.05 m = 5 cm.'),
]
starts=['1. State whether','2. Fill in','3. When a ball','4. For each','5. A student','6. A crane','7. Which factors','8. A man','9. On a seesaw','10. A ball','11. A 10.0','12. The gravitational','13. A 1000','14. The potential','15. A coconut']
for n,(steps,final) in enumerate(answers,1):
    end=starts[n] if n<15 else '\nForce (N)'
    if n==1:end='\nRevise, Reflect, Refine'
    q=add(s,str(n),starts[n-1],end,steps,final,[21 if n==1 else 22 if n<=8 else 23],flags=['uncertain'] if n in (4,6) else [],numerical=n in (2,5,6,7,8,9,10,11,12,13,14,15))
    if n==9:
        spec={'type':'balanced_lever','loads':[{'position':-2,'label':'Child: W'},{'position':1,'label':'Adult: 2W'}],'arms':[{'start':-2,'end':0,'label':'2d'},{'start':0,'end':1,'label':'d'}],'balance':'W × 2d = 2W × d'}
        q['solution_images']=[graph(7,q['qid'],spec)]

s=section('beyond','The Journey Beyond')
add(s,'—','Remove both the ends','\ny Construct one or more',['Stretching the band stores elastic potential energy, which transfers to the refill’s kinetic energy on release.','Greater stretch generally gives more stored energy and a longer travel distance. The actual stretch–distance relationship requires the requested experiment.'],'Record the measured stretch and travel distance; no numerical relationship is supplied.',[24],suffix='1',flags=['uncertain'])
add(s,'—','Construct one or more','\ny Computer simulations',['Build the lever, pulley or inclined-plane model and measure effort and load.','Calculate MA = load/effort. No measured forces are supplied.'],'The numerical mechanical advantage requires the model’s measured load and effort.',[24],suffix='2',flags=['uncertain'],numerical=True)
add(s,'—','Computer simulations can help','\n(a)',['The chapter gives K = ½mv² and U = mgh; ideal mechanical energy is conserved and friction reduces mechanical energy.','The requested external simulation observations are not included in the supplied source.'],'Run the named simulations and record the results; their actual outputs cannot be inferred from the supplied pages.',[24],suffix='3',flags=['uncertain'])

db=sqlite3.connect(ROOT/'db/image_registry.db')
foreign=json.loads((ROOT/'generator/ch06_image_ids.json').read_text())
for sec in sections:
    for q in sec['questions']:
        linked=[r[0] for r in db.execute("SELECT image_id FROM image_links WHERE question_id=? AND role='question'",(q['qid'],))]
        refs=q['_source']['figures']+re.findall(r'Fig\.?\s*(\d+\.\d+)(?!\d)',q['question_text'])
        for f in refs:
            choices=['7.13a','7.13b'] if f=='7.13' else [f]
            for actual in choices:
                iid=ids.get(actual) or foreign.get(actual)
                if iid and iid not in linked:linked.append(iid);link(iid,7,q['qid'],'question')
        q['question_images']=linked
db.close()
if __name__=='__main__':
    publish_batches(7,sections,['Work = force × displacement in its direction; work is positive, negative or zero according to the directions.','Work-energy theorem: work done equals the change in energy. K = ½mv² and gravitational U = mgh.','Neglecting dissipative forces, kinetic and potential energy interchange while total mechanical energy stays constant.','Average power = work/time; 1 W = 1 J s⁻¹.','Ideal machines change effort or its direction while preserving work. MA = load/effort; ramp MA = L/h; lever MA = effort arm/load arm.'])
    print(sum(len(s['questions']) for s in sections),'questions saved.')
