"""Revise only the 54 explicitly deferred records, in resumable batches of five."""
from pathlib import Path
import copy, hashlib, json
from common import ROOT, write, log, now

POLICY='supplied textbook plus user-authorized primary-source research'
R={}

def add(qid,steps,final,defer=None,sources=()):
    R[qid]={'solution_steps':steps,'final_answer':final,'flags':['uncertain'] if defer else [],'defer_reason':defer,'research_sources':list(sources)}

# Chapter 5: textbook examples are explicitly distinguished from a student's observations.
add('ch05_think_2',[
    'Evaporation takes place at the surface of a liquid and can occur below its boiling point; it is usually slow and causes cooling.',
    'Boiling takes place throughout the liquid, with vapour bubbles, at its boiling point for a given pressure.'
], 'Evaporation is a surface process below the boiling point; boiling is a bulk process at the boiling point.',sources=['ncert_matter'])
add('ch05_intext_7',[
    'Sample record from Fig. 5.4: milk powder contains 26 g fat, 49 g sugars and 15.5 g protein per 100 g; these are mass percentages.',
    'The glucose bottle is 5% m/v: 5 g glucose per 100 mL solution, or 25 g in 500 mL.',
    'The vinegar label is 5% v/v acetic acid: 5 mL acetic acid per 100 mL solution. Record the labels of the products you actually collect in the same way.'
], 'Use a table with product, component, amount per 100 g or 100 mL, and concentration type; Fig. 5.4 gives the sample entries above.')
add('ch05_intext_23',[
    'The textbook names this spinning folk dance phugadi in Marathi and kikli in Punjabi.',
    'Ask a family member or local teacher for the name used in your region and write that name.'
], 'Textbook examples: phugadi (Marathi) and kikli (Punjabi); the local name depends on the region.',
    'The learner\'s region/local dance name is not supplied; textbook examples are provided without claiming a personal local name.')
add('ch05_intext_26',[
    'Check an existing blood-group laboratory report, or ask a parent/guardian to help obtain a blood-group test from a qualified laboratory.',
    'Record the ABO group (A, B, AB or O) and Rh type (+ or −) exactly as reported.'
], 'My blood group: [ABO group] [Rh type], as shown in my laboratory report.',
    'A personal blood group cannot be established by research; a real laboratory report is required.',sources=['who_blood'])
add('ch05_intext_32',[
    'Foldscope is a small, inexpensive paper microscope that helps magnify specimens where conventional microscopes are difficult to obtain.',
    'Paperfuge is a hand-powered centrifuge that separates blood components without electricity. Such portable tools support sample examination in remote areas.'
], 'Examples are Foldscope for microscopy and paperfuge for centrifugation.',sources=['stanford_tools','stanford_paperfuge'])
add('ch05_ready_prompt1',[
    'If you have visited a natural crystal deposit, write the place and describe the crystals you saw.',
    'If you have not visited one, write “I have not visited such a place”; do not claim a visit based on pictures.'
], 'Personal response: [place and observations], or “I have not visited a natural crystal deposit.”',
    'The student\'s actual visit history is not supplied.')
add('ch05_whatif_prompt1',[
    'Immiscibility means that the liquids do not mix into a single uniform phase.',
    'Equal densities provide no gravity-based reason for one liquid to lie below the other. Separate phases may form, but their upper/lower order is not fixed by density.'
], 'Equal density does not imply miscibility; the usual density-based upper/lower layer arrangement cannot be predicted.')
add('ch05_beyond_2',[
    'Prepare separate saturated solutions, and grow crystals by slow cooling or evaporation as described in the chapter.',
    'Observe each sample with a magnifying glass. Record compound, colour and crystal shape in a table.',
    'Expected example: Epsom salt can form colourless, needle-like crystals. This is a reference expectation, not a recorded result from your sample.'
], 'Observation table: compound | observed colour | observed shape. Fill it from the crystals actually obtained.',
    'The actual colours and shapes of the student\'s prepared samples have not been recorded.',sources=['acs_crystals'])
