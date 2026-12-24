# Wave 73D · Two half starts at nine speeds

Step 1 [THM_W69D_DEFECT1_EIGHT, THM_W70D_DEFECT2_EIGHT]. For nine distinct positive integers V let L(V;β) be the maximum over real times y of the least ‖vy+β_v‖,
with ‖·‖ distance to the nearest integer. Passage means all distances ≥1/10. Take starts h_v/2 with seven stationary bits 0 and two moving bits 1.
Divide speeds by their gcd by surjectivity on time. Permute and sign freely since half starts are self-negative. A unit is prime to five.
On failure at least five rows are units. Otherwise clear the nonunits at 1/9 by the cited theorems, padding to eight with fresh stationary speeds.
Among five translates by fifths each unit spoils at most one. Also a stationary multiple of five is necessary by time 1/5.

## A core that survives a change of rows

Step 2 [1, OBJ_W73D_EXCHANGE]. Work modulo powers d of five. A representation uses independent signs and a common unit scaling absorbed into time.
The core C consists of stationary (1,3,4,5,7,9) and moving (3,12), with one further stationary row. Suppose C occurs at d≥625.
Lift the scaling to 5d keeping its first entry fixed, possible since it is a unit. The core becomes C+dz with first digit zero.
We show that failure forces another representation of C at 5d whenever 5d does not divide the extra speed.

Step 3 [2]. Zero digits already suffice for persistence. Otherwise use times x with numerator a mod 5 over 5d, a=1 or 2. The core phases are C_i x+a z_i/5+h_i/2. With B=625 mark centers j/B passing with added margin C_i/(2B).
For every nonzero code of seven digits ‘exchange’ finds m≥8 consecutive marks for some a. Their closed neighborhoods of radius 1/(2B)
give a passing interval of length m/B. Write the extra signed scaled row as u+db with 0≤u≤d/2. If u=0 it passes since b≠0 mod 5.
Otherwise if it spoils every allowed point there, successive phases in the open bad arc differ by u/d since its length is 1/5. The extreme points span at least (m−2)/B in time, so 5u(m−2)<B.

Step 4 [3]. For every such u,b test the same centers and both a with extra phase uj/B+ab/5 and margin u/(2B). A common mark suffices by rounding to an allowed time at cost ≤1/(2d). For the 24 misses the replay finds t mod 5
such that each digit z_i+tC_i vanishes mod 5, except possibly one stationary entry C_i=u with b+tu zero mod 5. Multiplication by 1+td and exchange with the extra row then restore C. This proves Step 2.
Unbounded persistence is impossible since the two entries 3 would impose equality up to sign on some fixed pair at unbounded moduli.

Step 5 [1–4]. Suppose no stationary row is divisible by 125. ‘tree’ scales a stationary unit to 1 and takes six further sorted stationary residues
1,…,62 and two sorted moving residues 0,…,62 after signing. Apply Step 1. At numerators 1,…,62 over 125 stationary passes residues 13,…,112,
moving loses 51,…,74. ‘rec’ intersects last-row loss masks over all numerators passing the first eight. Reflection gives full coverage.
Minimize each miss over stationary unit normalizations, centering signs and sorting within starts. Of 820413 misses 144232 remain.
At d=125 and 625 keep the first 1 and lift each other w independently to the centered magnitude of w+jd mod 5d, j=0,…,4.
‘Lift’ tries the first five digits and packs the last three into bits a+5b+25c. At each numerator passing the first six intersect with the union
of the last three loss masks, testing through half the modulus. Canonical counts are 578 and 1647.

Step 6 [5]. All but 97 final leaves contain C modulo 625 after scaling, impossible by Steps 2–4 since no stationary speed vanishes mod 125.
For the rest minimize the descending magnitude list over unit scalings modulo 3125. The resulting positive templates have maximum ≤150.
Move a stationary unit first and lift as in Step 2. At any first nonzero code of eight digits ‘fixed’ verifies a common mark as in Steps 3–4
on all nine rows with B=3125. If there is no departure, cross products with the first row vanish modulo unbounded powers, so the signed speeds
are proportional to the template. Repetitions are impossible and every distinct template passes at a tested tenth.
Hence reserve a stationary H divisible by 125. Call multiples of 25 heavy and all others lights. There are five to eight lights.

