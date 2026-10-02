from common import *
from registry import link, graph, active_question_links
import sqlite3

text=raw(8)
ids=json.loads((ROOT/'generator/ch08_image_ids.json').read_text(encoding='utf-8'))
sections=[]
REVIEWED_TEXT_QIDS={
    'ch08_think_1','ch08_think_2','ch08_intext_6','ch08_intext_7',
    'ch08_intext_17','ch08_intext_30',*[f'ch08_beyond_{n}' for n in range(1,7)]
}

def section(sid,title):
    s={'section_id':sid,'title':title,'questions':[]};sections.append(s);return s

def add(s,num,start,end,steps,final,pages,suffix=None,flags=None,figures=None,numerical=False):
    def locate(anchor,at):
        pattern=r'[\s\x07]+'.join(re.escape(part) for part in re.split(r'\s+',anchor.strip()))
        match=re.search(pattern,text[at:])
        if not match:raise ValueError(f'Source anchor missing: {anchor!r}')
        return at+match.start(),at+match.end()
    a,after=locate(start,0);b=locate(end,after)[0]
    q=record(8,s['section_id'],num,a,b,steps,final,pages=pages,suffix=suffix,flags=flags,figures=figures,numerical=numerical)
    q['question_text']=re.sub(r'(?:Exploration\|Grade 9\s+\d+|\d+\s+Journey Inside the Atom)','',q['question_text']).replace('\x07','').strip()
    if q['qid'] in REVIEWED_TEXT_QIDS:
        q['question_text']=re.sub(r'\s+y$','',q['question_text'])
        q['question_text']=re.sub(r'\by\b','•',q['question_text']).replace('\x8a','•')
    s['questions'].append(q);return q

s=section('think','Think It Over')
add(s,'—','Are atoms the smallest','Why do electrons',
    ['The supplied chapter identifies electrons, protons and neutrons as subatomic particles.'],
    'No; atoms contain smaller subatomic particles.',[1],suffix='1')
add(s,'—','Why do electrons not fall','Why did scientists',
    ['In Bohr’s model, an electron in an allowed stationary shell has constant energy.','It does not lose energy while moving in that shell, so it does not spiral into the nucleus.'],
    'Bohr’s stationary-state postulate explains stability within his model.',[1],suffix='2')
add(s,'—','Why did scientists keep modifying','141 Journey Inside the Atom',
    ['New experiments supplied evidence that earlier models could not explain.'],
    'Scientists revised atomic models to explain new experimental evidence.',[1],suffix='3')

