from common import *
from registry import link,graph
import sqlite3
text=raw(6);ids=json.loads((ROOT/'generator/ch06_image_ids.json').read_text());sections=[]
def section(sid,title):
    s={'section_id':sid,'title':title,'questions':[]};sections.append(s);return s
def add(s,num,start,end,steps,final,pages,suffix=None,flags=None,figures=None,numerical=False):
    a,b=span(text,start,end);return offsets(s,num,a,b,steps,final,pages,suffix,flags,figures,numerical)
def offsets(s,num,a,b,steps,final,pages,suffix=None,flags=None,figures=None,numerical=False):
    q=record(6,s['section_id'],num,a,b,steps,final,pages=pages,suffix=suffix,flags=flags,figures=figures,numerical=numerical)
    q['question_text']=re.sub(r'(?:How Forces Affect Motion \d+|\d+ Exploration\|Grade 9)','',q['question_text']).strip()
    s['questions'].append(q);return q
def numbered(s,start,end,answers,pages,uncertain=(),numerical=()):
    a,b=span(text,start,end);matches=list(re.finditer(r'(?m)^\s*(\d+)\.[ \t]',text[a:b]))
    for i,m in enumerate(matches):
        n=int(m[1]);begin=a+m.start();finish=a+matches[i+1].start() if i+1<len(matches) else b
        # Captions after an activity step are displayed through the registered crop.
        caption=re.search(r'(?m)^Fig\.',text[begin:finish])
        if caption:finish=begin+caption.start()
        ans=answers[n-1];steps=ans if isinstance(ans,list) else [ans]
        offsets(s,str(n),begin,finish,steps,steps[-1],pages.get(n,pages.get('all')),flags=['uncertain'] if n in uncertain else [],numerical=n in numerical)

