"""One-time source-only Chapter 8 inventory and derivation freeze; never reads output."""
import hashlib
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from validate import atomic_json

ROOT = Path(__file__).resolve().parents[1]
raw_bytes = (ROOT/'input/ch08/raw.txt').read_bytes()
raw = raw_bytes.decode('utf-8-sig')
lines = raw.splitlines(keepends=True)
offsets = [0]
for line in lines: offsets.append(offsets[-1]+len(line))
now = datetime.now(timezone.utc).isoformat()
reviewer = 'fresh independent Chapter 8 checker; source pages visually read before any generated solution'
entries = []
answers = []

def add(sid, section, number, page, start, end, answer, refs=(), numeric=False,
        prompt=None, evidence=None, insufficient=False, limitation=''):
    text = raw[offsets[start-1]:offsets[end]].strip()
    entry = dict(source_id=sid, section_id=section, number=number, source_page=page,
                 raw_line_start=start, raw_line_end=end, raw_char_start=offsets[start-1],
                 raw_char_end=offsets[end], source_text=text, references=list(refs), numerical_graph=numeric)
    if prompt: entry['prompt_text'] = prompt
    if section in ('pp','ex','think'): entry['expected_qid'] = f'ch08_{section}_{number if number != "—" else sid[-1]}'
    entries.append(entry)
    answers.append(dict(source_id=sid, answer=answer,
                        source_evidence={'source_pages':[page], 'prompt_raw_lines':[start,end],
                                         'support':evidence or answer},
                        numerical_graph=numeric, source_insufficient=insufficient,
                        source_insufficiency_evidence=limitation))

add('intro_observe','intext','—',1,7,10,
    'Both living bodies and a non-living house are composed of atoms. The diagram traces house → room → wall → brick → silicates → atoms and body → organ → tissue → cell → protein → atoms.',
    ['intro_atoms'])
add('intro_divisible','intext','—',1,12,13,
    'An atom can be divided into subatomic components: electrons, protons and neutrons.',
    evidence='Pages 3, 6 and 8 identify electrons, protons and neutrons; page 3 explains that radioactivity and electron discovery refuted indivisibility.')
add('intro_constituents','intext','—',1,14,15,
    'Protons and neutrons are in the small central nucleus; electrons are arranged around it in energy levels in the Bohr model. The later description uses electron clouds.',
    evidence='Pages 6–8, 11 and 17 describe positive nucleus, neutrons, shells and modern electron clouds.')
add('think1','think','—',1,41,43,'No. Atoms have smaller subatomic components: electrons, protons and neutrons.',evidence='Pages 3, 6 and 8.')
add('think2','think','—',1,45,50,'According to Bohr, electrons in allowed stationary shells keep a definite energy and do not radiate energy in that shell, so they do not spiral into the nucleus.',evidence='Page 7, raw lines 345–375, compared with Rutherford limitation on page 6.')
add('think3','think','—',1,52,54,'New experiments revealed evidence that previous models could not explain; models were modified to fit observations, including scattering and atomic stability.',evidence='Page 2 lines 95–101; pages 4–7.')
add('everything_made','intext','—',2,63,64,'Matter is made of atoms, described historically as parmanus or atomos; combinations form substances.',prompt='What is everything made up of?',evidence='Page 2 lines 65–86.')
add('dalton_evolution','intext','—',2,87,88,'The indivisible atom idea developed into Thomson’s positive sphere with electrons, Rutherford’s concentrated nucleus, Bohr’s fixed energy shells and later the quantum mechanical electron-cloud model.',refs=['8.16'],evidence='Pages 2–7 and 17–18 trace these developments.')
add('atoms_made','intext','—',2,91,91,'Atoms contain electrons, protons and neutrons.',evidence='Pages 3, 6 and 8.')
add('atoms_appearance','intext','—',2,92,92,'A model has a tiny nucleus with electrons around it; atoms are mainly empty space. Modern models show probable electron regions rather than definite paths, and diagram colours are illustrative.',refs=['8.5','8.7','8.15'],evidence='Pages 3, 5, 7 and 17.')
add('element_difference','intext','—',2,93,94,'The number of protons, called atomic number Z, identifies the element; a neutral atom has the same number of electrons.',evidence='Pages 10–11.')
add('positive_charge','intext','—',3,125,129,'In Thomson’s model, positive charge is spread throughout a sphere with electrons embedded in it.',refs=['8.2','8.3'],prompt='Atoms are neutral, so where is the positive charge present?',evidence='Page 3 lines 125–139.')

