from common import ROOT,write,log,state
from registry import crop
FIGURES=[
(1,'6.1',[.32,.80,.88,.95],['ch06_intext_1']),
(2,'6.2',[.79,.22,.945,.59],['ch06_intext_3']),
(2,'6.3a',[.79,.62,.96,.735],['ch06_intext_4']),
(2,'6.3b',[.79,.785,.96,.93],['ch06_intext_4']),
(3,'6.4',[.04,.06,.53,.32],['ch06_intext_5']),
(3,'6.5',[.04,.38,.425,.54],['ch06_intext_6']),
(3,'6.6',[.135,.565,.89,.67],['ch06_examples_6_1']),
(3,'6.7',[.685,.76,.93,.92],['ch06_intext_7']),
(4,'6.8',[.52,.105,.735,.235],['ch06_pp_1','ch06_examples_6_4']),
(4,'6.9',[.735,.115,.945,.265],['ch06_pp_2']),
(4,'6.10',[.60,.28,.93,.46],['ch06_intext_8']),
(4,'6.11',[.665,.645,.94,.785],['ch06_intext_8']),
(5,'6.12',[.185,.575,.91,.755],[f'ch06_act_1_{n}' for n in range(1,7)]),
(6,'6.13',[.64,.07,.955,.315],['ch06_act_1_4']),
(6,'6.14',[.125,.585,.80,.705],[f'ch06_act_2_{n}' for n in range(1,6)]),
(8,'6.15',[.10,.435,.47,.625],['ch06_examples_6_3']),
(8,'6.16',[.455,.435,.83,.625],['ch06_examples_6_3']),
(9,'6.17',[.03,.43,.46,.73],[f'ch06_act_3_{n}' for n in range(1,8)]+[f'ch06_act_4_{n}' for n in range(1,4)]),
(11,'6.18',[.02,.765,.245,.94],['ch06_intext_15']),
(12,'6.19',[.64,.17,.935,.32],['ch06_intext_16']),
(12,'6.20',[.12,.31,.37,.43],['ch06_intext_17']),
(13,'6.21',[.575,.075,.945,.282],['ch06_examples_6_6']),
(14,'6.22',[.775,.075,.955,.225],['ch06_intext_18']),
(14,'6.23',[.745,.215,.955,.555],[f'ch06_act_5_{n}' for n in range(1,4)]+['ch06_intext_19']),
(14,'6.24',[.725,.575,.955,.76],['ch06_intext_20']),
(14,'6.25',[.735,.76,.955,.94],['ch06_intext_21']),
(15,'6.26',[.21,.33,.91,.435],[f'ch06_act_6_{n}' for n in range(1,5)]+['ch06_intext_22']),
(15,'6.27',[.04,.51,.31,.76],['ch06_intext_23']),
(15,'6.28',[.01,.77,.34,.92],['ch06_think_1','ch06_think_2','ch06_intext_24']),
(16,'6.29',[.245,.585,.72,.705],[f'ch06_act_7_{n}' for n in range(1,6)]),
(16,'6.30',[.735,.37,.97,.84],['ch06_intext_25']),
(17,'6.31',[.17,.34,.64,.46],['ch06_intext_26']),
(17,'6.32',[.65,.34,.91,.475],['ch06_intext_26','ch06_beyond_2']),
(17,'6.33',[.02,.47,.27,.725],['ch06_examples_6_7']),
(18,'6.34',[.285,.46,.79,.59],['ch06_intext_28']),
(18,'6.35',[.255,.765,.575,.95],['ch06_intext_28']),
(19,'6.36',[.39,.755,.74,.84],['ch06_ex_3']),
(20,'6.37',[.115,.46,.86,.62],['ch06_ex_6']),
(20,'6.38',[.135,.66,.46,.855],['ch06_ex_7']),
(20,'6.39',[.47,.665,.78,.855],['ch06_ex_8']),
(21,'6.40',[.32,.24,.59,.45],['ch06_ex_10']),
(21,'6.41',[.62,.24,.83,.45],['ch06_ex_11']),
(21,'6.42',[.015,.61,.205,.93],['ch06_ex_16']),
(22,'6.43',[.78,.48,.96,.665],['ch06_beyond_3']),
]
if __name__=='__main__':
    if state(6).get('status') in ('passed','human_review'):raise SystemExit('Finished chapter protected.')
    if (ROOT/'input/ch06/figure_manifest.json').exists():raise SystemExit('Already extracted; refine existing rows.')
    rows=[];ids={}
    for p,f,b,q in FIGURES:
        iid=crop(6,p,f,b,q);ids[f]=iid;rows.append({'page':p,'figure':f,'bbox_normalized':b,'question_ids':q,'image_id':iid})
    write(ROOT/'input/ch06/figure_manifest.json',rows);write(ROOT/'generator/ch06_image_ids.json',ids);log(6,'registry','Visually inspected all22pages; registered43numbered scientificfigures as44crops (6.3two panels).');print(len(ids),'crops registered.')
