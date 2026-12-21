#!/usr/bin/env python3
"""Wave 33A verify: OPEN_MARKED_GAP_EQUALITY (variable versus equal interval lengths under g_2 <= 1).

Exact int / Fraction arithmetic only. No binary floats. Checks raise ValueError (-O safe).
Reads ../native/ read-only (stdlib JSON plus a regex for objects.yaml, no PyYAML) and imports ../native/oracle.py
unmodified for verify_lp_dual_exact.

S1  equal-length word test (THM_STATIONARY_WORDS Step 1): dual certificates, j_n - 1 infeasible, n = 2..8
S2  equal-length word test: rotation-invariant primal certificates, j_n feasible, n = 2..8; table and bathtub
S3  two-length word test at n = 4 (long length 3/2, 2 and 3): dual certificates and grid thresholds
S4  the 3/2 ladder and its Gram obstruction (covering, packing, lattice n = 2)
S5  homogenization witnesses and the ratio window
S6  delta schema, ID collisions and dangling references against native/
"""
import json
import re
import sys
import time
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
NATIVE = HERE.parent / "native"
sys.dont_write_bytecode = True  # native/ stays read-only
sys.path.insert(0, str(NATIVE))
import oracle  # noqa: E402  (unmodified shared toolbox: verify_lp_dual_exact)
PINNED_BASE = 649  # claims at 674f37db; native/ may be resynced later, so only >= is checked
J = {2: 3, 3: 4, 4: 6, 5: 7, 6: 9, 7: 10, 8: 12}


def check(cond, msg):
    if not cond:
        raise ValueError("CHECK FAILED: " + msg)