pp = [
(1,4,191,196,'(i) The model has a net negative charge because the total negative charge exceeds the positive charge. (ii) Negative clay would add negative charge and would not represent Thomson’s neutral atom; neutrality requires equal opposite totals.', ['8.2'],False),
(2,4,197,198,'Seeds in pulp resemble electrons embedded in a positive sphere, so an orange or lemon is a partial analogy. It does not literally carry the required positive and negative charges or represent their equality and actual atomic structure.', ['8.3'],False),
(3,4,199,199,'The properties of cathode rays did not depend on the cathode material or gas, so electrons were a common component of all atoms.', ['8.1'],False),
(4,5,258,259,'Negative particles would be attracted toward the positive nucleus instead of repelled away as alpha particles are; paths near a nucleus would bend toward it. The supplied source does not fix their masses, energies or exact scattering counts.', ['8.4'],False),
(5,5,260,262,'Large-angle scattering and backscattering require a very small dense region of concentrated positive charge and mass. A diffuse positive sphere cannot explain those rare sharp deflections.', ['8.4'],False),
(6,5,263,263,'One suitable question is: How can electrons remain around the nucleus without losing energy and collapsing into it?', [],False),
(7,6,305,315,'(ii). Both statements are true, but Thomson’s description is not the explanation of Rutherford’s concentration-of-mass conclusion; the scattering evidence is.', [],False),
(8,10,677,679,'A personal hypothetical example can be Anshium, symbol An: the first letter is capital and the second lowercase, using the name’s initial letters. This illustrates the chapter’s writing rules; an imagined classroom name is not an officially approved element.', ['table8.2'],False),
(9,10,680,681,'Different symbols for the same element would cause confusion and communication errors between scientists; common internationally recognised symbols avoid language barriers.', [],False),
(10,11,762,768,'Z = 26 and A = 56. Protons = 26; electrons = 26 for the neutral atom; neutrons = 56 − 26 = 30.', [],True),
(11,11,769,773,'Neutrons = A − protons = 41 − 20 = 21.', [],True),
(12,11,774,777,'A = protons + neutrons = 17 + 18 = 35.', [],True),
(13,11,778,786,'The superscript 23 is mass number. A neutral atom with 11 electrons has 11 protons; neutrons = 23 − 11 = 12.', [],True),
(14,13,1027,1038,'(i) Carbon: 2,4, so 4 outermost electrons. (ii) Fluorine: 2,7, so 7. (iii) Silicon: 2,8,4, so 4.', ['table8.4'],True),
(15,13,1039,1040,'Z = 12: 2,8,2; Z = 16: 2,8,6; Z = 18: 2,8,8.', ['table8.4'],True),
(16,13,1041,1043,'The atom is sodium (Na), Z = 11, with 23 − 11 = 12 neutrons. A source-supported example riddle is: I have atomic number 8 and mass number 16; my electrons fill two shells. Who am I? Oxygen, with 8 neutrons and configuration 2,6.', ['table8.4'],True),
(17,17,1285,1288,'Both have Z = 11, so they are the same element. Their mass numbers are 11 + 12 = 23 and 11 + 13 = 24; they are isotopes.', [],True),
(18,17,1289,1295,'Weighted average = 79 × 0.497 + 81 × 0.503 = 39.263 + 40.743 = 80.006 u (about 80.01 u).', [],True)
]
for n,p,s,e,a,r,num in pp: add('pp'+str(n),'pp',str(n),p,s,e,a,r,num,evidence='Chapter definitions: Z = protons = electrons for neutral atoms; A = protons + neutrons (page 11); shells and Table 8.4 (pages 12–14); isotope weighted average method (pages 16–17). The non-numerical model answers follow pages 3–10.')

