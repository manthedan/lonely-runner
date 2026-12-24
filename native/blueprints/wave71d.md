# Wave 71D · Nine speeds and one remaining quinary stratum

Step 1 [THM_W39B_ONE_DEFECT_FOLD]. For nine distinct positive integers V write L for the maximum over real times y of the least distance
‖vy+α_v‖ to an integer. Passage means all distances ≥1/10. Divide by the gcd by surjectivity. Permutation and independent signs are harmless
at starts h/2, h=0 (stationary) or 1 (moving). Test separately zero and one moving row. For arbitrary start on one coordinate the fold gives
the minimum of the two corner values and 1/4 as a lower bound. We assume neither corner at nine speeds.

Step 2 [1, THM_W69D_DEFECT1_EIGHT, THM_W66E_DYADIC_DEFECT]. For p=2,3,5 there are ≥p units modulo p on failure. Otherwise clear
nonunits at 1/9 by padding to eight with fresh stationary speeds, then use p translates by 1/p. Each unit spoils at most one. Thus each p has
a stationary unit. There must be stationary multiples of 8,9,5 respectively. For 8 use the cited dyadic theorem with one mover or time 1/8 without.
For 9 try 1,2,4 over 9 since only raw residues ±4 spoil a mover. At 1/5 a mover always passes.

Step 3 [1, THM_VOLUME_ANCHOR, THM_W69D_DEFECT1_EIGHT]. The primitive maximum M is ≤45^8 on failure. Otherwise place the M points jV/M
modulo one, 0≤j<M, in 45^8 equal half-open boxes in the other eight coordinates. Subtraction gives a centered representative z of rV/M with
last entry zero, sup norm <1/45 and nonzero by primitivity. On the rank-two torus yV+sMz the integral rows are distinct up to sign.
If at most four lie on each rational line, at any radius δ<1/9 close to 1/9 the volume theorem applies with widths 2δ and density 9δ.
Take the limit by compactness. Otherwise clear the five to eight rows on a common line using the eight-speed theorem on its primitive character,
signing to positive speeds and padding. On this connected circle fiber each other row costs 2/9 in Haar probability, at most 8/9 total.
At the resulting clearance 1/9 round sM to an integer. This loses <1/90 and returns to the original orbit.

## Three prime-power trees

Step 4 [2]. For (p,d)=(2,64),(3,81),(5,125) suppose no stationary row vanishes modulo d. Scale by the inverse of a stationary unit
and center residues up to sign. Try a fixed stationary 1, seven further rows and one final row, stationary entries positive, mover allowed zero,
all through floor(d/2). Require the p filters of Step 2. Test every numerator through half by reflection. Retain misses only, taking the least
sorted stationary tuple with mover appended over all stationary unit normalizations. At d→pd keep 1 by lifting the scaling unit.
Each other x lifts independently to the centered x+jd for 0≤j<p. The same operations apply at every depth.

Step 5 [4]. In verify.py ‘more’ orders all stationary entries, tests the last by masks and requires the initial tuple already canonical.
‘tree’ for five orders the first eight and, for zero movers, puts a multiple of five last. At 125 a station passes residues 13,…,112
and a mover loses 51,…,74. At larger grids the test is 5 times the centered magnitude of 2iv+hd modulo 2d at least d.
‘Lift’ enumerates five digits separately and packs the last three into bits a+5b+25c. At each numerator clearing the first six rows
retain the union of the last three loss masks. Intersect over all such numerators. Canonical counts by increasing depth are

    p    zero movers                         one mover
    2    98518 27406 27 3 1 1 1             1527925 615705 46824 110 14 13 13
    3    46641 67 1 1                       292146 697 15 14
    5    27118 2 1                          93898 37 14

Step 6 [5]. At the last modulus minimize the descending list over unit multipliers, retaining row identities. If the largest exceeds 40 project
one level down and repeat. Every leaf gives a positive template W of maximum ≤40 at modulus B≥2048. Move a stationary unit to position one.
At each further lift preserve this entry exactly by choice of scaling. Either W persists forever, making the signed speeds proportional to W
by cross multiplication modulo unbounded powers, or there is a first departure from W at pd with d≥B. In the persistent case W must be distinct
and the replay tests all tenths directly.