DATA = json.loads(r'''{"eq_dual":[[2,2,4,[0,0,1333333,0],[0,0,0,0,1333333,0]],[3,3,5,[0,0,1500000,0,0],[0,0,1500000,0,0,1500000,1500000,0,0,0]],[4,5,6,[0,0,1089362,1089362,0,0],[0,0,0,1089362,0,0,0,1089362,1089362,0,0,0,0,0,0]],[5,6,8,[0,0,0,1211240,1211240,0,0,0],[0,0,0,0,1211240,0,0,0,0,0,1211240,1211240,0,0,0,1211240,1211240,1211240,0,0,0,0,0,0,0,0,0,0]],[6,8,9,[0,0,0,1038462,1038462,1038462,0,0,0],[0,0,0,0,0,1038462,0,0,0,0,0,0,1038462,1038462,0,0,0,0,1038462,1038462,1038462,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]],[7,9,10,[0,0,0,1067111,1067111,1067111,1067111,0,0,0],[0,0,0,0,0,0,1067111,0,0,0,0,0,0,0,1067111,1067111,0,0,0,0,0,1067111,1067111,1067111,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]],[8,11,13,[0,0,0,0,0,1043035,1043035,1043035,0,0,0,0,0],[0,0,0,0,0,0,0,1043035,0,0,0,0,0,0,0,0,0,0,1043035,1043035,0,0,0,0,0,0,0,0,1043035,1043035,1043035,0,0,0,0,0,0,1043035,1043035,1043035,1043035,0,0,0,0,1043035,1043035,1043035,1043035,1043035,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]],"eq_primal":[[2,3,4,8,[["0xb7",4991764778],["0xab",2520588056],["0xbf",2487647166]]],[3,4,9,18,[["0x2552a",1144324516],["0x24a72",2239635728],["0x25553",2157946887],["0x2492a",2182453539],["0x2aaaa",22388794],["0x24932",16337768],["0x249c9",2228743883],["0x24e53",8168884]]],[4,6,16,32,[["0x8a314a91",915463252],["0x89224934",639388689],["0x88a46511",707312376],["0x8a4924b4",903874336],["0x8915c89c",35047102],["0x92524a52",1181364545],["0x88988989",342838305],["0x88a28a2a",833578701],["0x88b1244a",164362253],["0x88f18d14",113034149],["0x8918a546",972849620],["0x894a5225",659726781],["0x89d151a2",1737902208],["0x88912b5a",793257684]]],[5,7,25,50,[["0x210a885442288",173770205],["0x2112486844922",298467158],["0x2112112222244",431278798],["0x2114445091144",89916599],["0x210842850a122",324215483],["0x2110924844284",88904359],["0x2109088a2150a",876888671],["0x210a848454224",1123173850],["0x2108843c28842",126526471],["0x2124249242488",442964782],["0x210850a218443",160686691],["0x210a244285422",611175227],["0x2112248892488",182475067],["0x2124912492248",601397798],["0x2109142485086",506082346],["0x212121212142c",241508363],["0x2110908a28544",643967746],["0x211428a214444",226981984],["0x2109228a14222",105736732],["0x2114288a28886",207653608],["0x210a211212424",8087769],["0x21092288a2284",1468923560],["0x2112424890924",799897209],["0x2111424222884",259319524]]],[6,9,36,72,[["0x822122825050541488",160499919],["0x8210c11a08a0850821",247314836],["0x8220a5124414210862",160282208],["0x820924212824124124",127514296],["0x822124882482248544",654264925],["0x8209050a44a110a850",36514252],["0x822148848882414122",983448686],["0x821108521110a12208",475487737],["0x820909090894824292",90611253],["0x822222228888a10888",27907139],["0x8210822088282b0a12",271552887],["0x822248248284482444",577222620],["0x821084884a09048824",81630998],["0x820891052448445044",54570866],["0x822411412221091412",18910795],["0x8222444889210a0a88",702067501],["0x821084284821421484",824266559],["0x820e08521244221208",480832201],["0x820b410848a0884848",225285984],["0x8210a4421122448844",180341769],["0x822210844423214888",114438358],["0x821122214288504842",272648459],["0x842224448444888448",518110706],["0x821212231210948844",142786651],["0x820924224244229054",336616196],["0x820822412c21841106",223367273],["0x821289082448258414",208056313],["0x82224850a109121050",351093415],["0x820889208905091048",193306766],["0x822448282441211084",1089858812],["0x821222144444909111",169189620]]],[7,10,49,98,[["0x2042205102212082420881088",29460539],["0x2040821090409090484120888",538107676],["0x2040884241020902220410908",228147380],["0x2042221088442111040884084",247398502],["0x2049041110248482088124104",457984712],["0x2044221208208210424221208",241702277],["0x2040822048104902409040920",216498806],["0x2040840881502222204108824",3671773],["0x2040882081240884841210208",235523056],["0x204208120909081090840a408",542806392],["0x2040888104822210490811024",88676818],["0x2044088484220482120824102",338760504],["0x2042090422212108112044098",62318689],["0x2041111110222044141081204",724718614],["0x2041110425022110821024120",159671391],["0x2041041108884840921024108",46764031],["0x2044120842410420908212108",238468059],["0x2042204824104444410412408",535177843],["0x2042220484414108444422204",11520459],["0x2041240844240842211048410",99625135],["0x2042212049044088110824204",235818754],["0x2042090232109082420848220",116805348],["0x2041212082048109025040884",181890635],["0x2042092048484442044084204",488068278],["0x2040829020908109041481028",191227920],["0x2041102504204441024248110",417801193],["0x204090240a08108212040b408",134351067],["0x2041108888842411210241090",464388963],["0x2048208484904841090841090",112693468],["0x2040888840888420442412408",75588724],["0x2041208408881210282082482",25674338],["0x2041048242408242088811108",341918173],["0x2044108884441024102222110",389250755],["0x2040908410212042410884088",244051105],["0x2044088222102902210412084",584926259],["0x2040848120424090420888814",388404548],["0x204110815020a048212102110",100073474],["0x2041110221090248411021084",15379217],["0x2042410408820482208408484",303815445],["0x2041022102241044422109024",140869680]]],[8,12,64,128,[["0x80810440810491010220410204082484",66912074],["0x80820888088120881208104820220510",73084559],["0x80842084420220882101088202481108",70370988],["0x80808340822022082082101084044210",132967943],["0x80811042241088209208810208822024",329489972],["0x80808124048280820881028241080902",4620341],["0x80808280910144220888082211044040",155264162],["0x80824044222044202284110108810808",91978747],["0x8080814c120202a04104108902104110",65492063],["0x80844120880884204104220881048104",900189717],["0x80808848204221048102241010880824",186312864],["0x80822041280840820220242202480884",161925798],["0x80810220244048204089042024410810",422797123],["0x80808840822024202109080842028210",36316410],["0x8080841208844281084410108a211040",39119534],["0x80811102104062042108408484108810",141494190],["0x808080a08104044a1088081012421014",203938329],["0x8081150108a841040881081202088204",86220560],["0x80842040822021088440822101108120",179336507],["0x80810240884421012210881088420810",523761185],["0x80881101108101208410208810442902",21309673],["0x80810881120422104422088204049020",25918529],["0x80824084044110290202404814248140",528408503],["0x8082104088108a040811088102404148",80626500],["0x80808810422020404484204094202110",63146100],["0x80812041210203084221044080820448",504556946],["0x80814048240491010440480824048208",67886359],["0x8080848410221020882240440901020a",34916632],["0x8081120440440a410108150144108404",117117131],["0x8081040408901080904290110122080c",308460165],["0x8080a101108090114081084404108844",325211789],["0x808204042020c8220882022110241220",72373003],["0x80810840808404144211084211041128",22926350],["0x80809010421044108444104210221014",268691741],["0x80808241082020808422042025024104",276770471],["0x80809104408881048108220822040440",174706893],["0x8080940884108211010c204208108810",251988343],["0x80822104205040502082041104405020",94849949],["0x80808110411020404808981010412a04",85459749],["0x8081010221011088440a808808204210",424351374],["0x80808408412901204210105202404110",42235068],["0x80821040824102410209048824821410",248301458],["0x808090410a021042082049012021080c",56684557],["0x808104880848a0820248111202240420",48355489],["0x80810441020244042208620410490810",12600646],["0x80809210840840808822020408202124",32508873],["0x8080840808094080921010a811040920",242274348],["0x80810810880885011081440420204408",170223701],["0x80812202501104121104411080882208",787055127],["0x80808904080884820412108808840808",199658690],["0x80820808240890204128128088108104",362407594],["0x80821044081088084422240881102024",176425187]]]],"eq_half":[4,11,32,32,[["0x8a525294",1294157327],["0x88a25114",934569057],["0x88888b47",85690040],["0x894518a2",510973713],["0x89294894",950580747],["0x8888f114",128047967],["0x8915148b",658604837],["0x891a2514",1707439471],["0x88a25116",195785187],["0x888a229e",50501041],["0x8924a492",347474793],["0x88a22c46",64914872],["0x888a28a2",1160730523],["0x8944a914",501050880],["0x88949494",676215629],["0x89122945",733263917]]],"mk_dual":[[4,8,10,3,1,[0,0,0,0,1066667,1066667,0,0,0,0],[0,0,1066667,1066667,1066667,1066667,1066667,1066667,0,0],[[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,1066667,0,0,0],[0,0,0,0,0,0,1066667,1066667,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0]],[[0,0,0,0,0,0,0,0,1066667,0],[0,0,0,0,0,0,0,0,1066667,1066667],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0]],[[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,1066667,0],[0,0,0,0,0,0,0,0,1066667,1066667],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[1066667,1066667,0,0,0,0,0,0,0,0],[0,1066667,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0]]],[4,8,10,1,2,[0,0,0,0,1019920,1019920,0,0,0,0],[0,0,1019920,1019920,1019920,1019920,1019920,1019920,0,0],[[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,1019920,0,0,0],[0,0,0,0,0,0,1019920,1019920,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0]],[[0,0,0,0,0,0,0,0,1019920,0],[0,0,0,0,0,0,0,0,1019920,1019920],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0]],[[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,1019920,0],[0,0,0,0,0,0,0,0,1019920,1019920],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[1019920,1019920,0,0,0,0,0,0,0,0],[0,1019920,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0]]],[4,6,10,3,1,[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,1333333,1333333,0,0,0,0],[[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,1333333,0,0,0,0],[0,0,0,0,0,1333333,1333333,0,0,0],[0,0,0,0,0,1333333,1333333,1333333,0,0],[0,0,0,0,0,1333333,1333333,1333333,1333333,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0]],[[0,0,0,0,0,0,1333333,0,0,0],[0,0,0,0,0,0,1333333,1333333,0,0],[0,0,0,0,0,0,1333333,1333333,1333333,0],[0,0,0,0,0,0,1333333,1333333,1333333,1333333],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0]],[[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,1333333,0,0,0],[0,0,0,0,0,0,1333333,1333333,0,0],[0,0,0,0,0,0,1333333,1333333,1333333,0],[0,0,0,0,0,0,1333333,1333333,1333333,1333333],[1333333,1333333,1333333,1333333,0,0,0,0,0,0],[0,1333333,1333333,1333333,0,0,0,0,0,0],[0,0,1333333,1333333,0,0,0,0,0,0],[0,0,0,1333333,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0]]],[4,6,10,2,2,[0,0,0,0,0,1142857,0,0,0,0],[0,0,0,0,1142857,1142857,1142857,0,0,0],[[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,1142857,0,0,0],[0,0,0,0,0,0,1142857,1142857,0,0],[0,0,0,0,0,0,1142857,1142857,1142857,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0]],[[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,1142857,0,0],[0,0,0,0,0,0,0,1142857,1142857,0],[0,0,0,0,0,0,0,1142857,1142857,1142857],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0]],[[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,1142857,0,0],[0,0,0,0,0,0,0,1142857,1142857,0],[0,0,0,0,0,0,0,1142857,1142857,1142857],[0,0,0,0,0,0,0,0,0,0],[0,1142857,1142857,1142857,0,0,0,0,0,0],[0,0,1142857,1142857,0,0,0,0,0,0],[0,0,0,1142857,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0]]],[4,6,10,0,3,[2000000,2000000,2000000,2000000,2000000,2000000,2000000,2000000,2000000,2000000],[0,0,0,0,1376344,1376344,0,0,0,0],[[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0]],[[0,0,0,0,0,0,1376344,0,0,0],[0,0,0,0,0,0,1376344,1376344,0,0],[0,0,0,0,0,0,1376344,1376344,1376344,0],[0,0,0,0,0,0,1376344,1376344,1376344,1376344],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0]],[[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0]]],[4,12,14,2,1,[0,0,0,0,0,0,1019920,1019920,0,0,0,0,0,0],[0,0,1019920,1019920,1019920,1019920,1019920,1019920,1019920,1019920,1019920,1019920,0,0],[[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,1019920,0,0,0,0,0],[0,0,0,0,0,0,0,0,1019920,1019920,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0]],[[0,0,0,0,0,0,0,0,0,0,0,0,1019920,0],[0,0,0,0,0,0,0,0,0,0,0,0,1019920,1019920],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0]],[[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,1019920,0],[0,0,0,0,0,0,0,0,0,0,0,0,1019920,1019920],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[1019920,1019920,0,0,0,0,0,0,0,0,0,0,0,0],[0,1019920,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0]]]]}''')


