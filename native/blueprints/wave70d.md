# Wave 70D · Two half starts at eight
Step 1 [THM_W68D_DEFECT1_SEVEN]. Let V consist of eight distinct positive integers. L is the maximum over real t of the minimum of ‖vt+h_v/2‖, distance to the integers.
Take exactly two movers (h=1), all others stationary (h=0). Seek passage, meaning all distances ≥1/9. Divide by the gcd by surjectivity and freely sign and permute rows.
A unit is prime to 3. With ≤2 units clear the other rows by the cited theorem (pad by fresh stationary speeds), then use three third translates. Each unit spoils at most one.
Thus ≥3 units, including a stationary one. If no stationary multiple of 9, try numerators 1,2,4 over 9. Each mover can spoil at most one by hitting ±4 mod 9.
Step 2 [1]. Let A be the greatest stationary valuation at 3, H such a stationary row and D=3^(A+2). At y=j/D for uniform unit j each raw phase vy has uniform unit
numerator at order q=D/gcd(v,D), interpreting order 1 as zero. Stationary orders are ≥9. H passes at ny whenever 9∤n. Unit counts use two grids of spacing 3/q,
so intervals of length a multiple of 3/q without unit endpoints have probability their length. Multiples of 9 are heavy, deep if divisible by 27, otherwise shallow.
Others are light. With ≤3 lights clear heavies as in Step 1 then use nine translates. Each light is then a unit and spoils at most two.

## Persistent congruences
Step 3 [OBJ_W70D_FIRST_LIFT]. Suppose after signing, reordering and scaling by one unit modulo a power d of three the rows equal a tuple W below,
possibly with one additional unrestricted stationary heavy of order ≥9. The last two entries move. Use d≥B=2187, or d≥B=243 for four rows.
FIXED consists of (1,6,8,16,28,54,1,2), (1,3,4,5,7,b,3,12) for b=9,18, (1,3,4,5,9,14,3,12), (2,b,9,7,5,3,6,9) for b=8,16,
and (1,6,14,16,18,60,1,2). Use these without an additional row, either FREE tuple (1,6,8,14,16,1,2) or (1,3,6,8,21,1,2) with one,
or (1,3,1,4),(1,6,1,4) alone. We certify passage for these rows, simultaneously at y and 2y for the four-row versions.
Step 4 [3]. Lift the scaling unit to 3d to keep the first entry fixed, possible since it is a unit. The others become v+dz for z=0,1,2.
If all listed z vanish, iterate, ignoring the unrestricted row. Its order stays ≥9. This cannot continue forever since a repeated entry forces two distinct
signed speeds congruent at unbounded depth. At the first departure use numerators 1 mod 3 over 3d, with scaling absorbed into time. At such an x the phase
at multiplier n is nvx+nz/3+h/2. ‘transfer’ tries every nonzero digit vector and marks i mod B if at x=i/B all required distances are ≥1/9+nv/(2B).
A marked center suffices by rounding to the nearest allowed x, costing ≤1/(2d). Every fixed test has such a center.
Step 5 [4]. For FREE there are even 15 consecutive marked centers. Thus on a whole interval of length 15/B the listed rows pass.
Write the extra scaled row u+dz with 0<|u|≤d/2, reversing to make u positive. If it spoils all allowed points there, consecutive phases lie within
the open bad arc of length 2/9. Their signed differences in that arc equal u/d since u/d≤1/2. The extreme points span ≥13/B in time.
Hence u<2B/117, so u is 9,18,27 or 36. ‘transfer’ finds a marked center also clearing this row with its margin, for every u,z. This proves Step 3.
Step 6 [2–5]. For A=2 start at d=27. Normalize a stationary unit to 1 and center up to sign, reserving a stationary 9. ‘initial’ takes four more stationary
residues 1 through 13 and two movers 0 through 13 as multisets. Require ≥3 units. Test every grid numerator through half by reversal.
Retain only failures, minimizing over stationary unit anchors and sorting each start class. ‘lift’ fixes 1 and tries x,d−x,d+x independently elsewhere,
the complete centered lifts to 3d. Counts at 27 through 2187 are 1991,1263,45,35,87. Every leaf satisfies Step 3 by ‘targets’. Henceforth A≥3.