add('ch05_beyond_3',[
    'Yes. Many red leaves contain green chlorophyll, which can be masked by red pigments.',
    'Prepare an extract of a red leaf and place a spot on a pencil baseline of chromatography paper. Keep the spot above the solvent level.',
    'Allow the solvent to rise. A separated green band would indicate chlorophyll; record the actual bands for the chosen leaf.'
], 'Many red leaves also contain green chlorophyll; chromatography can separate it from the pigments giving the leaf its red colour.',sources=['leaf_chromatography'])
add('ch05_beyond_4',[
    'Dissolve a little food colour and place a small spot above the solvent on chromatography paper.',
    'Let the solvent rise and count the separated coloured spots. Different spots indicate separated colouring components.',
    'For example, two resolved spots show at least two separated components; one spot alone does not prove purity because components may fail to separate.'
], 'Report the number of resolved spots in the actual chromatogram; no fixed component count follows from the colour name.',
    'The sample\'s actual chromatogram is required to give its component count.',sources=['imperial_chromatography'])
add('ch05_beyond_6',[
    'Put impure water in a pot and place a small clean collecting cup on a support above the water level.',
    'Cover the pot with an inverted lid and keep the lid cool with ice or cold water. Heat the water gently.',
    'Water vapour condenses on the cool lid and drips into the collecting cup; non-volatile dissolved substances remain in the pot.'
], 'A pot, raised collecting cup and cooled inverted lid form a simple distillation setup.')
add('ch05_beyond_7',[
    'States of Matter: Basics — use heating and cooling to compare the arrangement and motion of particles in solids, liquids and gases.',
    'Concentration — for an unsaturated solution, adding dissolved solute or evaporating water increases concentration; adding water decreases it.',
    'At saturation, additional solute remains undissolved. Use the linked controls to check these textbook predictions.'
], 'Explore particle motion and changes of state; compare dilution, concentration and saturation without inventing a simulation reading.',sources=['phet_states','phet_concentration'])
add('ch05_quest_prompt1',[
    'A complete substitute would need to transport gases and nutrients, support defence and clotting, and be compatible with different patients.',
    'Research substitutes aim to replace particular functions, such as oxygen transport or platelet action; these are not the same as reproducing every function of whole blood.'
], 'Creating artificial blood that performs every function for all patients remains a research challenge; replacing one blood function is only a partial solution.',sources=['nih_blood','nih_platelets'])

# Chapter 6: correct theoretical conclusions; measurements remain explicitly unfilled.
add('ch06_act_1_4',[
    'Release the coins from the same rubber-band stretch C in all three trials.',
    'Friction slows the coins after they leave the band and brings them to rest. Measure each stopping distance from C in centimetres.'
], 'Trial distances: d₁ = [ ] cm, d₂ = [ ] cm, d₃ = [ ] cm; the gradual slowing is due to friction.',
    'Three actual stopping distances are required and have not been supplied.')
add('ch06_act_1_5',[
    'Keep the coins and rubber-band stretch the same as on the wooden surface.',
    'For the smoother laminated surface, the expected result is less friction, a slower decrease in speed and a longer stopping distance.'
], 'Expected: the coins travel farther and slow more gradually on the laminated surface; compare using your trials.')
add('ch06_act_1_6',[
    'Repeat with the same release on polished marble or tile.',
    'Expected: a smoother surface gives smaller friction and a longer stopping distance than the rougher surface.'
], 'Friction depends on the nature of the surfaces; lower friction gives a slower decrease in velocity and a greater stopping distance.')
add('ch06_act_2_3',[
    'The reading just before the block starts sliding measures the limiting static friction.',
    'When the block moves at constant velocity, its net force is zero and the horizontal pull equals the opposing friction.'
], 'At constant velocity, Fnet = 0 and Fpull = Ffriction. Record the measured spring-balance reading in N.',
    'The actual force reading in newtons is required; no measurement is supplied.',sources=['ncert_friction'])
add('ch06_act_2_4',[
    'Use the same block and repeat the spring-balance measurement on each of the remaining surfaces.',
    'Record both the force needed to start sliding and the force during steady sliding, using newtons.'
], 'Record each surface and its measured spring-balance readings in N.',
    'The three surface-specific force measurements are not supplied.')
add('ch06_act_2_5',[
    'Different surfaces produce different frictional forces, so the spring-balance readings are expected to differ.',
    'For otherwise comparable trials, the smallest friction reading corresponds to the greatest stopping distance, and the largest reading to the shortest.'
], 'Expected comparison: smaller friction → smaller balance reading and longer stopping distance; larger friction → the reverse.')
add('ch06_act_3_4',[
    'Measure the combined mass of the cup and its contents with the weighing scale.',
    'Convert grams to kilograms when using SI force calculations: mass in kg = mass in g ÷ 1000.'
], 'Mass of cup and contents, mc = [measured value] kg.',
    'The mass of the actual cup and contents requires a measurement.')