s=section('intext','In-text questions and learning prompts')
items=[
('Take a closer look at the picture','These atoms are so tiny',
 ['The house and the human body both lead through their constituent structures to atoms in the picture.'],
 'Both living beings and non-living things are ultimately made of atoms.',[1]),
('Is an atom truly the smallest','Scientists, too,',
 ['Electrons, protons and neutrons are smaller components of atoms.'],
 'An atom can be divided into subatomic components.',[1]),
('If so, what are their constituents','Let us examine',
 ['Protons and neutrons occupy the nucleus; electrons are arranged around it.'],
 'Atoms contain a nucleus of protons and neutrons surrounded by electrons.',[1]),
('What is everything made up of?','Acharya Kanada suggested',
 ['The source traces this question from philosophical atomic ideas to the experimental study of atoms.'],
 'Matter is made up of atoms.',[2]),
('You may be wondering how Dalton’s idea','Following Dalton’s theory',
 ['Discovery of electrons showed that atoms have smaller components.','Scattering revealed a nucleus; Bohr introduced fixed energy levels. Later evidence led to further models.'],
 'Atomic models developed as new experiments revealed atomic structure.',[2]),
('What are atoms made up of','What would atoms look like',
 ['The three subatomic particles described are electrons, protons and neutrons.'],
 'Atoms are made up of electrons, protons and neutrons.',[2]),
('What would atoms look like','What makes the atoms',
 ['The source models show a tiny dense nucleus with electrons around it and mostly empty space.','Their colours are illustrative; the later model describes electron clouds rather than fixed paths.'],
 'A tiny nucleus is surrounded by electrons; models represent structure rather than an ordinary coloured object.',[2]),
('What makes the atoms of one element','8.2 A Short Historical Journey',
 ['The number of protons is the atomic number Z and fixes the identity of an element.'],
 'Atoms of different elements have different numbers of protons.',[2]),
('When J. J. Thomson discovered','To solve this,',
 ['Thomson proposed a sphere of positive charge with negative electrons embedded throughout it.','Equal total positive and negative charges make the atom neutral.'],
 'In Thomson’s model, positive charge is spread throughout a sphere containing electrons.',[3]),
('In 1897, J. J. Thomson studied','Electron Positive sphere',
 ['Cathode rays move from the negative cathode towards the positive anode.','Study of the rays showed streams of negatively charged particles much lighter than atoms, later called electrons.'],
 'The cathode-ray experiment revealed electrons as subatomic components.',[3]),
('You may be wondering, how does Bohr’s model','Bohr addressed this',
 ['Bohr postulated allowed stationary states. An electron’s energy remains constant while it moves in one of these shells.'],
 'Electrons in stationary states do not lose energy and collapse into the nucleus.',[7]),
('Why are Bohr’s shells called K','The naming came',
 ['Barkla called the first observed X-ray series K, leaving earlier letters for possible earlier series.','Bohr adopted this notation for shells.'],
 'The K, L, M, N names came from the earlier X-ray notation.',[7]),
('8.3 What Components Contribute','However, something puzzling',
 ['Most atomic mass is concentrated in the nucleus. Electron mass is negligible for the chapter’s mass calculations.'],
 'Protons and neutrons contribute almost all of an atom’s mass.',[8]),
('However, something puzzling appeared','8.3.1 Discovery of the Neutron',
 ['Helium has two protons but about four times the mass of ordinary hydrogen.','The additional nuclear mass is accounted for by neutral neutrons; helium has two protons and two neutrons.'],
 'Neutrons add mass to the nucleus without adding electrical charge.',[8]),
('You may wonder that since all the protons','Think of it this way',
 ['Protons repel each other because they carry the same positive charge.','The supplied explanation describes neutrons and the nuclear force helping bind the nucleus.'],
 'The nuclear force binds the nuclear particles; neutrons help hold the nucleus together.',[8]),
('Research and explore more about Dhruva!','India\'s Scientific Contributions',
 ['The supplied page identifies Dhruva as a reactor used by BARC for neutron-scattering experiments.','It describes studies of drug molecules, battery electrodes, superconductors and alloys. Further requested research is not supplied.'],
 'Dhruva supports neutron-scattering research at BARC; additional researched details require another supplied source.',[9],['uncertain']),
('John Dalton realised the need','8. Imagine you are a scientist',
 ['Dalton used pictorial symbols; later alphabetic symbols made communication simpler.','The first letter is capitalised and a second letter, if present, is lowercase: H, Al and Co.','Some symbols come from other names, such as Fe from ferrum. Table 8.2 gives the source examples.'],
 'Standard element symbols help scientists communicate consistently across languages.',[9,10]),
('Can you now say that elements','8.6 Mass Number',
 ['The atomic number Z is the number of protons and uniquely identifies an element.','Figure 8.10 and Table 8.3 show lithium with 3 protons and 4 neutrons.'],
 'Yes; atomic number identifies the element. Lithium has 3 protons, 4 neutrons and Z = 3.',[11]),
('In the standard notation for an atom','So far, you know',
 ['Write the mass number A at the upper left and atomic number Z at the lower left of the element symbol.','For ¹²₆C, A = 12 and Z = 6; the neutral atom has 6 protons, 6 neutrons and 6 electrons.'],
 'Carbon is written ¹²₆C; A = 12, Z = 6.',[11]),
('8.7 How Are Electrons Distributed','Bohr and Bury suggested',
 ['The maximum capacity of shell n is 2n²: K holds 2, L holds 8 and M holds 18.','The outermost shell holds at most 8 electrons, except K, which holds at most 2.','Fill shells stepwise from the nucleus outward.'],
 'Use the Bohr–Bury capacity and filling rules; for the first eighteen elements the configurations are shown in Table 8.4.',[12]),
('Helium contains two protons','8.7.1 Building up atoms',
 ['Helium has 2 electrons. K is the first shell and can accommodate exactly 2 electrons.'],
 'Both helium electrons occupy the K-shell: configuration 2.',[12]),
('Let us create two-dimensional','Na Mg Al Si',
 ['Add one electron for each increase of 1 in atomic number, filling the allowed shells.','H: 1; He: 2; Li: 2,1; Be: 2,2; B: 2,3; C: 2,4; N: 2,5; O: 2,6; F: 2,7; Ne: 2,8.','Na: 2,8,1; Mg: 2,8,2; Al: 2,8,3; Si: 2,8,4; P: 2,8,5; S: 2,8,6; Cl: 2,8,7; Ar: 2,8,8.'],
 'The supplied Figure 8.11 shows the eighteen required 2-D atomic structures; Table 8.4 gives their electron counts.',[12,13]),
('For example, in H2O','These examples show',
 ['In NH₃, one nitrogen atom combines with 3 hydrogen atoms.','In MgCl₂, one magnesium atom combines with 2 chlorine atoms.'],
 'Combining capacities: nitrogen 3; magnesium 2.',[14]),
('Can you predict what happens','Examine Table 8.4.',
 ['Atoms with a complete octet, or a complete K-shell of 2 electrons, already have a stable outer shell.'],
 'They are largely unreactive and generally do not gain or lose electrons; their valency is 0.',[14]),
('Examine Table 8.4. Add one more column','You have learnt that all the atoms',
 ['Use the chapter’s usual octet/duplet rule for the common valencies requested.','H 1; He 0; Li 1; Be 2; B 3; C 4; N 3; O 2; F 1; Ne 0.','Na 1; Mg 2; Al 3; Si 4; P 3; S 2; Cl 1; Ar 0.'],
 'Add the common valencies listed above to Table 8.4.',[14]),
('You have learnt that all the atoms of an element','Grade 8 Curiosity Chapter 7',
 ['Atoms of the same element can have different neutron counts: these are isotopes.','Their atomic number and electronic configuration remain the same, but their mass numbers differ.','Their chemical properties are similar; their physical properties can differ.'],
 'No; neutron counts can differ among isotopes of the same element.',[14,15]),
('Let us take hydrogen as an example.','Fig. 8.12:',
 ['All three neutral hydrogen isotopes have atomic number 1, so each has 1 electron.'],
 'Protium, deuterium and tritium each have 1 electron.',[15]),
('The chemical properties of isotopes are similar. Do you','It is so because',
 ['Isotopes have the same number of electrons and the same electronic configuration, including the valence electrons.'],
 'Their chemical properties are similar because their electronic configurations are the same.',[15]),
('Similarly, carbon has three isotopes','Carbon – 12',
 ['Each carbon isotope has Z = 6, hence 6 protons and 6 electrons.','Number of neutrons = A − Z: 12 − 6 = 6; 13 − 6 = 7; 14 − 6 = 8.'],
 '¹²₆C, ¹³₆C and ¹⁴₆C have 6, 7 and 8 neutrons respectively.',[15]),
('Some isotopes have special properties','A. Average atomic mass',
 ['²³⁵₉₂U: fuel in nuclear reactors for electricity generation.','⁶⁰₂₇Co: cancer radiation treatment; ¹³¹₅₃I: treatment of goitre and thyroid cancer, as listed in the source.','¹⁴₆C: determining the age of ancient fossils and artefacts.'],
 'The source describes isotope uses in electricity generation, healthcare and dating old materials.',[16]),
('Chlorine occurs in nature in two isotopic forms','If the atomic mass of a natural element',
 ['An individual atom is one isotope, with the given mass 35 u or 37 u.','In the given ratio 3:1, weighted average = (35 × 3 + 37 × 1)/4 = 35.5 u.'],
 'Individual isotope: 35 u or 37 u; the natural sample’s weighted average atomic mass is 35.5 u.',[16,17]),
('You have learnt that the two atoms','8.9.2 Isobars',
 ['Isobars have equal mass numbers A but different atomic numbers Z.','The source gives calcium, potassium and argon with A = 40 and Z = 20, 19 and 18 respectively.'],
 'Such atoms are called isobars.',[17]),
('Electron microscopes, such as Scanning','Fig. 8.15:',
 ['The supplied page describes STM images of surfaces with atomic-level detail.','It describes TEM images showing atomic arrangements inside very thin samples.'],
 'Atomic-level images can reveal surface atoms or arrangements within very thin materials.',[17]),
('As we end our journey into the structure','Ready to Go Beyond Electron microscopes',
 ['New observations showed limitations even in Bohr’s model.','The later model describes electron clouds: regions in which electrons are most likely to occur, rather than fixed Bohr paths.'],
 'The understanding of atomic structure is still developing; later models use electron clouds.',[17,18]),
]
numeric={14,18,19,20,21,22,23,25,27,29,31,32}
for n,item in enumerate(items,1):
    a,b,steps,final,pages,*extra=item
    q=add(s,'—',a,b,steps,final,pages,suffix=str(n),flags=extra[0] if extra else [],numerical=n in numeric)
    if n==19:q['question_text']=q['question_text'].replace('12 6 C','¹²₆C')
    if n==23:
        q['question_text']=q['question_text'].replace('H2O','H₂O').replace('NH3','NH₃').replace('MgCl2','MgCl₂')
    if n==29:
        q['question_text']=q['question_text'].replace('12 6 C','¹²₆C').replace('13 6 C','¹³₆C').replace('14 6 C','¹⁴₆C')
    if n==27:
        for plain,sup in [('1 1 H','¹₁H'),('2 1 H','²₁H'),('3 1 H','³₁H')]:q['question_text']=q['question_text'].replace(plain,sup)
    if n==30:
        for plain,sup in [('235 92 U','²³⁵₉₂U'),('60 27 Co','⁶⁰₂₇Co'),('131 53 I','¹³¹₅₃I'),('14 6 C','¹⁴₆C')]:
            q['question_text']=q['question_text'].replace(plain,sup)
    if n==22:
        q['solution_images']=[ids['8.11']];link(ids['8.11'],8,q['qid'],'solution')