# ---------------------------------------------------------------- S1
def min_equal(n, W, Y, Z):
    """min over binary words of length W with every n-window nonempty of sum Y_i w_i + sum_{i<k} Z_ik w_i w_k."""
    best = [None]
    ones = []

    def rec(i, zr, cost):
        if i == W:
            if best[0] is None or cost < best[0]:
                best[0] = cost
            return
        c = cost + Y[i]
        for k in ones:
            c += Z[k][i]
        ones.append(i)
        rec(i + 1, 0, c)
        ones.pop()
        if zr + 1 < n:
            rec(i + 1, zr + 1, cost)

    rec(0, 0, 0)
    return best[0]


def valid_words(n, W):
    out = []

    def rec(pref, zr):
        if len(pref) == W:
            out.append(tuple(pref))
            return
        rec(pref + [1], 0)
        if zr + 1 < n:
            rec(pref + [0], zr + 1)

    rec([], 0)
    return out


def s1_equal_duals():
    """Upper constraints only, so the certificate also covers count words: lowering a count >= 2 to 1 keeps
    every window positive and cannot raise a form with nonnegative coefficients."""
    seen = {}
    for n, jbad, W, Y, Zl in DATA["eq_dual"]:
        check(W <= 2 * n * n and jbad == J[n] - 1, "dual window or target")
        check(all(isinstance(v, int) and v >= 0 for v in Y + Zl), "dual sign")
        Z = [[0] * W for _ in range(W)]
        for (i, k), v in zip(combinations(range(W), 2), Zl):
            Z[i][k] = v
        g = min_equal(n, W, Y, Z)
        # E G <= p sum Y + p^2 sum Z with p = jbad/n^2, while G >= g on every valid word
        check(g * n ** 4 > jbad * n * n * sum(Y) + jbad * jbad * sum(Zl), "dual margin n=%d" % n)
        # the same certificate through the shared verifier: min t s.t. c_r t - sum_w P_w a_r(w) >= 0, sum_w P_w >= 1
        p = F(jbad, n * n)
        prs = list(combinations(range(W), 2))
        ws = valid_words(n, W)
        cr = [p] * W + [p * p] * len(prs)
        A = [[-w[i] for w in ws] + [cr[i]] for i in range(W)]
        A += [[-(w[i] * w[k]) for w in ws] + [cr[W + q]] for q, (i, k) in enumerate(prs)]
        A.append([1] * len(ws) + [0])
        T = p * sum(Y) + p * p * sum(Zl)
        y = [F(v) / T for v in Y + Zl] + [F(g) / T]
        bound = oracle.verify_lp_dual_exact(A, [0] * (len(A) - 1) + [1], [0] * len(ws) + [1], y)
        check(bound == F(g) / T and bound > 1, "oracle dual n=%d" % n)
        seen[n] = jbad
    check(sorted(seen) == list(range(2, 9)), "dual coverage")
    return seen


