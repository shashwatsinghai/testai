from common import ROOT,write,log,state
from registry import crop
FIGURES=[
(1,'slides',[0,.17,1,.53],[f'ch07_think_{n}' for n in (1,2,3)]),
(1,'7.1',[.318,.713,.819,.849],['ch07_intext_1']),
(2,'7.2',[.518,.083,.970,.348],['ch07_intext_2']),
(2,'7.3',[.572,.718,.951,.920],['ch07_intext_2']),
(3,'7.4',[.640,.202,.915,.412],['ch07_intext_3']),
(3,'7.5',[.072,.460,.213,.606],['ch07_intext_4']),
(3,'7.6',[.065,.678,.323,.813],['ch07_intext_4']),
(4,'7.7',[.107,.232,.775,.447],['ch07_examples_7_1','ch07_examples_7_2']),
(5,'7.8',[.04,.076,.219,.535],['ch07_intext_5','ch07_intext_6']),
(5,'7.9',[.723,.784,.898,.927],['ch07_examples_7_3']),
(6,'7.10',[.669,.163,.963,.710],['ch07_intext_7','ch07_ex_4']),
(6,'7.11',[.108,.725,.784,.874],['ch07_intext_8']),
(8,'7.12',[.656,.187,.961,.364],['ch07_examples_7_6']),
(8,'7.13a',[.780,.647,.963,.793],['ch07_intext_9']),
(8,'7.13b',[.772,.815,.974,.956],['ch07_intext_9']),
(9,'7.14',[.033,.080,.220,.335],['ch07_intext_10']),
(9,'7.15',[.220,.510,.894,.616],['ch07_intext_11']),
(9,'7.16',[.020,.595,.228,.859],['ch07_intext_12']),
(10,'7.17',[.670,.274,.964,.378],[f'ch07_act_1_{n}' for n in (1,2,3)]),
(10,'7.18',[.779,.627,.949,.900],['ch07_intext_13']),
(11,'7.19',[.039,.504,.221,.807],['ch07_pp_7']),
(12,'7.20',[.488,.373,.963,.582],[f'ch07_act_2_{n}' for n in (1,2,3)]+['ch07_intext_14']),
(13,'7.21',[.04,.519,.287,.664],['ch07_examples_7_9']),
(14,'7.22',[.504,.216,.851,.430],['ch07_pp_8']),
(15,'7.23',[.080,.375,.215,.493],['ch07_intext_15','ch07_ex_7']),
(15,'7.24',[.047,.491,.382,.744],['ch07_intext_15']),
(15,'7.25',[.638,.774,.856,.905],['ch07_intext_16']),
(16,'7.26',[.105,.165,.786,.382],['ch07_intext_17','ch07_intext_18']),
(16,'7.27',[.538,.467,.925,.795],[f'ch07_act_3_{n}' for n in (1,2,3,4)]),
(17,'7.28',[.100,.083,.900,.239],['ch07_intext_19']),
(17,'7.29',[.034,.664,.223,.768],['ch07_examples_7_12']),
(17,'7.30',[.739,.803,.897,.916],['ch07_pp_10']),
(18,'7.31',[.653,.135,.963,.292],[f'ch07_act_4_{n}' for n in (1,2,3)]),
(18,'7.32',[.650,.320,.970,.514],['ch07_intext_20']),
(18,'7.33',[.653,.731,.965,.929],[f'ch07_act_5_{n}' for n in range(1,8)]),
(19,'table7.1',[.220,.260,.899,.432],['ch07_act_5_7','ch07_act_5_analysis_1']),
(19,'7.34',[.076,.739,.320,.919],['ch07_examples_7_13']),
(20,'table7.2',[.146,.159,.911,.525],['ch07_intext_21','ch07_pp_11','ch07_pp_12']),
(20,'7.35',[.553,.703,.746,.834],['ch07_pp_11']),
(21,'7.36',[.599,.119,.869,.314],['ch07_intext_22']),
(23,'7.37',[.042,.254,.315,.425],['ch07_ex_11']),
(23,'7.38',[.040,.440,.293,.607],['ch07_ex_13']),
(23,'7.39',[.036,.626,.299,.800],['ch07_ex_14']),
(24,'7.40',[.638,.153,.780,.489],['ch07_beyond_1']),
]
if __name__=='__main__':
    if state(7).get('status') in ('passed','human_review'):raise SystemExit('Finished chapter protected.')
    if (ROOT/'input/ch07/figure_manifest.json').exists():raise SystemExit('Already extracted; refine existing rows.')
    rows=[];ids={}
    for p,f,b,q in FIGURES:
        iid=crop(7,p,f,b,q);ids[f]=iid;rows.append({'page':p,'figure':f,'bbox_normalized':b,'question_ids':q,'image_id':iid})
    write(ROOT/'input/ch07/figure_manifest.json',rows);write(ROOT/'generator/ch07_image_ids.json',ids)
    log(7,'registry','All24sourcepages inspected;40numberedfigures,2tables andcover cropped;7.13 has2panels. Registered44sourcecrops before answers.')
    print(len(ids),'source crops registered.')