s=section('pp','Pause and Ponder')
pp=[
('1. Suppose you made up','2. Could an orange',
 ['(i) The total negative charge exceeds the positive charge, so the model has a net negative charge.','(ii) Negative clay adds to the beads’ negative charge; it cannot balance them to represent a neutral atom.'],
 '(i) Net negative; (ii) the model would not be neutral.',[4]),
('2. Could an orange','3. Why did Thomson',
 ['Seeds distributed through pulp resemble electrons embedded in Thomson’s positive sphere.','The pulp and seeds do not actually represent the required balanced positive and negative electrical charges; the comparison only illustrates arrangement.'],
 'Yes, as a limited structural analogy; it does not reproduce atomic charges or actual atomic structure.',[4]),
('3. Why did Thomson','Pause and Ponder',
 ['The nature of cathode rays did not depend on the cathode material or the gas in the tube.'],
 'Electrons must be fundamental components present in atoms of every element.',[4]),
('4. What do you think would happen','5. Rutherford found',
 ['Negative particles would be attracted towards the positive nucleus, whereas positive α-particles are repelled.'],
 'Their paths would bend towards the nucleus rather than away from it; exact paths depend on the replacement particles.',[5]),
('5. Rutherford found','6. If you could ask',
 ['A large-angle reversal requires a concentrated dense positive centre.','Thomson’s spread-out positive charge could not explain sharply backscattered α-particles.'],
 'The result establishes a small dense nucleus and rules out uniformly spread positive charge.',[5]),
('6. If you could ask','Pause and Ponder',
 ['A source-based question can focus on the unexplained stability of atoms.'],
 'Example: How does your model prevent electrons from losing energy and falling into the nucleus?',[5]),
('7. Assertion (A): Rutherford concluded','Pause and Ponder',
 ['Rutherford placed most atomic mass in a tiny nucleus; Thomson described embedded electrons in a positive sphere.','Both statements are true, but the description of Thomson’s model does not explain Rutherford’s conclusion.'],
 'Option (ii): both A and R are true, but R is not the correct explanation of A.',[6]),
('8. Imagine you are a scientist','9. What problems',
 ['For a hypothetical student Mira, a classroom example is the name Mirium with symbol Mi.','The symbol uses a capital first letter and a lowercase second letter, following the writing conventions in the source.'],
 'Example: Mirium, Mi, named after Mira. This is a hypothetical proposal; IUPAC approval is required for an official name.',[10]),
('9. What problems','Pause and Ponder',
 ['Different symbols for the same element would cause confusion in formulae, records and international communication.'],
 'Scientists need standard recognised symbols to communicate clearly.',[10]),
('10. An atom with an atomic','11. The nucleus',
 ['Protons = Z = 26; a neutral atom has 26 electrons.','Neutrons = A − Z = 56 − 26 = 30.'],
 'Electrons 26; protons 26; neutrons 30.',[11]),
('11. The nucleus','12. An atom has',
 ['Neutrons = A − protons = 41 − 20 = 21.'],
 '21 neutrons.',[11]),
('12. An atom has','13. An atom',
 ['Mass number = protons + neutrons = 17 + 18 = 35.'],
 'Mass number 35.',[11]),
('13. An atom','151 Journey Inside the Atom',
 ['For the neutral atom, protons = electrons = 11.','Neutrons = 23 − 11 = 12.'],
 '12 neutrons.',[11]),
('14. Identify the number','15. Write the electronic',
 ['¹²₆C: configuration 2,4; ¹⁹₉F: 2,7; ²⁸₁₄Si: 2,8,4.'],
 '(i) 4; (ii) 7; (iii) 4 outermost-shell electrons.',[13]),
('15. Write the electronic','16. Solve this riddle',
 ['Fill K first, then L, then M according to the source rules.'],
 'Z = 12: 2,8,2; Z = 16: 2,8,6; Z = 18: 2,8,8.',[13]),
('16. Solve this riddle','Pause and Ponder',
 ['Z = 11 identifies sodium; neutrons = 23 − 11 = 12.','Example riddle: I have 6 protons and 6 neutrons. What element am I and what is my mass number? Answer: carbon, A = 12.'],
 'Sodium, Na, with 12 neutrons; an additional source-based riddle is given above.',[13]),
('17. Two different atoms','18. If a bromine',
 ['Both atoms have Z = 11. Their mass numbers are 11 + 12 = 23 and 11 + 13 = 24.'],
 'They are isotopes of the same element, sodium: Z = 11; A = 23 and 24.',[17]),
('18. If a bromine','Pause and Ponder',
 ['Use the weighted average: 79 × 49.7/100 + 81 × 50.3/100.','39.263 + 40.743 = 80.006 u.'],
 'Average atomic mass = 80.006 u.',[17]),
]
for n,(a,b,steps,final,pages) in enumerate(pp,1):
    q=add(s,str(n),a,b,steps,final,pages,numerical=n>=10)
    if n==13:q['question_text']=q['question_text'].replace('23A','²³A')
    if n==14:
        for plain,sup in [('12 6 C','¹²₆C'),('19 9 F','¹⁹₉F'),('28 14 Si','²⁸₁₄Si')]:q['question_text']=q['question_text'].replace(plain,sup)
    if n==18:q['question_text']=q['question_text'].replace('79 35 Br','⁷⁹₃₅Br').replace('81 35 Br','⁸¹₃₅Br')