# ---------------------------------------------------------------- S2
def cyclic_law_ok(n, p, W, cert):
    """Law = uniformly rotated random cyclic word. Checks cyclic coverage, p - p^2/K <= E X_i <= p and
    E X_i X_k <= p^2 at every lag; counts are 0/1 so the same-cell factorial moment is 0."""
    K = 512 * n
    tot = sum(c for _, c in cert)
    check(tot > 0 and all(c > 0 for _, c in cert), "weights")
    mean = 0
    pair = [0] * W
    for hx, c in cert:
        m = int(hx, 16)
        w = [(m >> (W - 1 - i)) & 1 for i in range(W)]
        check(all(any(w[(i + t) % W] for t in range(n)) for i in range(W)), "cyclic coverage")
        ones = [i for i in range(W) if w[i]]
        s = set(ones)
        mean += c * len(ones)
        for d in range(1, W):
            pair[d] += c * sum(1 for i in ones if (i + d) % W in s)
    mean = F(mean, W * tot)
    check(p - p * p / K <= mean <= p, "mean window n=%d" % n)
    check(all(F(pair[d], W * tot) <= p * p for d in range(1, W)), "pair bound n=%d" % n)
    return len(cert)


def bathtub_ok(n, j):
    """Lattice nearest-neighbour bathtub: gap in {1..n}, P(gap = r) <= p, mean gap >= 1/p."""
    p = F(j, n * n)
    left, mean, r = F(1), F(0), n
    while left > 0 and r >= 1:
        q = min(p, left)
        mean += q * r
        left -= q
        r -= 1
    return left == 0 and mean * p >= 1


