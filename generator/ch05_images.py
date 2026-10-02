from registry import crop
from common import ROOT, write, log, state

# Bounding boxes were identified by visually inspecting all 22 supplied page images.
FIGURES=[
 (2,'5.1',[.68,.085,.925,.285],['ch05_intext_2']),
 (2,'5.2',[.68,.285,.925,.49],['ch05_intext_2','ch05_intext_20']),
 (2,'5.3',[.46,.49,.935,.94],[f'ch05_act_1_{n}' for n in range(1,9)]+['ch05_think_1','ch05_think_3']),
 (4,'5.4',[.77,.14,.97,.88],['ch05_intext_7']),
 (5,'5.5',[.06,.14,.27,.44],['ch05_intext_6']),
 (6,'5.6',[.14,.31,.76,.615],['ch05_act_2_prompt1','ch05_act_2_prompt2','ch05_pp_4']),
 (7,'5.7',[.025,.06,.23,.45],['ch05_act_3_1']),
 (7,'5.8',[.015,.42,.555,.935],[f'ch05_act_3_{n}' for n in range(1,7)]),
 (8,'5.9',[.12,.58,.54,.665],['ch05_act_4_prompt1']),
 (8,'5.10',[.07,.69,.515,.89],['ch05_ready_prompt1']),
 (9,'5.11',[.06,.37,.255,.56],['ch05_intext_10']),
 (9,'5.12',[.13,.57,.97,.92],['ch05_intext_11']),
 (10,'5.13',[.60,.28,.95,.465],['ch05_intext_11']),
 (10,'5.14',[.08,.56,.94,.93],['ch05_intext_11']),
 (11,'5.15',[.09,.38,.555,.73],[f'ch05_act_5_{n}' for n in range(1,7)]),
 (12,'5.16',[.515,.40,.975,.72],[f'ch05_act_6_{n}' for n in range(1,8)]+['ch05_pp_7','ch05_whatif_prompt1']),
 (13,'5.17',[.035,.18,.445,.525],[f'ch05_act_7_{n}' for n in range(1,8)]),
 (14,'5.18',[.725,.60,.985,.80],['ch05_intext_22']),
 (14,'5.19',[.15,.60,.73,.88],['ch05_intext_20','ch05_intext_21']),
 (15,'5.20',[.63,.16,.96,.335],['ch05_act_8_prompt1']),
 (15,'5.21',[.06,.365,.515,.765],['ch05_intext_24']),
 (16,'5.22',[.565,.11,.95,.355],['ch05_intext_25']),
 (16,'5.23',[.485,.45,.93,.635],['ch05_intext_27','ch05_act_9_prompt1']),
 (17,'5.24',[.025,.055,.39,.25],['ch05_intext_29','ch05_think_3']),
 (17,'table5.1',[.10,.655,.875,.94],['ch05_act_9_prompt1']),
 (19,'table5.2',[.20,.66,.87,.93],['ch05_ex_3']),
 (20,'table5.3',[.11,.50,.86,.795],['ch05_ex_7']),
 (21,'5.25',[.21,.155,.89,.41],['ch05_ex_11']),
 (21,'table5.4',[.11,.50,.90,.72],['ch05_ex_13']),
 (22,'5.26',[.625,.10,.965,.305],['ch05_ex_15']),
 (22,'table5.5',[.105,.30,.92,.415],['ch05_ex_15']),
]
def main():
    if state(5).get('status') in ('passed','human_review'):raise SystemExit('Finished chapter is protected.')
    if (ROOT/'input/ch05/figure_manifest.json').exists():raise SystemExit('Chapter5figures already registered; refine existing rows instead of re-extracting.')
    ids={}
    for page,figure,bbox,qids in FIGURES:ids[figure]=crop(5,page,figure,bbox,qids)
    write(ROOT/'input/ch05/figure_manifest.json',[{'page':p,'figure':f,'bbox_normalized':b,'question_ids':q,'image_id':ids[f]} for p,f,b,q in FIGURES])
    write(ROOT/'generator/ch05_image_ids.json',ids);log(5,'registry',f'Inspected 22 page images; registered {len(ids)} scientific figures/tables before solutions.')
    print(f'Registered {len(ids)} chapter5 scientific figures/tables.')
if __name__=='__main__':main()