## Simultaneous heavy tests

Step 7 [definitions]. A list requires passage at each listed multiple of y, keeping starts fixed. Put T=(1,…,7), P=(1,2,3,5), S=(1,5).
Two distinct speeds with at most one moving pass T. Their raw phases fill ax=bz mod one for distinct coprime positive a,b by Bézout.
Each phase has a good interval of length ≥1/35, namely [1/10,9/70] stationary or [0,2/35] moving. At coefficient ≥35 fix the other phase
and use the grid. Otherwise ‘pairs’ checks intersection of projected good residues over 8400.

Step 8 [definitions]. Three distinct speeds with at most two moving pass P. Divide by the gcd. If the maximum is ≤2160 normalize one of two
same-start rows to 1 modulo the checked prime 2203, choosing the smaller of those speeds. ‘small’ tries both other residues 1,…,1101 after signing.
Testing numerators through half leaves 0,12,34 residue pairs for zero, one, two movers. For each miss undo scaling with every possible first speed,
both signs independently on the others and the stated ordering and distinctness. Some tested time (10j+1+5h)/(10nv) in one period from a row v and test n with bit h passes all tests.

Step 9 [8]. For larger maximum c put the c points at times j/c, 0≤j<c, into 40² equal boxes on the other two coordinates.
A difference gives a nonzero displacement by primitivity, fixing c and moving each other phase by <1/40 after centering.
Allow real steps then round to an integer at cost <1/80. If both vary, the real steps fill ax+bz=D mod one after reflections
with coprime positive a,b. ‘lines’ marks centers i/600 passing with margin 8n/600 on test n. Consecutive marks include the intervening segment since lifted acceptable intervals are separated by gaps of length 1/(5n)>1/600.

Step 10 [9]. For a run of m≥2 marks on x, a≥ceil(600/(m−1)) suffices by fixing a marked z, and likewise with roles reversed.
Below both limits the sums ai+bj of marks miss at most 165 classes mod 600. Zero is covered except possibly at a=b=1 for mixed starts,
where D cannot be identically zero by distinctness. As initial time varies, nonconstant D is uniform. The cost of requiring its nearest class
covered is ≤165/600, below the good mass on c by counting adjacent passing points in 600ths. Choose initial time accordingly,
adjust one marked phase by ≤1/1200 to reach the line, then round as above. With one varying coordinate first clear the two fixed rows
by the same zero-class argument on their actual ratio, then reach a mark on the varying row. This proves Step 8.

## Digit tests

Step 11 [6]. Fix a unit light as anchor 0 with inverse r mod 125, signing other lights so w=rv mod 25 lies in 1,…,12.
Thus W=rv mod 125 is w+25a for a digit a, with anchor W=1. Write X=vy+h/2. At ny+ir/t for t=25 or 125 the phase is
nX+(1−n)h/2+iW/t. On a closed X cell of width b mark digit i when the left phase mod one lies in [1/10,9/10−nb].
A common mark at any one n certifies that box if heavies also pass there. Coarse cells have centers z/25 and width 1/25.
A translate by r/25 puts the anchor in cell zero, and reversal if needed puts it in [0,1/50]. These operations preserve heavy distances.

Step 12 [11]. For five lights all are units. Let s≤3 count heavies nonzero mod 125. Uniform y clears the other heavies on mass ≥(1+s)/5.
Among translates by ir/125 at least 5−s classes mod five clear all heavies since each varying heavy spoils at most one class.
Start in one good class and normalize the anchor by 25 digits without reversal. At n=1 each light loses five coarse marks at t=25.
Failure requires disjoint losses. ‘five’ finds 46 covers with the four nonanchors sorted by slope then label, and restores all label orders within ties.