add('paper_atoms','ready','—',5,242,245,'0.1 mm = 10⁻⁴ m. Across the thickness, 10⁻⁴ ÷ 10⁻¹⁰ = 10⁶ atoms, about one million atoms in a single stack. This is not a count for the whole sheet area.',numeric=True)
add('thick_foil','scientist','—',5,252,256,'A thicker foil gives particles more opportunities to encounter nuclei: expect a larger fraction deflected or backscattered and fewer undeflected transmissions. A qualitative side-by-side diagram should show the increased nuclear layers and more bent/backward paths, without inventing exact percentages.',refs=['8.4'],evidence='Page 4 scattering observations and page 5 hint explicitly relating thickness to chances of hitting a nucleus.')
add('bohr_stability','intext','—',7,368,371,'Bohr postulated stationary states: electrons in allowed fixed shells keep a constant energy rather than losing it in a continuous spiral.',refs=['8.6','8.7'],evidence='Page 7 lines 372–375 and allowed-shell rules 349–366.')
add('shell_names','threads','—',7,376,376,'Charles Barkla used K for the first observed X-ray series, leaving room for an earlier series; Bohr adopted this lettering for shells.',evidence='Page 7 lines 377–381.')
add('extra_nuclear_mass','intext','—',8,429,434,'Neutrons add mass without electrical charge. Helium’s nucleus has two protons and two neutrons, which accounts for about four proton masses.',refs=['table8.1','table8.3'],numeric=True,evidence='Page 8 lines 435–445, and page 11 Table 8.3.')
add('nuclear_binding','threads','—',8,468,470,'Positive protons repel, but the nuclear force binds nuclear particles. The chapter explains that neutrons contribute to this binding and heavier nuclei need more neutrons.',evidence='Page 8 lines 471–477.')
add('no_empty_space','whatif','—',8,520,524,'Objects would become vastly smaller and more compact if the atomic empty space were removed; most atomic space is outside the tiny nucleus.',evidence='Page 5: atomic diameter about 10⁻¹⁰ m versus nuclear diameter about 10⁻¹⁵ m; most atom is empty space.')
add('dhruva_research','research','—',9,528,554,'The supplied source says BARC in Mumbai uses reactors such as Dhruva for neutron-scattering research into superconductors, battery electrodes and drug molecules. Further Dhruva research is not supplied.',refs=['8.8'],prompt='Research and explore more about Dhruva!',insufficient=True,limitation='Page 9 names Dhruva and gives these uses, but provides no additional reactor details, results, references or research material. No external source consulted.')
add('atomic_identity','intext','—',11,698,700,'Yes. Different atomic numbers mean different proton counts and therefore different elements; Z uniquely identifies the element.',prompt='Can you now say that elements with different atomic numbers are distinct from each other, and the atomic number uniquely identifies an element?',evidence='Page 10 lines 684–689 and page 11 lines 693–697.')
add('lithium_counts','intext','—',11,700,702,'Lithium has 3 protons and 4 neutrons, so Z = 3 and A = 7.',refs=['8.10','table8.3'],numeric=True,prompt='Observe Fig. 8.10. How many neutrons and protons are present in a lithium atom, and what is its atomic number?',evidence='Figure 8.10 on page 11, confirmed by Table 8.3.')
add('helium_shell','intext','—',12,806,808,'Both helium electrons occupy the K shell, whose capacity is two; electronic configuration is 2.',refs=['8.11'],numeric=True,evidence='Page 12 2n² shell rule and Figure 8.11; Table 8.4 page 13.')
add('build_atoms','building','—',12,810,816,'The first 18 2-D Bohr schematics have shell populations: H 1; He 2; Li 2,1; Be 2,2; B 2,3; C 2,4; N 2,5; O 2,6; F 2,7; Ne 2,8; Na 2,8,1; Mg 2,8,2; Al 2,8,3; Si 2,8,4; P 2,8,5; S 2,8,6; Cl 2,8,7; Ar 2,8,8.',refs=['8.11','table8.4'],numeric=True,evidence='Page 12 Figure 8.11 and page 13 Table 8.4. A required set of schematics must use these counts.')
add('combining_capacity','intext','—',14,1054,1057,'In NH₃, nitrogen combines with 3 hydrogen atoms, so its combining capacity is 3. In MgCl₂, magnesium combines with 2 chlorine atoms, so its capacity is 2.',numeric=True,evidence='Page 14 definition, hydrogen and chlorine each have capacity one.')
add('full_octet','intext','—',14,1085,1088,'Atoms with a full outer octet, or a full two-electron first shell, are largely stable and unreactive and generally do not gain or lose electrons to complete that shell.',evidence='Page 14 lines 1065–1083.')
add('valency_column','intext','—',14,1089,1090,'Common valencies in the table order: H 1; He 0; Li 1; Be 2; B 3; C 4; N 3; O 2; F 1; Ne 0; Na 1; Mg 2; Al 3; Si 4; P 3; S 2; Cl 1; Ar 0.',refs=['table8.4'],numeric=True,evidence='Page 13 Table 8.4 and page 14 octet/duplet valency rule.')
add('neutron_variation','intext','—',14,1091,1096,'No. The same element can have different neutron counts, producing isotopes with different mass numbers. Their chemical properties remain similar because their electron configurations are the same, while physical properties can differ.',evidence='Page 15 lines 1108–1134.')
add('hydrogen_isotope_electrons','intext','—',15,1121,1123,'Each neutral hydrogen isotope has one electron, because each has one proton. Protium, deuterium and tritium respectively have 0, 1 and 2 neutrons.',refs=['8.12'],numeric=True,evidence='Page 15 Figure 8.12; neutral-atom rule page 11.')
add('isotope_chemical_properties','intext','—',15,1128,1134,'Isotopes have the same number of electrons and the same electronic configuration, including valence electrons, so their chemical properties are similar.',refs=['8.13'],prompt='The chemical properties of isotopes are similar. Do you know why?',evidence='Page 15 lines 1128–1146.')
add('chlorine_average','intext','—',16,1194,1197,'An individual chlorine atom is one isotope (35 u or 37 u); for the natural mixture in a 3:1 ratio, weighted average = (3 × 35 + 1 × 37)/4 = 35.5 u. The equal-weight arithmetic mean 36 u ignores the unequal abundance.',refs=['8.14'],numeric=True,evidence='Page 16 formula and page 17 lines 1275–1284 distinguish individual atoms from average.')
add('isobars_prompt','intext','—',17,1297,1301,'They are isobars: different elements with equal mass number but different atomic numbers. The source gives calcium, potassium and argon with A = 40.',numeric=True,evidence='Page 17 lines 1302–1310.')