s=section('ready','Ready to Go Beyond: Atoms across paper thickness')
q=add(s,'—','Can you calculate how many atoms','number of atoms ≈',
    ['Paper thickness = 0.1 mm = 10⁻⁴ m; atomic diameter ≈ 10⁻¹⁰ m.','Number across the thickness ≈ 10⁻⁴/10⁻¹⁰ = 10⁶.'],
    'About 1 million atoms across the paper’s thickness.',[5],suffix='1',numerical=True)
q['question_text']=q['question_text'].replace('If the diameter','Given: the diameter').replace('10–10 m','10⁻¹⁰ m').replace('10–4 m','10⁻⁴ m').rstrip(',')+'.'

s=section('scientist','Think as a Scientist')
q=add(s,'—','Observe Fig. 8.4 of the gold foil','Think as a Scientist',
    ['A thicker foil provides more chances for an α-particle to encounter a nucleus.','Expect a larger fraction to be deflected and a smaller fraction to pass straight through. Exact amounts are not supplied.','The linked schematic illustrates this qualitative comparison; its drawn paths are not numerical measurements.'],
    'Thicker foil: more chance of scattering and fewer undeflected particles, qualitatively.',[5],suffix='1',numerical=True)
foil_spec={'type':'thick_foil','comparison':['thin foil','thicker foil'],'source_figure':'8.4','qualitative':True,'prediction':'Greater thickness increases the chance of an encounter with a nucleus.','note':'Paths are illustrative, not measured counts.','avoid_nucleus_crossings':True,'nucleus_rows':{'thin':[[.9,1.9]],'thick':[[.9,1.9],[.62,1.9],[.9,1.9]]}}
q['solution_images']=[graph(8,q['qid'],foil_spec)]

