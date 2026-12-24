# Wave 69D · One arbitrary start at eight

Step 1 [THM_W58E_ONE_SEVEN]. For eight distinct positive integers V write L(V;α) for the maximum over real t of the least distance ‖vt+α_v‖ to an integer.
Passage means all distances ≥1/9. After time translation take at most one mover (start 1/2), all other rows stationary (start zero). Divide out the gcd by surjectivity.
Independent signs, reversal and relabeling preserve the problem. With ≤2 speeds prime to three, clear the others by the seven-speed theorem and choose among
three third translates, each unit spoiling at most one. Hence assume ≥3 units. There is a stationary unit. If no stationary multiple of 9, try j/9 for j=1,2,4.
All stationary rows pass, and a mover cannot fail all three since its bad residues are ±4 mod 9.

Step 2 [1]. Write A for the greatest stationary 3-adic valuation. For A=2 start on denominator 27. Up to a unit multiplier normalize a stationary unit to 1.
Center residues up to sign and reserve a stationary 9. Enumerate remaining positive stationary multisets through 13, and mover 0 through 13 if present.
Keep misses at all grid times, testing only positive numerators through half by reversal. Canonicalize over stationary unit anchors. At each tripling d→3d
restore the anchor to 1 by a unit congruent to 1 mod d. Each other centered x lifts independently to x,d−x,d+x. ‘shallow’ counts through extinction
are 84,69,0 without mover and 629,360,9,1,0 with mover. The replay filters for ≥3 units already at 27.

Step 3 [1–2]. Hence A≥3. Put D=3^(A+2) and reserve a stationary H of valuation A. A heavy is a multiple of 9, deep if divisible by 27, otherwise shallow.
All others are lights. At y=j/D with j a unit (3∤j), H passes at ny for 9∤n. Raw phases before adding starts are uniform on units of their orders for uniform j,
with order 1 interpreted as zero. A row of speed v has order D/gcd(v,D). Stationary orders are ≥9.
For counts at order q≥3 the 2q/3 units form two equally spaced grids of step 3/q. In particular, an interval of length a multiple of 3/q
with no unit endpoints has probability its length. The case of at most three lights follows by clearing heavies as in Step 1 and choosing among nine translates.
Indeed then all lights are units and each spoils at most two translates. We treat four through seven lights.

Step 4 [3, OBJ_W69D_TERNARY_BOX]. For modulus t=9,27,81 or 243 take a unit r and signed slopes w=rV mod t. Put X=Vy+h/2 mod one with h the mover bit.
At ny+ir/t the phase is nX+(1−n)h/2+iw/t. On a closed cell [z,z+1]/d take the bit i if the left phase mod one lies in [1/9,8/9−n/d].
Intersect across rows, keeping n separate. One bit proves passage throughout, including endpoints. Cells may be chosen either way on boundaries.
For t=9 or 27 normalize a stationary unit slope to 1, translate y by ir/t and reverse as needed to put its X in [0,1/(2t)].
These operations preserve all required multiple tests on rows divisible by t. At t=27 they preserve ‖3X‖ on shallow heavies.
The replay uses a fixed C++17 kernel for t=27 and Python integers elsewhere. A kernel mask uses 27 bits per n, with n−1 indexing the word.
For d=27b the kernel reduces 2nz+2iwb+(100+(1−n)h)27b mod 54b and accepts [6b,48b−2n]. Products and sums here are below 100000.

## Four lights

Step 5 [4]. Use t=9, this time allowing a moving anchor. Minimize the sorted centered slopes over units, testing multipliers 1,2,4 up to sign.
Some slope is 1. For d=9 fix its cell 0. ‘four’ finds six misses at n=1 across all slope lists. Subdivide each coordinate into 2n parts.
All pass at n=2 except that for slopes 1,1,1,3 with the 3 moving we use n=3 instead. It suffices to choose y clearing the four heavies at 1,n.

Step 6 [5]. First take n=2. Use Step 3 and call the largest of the other three heavy orders Q. At order 9 a stationary row always passes both.
For order ≥27 a stationary row fails on ‖x‖<1/9 or ‖x−1/2‖<1/18, total probability 1/3 by counting units. It spoils ≤1 of three third translates
since the good intervals are [1/9,4/9] and its negative. If Q=9 choose the mover good too (raw 1/9 at order 9, orders 1,3 automatic).
For Q≥27 varying j by Q/3 cycles each top phase through thirds and fixes smaller orders, preserving unit status.

Step 7 [6]. With one top row clear the two lower rows first. Two stationary rows use the union bound. For a mixed pair take the mover good at a unit
(e.g. smallest positive numerator), then if the stationary order is larger vary by its third. Otherwise the stationary order is 9 or both orders are ≥27,
in which latter case mover failure has probability 4/9 (intervals about 1/2,1/4,3/4 of radii 1/9,1/18,1/18). Now clear the top by thirds.
A mover always has a good third choice since one translate has raw distance ≤1/6. With two stationary tops first clear the remaining row, then use thirds.
With two tops including a mover of raw phase x, require ‖3x‖≤1/6 or ≥5/12. Up to sign the choices are u,u±1/3 with u=‖3x‖/3.
The choice u passes both tests, as does u+1/3 for u≤1/18 or u−1/3 for u≥5/36. The lower range has mass 1/3 by counting units at order Q/3≥9,
and the upper includes the unit nearest half. Thus the union has mass >1/3, enough to intersect lower stationary success.