s=section('think','Think It Over')
add(s,'—','Why does a canoe','\ny\nSuppose the same',['The paddle pushes water backwards; water applies an equal forward force on the paddle and canoe.','A harder push gives a larger forward force and acceleration.'],'The canoe moves forward by Newton’s third law; a harder push increases its velocity.',[1],suffix='1')
add(s,'—','Suppose the same','\n\nHow Forces',['For equal net force, a = F/m. The empty canoe has a smaller total mass.'],'With other conditions alike, the empty canoe gains velocity faster.',[1],suffix='2')
s=section('intext','In-text questions and prompts')
items=[
('Is there an underlying cause',' In this chapter',['A net force changes velocity; force is an interaction between objects. Uniform motion does not require a net force.'],'A net force causes a change in motion.',[1]),
('While learning about force earlier',' For example',['A force has magnitude, direction and unit.'],'Yes; specify the magnitude and direction of force.',[2]),
('How can we measure the magnitude',' A spring balance',['Use a spring balance; its scale measures force in newtons. Weight is the gravitational force exerted by the Earth.'],'Use a spring balance.',[2]),
('In such cases, what is','\nHave you ever played',['Combine all forces on the object to find the net force. Balanced forces give zero net force; unbalanced forces change velocity.'],'Motion depends on the net force.',[2]),
('Have you ever played a game','\nIf the forces applied',['Equal opposite pulls balance. Unequal pulls give a net force equal to their difference, towards the stronger team.'],'The rope moves towards the larger pull when the forces are unbalanced.',[2,3]),
('Now, think of a situation','\nExample 6.1',['For forces in the same direction, add their magnitudes.'],'Net force = F₁ + F₂, in their common direction.',[3]),
('There are situations in which forces','\nReady to Go Beyond',['Equal opposite forces applied at different ends can rotate an extended object, as shown by the handlebar.'],'The object can turn even when the forces are equal and opposite.',[3]),
('Suppose an object is kept','\nIt is due',['Friction may balance the applied force. Motion starts when the forward force exceeds the opposing friction, producing a net force.'],'A larger force is needed to overcome friction.',[4]),
('Does it mean that you need',' On a moving object',['On a surface with friction, a continuous forward force counters friction. Without net force, a moving object keeps constant velocity.'],'A continuous force is needed to counter friction, not to maintain frictionless uniform motion.',[4,5]),
('Do you remember doing an activity',' Let us carry out',['The force of friction depends on the nature of the surfaces in contact.'],'Different surfaces can exert different frictional forces.',[5]),
('But how can you check','\nActivity 6.2',['Pull the same block using a spring balance on each surface. Compare readings while it moves at constant velocity.'],'Compare spring-balance readings on the different surfaces.',[6]),
('But was a force',' For ages',['When all impediments are removed, an object moving horizontally continues indefinitely with constant velocity.'],'No net force is required to maintain constant velocity.',[7]),
('But what is the relationship','\nFrom our everyday',['Newton’s second law gives a = F/m. Acceleration is in the direction of the net force.'],'a = F/m, or F = ma.',[9]),
('How much does a','\nThreads of',['100 g = 0.1 kg; weight = mg = 0.1 × 9.8 = 0.98 N.'],'About 1 N feels like supporting a 100 g mass.',[11]),
('In a game of cricket','\nFig. 6.18',['Pulling the hands backwards increases the stopping time and decreases the ball’s acceleration and the required force.'],'A longer stopping time reduces the force and injury risk.',[11,12]),
('For a similar reason, airbags','\nHave you ever attempted',['An airbag increases the time over which the passenger stops. The smaller deceleration reduces the force on the passenger.'],'Airbags reduce collision force by increasing stopping time.',[12]),
('Have you ever attempted',' It is brought',['The coconut stops in a very short time on the hard surface. Its large deceleration requires a large force, which breaks the shell.'],'A large stopping force breaks the coconut shell.',[12]),
('But do you remember learning earlier',' It is then natural',['At least two objects interact. The ball exerts a force on the foot while the foot exerts a force on the ball.'],'Forces arise through interaction between objects.',[14]),
('What conclusion can you draw from this activity?','\nIf you are sitting',['The table exerts a force on you opposite to the force you exert on it. These forces act on different objects.'],'The interacting objects exert equal and opposite forces on each other.',[14]),
('If you are sitting on a bicycle',' You push',['Push the ground backwards with your feet; the ground applies a forward force on you.'],'Push the ground backwards to move forward.',[14]),
('In fact, this is how you walk','\nBridging Science',['Your feet push the ground backwards. Forward friction from the ground pushes you forward.'],'Friction helps walking by providing a forward force.',[14]),
('Can you also observe this in some other way?','\nActivity 6.6',['Connect two spring balances and pull them while they remain stationary. Their readings are equal.'],'Equal readings show equal magnitudes of the interaction forces.',[15]),
('Many daily life observations','\nHave you ever noticed',['The climber pushes the trunk down; upward friction from the trunk acts on the climber. Smoother trunks give less grip.'],'Upward friction helps the person climb.',[15]),
('Have you ever noticed how a boat','\nFig. 6.28',['The paddle pushes water backwards; water pushes the paddle forwards with an equal force. The forces act on different objects.'],'The forward reaction force propels the canoe.',[15]),
('What will happen if the engine',' The exhaust',['Expelling gas in the direction of motion gives the rocket a force opposite to its motion.'],'The rocket slows down.',[16]),
('Is Newton’s third law applicable',' Newton’s third',['Newton’s third law applies to both contact and non-contact forces, including magnetic, electrostatic and gravitational interactions.'],'No; it applies to contact and non-contact forces.',[17]),
('But can we apply these laws','\nConsider two boxes',['Treat the connected objects as one system and apply Newton’s second law to its total mass and external net force.'],'Yes; use the total mass and external net force.',[18]),
('Consider two boxes of masses','\nFig. 6.34',['The boxes form a system of mass m₁ + m₂; the tension forces are internal and cancel in the system calculation.','The vertical normal force and weight balance. The external horizontal net force is F.'],'Each box has acceleration a = F/(m₁ + m₂) to the right.',[18]),
('The readings of the scales','\nIt indicates',['Equal readings mean the forces the balances exert on each other have equal magnitudes and opposite directions.'],'The interaction forces are equal and opposite.',[15])]
for n,(a,b,steps,final,pages) in enumerate(items,1):add(s,'—',a,b,steps,final,pages,suffix=str(n),numerical=n in (14,28))
s=section('what_if','What if …')
add(s,'—','the force of friction disappears','\n\nHow Forces',['Without friction and other opposing forces, a moving object keeps its velocity. Walking loses the forward frictional force from the ground.'],'Objects would not slow due to friction; walking would lose the required grip.',[5],suffix='1')
s=section('act_1','Activity 6.1: Let us investigate')
numbered(s,'Activity 6.1:','\nBefore you release',[
'Collect the stated coins, rubber band and tape; choose level surfaces of different materials.',
'Tape the four coins into one stack.',
'Mark A and B at the rubber-band ends and C as the fixed stretch point.',
['Release the stack from the same stretch C and measure its stopping distance for three trials.','Expected: after losing rubber-band contact, friction slows it to rest. Actual distances are not supplied.'],
['Repeat with the same A, B and C on the laminated surface.','Smaller friction gives a longer stopping distance and slower decrease of velocity; verify with your measurements.'],
['Repeat on polished marble or tile.','Friction depends on the surfaces; less friction gives a greater distance before stopping. Actual observations must be recorded.']],{'all':[5]},uncertain=(4,5,6))
s=section('act_2','Activity 6.2: Let us measure')
numbered(s,'Activity 6.2:','\nThe reading of the spring balance gives',[
'Take a spring balance and wooden block.',
'Set the balance horizontally, check zero and attach the block to its hook.',
['Increase the pull and record the reading when motion starts; this measures the opposing friction approximately.','At constant velocity the net force is zero, so the pull equals friction. An actual measured reading is not supplied.'],
'Repeat the same measurement on the other three surfaces; record your own readings.',
['Compare the readings: smaller reading means smaller friction.','The surface giving the largest stopping distance should give the smallest reading, and conversely; measured readings are not supplied.']],{'all':[6]},uncertain=(3,4,5))
s=section('scientist','Think as a Scientist')
add(s,'—','Now, conduct a thought experiment','\nThink as a Scientist',['After the initial push ends, the net horizontal force is zero.'],'Its velocity stays constant; it keeps moving unless another net force acts.',[7],suffix='1')
add(s,'—','From our everyday experiences,','\nThink as a Scientist',['Keep the cart mass and surface unchanged; use different hanging weights to change the applied force.','Release from rest over the same distance and compare a = 2s/T².'],'A larger net force gives larger acceleration for the same mass.',[9],suffix='2',numerical=True)
add(s,'—','Apart from force, does acceleration','\nThink as a Scientist',['Keep the applied force and surface alike; increase the cart mass. Compare a = 2s/T² over the same distance.'],'For the same net force, a larger mass has a smaller acceleration.',[10],suffix='3',numerical=True)
s=section('act_3','Activity 6.3: Let us experiment (Demonstration activity)')
numbered(s,'Activity 6.3:','\nUsing the values of the time measured',[
'Collect the stated wheels, pencils, box, cup, pipe, thread, coins and weighing scale.',
'Make the wheeled cart using pencil axles and attach a pulling thread.',
'Mark the start line; pass the thread over the pipe and attach the weighted cup.',
'Weigh the cup and contents; their measured mass is not supplied.',
'Record a slow-motion video from release at the start line to arrival at the pipe; no video is supplied.',
'Find T₁ = arrival time − release time from the video; those times are not supplied.',
'Double the cup-and-contents mass and repeat to obtain T₂; the measured time is not supplied.'],{'all':[9],6:[10],7:[10]},uncertain=(4,5,6,7),numerical=(6,7))
s=section('act_3_analysis','Activity 6.3: Analysis')
add(s,'—','Using the values of the time measured','\nApart from force',['For equal distance from rest, s = ½a₁T₁² = ½a₂T₂².','Thus a₁/a₂ = T₂²/T₁². Substitute the measured T₁ and T₂; they are not supplied.'],'a₁/a₂ = T₂²/T₁²; the measured numerical ratio requires observations.',[10],suffix='1',flags=['uncertain'],numerical=True)
s=section('act_4','Activity 6.4: Let us experiment (Demonstration activity)')
numbered(s,'Activity 6.4:','\nUsing the values of time measured',[
'Keep the hanging cup-and-contents mass fixed and double the cart mass.',
'Weigh the cart with its added objects; the actual mass is not supplied.',
'Repeat the video timing over the same distance; the measured times are not supplied.'],{'all':[10]},uncertain=(2,3),numerical=(3,))
s=section('act_4_analysis','Activity 6.4: Analysis')
add(s,'—','Using the values of time measured','\nThe relation between',['At fixed net force, a = F/m. Doubling the cart mass ideally halves its acceleration.','Use a₁/a₂ = T₂²/T₁² for the measured times; no measured times are supplied.'],'Ideal prediction: a₂ = a₁/2. The measured ratio requires the experiment.',[10],suffix='1',flags=['uncertain'],numerical=True)
s=section('act_5','Activity 6.5: Let us explore')
numbered(s,'Activity 6.5:','\nWhat conclusion can you draw',[
'Use a wheeled chair and a large heavy table.',
'When you push the table away with feet raised, the table pushes you and the chair backwards.',
'When you pull the table towards yourself, its opposite force moves you and the chair towards it.'],{'all':[14]})
s=section('act_6','Activity 6.6: Let us verify')
numbered(s,'Activity 6.6:','\nThe readings of the scales',[
'Take two identical spring balances.',
'Connect their hooks horizontally and fix the free end of one balance.',
'Both stationary balances show the same reading, equal to the applied pull; they do not show twice the pull.',
'Repeat for different pulls. Equal readings are expected; your actual observations are not supplied.'],{'all':[15]},uncertain=(4,))
s=section('act_7','Activity 6.7: Let us understand')
numbered(s,'Activity 6.7:','\nThe stretched material',[
'Collect the balloon, straw, tape, long thread and wall hooks.',
'Inflate the balloon and tie its neck temporarily.',
'Tape the straw to the balloon with one end pointing towards its neck.',
'Pass the thread through the straw and tie it taut between the hooks.',
'Release the balloon neck; balloon and straw move opposite to the direction of the escaping air.'],{'all':[16]})
s=section('examples','Worked examples')
examples=[
('6.1','Example 6.1:','\nFig. 6.6',[3],['(a) Same direction: 10 + 6 = 16 N right.','(b) Opposite directions: 10 − 6 = 4 N right.','(c) Opposite directions: 10 − 6 = 4 N left.'],'(a) 16 N right; (b) 4 N right; (c) 4 N left.',['6.6'],True),
('6.2','Example 6.2:','\nAnswer:',[8],['Forward push and backward friction are equal, so the net force and acceleration are zero.'],'The box continues moving with constant velocity.',[],False),
('6.3','Example 6.3:','\nAnswer:',[8],['At rest: position is constant and velocity is zero; both graphs are horizontal.','Moving with constant velocity: the position–time graph is a straight line of constant slope, and the velocity–time graph is horizontal.'],'The required graphs are shown in the attached book figures.',['6.15','6.16'],True),
('6.4','Example 6.4:','\nAnswer:',[12],['Total mass = 10 + 10 + 10 = 30 kg.','Weight = mg = 30 × 9.8 = 294 N downward.'],'The lifter applies 294 N upward.',['6.8'],True),
('6.5','Example 6.5:','\nAnswer:',[12],['(i) Net force = 50 − 50 = 0 N; the initially stationary block stays at rest, s = 0 m.','(ii) Net force = 55 − 50 = 5 N; a = 5/25 = 0.2 m s⁻².','s = ut + ½at² = 0 + ½ × 0.2 × 2² = 0.4 m.'],'(i) 0 m; (ii) 0.4 m forward.',[],True),
('6.6','Example 6.6:','\nAnswer:',[13],['(i) 0–5 s: a = (10 − 0)/5 = 2 m s⁻²; F = 1500 × 2 = 3000 N east.','(ii) 5–10 s: velocity is constant, so a = 0 and net F = 0 N.','(iii) 10–15 s: a = (0 − 10)/5 = −2 m s⁻²; F = −3000 N.'],'(i) 3000 N east; (ii) 0 N net; (iii) 3000 N west.',['6.21'],True),
('6.7','Example 6.7:','\nAnswer:',[17],['The interaction forces are equal. Since a = F/m and the Earth has a much greater mass, its acceleration is extremely small.'],'The Earth’s acceleration is too small to be noticed.',['6.33'],False),
('6.8','Example 6.8:','\nAnswer:',[17],['The gun and bullet experience equal 2 N forces in opposite directions.','Bullet: a = 2/0.1 = 20 m s⁻². Gun: a = 2/5 = 0.4 m s⁻².'],'Bullet: 20 m s⁻²; gun: 0.4 m s⁻², in opposite directions.',[],True)]
for n,a,b,pages,steps,final,figs,num in examples:
    q=add(s,n,a,b,steps,final,pages,figures=figs,numerical=num)
    if n=='6.3':
        q['solution_images']=[ids[f] for f in figs]
        for f in figs:link(ids[f],6,q['qid'],'solution')