s=section('whatif','What If …')
add(s,'—','an atom had no empty space?','Exploration|Grade 9 148',
    ['Most atomic volume is empty space in the model described.','Removing that empty space hypothetically would greatly reduce the volume occupied by the same amount of matter.'],
    'Objects would become much smaller; the question supplies no numerical size reduction.',[8],suffix='1')

s=section('ex','Revise, Reflect, Refine')
ex=[
('1. Choose the correct options','2. Which of the following',
 ['(i) Incorrect: the scattering experiment did not discover neutrons; Chadwick identified them later.','(ii) Correct: the observations contradicted a spread-out positive sphere and led to the nuclear model.','(iii) Correct: large deflections show a tiny dense centre containing positive charge and most mass.','(iv) Incorrect: scattering showed the nucleus; it did not demonstrate the motion of electrons around it.'],
 'Correct options: (ii) and (iii).',[19]),
('2. Which of the following','3. The composition',
 ['(i) Incorrect: electrons do not lose energy in allowed fixed shells.','(ii) Incorrect: the allowed shells have definite energies.','(iii) Correct: stationary-shell motion occurs without energy loss.','(iv) Incorrect: electrons cannot occupy regions between the allowed energy levels in Bohr’s model.'],
 '(i) Incorrect; (ii) incorrect; (iii) correct; (iv) incorrect.',[19]),
('3. The composition','4. What conclusion',
 ['X: Z = 18, A = 18 + 19 = 37; Y: Z = 17, A = 17 + 18 = 35; Z: atomic number 17, A = 17 + 20 = 37.','Y and Z have equal atomic numbers but different mass numbers. Z and X have equal mass numbers but different atomic numbers.'],
 '(i) Y and Z are isotopes. (ii) Z and X are isobars.',[19]),
('4. What conclusion','Revise, Reflect, Refine',
 ['The few sharply deflected or returning α-particles encountered a concentrated positive centre.'],
 'The positive part is a tiny dense central nucleus containing all the positive charge and most atomic mass.',[19]),
('5. Explain and arrange','6. Electrons move',
 ['Dalton: indivisible atoms; Thomson: electrons embedded in a positive sphere.','Rutherford: dense central nucleus; Bohr: electrons in fixed energy shells.'],
 'Chronological order: (iv) → (ii) → (iii) → (i).',[20]),
('6. Electrons move','7. Assertion',
 ['Electrons are negatively charged and the nucleus contains positively charged protons.','Opposite charges attract.'],
 'Electrical attraction towards the positive nucleus keeps electrons associated with the atom.',[20]),
('7. Assertion (A): The discovery of subatomic','8. Magnesium is essential',
 ['Discovering subatomic particles improved atomic models, so A is true.','Equal electron and proton counts make a neutral atom, so R is true; this equality does not explain the contribution of the discoveries.'],
 'Option (ii): both A and R are true, but R is not the correct explanation of A.',[20]),
('8. Magnesium is essential','9. Find the following',
 ['Protons = Z = 12; neutrons = A − Z = 24 − 12 = 12.','A neutral atom has 12 electrons: K = 2, L = 8, M = 2.','The Mg panel in the supplied Figure 8.11 illustrates this arrangement and is reused as the solution diagram.'],
 '(i) 12 protons; (ii) 12 neutrons; (iii) 12 electrons; configuration 2,8,2.',[20]),
('9. Find the following','Fig. 8.17 (a)',
 ['Count the dots in each supplied diagram: (a) 2,1; (b) 2,5; (c) 2,8,3; (d) 2,7.','(a) Lithium, Li: electrons 3; valence electrons 1; valency 1; protons 3; Z = 3.','(b) Nitrogen, N: electrons 7; valence electrons 5; valency 3; protons 7; Z = 7.','(c) Aluminium, Al: electrons 13; valence electrons 3; valency 3; protons 13; Z = 13.','(d) Fluorine, F: electrons 9; valence electrons 7; valency 1; protons 9; Z = 9.'],
 '(a) Li; (b) N; (c) Al; (d) F, with all seven requested quantities listed above.',[20]),
('10. Both Rutherford’s','11. An atom',
 ['In Rutherford’s model, an orbiting electron accelerates, should lose energy and spiral into the nucleus.','Bohr postulated fixed stationary shells in which electrons do not lose energy.'],
 'Rutherford’s model predicted collapse; Bohr’s stationary states accounted for stability.',[21]),
('11. An atom','12. An atom has',
 ['For the neutral atom, protons = electrons = 31.','Neutrons = 70 − 31 = 39.'],
 '39 neutrons.',[21]),
('12. An atom has 79 protons','13. Complete the Table',
 ['Neutrons = 197 − 79 = 118.','Electrons = protons = 79 for the neutral atom.'],
 '(i) 118 neutrons; (ii) 79 electrons.',[21]),
('13. Complete the Table','14. Aman was discussing',
 ['Use Z = protons = electrons and A = protons + neutrons for neutral atoms.','Columns below are Z, A, neutrons, protons, electrons, element.','5, 11, 6, 5, 5, Boron; 7, 14, 7, 7, 7, Nitrogen.','12, 24, 12, 12, 12, Magnesium; 15, 31, 16, 15, 15, Phosphorus.','1, 1, 0, 1, 1, Hydrogen.'],
 'Complete the five rows of Table 8.5 with the values listed above.',[21]),
('14. Aman was discussing','15. In an atom',
 ['Protons = A − neutrons = 35 − 18 = 17; electrons = 17.','Z = 17 identifies chlorine; electronic configuration = 2,8,7, so there are 7 valence electrons.','Adding 2 neutrons gives A = 37 without changing Z.'],
 '(i) 17 electrons and 17 protons; (ii) Z = 17; (iii) chlorine, Cl; (iv) 2,8,7; (v) 7; (vi) A = 37; (vii) isotopes.',[21]),
('15. In an atom','161 Journey Inside the Atom',
 ['Atomic number depends on protons, which remain 12. Mass number counts protons and neutrons, so it remains 24.','Replacing the 12 electrons with equally charged heavier particles increases the total atomic mass. It does not multiply the entire atom’s mass by 500.','The 12 negative charges still balance the 12 positive charges.'],
 '(i) Z = 12, unchanged; (ii) atomic mass increases; (iii) A = 24, unchanged; (iv) net charge 0, unchanged.',[21]),
]
for n,(a,b,steps,final,pages) in enumerate(ex,1):
    q=add(s,str(n),a,b,steps,final,pages,numerical=n in (3,8,9,11,12,13,14,15))
    if n==3:
        q['question_text']='3. The composition of the nuclei of three atomic species X, Y, and Z are given as follows. Number of protons: X 18, Y 17, Z 17. Number of neutrons: X 19, Y 18, Z 20. Explain the relation between the following: (i) Y and Z (ii) Z and X.'
    if n==8:
        q['solution_images']=[ids['8.11']];link(ids['8.11'],8,q['qid'],'solution')
    if n==11:q['question_text']=q['question_text'].replace('70 X','⁷⁰X')
    if n==13:q['question_text']='13. Complete Table 8.5. Columns: atomic number, mass number, number of neutrons, number of protons, number of electrons, name of the element. Given rows: (5, —, 6, —, —, —); (—, 14, —, —, 7, Nitrogen); (—, 24, —, 12, —, —); (15, —, 16, —, —, —); (—, 1, 0, —, —, —).'