Step 8 [6]. With three tops and Q=27 take j=3 times a unit, reducing to order 9 with H of order 3. For Q≥81 and a mover take its raw phase 1/Q,
so all three third choices pass for it. With all three stationary arrange that two fail together at some j. Normalize their coefficients at order Q to 1,λ by a unit.
Among the first nine multiples 0,…,8 of λ/Q two have distance ≤1/9 by cyclic gaps, strictly since their index difference is <Q/9.
Take the positive difference as normalized numerator. Both fail. Undo the unit. On its stratum (unit or three times a unit), all three failure probabilities
are 1/3 since reduced orders are ≥27. Overlap gives passage somewhere in that stratum, and H passes on both strata.

Step 9 [5]. For n=3 all heavies are stationary. As before let Q be the largest order besides H. Order 9 is automatic. For Q≥27 first require all three
tripled phases good and all below Q also good at y. Each test loses ≤2/9 by counting units, zero at orders 9 or 3.
With two tops the cost is ≤8/9. With one top the cost is ≤2/9+2·10/27 since each lower row loses ≤10/27 jointly.
Indeed at order 27 the tripled test is automatic, and above it both failures include ‖x‖<1/27 of mass 2/27. Now choose among thirds as in Step 6.
With three tops first clear the three tripled tests. If none of these tripled distances reaches 1/3, double j. All remain good.
If still none reaches 1/3, the original three were in [1/9,1/6), so quadruple the original j. Now one tripled distance is ≥1/3.
That row passes at y on all third choices. Clear the other two by thirds.

## Five or six lights

Step 10 [4]. Use t=27 and write P=1235, R=1345, S=1356, T=125 for lists of multipliers (digits read separately).
The following tests on arbitrary phases with ≥3 units and ≤1 mover always pass for some digit and listed multiplier. In (i) and (ii) passage is guaranteed for each prescribed list separately.
(i) Five lights with any one of P,R,S, also T if stationary.
(ii) Six rows, all lights except optionally one shallow heavy V with ‖3X_V‖≥1/9, with either P or R.
(iii) The same six plus a shallow heavy U with ‖3X_U‖≥1/3, multipliers 1 through 8.
In (iii) if V is absent and a light moves require also ‖3X_U‖≤4/9.

Step 11 [10]. Here and below ‘cells’ implements Step 4 with d=27b. Sign to slopes 1,…,13. Anchor as in Step 4, use its cell 0 at b=2.
The non-anchor rows (four in (i), five in (ii)) start at b=1, with V restricted to labels 1,…,7 mod 9. Order the non-anchor stationary rows by
(slope,label), placing slope 9 last among slopes. Put a mover last overall. Each list includes 1, and U passes every digit there by the middle-third condition.
‘small’ therefore generates just misses at 1. At 1 the six spoiled labels form a cyclic interval, so a light spoils six digits even at slope divisible by 3 (two labels with three lifts each).
Slope 9 spoils at most nine. For a last row store it at every subset of its spoiled
bits within anchor bits 3,…,23. Look up the surviving prefix mask. ‘inspect’ obtains 3890 and 15221450 boxes respectively after the row filters.

Step 12 [11]. Test (i),(ii) by masking to their listed multipliers (codes 23,29,53,19 in order P,R,S,T, bit n−1 for n). For (iii) skip if at any n surviving digits occupy ≥2 classes mod 3,
since U spoils at most one. Otherwise try slope 9 with every U cell at b=8 obeying Step 10, including both start choices when allowed.
These are labels 24,…,47 mod 72, excluding 32,…,39 when the upper limit applies. For each possible miss ‘bisect’ independently doubles
the resolution on all rows except U up to b=4, retaining the anchor half-cell condition. No miss survives, proving Step 10.

Step 13 [3,10]. Use unit j over D. For any additional deep heavy U, the probability of passing all P or all R exceeds 2/9.
Orders 1,3 are automatic for movers. ‘pairs’ checks orders 9,27,81. For order q≥243, in units 1/360 take [40,64],[80,106] and their negatives
for stationary raw phases, [0,28],[116,140] and negatives for movers. These pass P. Each interval loses at most 3/q from its length
by counting the two progressions of units separately. Thus the probability is ≥100/360−12/q>2/9.