add('ch06_act_3_5',[
    'Keep the start line and end position visible in a slow-motion video.',
    'Release the cart from rest and record until it reaches the pipe; use the video\'s original-time scale for the timing.'
], 'Record the release-to-arrival video, then obtain the elapsed time from its timestamps.',
    'No physical experiment video has been supplied or recorded.')
add('ch06_act_3_6',[
    'Read the release time and arrival time on the original-time scale of the recording.',
    'Subtract: T₁ = tarrival − trelease; express the result in seconds.'
], 'T₁ = tarrival − trelease = [measured value] s.',
    'The actual release and arrival timestamps are absent.')
add('ch06_act_3_7',[
    'Double the mass of the cup and contents and release the cart over the same distance.',
    'Record T₂ = tarrival − trelease in seconds. Increased pulling force is expected to produce increased acceleration.'
], 'T₂ = [measured value] s for the second trial; compare T₂ with T₁.',
    'The second trial\'s measured elapsed time is absent.')
add('ch06_act_3_analysis_1',[
    'For each trial starting from rest over the same distance: s = ½a₁T₁² = ½a₂T₂².',
    'Therefore a₁/a₂ = T₂²/T₁². Insert the measured times to obtain the experimental ratio.',
    'For fixed mass, a larger net force gives a larger acceleration; do not assume that doubling the hanging cup\'s mass exactly doubles the cart\'s net force.'
], 'a₁/a₂ = T₂²/T₁²; the numerical ratio needs the measured times.',
    'The question explicitly requests substitution of measured T₁ and T₂, which are not supplied.')
add('ch06_act_4_2',[
    'Weigh the cart together with the objects inside it, rather than the added objects alone.',
    'Record the total moving mass in kilograms.'
], 'Total mass of loaded cart, M = [measured value] kg.',
    'The loaded cart\'s mass is not supplied.')
add('ch06_act_4_3',[
    'Repeat the release-from-rest video and timing over the same distance, using the changed cart mass.',
    'Keep the pulling arrangement the same and record the new elapsed time in seconds.'
], 'New elapsed time = arrival time − release time = [measured value] s.',
    'The repeated video\'s actual timing is not supplied.')
add('ch06_act_4_analysis_1',[
    'For equal distance from rest, a₁/a₂ = T₂²/T₁².',
    'For equal net force, a = Fnet/M, so a₁/a₂ = M₂/M₁. If the total mass doubles, the ideal acceleration halves.'
], 'At fixed net force, acceleration is inversely proportional to total mass; obtain the experimental ratio from the measured times.',
    'The measured acceleration ratio needs the trial times; the symbolic law and conditional doubling result are supplied.')
add('ch06_act_6_4',[
    'Repeat the pulls at several strengths and compare the two spring balances.',
    'Expected: the two balances show equal magnitudes for each pull, although the magnitude changes when the pull changes.'
], 'The predicted result is equal-magnitude forces in opposite directions, in agreement with Newton\'s third law; compare with your readings.')
add('ch06_pp_2',[
    'In the textbook\'s intended comparison, the tilt is caused by an unbalanced turning effect.',
    'The player producing the larger turning effect in the direction of the tilt gains the advantage. Figure 6.9 does not specify which labelled player pushes towards the viewer.'
], 'The turning effects are unbalanced; selecting R or S requires a direction cue not shown in the supplied figure.',
    'The front/back force direction cannot be assigned to R or S from the supplied labelled figure.')