s=section('beyond','The Journey Beyond')
add(s,'—','Create an ‘Atomic Prediction Board’','Prepare a report',
    ['Make clue cards with atomic number, mass number, electron/proton/neutron counts and common valency; students identify the element.','Example cards from Table 8.4: Z = 12, A = 24, p = e = n = 12, valency 2 → magnesium.','Z = 6, A = 12, p = e = n = 6, valency 4 → carbon; Z = 1, A = 1, p = e = 1, n = 0, valency 1 → hydrogen.'],
    'Use the source-based clue cards above for the Atomic Prediction Board game.',[22],suffix='1',numerical=True)
add(s,'—','Prepare a report','Create a role-play,',
    ['Healthcare: the source lists Co-60 for cancer radiation treatment and I-131 for goitre and thyroid cancer.','Energy: U-235 is fuel in nuclear reactors. Technology: neutron-scattering studies support medicines, batteries and alloys.','The Bhabha profile mentions agriculture but supplies no detailed agricultural application. Further information needed for a complete researched report is absent.'],
    'The supplied material supports the healthcare, energy and technology examples above; detailed agricultural applications need an additional supplied source.',[22],suffix='2',flags=['uncertain'])
add(s,'—','Create a role-play, stage play','Use selected software',
    ['Classroom story: Dalton introduces atoms as indivisible building blocks. Thomson’s electron discovery reveals smaller components and a positive-sphere model.','Rutherford’s scattering results introduce the dense nucleus and mostly empty space. Bohr introduces stationary energy shells to explain stability.','Chadwick identifies the neutron to account for nuclear mass. End with the source’s reminder that later evidence continued to improve the models.'],
    'Use the five source-based scenes above as a short classroom role-play about the developing atomic model.',[22],suffix='3')