## Four lights
Step 7 [2]. For a digit modulus t and unit r write w=rv mod t and X=vy+h/2. At ny+ir/t phases equal nX+(1−n)h/2+iw/t.
On a closed cell [z,z+1]/b mark digit i if the left phase mod one belongs to [1/9,8/9−n/b]. A common bit for one n suffices throughout.
Use t=9. Minimize sorted centered light slopes over units 1,2,4, so the first is 1. Translate y by a digit to put its X in cell 0 at b=9.
‘four’ finds six misses at 1. Divide each cell into 72 parts. With any ≤2 movers all pass at 2 except for slopes 1,1,1,3 with only 3 moving,
where 3 suffices. With stationary lights the alternative list 3,4 also suffices. All heavy phases ignore digits.
Step 8 [7, THM_W69D_DEFECT1_EIGHT]. Seek heavies passing 1,n. For n=2 with ≤1 heavy mover apply Wave 69D Steps 6–8 as follows.
Of the three besides H call those of largest order Q top. Q=9 is immediate (choose mover raw numerator 1 if of order 9).
For Q≥27 with one top clear lower rows first using unit j, then vary by Q/3.
Indeed stationary and moving losses at orders ≥27 are 1/3 and 4/9 by counting the intervals [1/9,4/9] for stationary distance,
[0,7/36] and [11/36,7/18] for moving distance. At moving order 9 fix a good unit and adjust any larger stationary row by thirds.
With two tops clear the lower then vary by Q/3. Stationary rows lose ≤1 third choice each. For a moving top of raw phase x require initially
‖3x‖≤1/6 or ≥5/12. This has mass >1/3 (lower range has mass 1/3 and the nearest unit to half is included), exceeding lower stationary loss.
Two third choices then pass by these intervals. With three tops and Q=27 take j three times a unit, choosing any mover at raw 1/9.
For Q≥81 put any mover at raw 1/Q so all thirds work for it, then clear both stationary rows by thirds. If all stationary normalize two coefficients to 1,λ over Q. Two among 0,…,8 times λ/Q
are within 1/9 by circular gaps, strictly by denominator since index difference <Q/9. At that difference both fail. Undo normalization.
On its stratum (units or three times units), all lose 1/3 each by counting, so overlap gives passage. For the remaining cases the three rows have bits
0,1,1 at n=2 or 0,0,1 at n=3. Again let Q be their largest order. If Q≤81 ‘four_heavy’ writes all three phases over 81, trying all centered coefficients
and j with 9∤nj. Misses require n=2 and stationary coefficient of order 27, both moving orders dividing 27. Normalize the stationary coefficient to 1 over 27,
so H is 3,6 or 12 up to sign. Lift as in Step 6 through 243 testing lists 12 and 134 (read digits separately). Only the two four-row tuples of Step 3 remain.
Here and below the smaller phase denominators divide the time denominator, so each lift means tripling the time denominator too.
Step 9 [8]. Now suppose Q≥243, again calling rows of order Q top. Varying j by Q/27 preserves unit status and H, giving 27 digits of slopes the three coefficients over Q.
For n=3 with a row of order ≤Q/9, clear all such rows jointly. Each loses ≤4/9 by counting at both orders (direct at 1,3,9,27).
Vary j by Q/9. First choose among thirds of the digit set (classes mod 3) for the tripled tests of tops and single tests at order Q/3.
Each forbids at most one class and there are ≤2 tests. Tripled tests at Q/3 stay fixed, so require them initially too, costing ≤2/9 each.
Then vary j by Q/3 for the single top tests. With one top and both others at Q/3 require both lower tests and the tripled top test initially.
Each lower row loses ≤10/27 since the two losses of 2/9 overlap on ‖X‖<1/27 of mass 2/27. Total ≤26/27. Finish by thirds.
Step 10 [9]. At n=2 any row can pass both tests on some third translate. Stationary raw distances in [1/9,4/9] work, moving distances ≤1/6 work.
With one top and others of orders ≤Q/9 first clear the pair. For unequal orders choose the smaller good, then vary by thirds at the larger,
with orders ≤3 automatic for movers. At common order 9 use j=3 times a unit. At common order ≥27 a stationary row loses 1/3 and a mover 4/9
by counting units, so the union bound works. Now vary by Q/3 for the top. This also works for j three times a unit as H still passes.
If a coefficient is zero mod 27 and the others have orders Q,Q/3, clear it first then vary by Q/9 and Q/3 successively.
With two tops and one zero coefficient mod 27 clear the lower then vary by Q/27. Each top passes ≥14 digits.
Indeed stationary good intervals have length 1/3 each, moving raw intervals are [−7,7]/36 and ±[11,14]/36.
Step 11 [9–10]. Otherwise normalize a top coefficient to 1 over Q, preferring stationary. Center the others to slopes 1,…,13 mod 27.
Try j giving anchor raw phase 1/Q and its double, each with the 27 digits. The anchor raw cell is 0 in 108ths both times.
‘four_heavy’ takes all other raw labels b,c. Among misses no doubled label pair (2b+e,2c+f) mod 108, e,f independently 0 or 1, can miss.
It skips the cases already covered and uses the original order of remaining bits. This completes four lights.

## Five and six lights