Step 7 [6, OBJ_W71D_DEPARTURE]. At departure write the scaled rows as W+dz modulo td with t=p, first digit zero, some digit nonzero.
For a unit a modulo t seek a center r/B giving ‖rW_i/B+a z_i/t+h_i/2‖≥1/10+W_i/(2B) on every row.
Rounding to the nearest numerator a mod t over td costs at most 1/(2d) in time, with scaling absorbed into time. If needed lift to t=p²,
trying every next digit with first coordinate fixed and the same bound. ‘Transfer’ for five uses a=1 at the first level.
‘more’ tries all units at both levels for two and three. No branch survives. Hence failure requires stationary multiples of 64,81,125.

## Simultaneous tests for heavy rows

Step 8 [definitions]. Write P=(1,2,3,5), R=(1,2,5), S=(1,5), T=(1,…,7). A list requires passage at every indicated multiple of y,
keeping starts fixed. Any two distinct speeds with ≤1 mover pass T simultaneously. In raw phases x,z their image is ax=bz mod one for
coprime positive a,b by Bézout. Each coordinate has a good interval of length ≥1/35, namely [1/10,9/70] for stationary and [0,2/35]
for moving. If either coefficient is ≥35 fix the other coordinate and use the grid. Otherwise ‘pairs’ checks intersection of projected
good numerators over 8400 for every ratio.

Step 9 [definitions]. The following triple lemma uses three distinct speeds with test lists A,A,B. A test (n,h) requires ‖nx+h/2‖≥1/10
on the raw phase x. For h=0,1 take either A=P stationary and B=P with bit h, or for q=2,5 take A=(1,q) stationary
and B=((1,h),(q,0),(q,1),(q²,1−h)). In all six cases some time satisfies every test.

Step 10 [9]. Divide the triple by its gcd. For maximum ≤2160 ‘small’ normalizes the smaller A speed to 1 modulo the checked prime 2203.
Try both other residues 1,…,1101 after signing and all numerators through half. Miss counts in the stated order are 0,12,0,0,0,0.
For each miss undo scaling with each possible first speed, allowing both signs independently on the other two. Test times (10j+1+5h)/(10nv)
in one period from each row v and test (n,h), checking every constraint. All pass.

Step 11 [9]. Otherwise call the maximum c. For the other two coordinates use radii r in units 1/600, always 8 except for q=5 where A uses 18
and B uses 3. As in Step 3 take a difference of two among c points on the grid j/c, using 40 bins for radius 8, 18 for 18 and 120 for 3.
There are ≤2160 boxes. The nonzero displacement fixes the c phase. Rounding a real step count to an integer costs at most (r−1/2)/600
per varying coordinate. If both vary the continuous steps fill ax+bz=C modulo one after reflections for coprime a,b>0.

Step 12 [11]. ‘lines’ marks centers i/600 passing with extra nr/600 on each test. A run of m consecutive centers gives the whole segment
with this margin since for each test the lifted acceptable intervals have intervening gaps ≥1/(5n)>1/600. At coefficient ≥ceil(600/(m−1))
fix the other phase and use this run. Below both limits the residues ai+bj from marked centers miss ≤60 classes modulo 600.
Zero is covered except possibly at a=b=1 with mixed P. There C cannot be identically zero by distinctness. If C varies with initial time
it is uniform, so the cost of requiring its nearest class covered is ≤1/10. The c tests have mass >1/10 by counting adjacent passing points
in 600ths. Thus choose the initial time and correct one marked phase by ≤1/1200, then round as above. If only one coordinate varies,
clear the two fixed coordinates first by the same zero-class result on their actual ratio, then reach a marked center on the varying one.
This proves Step 9.

Step 13 [8–12, THM_W70D_DEFECT2_EIGHT]. Call multiples of 25 heavy and others light. Four heavies can pass (1,q) for q=2 or 5.
Indeed expand to eight speeds v,qv, keeping each bit. Merge repetitions with equal bits and pad, applying the eight-speed two-start theorem.
In case of opposite bits at one magnitude, two original speeds are u,qu with opposite bits. Bundle them as B on u in Step 9.
The remaining two stationary speeds use A, even if further expanded magnitudes coincide.

## Digit certificates

Step 14 [7]. Reserve stationary H divisible by 125. There are five to eight lights, at least five units modulo five. For a stationary unit
anchor use its inverse r modulo 125 and sign light slopes w=rv mod 25 into 1,…,12. Translate y by ir/25 and reverse to put the anchor
phase in [0,1/50]. This preserves all heavy tests and ‖5X‖ for a slope 5 or 10, where X=vy+h/2. At ny+ir/t, for t=25 or 125,
the phase is nX+(1−n)h/2+irv/t. Mark digit i if on a closed X cell of width b the left phase modulo one lies in [1/10,9/10−nb].
Intersect all rows separately for each n. A common bit certifies the whole cell, including both endpoints.

