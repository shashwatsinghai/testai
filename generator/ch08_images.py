from common import ROOT, write, log, state
from registry import crop

# Normalised rectangles measured on the supplied 1650 × 2180 source pages.
FIGURES = [
    (1, 'intro_atoms', [.086,.180,.892,.635], ['ch08_intext_1','ch08_think_1']),
    (3, '8.1', [.402,.287,.855,.533], ['ch08_intext_10','ch08_pp_3']),
    (3, '8.2', [.043,.717,.328,.907], ['ch08_intext_9','ch08_pp_1','ch08_pp_2']),
    (3, '8.3', [.700,.790,.927,.932], ['ch08_intext_9','ch08_pp_2']),
    (4, '8.4', [.089,.571,.772,.847], ['ch08_scientist_1','ch08_pp_4','ch08_pp_5','ch08_ex_1','ch08_ex_4']),
    (5, '8.5', [.010,.108,.227,.302], ['ch08_intext_7','ch08_intext_34','ch08_ex_10']),
    (6, '8.6', [.103,.333,.360,.528], ['ch08_think_2','ch08_intext_11','ch08_ex_10']),
    (7, '8.7', [.036,.080,.404,.285], ['ch08_intext_7','ch08_intext_11','ch08_intext_20','ch08_ex_2']),
    (8, 'table8.1', [.109,.495,.680,.621], ['ch08_intext_13','ch08_intext_14']),
    (9, '8.8', [.545,.111,.876,.277], ['ch08_intext_16']),
    (9, '8.9', [.229,.514,.879,.663], ['ch08_intext_17']),
    (10, 'table8.2', [.109,.202,.775,.571], ['ch08_intext_17','ch08_pp_8','ch08_pp_9']),
    (11, '8.10', [.028,.081,.335,.461], ['ch08_intext_18']),
    (11, 'table8.3', [.222,.482,.892,.616], ['ch08_intext_14','ch08_intext_18']),
    (11, 'atom_notation', [.436,.715,.805,.765], ['ch08_intext_19']),
    (11, 'carbon_notation', [.595,.818,.643,.858], ['ch08_intext_19']),
    (12, '8.11', [.117,.588,.905,.915], ['ch08_intext_21','ch08_intext_22','ch08_ex_8']),
    (13, 'table8.4', [.111,.086,.896,.666], ['ch08_intext_22','ch08_intext_25','ch08_pp_14','ch08_pp_15','ch08_pp_16','ch08_ex_8','ch08_ex_13','ch08_ex_14','ch08_beyond_6']),
    (15, '8.12', [.262,.356,.849,.501], ['ch08_intext_27']),
    (15, '8.13', [.331,.726,.891,.881], ['ch08_intext_28','ch08_intext_29']),
    (16, '8.14', [.620,.125,.913,.305], ['ch08_intext_30','ch08_intext_31','ch08_beyond_2']),
    (17, '8.15', [.075,.680,.308,.833], ['ch08_intext_7','ch08_intext_33']),
    (18, '8.16', [.110,.095,.926,.278], ['ch08_intext_5','ch08_intext_34','ch08_think_3','ch08_ex_5','ch08_beyond_3','ch08_beyond_4','ch08_quest_1']),
    (19, 'ex3_table', [.253,.603,.893,.713], ['ch08_ex_3']),
    (20, '8.17', [.153,.722,.730,.858], ['ch08_ex_9']),
    (21, 'table8.5', [.222,.239,.893,.417], ['ch08_ex_13']),
]

if __name__ == '__main__':
    if state(8).get('status') in ('passed','human_review'):
        raise SystemExit('Finished chapter protected.')
    if (ROOT/'input/ch08/figure_manifest.json').exists():
        raise SystemExit('Already extracted; refine existing rows.')
    rows=[];ids={}
    for page,figure,bounds,qids in FIGURES:
        iid=crop(8,page,figure,bounds,qids)
        ids[figure]=iid
        rows.append({'page':page,'figure':figure,'bbox_normalized':bounds,'question_ids':qids,'image_id':iid})
    write(ROOT/'input/ch08/figure_manifest.json',rows)
    write(ROOT/'generator/ch08_image_ids.json',ids)
    log(8,'registry','All 22 source pages inspected. Registered 17 numbered figures, 5 numbered tables, the exercise 3 table, introductory hierarchy and 2 atom-notation panels before solutions.')
    print(len(ids),'source crops registered.')