Step 12 [7]. At t=27 normalize a stationary unit slope to 1 and sign to slopes 1,…,13. Translate by digits and reverse to put anchor X in [0,1/54].
This preserves all deep tests and ‖3X‖ on shallow rows. Use P=1235, R=1345, S=1356. ‘small’ gives the following tests with ≥3 units.
(i) Five lights pass for each list P,R,S separately and if stationary also for 125 and 156.
(ii) Six rows, all light except optionally one shallow V with ‖3X_V‖≥1/9, pass with P or R separately for one mover.
With two movers and V present, P suffices. With just V moving and ‖3X_V‖<1/9 use 134568 instead.
(iii) Six lights with two movers use 1234567. (iv) To the six rows of (ii) with V absent or satisfying its lower bound add a shallow U.
Require two movers overall and ‖3X_U‖≥1/3, also ≤4/9 if V absent. Use 1 through 8. Tests (iii),(iv) have exceptions resolved below.

Step 13 [12]. Order non-anchor stationary rows then movers, each by slope (9 last) then label in 27ths. At 1 the anchor passes bits 3,…,23.
Each light spoils six digits (two labels each with three lifts for slopes divisible by 3), slope 9 at most nine. Prune prefixes exceeding remaining capacity.
Store a last row against every subset of its spoiled anchor bits. Look up surviving prefix bits since all lists include 1 and U passes every digit there.
‘inspect’ counts 8558 boxes in (i), 14605371 and 29206658 with one and two movers on six rows before V label restrictions.
At shared shallow-row phase endpoints (e.g. 3X_U = 4/9) either adjacent closed cell may be used. Require V labels 1,…,7 mod 9 for its lower bound, 0,8 for the alternate test. In (iv) skip if a multiplier succeeds in two classes mod 3 (exclude multiplier 6 from this shortcut when U is stationary and V is present),
since U spoils at most one. Otherwise test the explicit U masks for labels in 216ths, 24,…,47 mod 72 excluding 32,…,39 when the upper bound applies.
On misses ‘bisect’ doubles all resolutions except U through 108ths (216ths for one mover among the first six), respecting the anchor half-cell.

Step 14 [12–13]. Use (i) with two extra deep heavies besides H. Seek one common list on them with unit j over D.
Moving orders ≤3 are automatic. At order 9 stationary passes P,R everywhere, moving passes R at numerator 2. At order 27 or 81 P or R succeeds
with probability >2/9 by ‘pairs’. Above this use intervals in units 1/360, [40,64],[80,106] and negatives for stationary, [0,28],[116,140]
and negatives for moving raw phases. These pass P by ‘intervals’ (successive images cannot cross the bad arc). Mass ≥100/360−12/q>2/9 by grid counting.
For both moving at order 9 use j=3 and 125. For remaining orders Q≥q≥9 normalize to i/Q,ri/q with r a unit. If Q/q≥27 clear the smaller on P or R,
then vary lifts at the larger into [40,64] or [−28,28] respectively by start, good on both lists. Otherwise through Q≤43200 ‘pairs’ checks all r,i up to sign.

Step 15 [14]. For Q>43200 and Q/q≤9 two among 0,…,144 times 3r/q fall in one of 144 equal bins. Their positive index difference k gives
a displacement (3k/Q,3kr/q) centered with magnitudes nonzero and ≤1/120 since q>432 and Q≥59049. From i=1 the real line along it fills
ax−by=c mod one after reflections for coprime positive a,b by Bézout. Integer parameters preserve units, rounding costs ≤1/240 per coordinate.
If max(a,b)≥18 fix the coordinate of lesser coefficient in its final Step 14 interval with this margin. The other grid hits its interval of remaining length >1/18.
Otherwise ‘pairs’ tries centers X,Y in 360ths passing one list throughout offsets −3,…,3, testing integers as in Step 14.
Residues aX−bY cover all classes, so adjust one coordinate by ≤1/720 then round. For a=b=1 any missing nearest class uses 720ths instead.
‘pairs’ checks every possible nearest finer class in that case with the same three-step margins. Both displacements now have magnitude ≤1/144,
so total cost ≤1/288+1/1440=3/720. This completes (i).

Step 16 [12–15]. With one extra deep G and optionally V use (ii), or (iii) if six lights move in two places.
In (iii) G is stationary and can pass 1 through 7 at order 9, at 10/27, or in [1/9,8/63] at order ≥81 (use q/9+1).
In (ii) choose G on P or R when it moves. V then costs ≤2/9 unless moving with order 9 for 3Vy.
Then A=3, G has order ≤9. If order 9 take its numerator 2, giving R and 134568, so either V test works. Smaller G orders are automatic.
For stationary G seek P. The same bounds work, as G passes everywhere if 3Vy has order 9. At order 81 stationary G passes P=(1,2,3,5) at 18 of the 54 unit numerators, giving mass 1/3 > 2/9.
The order of 3Vy is at least that of G. If larger vary lifts for V, if equal ‘separated’ checks every relative unit and either V start.