Step 13 [12]. Try all four lift digits and refine all five cells to centers (5z+e)/125 for −2≤e≤2 with width 1/125.
At t=125 each row loses precisely the digits with shifted center index within 12 of zero. Count nonzero classes containing a common mark.
Retain counts ≤s. For each pair of equal w, record the possible original phase differences X_k−X_i as two adjacent closed 125ths
around the difference of centers, adding every t(W_k−W_i)/125 for t=0,…,4 to undo normalization. Union over labels and refinements for fixed W.
Some such pair uses at most 13,23,45,55 cells respectively for s=0,1,2,3. Its difference is uniform by distinctness, contradicting Step 12 since these bounds are below 25(1+s). This disposes of five lights.

Step 14 [7–11]. For six or seven lights use a stationary unit anchor and order the others by stationary first, then units first within starts,
then slope and coarse label. For six duplicate the first nonanchor stationary unit to fill seven slots. There are at least three stationary units.
‘middle’ indexes every ordered last pair by all subsets of the anchor digits 3,…,22 it jointly spoils at n=1, independent of starts.
Look up the common marks of the first five and impose ordering and unit counts. This covers every miss. Independent splits include the duplicate diagonal.

Step 15 [14]. For six choose the three heavies on P by Step 8. Mode 3 tests P at t=25 and bisects twice through hundredths on misses,
using only the upper anchor half at the first split. There remain 2,8,6 slope lists for zero, one, two light movers.
Retry those lists on S. Indeed shift the heavy witness by i/125. H and all fifth tests stay fixed, other heavies each cost at most one choice
mod five at n=1, and on the at most one light divisible by five require ‖5X‖≥1/10 at cost at most one more.
This persists under normalization. Mode 4 repeats the search with S and final labels 2,…,17 mod 20 on that row, choosing an adjacent cell at equality. No list remains.

Step 16 [14]. For seven choose H and G on T by Step 7. Minimize the sorted stationary slopes over all stationary unit anchors.
The first five stationary slopes must be least even among renormalizations of just those five, since adding back any omitted stationary slope
can only lower the first five. Mode 0 uses this filter and T at t=25. For one and two light movers respectively 36355 and 60240 boxes remain.
‘lift25’ tries all six lift digits independently at t=125. Two common digits in different nonzero classes mod five at one n suffice since
G loses at most one class. For the remaining 38785 and 111278 lifted boxes bisect as in Step 15, accepting also a common digit in class zero. After the first split 173 and 523 remain, after the second none.

## Eight lights

Step 17 [11]. Call y normalized if Hy is a unit tenth (numerator prime to ten) and X_0 lies in [0,1/250].
Use Step 11 with all n≤29 not divisible by ten. H always passes. Keep the full anchor interval. ‘eight’ generates sorted slopes starting at 1
with ≥5 units and minimizes over reanchoring at any unit, including movers. There are 7035 orbits. Choose one split per orbit into anchor,
five sorted slopes and a sorted pair. ‘greedy’ groups by first five nonanchor slopes and checks exact orbit coverage after the choice.
Fix this representation and anchor for all y. Any ties at 1 are allowed since lift digits and starts are unrestricted in the enumeration.

Step 18 [17]. Sort labels within equal slopes separately in the five and pair. Across 249 groups try 613866285 prefixes.
Use Step 14's lookup sorted within the pair, packing common marks at 3,5 in two 20-bit fields on digits 3,…,22.
The anchor marks exactly those digits at 1,3,5. Impose pair slope membership and check odd n through 9, leaving 293537045 completions.
Try all 28 mover masks at even n through 8. Bisect all seven nonanchor cells and test 2 through 9 at t=25.
‘pack’ uses eight lanes for the first three half choices at 2,3,5. A nonzero lane certifies a common mark for some such multiplier.