add('ch06_beyond_1',[
    'For the same dry surfaces, greater normal pressing force generally increases friction.',
    'The limiting static friction just before sliding is generally greater than the friction during sliding.',
    'Rolling resistance is usually much smaller than sliding friction; wheels therefore reduce the force required to move loads.'
], 'Infographic: pressing harder → more friction; limiting static friction > sliding friction; rolling resistance is usually smaller.',sources=['ncert_friction'])
add('ch06_beyond_2',[
    'Keep the magnets, initial separation and surface the same. For each trial, measure each car\'s total mass, stopping distance and travel time.',
    'Equal-mass cars under comparable conditions are expected to move equal distances in opposite directions; actual equality must be checked.',
    'Plot total mass in kg on the x-axis and measured distance in m on the y-axis, with separate points for each car. The attached graph is a blank template.',
    'The chapter prints Fig. 6.32 here, but the toy cars are drawn in Fig. 6.31.'
], 'Plot the measured (mass, distance) pairs; no numerical trend or measured graph can be given without the experiment.',
    'No masses, distances or times are supplied; the graph template contains no invented data points.')
add('ch06_beyond_4',[
    'Newton\'s Principia (1687) presents three laws as the basis of a mathematical account of motion.',
    'First: a body maintains rest or uniform straight-line motion unless a net force changes it. Second: force changes momentum; for constant mass, Fnet = ma.',
    'Third: interacting bodies exert equal-magnitude, opposite forces. Newton used these principles to analyse motion, including orbital motion.'
], 'The Principia unifies the analysis of motion using inertia, change of momentum by force, and equal-and-opposite interaction forces.',sources=['principia_context'])

# Chapter 7: symbolic answers, explicitly labelled models, and the recovered textbook figure.
add('ch07_think_1',[
    'Assume the child starts from rest, slides without friction and drops vertically by h.',
    'Conservation of mechanical energy gives mgh = ½mv², hence v = √(2gh).'
], 'v = √(2gh) m s⁻¹ when h is in metres and g in m s⁻²; no numerical height is supplied.')
add('ch07_think_3',[
    'For release from rest with negligible friction, v = √(2gh), where h is the vertical drop.',
    'The greatest vertical drop gives the greatest final speed. Equal drops give equal speeds even if slide shapes differ.'
], 'Choose the slide with the greatest vertical drop; the drawing has no measured heights to establish a reliable labelled ranking.',
    'The source does not establish the slides\' relative physical heights or friction sufficiently for a unique labelled answer.')
add('ch07_intext_21',[
    'Example: a model crane can combine a pivoted boom acting as a lever with a pulley that guides the lifting rope.',
    'The lever changes the effort needed through its arm lengths; the pulley changes the pull\'s direction. Identify these parts in the machine you observe.'
], 'A crane with a pivoted boom and lifting pulley combines a lever and a pulley; this is an illustrative example.')
add('ch07_pp_9',[
    'A winding road increases the distance L travelled to gain the same vertical height h, making the slope gentler.',
    'Ignoring friction, the required uphill force is F = mgh/L, so a longer gentle slope requires less force; the work mgh remains the same.'
], 'Hill roads wind in gentle slopes to reduce the uphill force needed over a longer distance.')
add('ch07_act_3_2',[
    'During a slow, steady vertical lift, acceleration is approximately zero.',
    'The balance reading is therefore the cart\'s weight: Fvertical = mg.'
], 'Fvertical = mg N, with m in kg and g in m s⁻²; record the actual balance reading.',
    'The cart\'s mass or measured spring-balance reading is not supplied.')
add('ch07_act_3_3',[
    'For an ideal incline of length L and height h, steady uphill motion requires F = mgh/L.',
    'Since L > h, the expected effort is less than mg; compare the measured readings, allowing for friction.'
], 'Expected: the inclined-plane reading is smaller than the vertical-lift reading when friction is sufficiently small.')
add('ch07_act_3_4',[
    'Reducing the slope for the same rise increases the distance L along the incline.',
    'Ignoring friction, F = mgh/L decreases as L increases.'
], 'A gentler incline requires less effort over a longer distance; its ideal work remains mgh.')
add('ch07_act_4_3',[
    'Let the eraser weight be We, the stapler weight Ws, and their perpendicular lever arms de and ds.',
    'One eraser lifts the stapler if We de > Ws ds; if this is insufficient, add another eraser and compare the turning effects again.'
], 'Whether one or two erasers are needed depends on the actual weights and lever arms.',
    'The real stapler/eraser weights and arm lengths are unspecified.')
add('ch07_act_5_5',[
    'Neglecting pan mass, equal coin weights cancel from the balance relation.',
    'With one coin on the left and two on the right: L₁ = 2L₂, so L₂ = L₁/2.'
], 'The heavier pan balances at half the lighter pan\'s arm length; measure and record L₂ in cm.',
    'An absolute distance in centimetres requires the actual measured L₁ and L₂.')