s=section('pp','Pause and Ponder')
pp=[
('1. A weightlifter','2. Two players',[4],['The lifter’s force acts upward and weight acts downward.'],'Yes; the two forces are balanced when the barbell is steady.',[]),
('2. Two players','\nPause and Ponder',[4],['Tilting means the opposing effects are unbalanced. The supplied drawing gives no forward force-direction cue to distinguish R from S.'],'Unbalanced; which player exerted the larger force cannot be identified reliably from the supplied figure.',['uncertain']),
('3. An object','4. Suppose',[8],['Constant velocity means a = 0; therefore net F = ma = 0.'],'No; the net force is zero.',[]),
('4. Suppose','5. In the real world',[8],['Zero net force means zero acceleration. The object may stay at rest or keep constant velocity.'],'(i) and (ii); (iii) is possible only if the stated constant acceleration is zero.',[]),
('5. In the real world','\nPause and Ponder',[8],['Push a moving box forward with a force equal to its backward friction; the vertical normal force and weight also balance.'],'The forces balance and the box moves at constant velocity.',[]),
('6. A toy car','7. Two children',[13],['Constant velocity gives a = 0; net F = 0.1 × 0 = 0 N.'],'0 N.',[]),
('7. Two children','8. How are glass',[13],['F = ma; for identical acceleration, the greater mass requires the greater force.'],'The heavier child requires a larger force.',[]),
('8. How are glass','\nPause and Ponder',[13],['Bubble wrap or hay increases stopping time during impact, reducing deceleration and force.'],'A longer stopping time reduces the force on the glass.',[]),
('9. Why does a fireperson','10. Suppose a spacecraft',[17],['The pipe pushes water forward; the water exerts an equal backward force on the pipe.'],'The backward reaction force makes the pipe difficult to hold.',[]),
('10. Suppose a spacecraft','\nPause and Ponder',[17],['Expel gas using a thruster; the gas applies an opposite force on the spacecraft.'],'Use a gas jet to change the spacecraft’s velocity.',[])]
for n,(a,b,pages,steps,final,flags) in enumerate(pp,1):add(s,str(n),a,b,steps,final,pages,flags=flags,numerical=n==6)
s=section('ex','Revise, Reflect, Refine')
starts=['1. Using a horizontal','2. For a ball','3. Two blocks','4. While practising','5. When a net','6. The position-time','7. A sailor','8. During a high','9. A hand cart','10. The acceleration-mass','11. The velocity-time','12. A bullet','13. An ace','14. An object of mass','15. A tractor','16. When the pole']
answers=[
(['At constant velocity, the net force is zero.'], 'Friction has magnitude F, opposite to the table’s motion.'),
(['(i) Zero net force maintains velocity.','(ii) A force along motion increases its speed.','(iii) An opposing force decreases its speed while it is still moving in the original direction.'],'(i) Remain the same; (ii) increase; (iii) decrease.'),
(['P: net force = 5 − 4 = 1 N right. Q has constant velocity, so its net force is zero.'],'(i) P experiences a net force; Q does not.'),
(['Forward force = 95 × 200 = 19,000 N.','Backward force = 5 × 200 = 1,000 N.','Net force = 19,000 − 1,000 = 18,000 N.'],'18,000 N forward.'),
(['a = F/m: for fixed mass, acceleration is proportional to net force and in its direction.'],'(iv).'),
(['The slope of a position–time graph gives velocity. Only C has a changing slope and hence non-zero acceleration.'],'(iii) Object C.'),
(['The sailor pushes the boat backwards; the boat pushes the sailor forwards.'],'Yes; the boat moves backwards, by Newton’s third law.'),
(['The mat increases the time taken to stop, reducing the athlete’s deceleration and the stopping force.'],'The smaller stopping force reduces injury risk.'),
(['Newton’s third law gives equal and opposite forces on the two carts.'],'(iv) Both exert equal magnitudes of force on each other.'),
(['Read (m, a) = (1 kg, 10 m s⁻²), (2 kg, 5 m s⁻²), (4 kg, 2.5 m s⁻²), (5 kg, 2 m s⁻²).','Each gives F = ma = 10 N. Plot mass on x and force on y.'],'A horizontal force–mass graph at F = 10 N.'),
(['From the graph, v changes from 10 to 30 m s⁻¹ in 8 s.','a = (30 − 10)/8 = 2.5 m s⁻².','F = ma = 10 × 2.5 = 25 N.'],'25 N in the direction of increasing velocity.'),
(['m = 50 g = 0.05 kg; u = 100 m s⁻¹; v = 0; s = 50 cm = 0.5 m.','Using v = u + at and s = ut + ½at² gives v² = u² + 2as.','a = (0 − 100²)/(2 × 0.5) = −10,000 m s⁻².','F = 0.05 × (−10,000) = −500 N.'],'Stopping force: 500 N opposite to the bullet’s motion.'),
(['108 km h⁻¹ = 30 m s⁻¹; initially the penalty ball is at rest.','a = F/m = 800/0.4 = 2000 m s⁻².','t = (v − u)/a = (30 − 0)/2000 = 0.015 s.'],'0.015 s.'),
(['Total opposing force = 7 + 3 = 10 N; a = −10/2 = −5 m s⁻².','From v = u + at, stopping time t = (0 − 10)/(−5) = 2 s.','s = ut + ½at² = 10 × 2 + ½ × (−5) × 2² = 10 m.'],'10 m.'),
(['m₁ = F/a₁ and m₂ = F/a₂.','a = F/(m₁ + m₂) = F/(F/a₁ + F/a₂).'],'a = a₁a₂/(a₁ + a₂).'),
(['Equal interaction forces do not necessarily produce equal motion. The small compass needle is free to turn; the much larger bar has a much smaller acceleration under the same force.'],'The freely moving, lighter needle shows a noticeable motion; the heavier bar’s response is negligible.')]
for n,(a,(steps,final)) in enumerate(zip(starts,answers),1):
    b=starts[n] if n<16 else '\nFig. 6.42:'
    if n==3:b='\nRevise, Reflect, Refine'
    if n==6:b='\nPosition'
    if n==7:b='\nFig. 6.38:'
    if n==10:b='\nVelocity (m'
    if n==16:b='\nFig. 6.42:'
    pages=[19 if n<=3 else 20 if n<=8 else 21]
    q=add(s,str(n),a,b,steps,final,pages,numerical=n in (3,4,6,10,11,12,13,14,15))
    if n==10:
        spec={'type':'line','axes':{'x':'Mass (kg)','y':'Force (N)'},'series':[{'x':[1,2,3,4,5],'y':[10,10,10,10,10],'label':'F = 10 N'}],'labels':{'title':'Force versus mass'}}
        q['solution_images']=[graph(6,q['qid'],spec)]