Step 19 [18]. For any surviving half choice ‘lift’ shares the coarse n=1 test at t=125 across all halves and starts.
On the 100 digits outside the 25-grid, try four lift digits and pack the last three as in Step 5. An empty list finishes that coarse box.
Of 3659244 coarse boxes sent to lift, 1502428 retain lifts. Test these lifts on surviving halves at 1,…,9 using all 125 digits.
Bisect the remaining 2329817 lifted half boxes through hundredths and test the full Step 17 list. Store all 17352 misses under 59 keys,
anchor first then sorted by W+125h. Each nonanchor label x denotes [x,x+1]/100. This table covers every normalized failure.

Step 20 [19]. We can achieve τ=125X_0 in [1/4,2/5]. Write H=125b and take y=j/(10H) for j prime to ten.
Before normalization 125X_0 equals ju/(10b)+h_0/2 mod one for anchor speed u. The reduced denominator q of u/(10b) is divisible by five.
Available numerators before adding the half are all those prime to gcd(q,10) by lifting j. For q=5,10,15,20,25 take respectively
2,3,4,7,7 if stationary or 1,1,2,3,3 if moving. For q≥30 the required numerator interval q times [1/4,2/5] or [1/10,1/4] has length ≥4
and contains a number prime to ten. Translate by 125 digits and reverse to realize the distance as τ.

Step 21 [19–20]. For n=3,7,9,11,13 take j nearest nτ and normalize ny−jr/125 by possible reversal of sign s. It must occur under the same key. For each source label x some target label z with the same key entry must satisfy
‖(n(2x+1)−s(2z+1))/200−jW/125‖≤(n+1)/200 by the cell radii. ‘check’ allows either sign and every j from floor(n/4+1/2)
through floor(2n/5+1/2). Only three keys survive, with no ties among nonanchors. Use all original boxes for these keys below.

Step 22 [21]. Lift W to modulus 625, keeping the anchor 1 by lifting its inverse. If 625 does not divide H, ‘extend’ tries every unit numerator
through half over 625 after scaling. H passes at order five. Otherwise choose Hy a unit tenth and normalize by 625 digits and reversal,
so X_0 lies in [0,1/1250]. Test each Step 19 box with that anchor interval at n=1,…,9 and t=625. In both cases all lifts pass except possibly
key (1,27,55,56,83,111,207,208) with slopes (1,277,555,556,208,486,207,208). Multiplication by 9 gives signed slopes F=(9,−7,−5,4,−3,−1,−12,−3) mod 625, the last two moving. Thus Step 2 applies after signing and ordering.

Step 23 [2–4,22]. While 5d divides H keep the signed F representation at d starting with 625. Lift the scaling to keep 9 fixed,
giving F+dz. Choose y as in the 625-divisible case of Step 22. For every nonzero code z with first digit zero, ‘extend’ tests all original boxes
on n=1,…,9 adding F_i j/625+a z_i/5 to each light phase with margin |F_i|/1250, for 0≤j<625 and 0≤a<5.
A common mark always exists. Indeed add to ny the scaling unit times the nearest time to j/625 with numerator a mod 5 over 5d.
H stays fixed and rounding costs ≤1/(2d) before multiplying by F_i. Hence failure forces zero digits until 5d no longer divides H.
Now Steps 2–4 force perpetual core persistence. Even if the extra row changes, a replaced core speed is nonzero mod d. This is impossible, finishing the two-half corner.

Step 24 [1–23, THM_W72D_DEFECT1_NINE, THM_W39B_ONE_DEFECT_FOLD]. The single half corner passes by Wave 72D.
The fold on the other coordinate bounds L(V;e_i/2+αe_j) below by the minimum of 1/4 and the two corner values, hence by 1/10 for all real α.

Step 25 [replay bounds]. Signed 32-bit phase arithmetic suffices. Triple products before reduction are ≤2160·108000, grid products <10⁸,
and digit numerators <10⁶ with positive offsets. Masks use ≤32,64,128 bits with guarded trailing-zero calls.
Greedy comparisons are ≤7035·25⁵ in signed 64 bits. Middle coarse counts are bounded by 300⁶ and the reported coarse and lift totals
bound later counts by at most 128² times those totals. Eight-light counts are below 613866285·45150·28·128²·5⁷ in unsigned 128 bits. Workers own separate outputs and all threads join.