Step 14 [10,13]. With six lights and one extra deep heavy apply (ii). With five lights and one extra deep plus one shallow V also use (ii).
The order of 3Vy is ≥9. Failure of ‖3X_V‖≥1/9 has mass ≤2/9 except for a mover at order 9 of 3Vy. Then A=3 so the extra deep stationary
has order 9 and passes P everywhere. With one or two shallow extras and no further deep heavy apply (iii), designating a shallow mover U if present.
For any shallow U, 3Uy has order ≥9. Thus ‖3X_U‖≥1/3 has probability 1/3 by counting units, and a second shallow V is stationary and costs ≤2/9.
With U alone and a light mover take ‖3Uy‖ in [1/3,4/9], possible at order 9 and above. Step 4 normalization preserves all these conditions.

Step 15 [10,13]. With five lights and two extra deep heavies seek a common list in (i). Allow T when a heavy moves. Orders ≤3 are handled by Step 13.
Write remaining orders Q≥q≥9. Normalize the two raw phases to i/Q,ri/q with i ranging over units and r a unit, changing signs as needed.
For Q/q≥27 choose the smaller order good on P or R. On the larger vary lifts to reach [1/9,8/45] for stationary or [−7/90,7/90] for mover,
sufficient on both lists by substitution. For ratios 1,3,9 and Q≤43200, ‘pairs’ checks each unit r up to sign, trying i up to sign. All pass.

Step 16 [15, OBJ_W69D_RETURN_LINE]. Otherwise among 0,…,120 times 3r/q two are within 1/120 by equal bins.
Their positive index difference k gives step i→i+3k, a nonzero displacement in both coordinates with centered magnitudes ≤1/120,
since q≥Q/9>360 and Q>43200. Starting at i=1, real multiples of this rational displacement trace a full line ax−by=c mod one
with coprime positive a,b after reflections (Bézout). Rounding the real multiplier to an integer costs ≤1/240 per coordinate and preserves unit status.

Step 17 [16]. If max(a,b)≥18 use the Step 15 intervals shortened at each end by 1/240. Fix the coordinate with smaller coefficient in its interval.
The other ranges over a grid meeting its interval of length >1/18. Otherwise ‘pairs’ uses centers X,Y in units 1/360 with all offsets −3,…,3
passing the same allowed list. Intermediate points pass since adjacent images differ by ≤6/360, too little to cross an open bad arc.
For each such coprime pair the residues aX−bY cover all of Z/360. Use the one nearest 360c, adjusting one coordinate by ≤1/720. Including rounding the cost is ≤2/360.
This proves Step 15 and completes five and six lights.

## Seven lights

Step 18 [3–4]. Only H is heavy. Normalize any stationary unit anchor to 1 by r modulo 3D. Take y=r/D without translation. For every t dividing H
used below, H passes at ny+ir/t when 9∤n. Sign lights to positive centered slopes mod 27. At t=27 test n=1,…,8,
using [0,1/243] for the anchor, other X cells at b=1 as in Step 11. ‘seven’ orders the six others as there, omitting slope 9.
After four non-anchor stationary choices, try every ordered fifth. Both at 1 and 2 the surviving bits must fit a last row's spoiled subset
within bits 3,…,23. Index the last row as in Step 11 at 1, checking all eight masks on completion. This gives 80847 boxes.

Step 19 [18]. For D=243,729 recover each signed scaled speed rV mod D from its label z, slope w and start h/2. In the half-open cell convention
it lies in the consecutive D/27 integers starting at zD/27−h floor(D/2), and is w mod 27, hence unique if present.
‘exact’ tests all numerators through half by reversal with 9∤j. Each D leaves 54 ordered misses. On 3D test every independent lift of the six residues
and every scaled H residue uD/9 with 1≤u≤13 prime to three up to sign. The anchor is still 1. All pass.

Step 20 [18]. For D≥2187 ‘split’ bisects the six cells twice, testing n≤26 with 9∤n at each resolution with anchor in [0,1/729].
6056 boxes remain. Failure requires a surviving slope list at every stationary unit anchor, obtained by multiplying by its inverse mod 27,
centering signs and sorting stationary slopes. ‘partners’ retains 138 lists and 5931 boxes. Lift slopes independently to 81 then 243
without changing signs, retaining the same X cells of width 1/108. Both moduli divide H. ‘extend’ tries all three lifts per row each time
with Step 4 at that new modulus t, n=1,…,8 and anchor in [0,1/(9t)]. There remain 49 lists with 935 boxes, then three with 189.

Step 21 [20, OBJ_W69D_TERNARY_BOX]. At y'=r/(3D) the phase triples to X, including for a mover. Thus try all three cells with labels z+108j
in units 1/324 per non-anchor row, j=0,1,2. The anchor is in [0,1/324]. H now has raw phase u/27 with u as in Step 19.
‘roots’ tests n≤26 with 9∤n and digit translations ir/81 using the lifted slopes. In each of the 137781 boxes and for every u some common bit passes.

Step 22 [1–21, THM_W39B_ONE_DEFECT_FOLD]. We have both zero and single-half corners for every eight-speed set. The one-coordinate fold bounds
L on the whole circle below by the minimum of those values and 1/4. Thus L(V;α e_j)≥1/9 for every real α. This proves THM_W69D_DEFECT1_EIGHT.