add(s,'—','Use selected software or digital tools','Watch a film or documentary',
    ['Make successive frames for Thomson’s embedded electrons, Rutherford’s nucleus and Bohr’s fixed shells, using the source models.','The source supplies no completed animation, chosen software or record of classroom sharing.'],
    'The model sequence guides the task; an actual software animation and classroom sharing remain to be completed.',[22],suffix='4',flags=['uncertain'])
add(s,'—','Watch a film or documentary','Draw a bar graph',
    ['Record the film’s title and its main idea.','Describe what it taught about atomic structure and models; list the scientists mentioned and their contributions.','Record your most interesting scene and the question you still have.','No film or documentary and no viewing observations are supplied, so these answers cannot be filled faithfully.'],
    'The four requested report parts require the student’s actual film or documentary viewing.',[22],suffix='5',flags=['uncertain'])
q=add(s,'—','Draw a bar graph','To learn more about atoms',
    ['Choose carbon, sodium and argon from Table 8.4.','Plot shells K, L and M against electron counts: carbon (2,4,0); sodium (2,8,1); argon (2,8,8).','For carbon the absent M-shell is represented by 0; it is not an occupied shell.'],
    'The linked grouped bar graph shows the supplied electron distributions for C, Na and Ar.',[22],suffix='6',numerical=True)