def s2_equal_primals():
    sizes = {}
    for n, pn, pd, W, cert in DATA["eq_primal"]:
        check(W == 2 * n * n and F(pn, pd) == F(J[n], n * n), "primal target")
        sizes[n] = cyclic_law_ok(n, F(pn, pd), W, cert)
    check(sorted(sizes) == list(range(2, 9)), "primal coverage")
    # native Step 11 replay: nine fair bits, cell = indicator of a nondecrease
    cnt = [0] * 8
    pr = {}
    for m in range(512):
        b = [(m >> i) & 1 for i in range(9)]
        x = [1 if b[i] <= b[i + 1] else 0 for i in range(8)]
        check(all(x[i] + x[i + 1] >= 1 for i in range(7)), "nine bits coverage")
        for i in range(8):
            cnt[i] += x[i]
            for k in range(i + 1, 8):
                pr[(i, k)] = pr.get((i, k), 0) + x[i] * x[k]
    check(all(F(c, 512) == F(3, 4) for c in cnt) and max(pr.values()) * 16 <= 9 * 512, "nine bits moments")
    table = []
    for n in range(2, 9):
        j = J[n]
        check(j == (3 * n) // 2 and 3 * n - 1 <= 2 * j <= 3 * n, "j_n = floor(3n/2) = ceil((3n-1)/2)")
        check(bathtub_ok(n, j) and not bathtub_ok(n, j - 1), "j_n is the lattice bathtub threshold")
        lo, hi = F(j - 1, n), F(n + 1) * (j + F(5, 4)) / (n * n)
        check(lo < F(3, 2) < hi, "small-n bounds straddle 3/2")
        table.append((n, j, lo, hi))
    return sizes, table


# ---------------------------------------------------------------- S3
def min_marked(n, Ln, W, YU, YD, ZUU, ZDD, ZUD):
    """min over words in {0,U,D}^W covering every grid point g in [Ln/2, W-Ln/2] (U in cells [g-n/2, g+n/2-1]
    or D in cells [g-Ln/2, g+Ln/2-1]) of the nonnegative linear plus pair form."""
    h1, h2 = n // 2, Ln // 2
    w = [0] * W
    us, ds = [], []
    best = [None]

    def ok(i):
        g = i + 1 - h2
        if g < h2 or g > W - h2:
            return True
        return any(w[k] == 2 for k in range(g - h2, g + h2)) or any(w[k] == 1 for k in range(g - h1, g + h1))

    def rec(i, cost):
        if i == W:
            if best[0] is None or cost < best[0]:
                best[0] = cost
            return
        w[i] = 0
        if ok(i):
            rec(i + 1, cost)
        w[i] = 1
        c = cost + YU[i]
        for k in us:
            c += ZUU[k][i]
        for k in ds:
            c += ZUD[i][k]
        us.append(i)
        if ok(i):
            rec(i + 1, c)
        us.pop()
        w[i] = 2
        c = cost + YD[i]
        for k in ds:
            c += ZDD[k][i]
        for k in us:
            c += ZUD[k][i]
        ds.append(i)
        if ok(i):
            rec(i + 1, c)
        ds.pop()
        w[i] = 0

    rec(0, 0)
    return best[0]


def s3_two_length():
    """A cell holding both types is replaced by D alone (its window contains the U window), and counts >= 2 by 1,
    so three symbols suffice for a nonnegative form. Infeasibility at (j1, j2) kills every componentwise smaller pair."""
    bad = {8: {(5, 0)}, 6: {(5, 0)}, 12: {(5, 0)}}  # (5,0) is the equal-length dual of S1 at n = 4
    for n, Ln, W, j1, j2, YU, YD, ZUU, ZDD, ZUD in DATA["mk_dual"]:
        check(n == 4 and Ln in (6, 8, 12) and W <= 2 * n * n, "marked window")
        flat = YU + YD + [v for M in (ZUU, ZDD, ZUD) for row in M for v in row]
        check(all(isinstance(v, int) and v >= 0 for v in flat), "marked dual sign")
        g = min_marked(n, Ln, W, YU, YD, ZUU, ZDD, ZUD)
        pU, pD = F(j1, n * n), F(j2, n * n)
        rhs = (pU * sum(YU) + pD * sum(YD) + pU * pU * sum(map(sum, ZUU)) + pD * pD * sum(map(sum, ZDD))
               + pU * pD * sum(map(sum, ZUD)))
        check(g > rhs, "marked dual margin %s" % ((Ln, j1, j2),))
        bad[Ln].add((j1, j2))
    check(bad[8] == {(5, 0), (3, 1), (1, 2)} and bad[6] == {(5, 0), (3, 1), (2, 2), (0, 3)}, "corner set")
    check(bad[12] == {(5, 0), (2, 1)}, "corner set, length 3")
    dom = lambda pt, S: any(pt[0] <= a and pt[1] <= b for a, b in S)
    # long length 2: cost j1 + 2 j2 on the integer grid; every point of cost <= 5 fails, (6,0) passes (S2)
    check(all(dom((a, b), bad[8]) for a in range(6) for b in range(3) if a + 2 * b <= 5), "length-2 grid")
    # long length 3: cost j1 + 3 j2; every point of cost <= 5 fails, (6,0) passes
    check(all(dom((a, b), bad[12]) for a in range(6) for b in range(2) if a + 3 * b <= 5), "length-3 grid")
    # long length 3/2: cost j1 + 3 j2 / 2 is a half-integer; every integer pair of cost <= 5 fails, so the
    # two-length threshold is at least 11/2
    check(all(dom((a, b), bad[6]) for a in range(6) for b in range(4) if 2 * a + 3 * b <= 10), "length-3/2 grid")
    # the equal-length test fails at 5 (S1) and passes at cost 11/2 (p = 11/32): its half-grid threshold is 11/2
    n, pn, pd, W, cert = DATA["eq_half"]
    check((n, F(pn, pd), W) == (4, F(11, 32), 32), "half-grid target")
    cyclic_law_ok(n, F(pn, pd), W, cert)
    return {k: sorted(v) for k, v in bad.items()}


# ---------------------------------------------------------------- S4
def s4_ladder():
    mu = F(3, 2)
    a, b = F(1, 3), F(1)
    # bathtub optimum: density mu on [1/3, 1] has mass 1 and mean 1/mu
    check(mu * (b - a) == 1 and mu * (b * b - a * a) / 2 == 1 / mu, "uniform gap law")
    # renewal with that gap law: f_2 = f*f equals mu^2 (r - 2/3) on [2/3, 4/3], so f_1 + f_2 > mu on (2/3, 1)
    for r in (F(3, 4), F(5, 6), F(1)):
        check(mu + mu * mu * (r - 2 * a) > mu, "renewal overshoot")
    check(mu + mu * mu * (1 - 2 * a) == F(9, 4), "renewal pair density 9/4 at r = 1")
    # forced ladder: slot k is [(2k-1)/3, (2k+1)/3]; slots tile (1/3, oo), each has mass 1 and mean 2k/3
    for k in range(1, 40):
        lo, hi = F(2 * k - 1, 3), F(2 * k + 1, 3)
        check(mu * (hi - lo) == 1 and (lo + hi) / 2 == k / mu, "ladder slot")
        check(hi == F(2 * (k + 1) - 1, 3), "ladder tiling")
    # packing dual (hard core 1, intensity 1/2): slot k is [2k-1, 2k+1]
    for k in range(1, 40):
        check(F(1, 2) * 2 == 1 and F(2 * k - 1 + 2 * k + 1, 2) == 2 * k, "packing ladder")
    # THM_VARIABLE_PALM (5): int over [A, B] of (r - u)_+ dr = a a' / 2 for clipped lengths
    grid = [F(i, 6) for i in range(1, 13)]
    for L in (F(1, 2), F(1), F(3, 2)):
        for l1 in grid:
            for l2 in grid:
                a1, a2 = min(l1, L), min(l2, L)
                u = ((l1 - a1) + (l2 - a2)) / 2
                A, B = abs(l1 - l2) / 2, (l1 + l2) / 2
                lo = max(A - u, 0)
                check(((B - u) ** 2 - lo ** 2) / 2 == a1 * a2 / 2, "pair charge identity")
    # Gram obstruction. D_k = x_k - k/mu has every pairwise difference uniform on [-1/3, 1/3]; at t = 9 pi / 2 the
    # common characteristic value is c = sin(3 pi/2)/(3 pi/2) = -2/(3 pi) < -7/33 because pi < 22/7.
    c_upper = -F(2) / (3 * F(22, 7))  # c < c_upper because pi < 22/7
    c_lower = -F(2) / (3 * F(3))      # c > c_lower because pi > 3
    check(c_upper == -F(7, 33) and c_lower == -F(2, 9), "sinc bounds")
    # the K x K matrix (1-c) I + c J has eigenvalues 1-c and 1 + (K-1) c
    check(1 + 4 * c_lower > 0 and 1 + 5 * c_upper == -F(2, 33), "Gram positive at K = 5, fails at K = 6")
    # lattice n = 2: complement has hard core 2 and bathtub intensity 1/3 with gap uniform on {2,3,4}
    q = F(1, 3)
    check(q * 3 == 1 and q * (2 + 3 + 4) == 1 / q, "lattice bathtub at n = 2")
    phi = F(1 + 2 * (-1), 3)  # (1 + 2 cos t)/3 at t = pi
    check(phi == -F(1, 3) and 1 + 3 * phi == 0 and 1 + 4 * phi < 0, "lattice Gram fails at K = 5")
    return True


# ---------------------------------------------------------------- S5
def s5_homogenization():
    out = {}
    # subdivision: iid Bernoulli(p) parents at even cells, each split into two adjacent children, uniform phase
    for p in (F(1, 2), F(1, 3), F(3, 4)):
        lag1 = (p + p * p) / 2  # same parent with probability 1/2
        check(lag1 > p * p and lag1 / (p * p) == (1 + p) / (2 * p), "subdivision breaks the pair bound")
    out["subdivision"] = (F(1, 2) + F(1, 4)) / 2 / F(1, 4)
    # scale mixture: with probability w the whole configuration carries mark a and is product-saturated
    for w in (F(1, 2), F(1, 3), F(9, 10)):
        lam, rho2 = F(1, 2), F(1, 4)
        check((w * rho2) / (w * lam) ** 2 == 1 / w and 1 / w > 1, "mixture inflates g_2 by 1/w")
    out["mixture"] = F(2)
    # a lattice artifact to keep out of the comparison: the all-ones configuration on Z has p = 1 and every pair
    # expectation 1 <= p^2, so one-cell intervals cover at cost 1 and any length set containing one cell is trivial
    check(F(1) * F(1) <= F(1) ** 2 and F(1) * 1 == 1, "one-cell lattice")
    # ratio window: m >= mu_* lbar/lmax, and 3/2 < mu_var <= mu_* <= 19/12 (audited) or 8195/5184 (Wave 32A)
    check(F(19, 12) / F(3, 2) == F(19, 18) and F(8195, 5184) / F(3, 2) == F(8195, 7776), "gain window")
    check(F(8195, 5184) < F(19, 12) and F(8195, 7776) < F(1054, 1000) and F(19, 18) < F(1056, 1000), "window size")
    out["window"] = (F(19, 18), F(8195, 7776))
    # two lengths a < b, Palm fractions (1-q, q), marks mean-independent of the adjacent gap: a gap r in (a, (a+b)/2]
    # forbids the pair (a, a), so 2(1-q) <= 1; the mean length a + q(b-a) is then at least (a+b)/2 >= r
    for a, b in ((F(1, 2), F(3, 2)), (F(2, 3), F(4, 3)), (F(1), F(2))):
        for q in (F(1, 2), F(2, 3), F(9, 10)):
            check(2 * (1 - q) <= 1 and a + q * (b - a) >= (a + b) / 2, "union bound")
        check(a + F(49, 100) * (b - a) < (a + b) / 2, "union bound is sharp at q = 1/2")
    return out


# ---------------------------------------------------------------- S6
def s6_schema():
    native = {}
    for line in (NATIVE / "claims.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            c = json.loads(line)
            native[c["id"]] = c
    check(len(native) >= PINNED_BASE, "native claim graph shrank below the pinned base")
    for need in ("OPEN_MARKED_GAP_EQUALITY", "THM_VARIABLE_PALM", "THM_CP_GAPS", "THM_STATIONARY_WORDS",
                 "THM_MARKED_PACKING", "THM_W23B_MU_STAR_GT_3Q"):
        check(need in native, "missing native card " + need)
    check(native["OPEN_MARKED_GAP_EQUALITY"]["status"] == "OPEN", "target card is no longer OPEN")
    pat = re.compile(r"^\s*-\s*id:\s*([A-Za-z0-9_]+)\s*$", re.M)
    native_obj = set(pat.findall((NATIVE / "objects.yaml").read_text(encoding="utf-8")))
    ytxt = (HERE / "delta_objects.yaml").read_text(encoding="utf-8")
    delta_obj = pat.findall(ytxt)
    check(len(delta_obj) == len(set(delta_obj)) and delta_obj, "duplicate or missing delta objects")
    check(all(x.startswith(("OBJ_W33A_", "EX_W33A_")) for x in delta_obj), "object prefix")
    check(not set(delta_obj) & (native_obj | set(native)), "object id collision")
    check("\t" not in ytxt and ytxt.count("objects:") == 1 and ytxt.count("counterexamples:") == 1, "yaml shape")
    cards = [json.loads(l) for l in (HERE / "delta_claims.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    keys = {"id", "kind", "status", "hypotheses", "conclusion", "depends_on", "killed_by", "source"}
    ids = [c["id"] for c in cards]
    check(len(ids) == len(set(ids)) and not set(ids) & (set(native) | native_obj | set(delta_obj)), "claim id collision")
    for c in cards:
        check(set(c) == keys, "schema keys " + c["id"])
        check("_W33A_" in c["id"], "id prefix " + c["id"])
        check(c["status"] in ("PROVED_UNAUDITED", "FALSIFIED", "OPEN"), "status " + c["id"])
        check(c["kind"] in ("theorem", "barrier", "falsified", "open_bridge"), "kind " + c["id"])
        check((c["kind"] == "falsified") == (c["status"] == "FALSIFIED") and (c["kind"] == "open_bridge") == (c["status"] == "OPEN"), "kind/status " + c["id"])
        check(all(isinstance(c[k], str) and c[k] for k in ("hypotheses", "conclusion", "source")), "text " + c["id"])
        check(all(x in native or x in ids for x in c["depends_on"]), "dangling depends_on " + c["id"])
        check(all(x in native_obj or x in delta_obj or x in native or x in ids for x in c["killed_by"]), "dangling killed_by " + c["id"])
        check(c["status"] != "FALSIFIED" or c["killed_by"], "falsified card without witness " + c["id"])
    return len(native), len(cards), len(delta_obj)


def main():
    t0 = time.perf_counter_ns()
    d = s1_equal_duals()
    print("S1 equal-length duals: j infeasible for j <= %s" % ", ".join("%d (n=%d)" % (d[n], n) for n in sorted(d)))
    sizes, table = s2_equal_primals()
    print("S2 equal-length primals (cyclic words used): %s" % ", ".join("n=%d:%d" % kv for kv in sorted(sizes.items())))
    print("   n  j_n  (j_n-1)/n  (n+1)(j_n+5/4)/n^2")
    for n, j, lo, hi in table:
        print("   %d  %-3d  %-9s  %s" % (n, j, lo, hi))
    bad = s3_two_length()
    print("S3 two-length word test n=4: infeasible corners long=3/2 %s, long=2 %s, long=3 %s" % (bad[6], bad[8], bad[12]))
    print("   long=2 and long=3: threshold 6 = j_4; long=3/2: threshold >= 11/2 = equal-length half-grid threshold")
    s4_ladder()
    print("S4 3/2 ladder: renewal pair density 9/4 > 3/2 at r=1; Gram value 1+5c <= -2/33 at six points; lattice n=2 fails at five")
    h = s5_homogenization()
    print("S5 homogenization: subdivision ratio %s at p=1/2, mixture ratio %s at w=1/2, gain window %s (audited) / %s (Wave 32A)" % (h["subdivision"], h["mixture"], h["window"][0], h["window"][1]))
    nn, nc, no = s6_schema()
    print("S6 schema: native claims %d (pinned base %d), delta claims %d, delta objects %d" % (nn, PINNED_BASE, nc, no))
    ms = (time.perf_counter_ns() - t0) // 10 ** 6
    print("ALL CHECKS PASSED in %d ms" % ms)
    return 0


if __name__ == "__main__":
    sys.exit(main())