Step 15 [13–14]. For five lights take cells centered at j/25 of width 1/25. Each slope removes five bits at n=1. Thus a miss requires
disjoint losses. With anchor label zero ‘five’ finds 46 covers after sorting the others. Every mover location or no mover passes at n=2
except that for all stationary with identical slopes use 5. The choice depends only on slopes and starts, so choose y by Step 13 first.

Step 16 [14]. The C++ modes below use the same coarse cells, anchor restricted as above. Sort nonanchor stationary rows by slope
(units first) then label, mover last. In six-light modes repeat the first nonanchor stationary unit in the enumeration to use seven slots.
At n=1 the anchor retains digits 3,…,22. Index every ordered last pair by every subset of these bits jointly spoiled, since the bits at 1
are independent of h in X coordinates. Look up the surviving prefix bits and impose the ordering and unit counts. ‘split’ bisects each cell
twice through hundredths, first taking just the upper anchor half. Independent splits of the repeated row include the true diagonal.
Where required, ‖5X‖≥1/10 on slopes 5,10 allows final labels 2,…,17 mod 20, choosing the appropriate adjacent cell at equality.

Step 17 [8–16]. For six lights use P on three heavies by Step 9. Mode 3 leaves 2 stationary and 8 moving slope lists.
On these retry S, requiring the Step 16 restriction on any slope 5 or 10. Shift the heavy witness by i/125. H stays fixed, fifth tests
stay fixed and each other heavy spoils at most one digit modulo five at 1 if it changes. The extra restriction costs at most one more.
Mode 4 leaves no lists.

Step 18 [8,14,16]. For seven lights clear H and the other heavy G on T. Mode 0 uses T. On stationary slopes (1,2,6,7,8,11,u)
or (1,1,3,4,7,7,u), u=5,10, ‘lift25’ handles 93 coarse boxes by lifting the six other slopes independently modulo 125.
For each lift some n gives common digits in two different nonzero classes mod five. H is fixed and G spoils at most one class.
After this test and splitting there remain 68 stationary and 250 moving lists.

Step 19 [18]. Retry these lists on P with ≤1 slope divisible by five (mode 1), or R with two (mode 2). Require Step 16 on each such slope.
Indeed shift the T witness by i/125. G loses at most three or two choices respectively since its fifth test is fixed, and each restriction
costs at most one. For moving list (1,1,1,1,1,9,3) ‘refine’ tests all lifts as above on 470 final boxes, accepting also class zero alone
since G passes there. Mode 2 leaves nothing. Mode 1 leaves six stationary lists and one moving list. Every survivor lacks a required partner
obtained by reanchoring at some stationary unit, centering and sorting. A failure would survive at every anchor. This proves passage.

## Remaining case

Step 20 [14,16]. With eight lights take any light v divisible by five. If a time y satisfies ‖5X_v‖=1/2 and H passes T,
omit v and apply mode 5 to the seven others. At odd n all digits pass v since five times the phase is half-integral. At even n
require two classes mod five among common digits, since v spoils at most one. These conditions persist through normalization as in Step 14.
Thus failure requires membership at every anchor in the mode 5 lists (340 stationary, 1334 moving), defined by survival through Step 16
on T with this even-multiplier rule. The time condition is exact by trying 5vy=j+(1−h_v)/2 modulo 5v.

Step 21 [1–20]. The remaining corner problem has primitive maximum ≤45^8, at least 2,3,5 units modulo 2,3,5 respectively,
stationary multiples of 64 and 81, exactly one multiple of 25, stationary and divisible by 125, and the Step 20 restrictions.
Outside this branch both corner tests suffice via Step 1 whenever neither corner remains. In particular arbitrary single starts pass
whenever the number of multiples of 25 differs from one. OPEN_W71D_EIGHT_LIGHTS retains both starts for the outstanding branch.

Step 22 [replay bounds]. Signed 32-bit arithmetic suffices. The largest endpoint product is ≤2160·540000 before reduction,
then test products are ≤50·540000+540000. Tree products are ≤2·4096²+4096, digit expressions below 10^6.
Masks use unsigned 32,64,128 bits with indices at most 27,63,124 respectively. Counts use 64 bits (even 300^6 fits,
and the reported coarse and first split totals bound following counts by 128 times those totals). Workers own separate outputs.