bar_spec={'type':'grouped_bar','title':'Electron distribution: carbon, sodium and argon','axes':{'x':'Shell','y':'Number of electrons'},'categories':['K','L','M'],'series':[{'label':'Carbon (C)','values':[2,4,0]},{'label':'Sodium (Na)','values':[2,8,1]},{'label':'Argon (Ar)','values':[2,8,8]}],'source_table':'8.4','missing_shell_value':0,'legend_layout':'above_axes'}
q['solution_images']=[graph(8,q['qid'],bar_spec)]
add(s,'—','To learn more about atoms','The Quest Continues',
    ['The supplied links name Rutherford scattering and isotopes/atomic-mass simulations.','The chapter explains the underlying nucleus and weighted-average ideas, but no simulation session or its results are supplied.'],
    'Run the requested simulations to record actual observations; their session results are unavailable in the supplied sources.',[22],suffix='7',flags=['uncertain'])

s=section('quest','The Quest Continues …')
add(s,'—','Is it possible to completely understand','The Journey Beyond',
    ['The source says atomic exploration is still continuing and earlier models have been revised with new evidence.'],
    'Our present understanding is still developing; the chapter does not claim a complete explanation of everything inside an atom.',[22],suffix='1')

db=sqlite3.connect(ROOT/'db/image_registry.db')
for sec in sections:
    for q in sec['questions']:
        linked=active_question_links(db,q['qid'])
        refs=q['_source']['figures']+re.findall(r'Fig\.?\s*(8\.\d+)(?!\d)',q['question_text'])
        for f in refs:
            iid=ids.get(f)
            if iid and iid not in linked:linked.append(iid);link(iid,8,q['qid'],'question')
        q['question_images']=linked
db.close()

if __name__=='__main__':
    publish_batches(8,sections,[
        'An atom contains electrons, protons and neutrons; most of its mass is concentrated in a tiny nucleus.',
        'Atomic number Z = protons = electrons for a neutral atom; mass number A = protons + neutrons.',
        'Bohr’s stationary shells have definite energies. Bohr–Bury shell capacity is 2n²; the outer shell holds at most 8 electrons, except K, which holds 2.',
        'Valency is the number of electrons gained, lost or shared to attain a stable configuration; complete outer shells have valency 0.',
        'Isotopes have the same Z and different A; isobars have the same A and different Z. Average atomic mass is weighted by isotopic abundance.',
    ])
    print(sum(len(s['questions']) for s in sections),'questions saved.')