add('ch07_act_5_6',[
    'For one coin on the left and n equal coins on the right, L₂ = L₁/n, neglecting pan mass.',
    'Four coins: L₂ = L₁/4. Eight coins: L₂ = L₁/8.'
], 'Predicted right arms: L₁/4 for four coins and L₁/8 for eight coins; record the measured distances in cm.',
    'The requested actual distances are not supplied; symbolic predictions do not replace measurements.')
add('ch07_act_5_7',[
    'Ideal table, neglecting pan mass: (n₁, n₂, L₁, L₂) = (1,1,L,L), (1,2,L,L/2), (1,4,L,L/4), (1,8,L,L/8).',
    'In every row, n₁L₁ = n₂L₂ = L. Replace the symbolic lengths with the measured centimetre values in your observation table.'
], 'Ideal products n₁L₁ and n₂L₂ are equal; the actual observation table needs measured lengths.',
    'Table 7.1 asks for experimental centimetre readings that are absent.')
add('ch07_act_5_analysis_1',[
    'With identical coins and negligible pan mass, W₁ = n₁mg and W₂ = n₂mg.',
    'Balanced turning effects give W₁L₁ = W₂L₂, hence n₁L₁ = n₂L₂.'
], 'A lever balances when load × load arm = effort × effort arm; here n₁L₁ = n₂L₂.')
add('ch07_ex_4',[
    '(i) Truck uphill: chemical energy of fuel → mechanical energy (kinetic and gravitational potential), with heat losses. (ii) Watch spring: elastic potential → kinetic.',
    '(iii) Photosynthesis: light → chemical. (iv) Dam water: gravitational potential → kinetic.',
    '(v) Matchstick: chemical → heat and light. (vi) Firecracker: chemical → heat, light, sound and kinetic.',
    '(vii) Microphone: sound → electrical signal. (viii) Glowing bulb: electrical → light and heat. (ix) Solar panel: light → electrical.'
], 'The principal energy transformations for all nine situations are listed above.',sources=['ncert_energy','ncert_microphone','doe_solar'])
add('ch07_ex_6',[
    'Let H be the height of the 10th floor and t the first lift time: E₁ = mgH and P₁ = mgH/t.',
    'If the comparison is of two lifts from ground level, the second rise is 2H in 2t: E₂ = 2E₁ and P₂ = P₁.',
    'If “then raises” means continuing from the 10th to the 20th floor, the second rise is H in 2t: E₂ = E₁ and P₂ = P₁/2.'
], 'Ground-level comparison: twice the energy, same average power. Sequential 10th-to-20th lift: same additional energy, half the average power.',
    'The starting floor of the second lift is ambiguous in the question; both interpretations are given explicitly.')
add('ch07_beyond_1',[
    'Stretching the rubber band stores elastic potential energy, which becomes kinetic energy of the refill on release.',
    'Keeping the refill, launch direction and other conditions the same, greater stretch generally gives a greater travel distance.'
], 'Expected qualitative relationship: greater stretch → more stored energy → a longer travel distance; measure trials to find the numerical relationship.')
add('ch07_beyond_2',[
    'Example model: balance a ruler on a pencil fulcrum, with an effort arm twice as long as the load arm.',
    'Ideally, effort × effort arm = load × load arm, giving effort = load/2 and theoretical MA = 2.',
    'Lift a small load and measure both forces in N. Actual MA = measured load ÷ measured effort; distinguish it from the ideal value.'
], 'For the example lever, theoretical MA = 2; the measured MA must be calculated from the actual load and effort.',
    'No measured load/effort values are available for the student\'s constructed machine.')
add('ch07_beyond_3',[
    'In Energy Skate Park, compare mass, starting height and friction one at a time.',
    'At the same height and speed, increasing mass increases both U = mgh and K = ½mv². Increasing starting height increases initial potential energy.',
    'Without friction, K + U stays constant; with friction, mechanical energy is transferred to thermal energy. Compare the energy bars to check these predictions.'
], 'Energy changes between kinetic, potential and thermal forms; total energy is conserved for the complete system.',sources=['phet_energy'])