ex = [
(1,19,1423,1434,'Correct: (ii), (iii). (i) is incorrect because the experiment established the concentrated positive nucleus, not neutrons; Chadwick discovered neutrons later. (iv) is incorrect as an experimental inference: alpha deflections did not show electron motion.', ['8.4'],False),
(2,19,1435,1444,'(i) Incorrect: allowed stationary orbits do not lose energy. (ii) Incorrect: shells have definite energies and electrons cannot be anywhere. (iii) Correct: fixed-energy orbits without loss of energy are Bohr’s postulate. (iv) Incorrect: electrons cannot occupy positions between allowed shells in this model.', ['8.7'],False),
(3,19,1445,1461,'X: Z = 18, A = 18 + 19 = 37. Y: Z = 17, A = 17 + 18 = 35. Z: Z = 17, A = 17 + 20 = 37. (i) Y and Z are isotopes. (ii) Z and X are isobars.', ['ex3_table'],True),
(4,19,1462,1465,'The positive part is a tiny dense central nucleus containing all the positive charge and most of the atom’s mass.', [],False),
(5,20,1470,1479,'(iv) Dalton → (ii) Thomson → (iii) Rutherford → (i) Bohr. Indivisible particle → electrons embedded in positive sphere → dense nucleus → definite-energy shells.', ['8.16'],False),
(6,20,1480,1481,'The negatively charged electrons are attracted to the positively charged protons in the nucleus by electrical attraction between opposite charges.', [],False),
(7,20,1482,1492,'(ii). Both A and R are true for a neutral atom, but electron–proton equality explains electrical neutrality rather than why discovering subatomic particles advanced atomic structure.', [],False),
(8,20,1493,1497,'(i) Protons = 12. (ii) Neutrons = 24 − 12 = 12. (iii) Electrons = 12. Shell arrangement K = 2, L = 8, M = 2; an illustration must show those shell counts.', [],True),
(9,20,1498,1510,'(a) Lithium, Li, 3 total electrons, 1 valence electron, valency 1, 3 protons, Z = 3. (b) Nitrogen, N, 7 electrons, 5 valence electrons, valency 3, 7 protons, Z = 7. (c) Aluminium, Al, 13 electrons, 3 valence electrons, valency 3, 13 protons, Z = 13. (d) Fluorine, F, 9 electrons, 7 valence electrons, valency 1, 9 protons, Z = 9.', ['8.17'],True),
(10,21,1514,1516,'Rutherford’s orbiting accelerating electron should radiate energy, spiral inward and collapse the atom; Bohr postulated allowed stationary shells in which electron energy does not change and no energy is lost.', ['8.6'],False),
(11,21,1517,1518,'A = 70; 31 electrons imply 31 protons in a neutral atom. Neutrons = 70 − 31 = 39.', [],True),
(12,21,1519,1520,'(i) Neutrons = 197 − 79 = 118. (ii) Electrons = protons = 79 in a neutral atom.', [],True),
(13,21,1521,1564,'Table rows (Z, A, neutrons, protons, electrons, name): (5,11,6,5,5,Boron); (7,14,7,7,7,Nitrogen); (12,24,12,12,12,Magnesium); (15,31,16,15,15,Phosphorus); (1,1,0,1,1,Hydrogen).', ['table8.5'],True),
(14,21,1565,1583,'(i) Protons = 35 − 18 = 17 and electrons = 17. (ii) Z = 17. (iii) Chlorine, Cl. (iv) 2,8,7. (v) 7 valence electrons. (vi) New A = 37. (vii) The old and new atoms are isotopes of chlorine because Z remains 17 and their mass numbers differ.', [],True),
(15,21,1584,1595,'(i) Z stays 12 because proton count is unchanged. (ii) Total atomic mass increases: if original electron mass is mₑ, the 12 replacements contribute 12 × 500mₑ instead of 12mₑ, so the increase is 5988mₑ; the atom itself is not 500 times heavier. (iii) A remains 24 since protons and neutrons are unchanged. (iv) Net charge stays zero if the neutral atom’s 12 electrons are replaced by 12 particles with the same charge.', [],True)
]
for n,p,s,e,a,r,num in ex: add('ex'+str(n),'ex',str(n),p,s,e,a,r,num,evidence='Independently applied the source’s Z, A, neutral-atom, shell and isotope definitions; page 20 Figure 8.17 was counted visually, and page 21 Table 8.5 was read visually. Model evidence is on pages 3–7.')