Step 17 [12–13]. With only shallow extras use (iv), choosing U moving if possible. The raw tripled orders are equal and ≥9.
The middle condition on U has mass 1/3, or at least 1/9 with the upper bound by counting. When V is present its cost is ≤2/9 except if both move at order 9
for the tripled phases. Then arrange tripled raw numerator 1 on one and ±1 or ±2 on the other by swapping (4 has inverse −2 mod 9).

Step 18 [13,16–17]. ‘review’ finds 15 exceptional marked lists counting (iii),(iv) separately. Reanchor by a stationary unit inverse and center again.
Every exception can be written with stationary slopes 1,6,8,w and movers 1,2, where w is 6 or 12 in (iii) or 3,4,6,9,12 in (iv).
Write Δ for the nonzero signed speed difference mover minus station at slope 1, divisible by 27. For (iii) use any real y clearing H,G at 1
and ‖Δy‖≥1/4, possible since 4/9+1/2<1. Normalize as before. The slope-one mover has label 0,…,15 or 40,…,53 in 54ths.
‘separated’ certifies passage at 1 for all other labels in 27ths.

Step 19 [18]. In (iv) repeat the test at this anchor for every eligible unit j. Every remaining miss has |z_mover−54−z_anchor|≤3 in 108ths,
forcing ‖Δj/D‖<1/27 (anchor interior). Eligible mass is ≥1/9. A nontrivial ternary order gives mass ≤2/27 in this open arc. Thus D divides Δ.
Now use uniform unit numerators over three times the largest power of three dividing Δ. H passes at 1 except on mass ≤2/9 and U retains its middle condition
without upper bound on mass 1/3. Hence choose both. The slope-one mover now has label 9 or 45 in 54ths since Δy=±1/3.
‘separated’ passes at 1 even with unrestricted V labels. This proves all five and six light cases.

## Seven lights

Step 20 [2,7]. Only H is heavy. Scale by the inverse r of any stationary unit anchor mod D. For D=243,729 take y=r/D.
For D≥2187 take any unit j over D, translate by digits r/243 and reverse to put anchor X in [0,1/486]. H retains order 9.
‘seven’ uses t=27 and 1 through 8, anchor [0,1/243], others in 27ths ordered as in Step 13. Index the final moving pair by subsets of jointly spoiled bits at 1.
Intersect all eight masks. There are 864932 misses. For small D each label z and slope w recovers at most one scaled residue, congruent to w among D/27
integers starting at zD/27−h floor(D/2), using half-open cells. ‘exact’ tests all j through half with 9∤j. Append all H residues of order 9 up to sign.
Canonical counts are 45,33. Combine and lift as in Step 6 to 2187. All 73 leaves satisfy Step 3.

Step 21 [20]. For larger D ‘split’ bisects twice with anchor [0,1/486], n≤26 excluding multiples of 9. For each of 220830 survivors ‘extend’ lifts
all six slopes independently to 81 then 243, testing 1 through 8 with digits at each new modulus and unchanged phases. Both moduli divide H.
There are 11400 then 3547 outputs. Center and sort within start classes. All stationary unit reanchorings must occur by Step 20.
‘review’ finds 14 compatible patterns, each admitting an anchor giving a FREE tuple, (1,6,8,16,28,1,2), (1,6,8,48,78,1,2) or (1,2,2,2,2,1,2).

Step 22 [21]. In the last case take y=r/D, lifting r to the anchor inverse modulo 3D. At y/3 every X triples back, including starts.
‘roots’ tries labels z+108i in 324ths for i=0,1,2 on each non-anchor row, anchor label zero. H has order 27. For all 39366 boxes and all H units
up to sign some bit passes at t=81 and n≤26 with 9∤n. For each other pattern take every unit j as in Step 20. For each centered signed slope a,
‘review’ subtracts the start and a times the anchor interval from the signed cell. No resulting distance belongs to [2/9,1/3].
Digits cancel since 243 divides v−a v_anchor. Every order q>1 here has a unit multiple in that range (1/3 or 1/3−1/q for q≥9).
Thus rV realizes the pattern mod D. The two non-FREE patterns remaining pass at unit numerators over 2187 with margin v/6561 per row by ‘review’.
For larger D use the same time on the listed small speeds rounded to a unit numerator over D at cost ≤1/D. FREE uses Steps 3–5.

Step 23 [1–22, THM_W69D_DEFECT1_EIGHT, THM_W39B_ONE_DEFECT_FOLD]. The single half and double half corners both reach 1/9. The one-coordinate fold takes their minimum with 1/4 as a lower bound. Hence L(V;e_i/2+α e_j)≥1/9 for every real α and i≠j.