# Chapter 8: researched extensions stay at the chapter's conceptual level.
add('ch08_intext_16',[
    'Dhruva is an indigenously built research reactor at BARC, Trombay, Mumbai, and a national facility for neutron-beam research.',
    'Its neutrons help scientists study the structure and properties of materials; the reactor also supports radioisotope production.',
    'The chapter connects such research with drug molecules, battery electrodes, superconductors and alloys.'
], 'Dhruva supports neutron-scattering studies of materials and production of radioisotopes at BARC.',sources=['barc_dhruva'])
add('ch08_beyond_2',[
    'Healthcare: radioisotopes such as cobalt-60 and iodine-131 are used in treatments discussed in the chapter.',
    'Energy: uranium-235 is a nuclear-reactor fuel. Agriculture: BARC uses radiation-induced mutations and breeding to develop improved crop varieties.',
    'Technology: studying atomic arrangements using neutron scattering helps develop medicines, battery materials and alloys.'
], 'Atomic and nuclear properties have applications in healthcare, nuclear energy, crop improvement and materials technology.',sources=['barc_agriculture'])
add('ch08_beyond_4',[
    'Open activities/atomic-models.html for the prepared offline animation; select Thomson, Rutherford or Bohr and use Play/Pause.',
    'Compare electrons embedded in positive charge, a small positive nucleus with mostly empty space, and allowed energy levels.',
    'The attached comparison diagram and animation are schematic, not to scale. Present the animation in class and explain each model.'
], 'A textbook-aligned atomic-model animation is supplied in activities/atomic-models.html; classroom presentation is the student\'s activity.')
add('ch08_beyond_5',[
    'After viewing, record (1) the film title and main idea; (2) its explanation of atomic structure and models.',
    'Record (3) the scientists actually mentioned and their contributions; (4) your most interesting part and a question you still have.',
    'Model background: Thomson — electron and embedded-electron model; Rutherford — small positive nucleus; Bohr — allowed energy levels; Chadwick — neutron. Include only those covered in the selected film.'
], 'Report: title/topic [ ]; structure/models [ ]; scientists/contributions [ ]; most interesting part and remaining question [ ].',
    'The film choice and personal viewing response are not supplied; a background guide cannot truthfully replace them.')
add('ch08_beyond_7',[
    'Rutherford Scattering: compare the nuclear and plum-pudding models. The nuclear model explains mostly straight alpha-particle paths with a few large deflections.',
    'Isotopes and Atomic Mass: change neutron number while keeping proton number fixed, then change isotope proportions in a mixture.',
    'The element remains the same when only neutron number changes; mass number changes. A larger proportion of a heavier isotope increases average atomic mass.'
], 'Use the simulations to compare scattering, isotopes and weighted-average atomic mass; no invented session measurements are included.',sources=['phet_rutherford','phet_isotopes'])

def load(path):return json.loads(path.read_text(encoding='utf8'))
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

# The checker-listed corrections are replayed as the current authorized target on resume.
# The repair itself is applied by testing_repair.py only after verifying exact before values.
repair_list=ROOT/'reports/testing_review_mismatches.json'
if repair_list.exists():
    for row in load(repair_list)['mismatches']:
        if row['qid'] not in R:raise RuntimeError('Checker repair outside the authorized revision scope.')
        for field in ['solution_steps','final_answer','flags']:R[row['qid']][field]=row['corrected'][field]
        R[row['qid']]['defer_reason']=None if not row['corrected']['flags'] else R[row['qid']]['defer_reason']