add('beyond1','beyond','—',22,1599,1601,'A source-supported game can use clue cards such as Z = 11, A = 23, p = 11, e = 11, n = 12, shells 2,8,1, valency 1; answer sodium. Players identify an element, complete missing counts using n = A − Z and score only internally consistent cards.',numeric=True,evidence='Page 13 Table 8.4 and pages 11–14 definitions provide the card data and rules.')
add('beyond2','beyond','—',22,1602,1604,'The source supports healthcare examples (cobalt-60 cancer treatment; iodine-131 thyroid treatment), uranium-235 electricity generation, carbon-14 dating and BARC materials/drug/battery research. A complete report covering agriculture requires additional evidence not supplied.',insufficient=True,limitation='Page 17 mentions Bhabha supporting agriculture but gives no detailed mechanism or example; the assigned chapter alone cannot independently verify a complete agriculture report.')
add('beyond3','beyond','—',22,1605,1607,'A source-supported role-play can progress from Dalton’s indivisible atom, to Thomson’s electrons in a positive sphere, Rutherford’s foil-scattering nucleus and proton, Bohr’s stationary shells, and Chadwick’s neutron, ending with the source’s electron-cloud model.',refs=['8.16'],evidence='Chapter historical narrative and timeline Figure 8.16.')
add('beyond4','beyond','—',22,1608,1609,'A plan can animate Thomson’s embedded electrons, Rutherford’s scattering and nucleus, and Bohr’s fixed shells; retain the limitations in the chapter. Actually creating a digital simulation and sharing it with classmates requires an external software/session artifact.',insufficient=True,limitation='The chapter asks for a software-created simulation and classroom sharing but provides no selected software, simulation output or record of sharing.')
add('beyond5','beyond','—',22,1610,1623,'The four report answers depend on the actual film: identify its title/topic; what it taught about structure/models; named scientists and contributions; the viewer’s favourite part and remaining question. No film was supplied or watched, so these cannot be invented.',insufficient=True,limitation='Source page 22 supplies four viewing questions but no film title, content, transcript or viewer response.')
add('beyond6','beyond','—',22,1624,1625,'One valid choice is Na, Mg and Al. With energy levels K, L, M on the horizontal axis and electron counts on the vertical axis, plot grouped bars Na (2,8,1), Mg (2,8,2), Al (2,8,3), with a labelled legend. Other three-element choices are valid if their counts match Table 8.4.',refs=['table8.4'],numeric=True,evidence='Table 8.4 page 13 is the supplied numerical data; graph must preserve the selected element names and counts.')
add('beyond7','beyond','—',22,1626,1630,'The chapter lists the Rutherford scattering and isotope/atomic-mass PhET links. Exploring the external simulations requires access beyond the supplied source; retain both supplied URLs without claiming external results.',insufficient=True,limitation='Only URLs, not external simulation contents, are supplied on page 22; the checker uses no internet.')
add('quest','quest','—',22,1632,1633,'Our understanding develops as new observations refine models. The source says atomic structure is still being explored and future discoveries remain; it does not support a claim that everything inside an atom is fully understood.',refs=['8.16'],evidence='Page 17 lines 1311–1322; timeline on page 18 ends “Still being discovered”.')