s=section('beyond','The Journey Beyond')
add(s,'—','You know that the force of friction depends','\ny Take two toy',['The requested pressure, sliding/rolling and pre-motion comparisons are not established in the supplied chapter.'],'Requires research or experiments not supplied by the chapter.',[22],suffix='1',flags=['uncertain'])
add(s,'—','Take two toy cars of equal mass','\ny Wrap a rope',['Measure each car’s distance for each total mass and plot mass on x and distance on y. No measured masses or distances are supplied.','The printed reference is Fig. 6.32; the toy cars are actually shown in Fig. 6.31.'],'A reliable distance–mass graph requires the recorded experimental data.',[22],suffix='2',flags=['uncertain'],figures=['6.31','6.32'],numerical=True)
add(s,'—','Wrap a rope once','\ny It is often',['An extra turn increases grip and friction, reducing the holding force needed for the same bucket.'],'More turns make the load easier to hold; the change is not simply linear.',[22],suffix='3',figures=['6.43'])
add(s,'—','It is often instructive','\nNewton’s laws describe',[],'Requires excerpts or commentary on the Principia, which are not supplied.',[22],suffix='4',flags=['uncertain'])

# All figures were registered first; attach their IDs, including base-number panels.
db=sqlite3.connect(ROOT/'db/image_registry.db')
for s in sections:
    for q in s['questions']:
        linked=[r[0] for r in db.execute("SELECT image_id FROM image_links WHERE question_id=? AND role='question'",(q['qid'],))]
        figs=q['_source']['figures']+re.findall(r'Fig\.?\s*(6\.\d+)(?!\d)',q['question_text'])
        for f in figs:
            choices=['6.3a','6.3b'] if f=='6.3' else [f]
            for actual in choices:
                if actual in ids and ids[actual] not in linked:linked.append(ids[actual]);link(ids[actual],6,q['qid'],'question')
        q['question_images']=linked
db.close()
if __name__=='__main__':
    publish_batches(6,sections,['Forces have magnitude and direction; combine them to find the net force.','Zero net force means an object stays at rest or keeps constant velocity.','Newton’s second law: F = ma; acceleration is in the net force’s direction. Weight = mg.','Newton’s third law: interaction forces are equal and opposite and act on different objects.','Friction depends on the contacting surfaces; longer stopping time reduces the force in an impact.'])
    print(sum(len(s['questions']) for s in sections),'questions saved.')