def revise():
    assets=load(ROOT/'generator/testing_asset_ids.json')
    research=load(ROOT/'reports/research_sources.json')
    source_ids={s['source_id'] for s in research['sources']}
    assert all(set(r['research_sources'])<=source_ids for r in R.values())
    baseline_qids=set()
    for ch in range(5,9):
        baseline=load(ROOT/f'reports/baseline/output/ch{ch:02d}/solutions.json')
        baseline_qids.update(q['qid'] for s in baseline['sections'] for q in s['questions'] if q['flags'])
    assert set(R)==baseline_qids, 'Only the explicit original 54 deferred records may be revised.'
    config=load(ROOT/'config.json');config.update(source_policy=POLICY,source_policy_authorization='User explicitly authorized research on 2026-10-02; textbook alignment remains mandatory.');write(ROOT/'config.json',config)
    journal_path=ROOT/'reports/testing_revision_log.json'
    journal=load(journal_path) if journal_path.exists() else {'revision':'testing_v1','authorized_scope':sorted(R),'baseline_commit':'b2b49fb79b813a4a12fd2b0e0f2a2edea4e6b43f','research_ledger_sha256':sha(ROOT/'reports/research_sources.json'),'changes':[]}
    for ch in range(5,9):
        folder=ROOT/f'output/ch{ch:02d}';doc=load(folder/'solutions.json');flat=[q for s in doc['sections'] for q in s['questions']]
        baseline=load(ROOT/f'reports/baseline/output/ch{ch:02d}/solutions.json');old={q['qid']:q for s in baseline['sections'] for q in s['questions']}
        expected=copy.deepcopy(doc);target={q['qid']:q for s in expected['sections'] for q in s['questions']}
        selected=[q['qid'] for q in flat if q['qid'] in R]
        for qid in selected:
            q=target[qid];r=R[qid]
            q.update({k:copy.deepcopy(r[k]) for k in ['solution_steps','final_answer','flags']})
            if qid in assets:
                field='question_images' if qid=='ch07_pp_9' else 'solution_images'
                q[field]=list(dict.fromkeys([*q[field],assets[qid]]))
        for q in flat:
            allowed=(old[q['qid']],target[q['qid']]) if q['qid'] in R else (old[q['qid']],)
            if q not in allowed:raise RuntimeError(f'Unexpected prior edit: {q["qid"]}; revision resume refuses to overwrite it.')
        st=load(folder/'status.json')
        if st.get('testing_revision')=='testing_v1' and st.get('revision_completed_questions')==len(selected) and doc==expected:continue
        st.update(status='revision_generating',testing_revision='testing_v1',baseline_retries_used=1,revision_retries_used=st.get('revision_retries_used',0),revision_total_questions=len(selected),revision_completed_questions=0)
        byid={q['qid']:q for q in flat}
        for start in range(0,len(selected),5):
            batch=selected[start:start+5]
            for qid in batch:
                before=copy.deepcopy(old[qid]);byid[qid].clear();byid[qid].update(copy.deepcopy(target[qid]))
                if not any(row['qid']==qid for row in journal['changes']):
                    journal['changes'].append({'qid':qid,'chapter':ch,'before':before,'after':copy.deepcopy(target[qid]),'research_sources':R[qid]['research_sources'],'defer_reason':R[qid]['defer_reason'],'changed_at':now()})
            write(folder/'solutions.json',doc)
            human=[{'qid':q['qid'],'flags':q['flags'],'reason':R[q['qid']]['defer_reason'] or 'Awaiting revision of original deferred record.','source_insufficient':True,'classification':'source_ambiguity' if q['qid'] in ['ch06_pp_2','ch07_think_3','ch07_ex_6'] else 'student_observation_or_personal_input'} for q in flat if 'uncertain' in q['flags']]
            pending=[{'qid':q['qid'],'flags':q['flags'],'reason':'Source image still awaiting the authorized revision.'} for q in flat if 'image_required' in q['flags']]
            write(folder/'human_review.json',human);write(folder/'pending_images.json',pending)
            st.update(revision_completed_questions=min(start+5,len(selected)),flagged_count=sum(bool(q['flags']) for q in flat),updated_at=now())
            write(folder/'status.json',st);write(journal_path,journal)
            log(ch,f'testing-{start//5+1}',f'Authorized five-record revision checkpoint: {", ".join(batch)}; preserved all unlisted records.')
        st.update(status='revision_ready_for_semantic_review',solutions_sha256=sha(folder/'solutions.json'),human_review=human,has_deferred_human_review=bool(human),updated_at=now());write(folder/'status.json',st)
        log(ch,'testing-complete','Textbook-aligned revision complete; awaiting independent comparison before ready_for_check.')
    write(ROOT/'reports/testing_answer_basis.json',{'policy':POLICY,'research_ledger_sha256':sha(ROOT/'reports/research_sources.json'),'records':[{'qid':qid,'basis':'primary_research_and_textbook' if r['research_sources'] else 'supplied_textbook_or_explicit_symbolic_model','research_sources':r['research_sources'],'defer_reason':r['defer_reason']} for qid,r in R.items()]})
    print('Revised the 54 authorized records, chapter by chapter, with five-record checkpoints.')

if __name__=='__main__':revise()