page_hashes = {str(p.relative_to(ROOT)).replace('\\','/'):hashlib.sha256(p.read_bytes()).hexdigest()
               for p in sorted((ROOT/'input/ch08/pages').glob('p*.png'))}
figure_pages = [3,3,3,4,5,6,7,9,9,11,12,15,15,16,17,18,20]
illustrations = [{'reference':f'8.{i}','source_page':p} for i,p in enumerate(figure_pages,1)]
illustrations += [{'reference':f'table8.{i}','source_page':p} for i,p in enumerate([8,10,11,13,21],1)]
illustrations += [{'reference':'intro_atoms','source_page':1}, {'reference':'ex3_table','source_page':19}]
manifest = dict(chapter=8, reviewer=reviewer, source_policy='supplied raw text and page images only',
                raw_sha256=hashlib.sha256(raw_bytes).hexdigest(), source_page_hashes=page_hashes,
                source_pages_visually_inspected=list(range(1,23)), frozen_at=now,
                entries=entries, source_illustrations=illustrations,
                source_non_task_boxes=[
                  {'label':'Meet a Scientist biographies','page':[3,6,7,8,17],'raw_lines':[[166,187],[319,341],[396,420],[479,502],[1339,1360]],'reason':'Biographical exposition, without a separate reader task.'},
                  {'label':'Ready to Go Beyond neutron applications','page':8,'raw_lines':[503,519],'reason':'Expository applications, no reader question.'},
                  {'label':'Ready to Go Beyond mass units','page':15,'raw_lines':[1152,1168],'reason':'Expository atomic-mass units, no reader question.'},
                  {'label':'Ready to Go Beyond microscopes','page':17,'raw_lines':[1323,1338],'reason':'Expository atomic imaging; Figure 8.15 preserved as scientific illustration.'},
                  {'label':'Section headings and At a Glance','page':[8,12,18],'raw_lines':[[424,425],[790,791],[1391,1419]],'reason':'Section-title questions and summary statements are headings/exposition, not separate embedded reader prompts.'}])
derived = dict(chapter=8, reviewer=reviewer, source_policy='supplied raw text and page images only',
               source_sha256=hashlib.sha256(raw_bytes).hexdigest(), derived_before_output_read=True,
               frozen_at=now, answers=answers,
               graph_readings={'Figure 8.17':{'a':[2,1],'b':[2,5],'c':[2,8,3],'d':[2,7]},
                               'Table 8.5':[[5,None,6,None,None,None],[None,14,None,None,7,'Nitrogen'],[None,24,None,12,None,None],[15,None,16,None,None,None],[None,1,0,None,None,None]],
                               'Journey Beyond bar graph':{'Na':[2,8,1],'Mg':[2,8,2],'Al':[2,8,3]}},
               caveats=['No external source, generated solution or generator notes read before this freeze.',
                        'Ex15 exact numerical atomic mass in u needs electron mass absent from this source; qualitative increase and symbolic increment are supported.',
                        'Research, film and completed software/sharing tasks may be deferred explicitly from initial generation.',
                        'Bar-graph examples may select any three supplied elements, provided labels and counts are consistent.'])
assert not (ROOT/'output/ch08/solutions.json').exists(), 'Independent derivation must precede generated solutions'
atomic_json(ROOT/'checker/ch08_coverage_manifest.json',manifest)
atomic_json(ROOT/'checker/ch08_independent_answers.json',derived)
frozen = {f'checker/{name}':hashlib.sha256((ROOT/'checker'/name).read_bytes()).hexdigest()
          for name in ['ch08_coverage_manifest.json','ch08_independent_answers.json']}
proof = dict(chapter=8, frozen_at=now, reviewer=reviewer, output_existed_at_freeze=False,
             derived_before_output_read=True, frozen_files=frozen,
             raw_sha256=hashlib.sha256(raw_bytes).hexdigest(), page_sha256=page_hashes,
             independent_source_prompt_count=len(entries), numerical_graph_source_count=sum(e['numerical_graph'] for e in entries),
             section_counts=dict(Counter(e['section_id'] for e in entries)))
atomic_json(ROOT/'reports/ch08_preoutput_freeze.json',proof)
print(json.dumps({'frozen':True,'prompt_count':len(entries),'numeric_graph_count':proof['numerical_graph_source_count'],'sections':proof['section_counts'],'files':frozen}))
