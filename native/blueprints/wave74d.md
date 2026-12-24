# Wave 74D · Ten speeds on two prime-power grids

Step 1 [THM_W39B_ONE_DEFECT_FOLD]. For ten distinct positive integer speeds put L(V;β)=max_y min_v ‖vy+β_v‖, using distance to the nearest integer.
A corner has starts h_v/2 with bits all zero (stationary) except possibly one 1 (moving). Passage means all distances ≥1/11.
The fold gives the minimum of 1/4 and the two corner values as a lower bound for one arbitrary start. Divide out the gcd by surjectivity. At a corner sign rows independently and reverse time freely. Assume failure of this corner.

Step 2 [1, THM_W72D_DEFECT1_NINE, THM_W66E_DYADIC_DEFECT]. There are ≥2,3,5,6 units modulo 2,3,5,11 respectively.
Otherwise clear the nonunits at 1/10 by padding to nine with fresh stationary speeds. Each unit spoils at most one translate by p-ths for p≤5,
at most two for 11. No prime divides nine speeds since the last would spoil at most one translate for small primes, or strictly fewer than p in general. Stationary multiples of 5,9,11 are necessary by trying unit numerators
over each denominator (at 9 or 11 a mover can fail only at the two residues nearest half). For 8 use time 1/8 or the cited dyadic theorem.

## A weighted height bound

Step 3 [2]. Write M for the maximum. On the other nine coordinates take the open box centered at zero with width 1/55 at the second largest
and 4/99 elsewhere. Intersect with the open ball of sum of absolute values <1/11. At least half the box remains since the absolute coordinates
are uniform on intervals with midpoint sum (1/55+32/99)/4 <1/11 and the sum distribution is symmetric. If M>110(99/4)^8 the M translates by jV/M, 0≤j<M, projected off M modulo one, overlap by volume.
Thus for some 0<t=j/M<1 and integral K, z=tV−K has last entry zero, other magnitudes strictly below the widths, and sum of magnitudes <2/11. Primitivity gives z≠0. Hence the rows (v,K_v) have rank two.

Step 4 [3, THM_VOLUME_ANCHOR, THM_W69D_DEFECT1_EIGHT, THM_W72D_DEFECT1_NINE]. Give each row width c_v=2/11+|z_v|, with total <2.
If every rational line has weight <1 choose density below one bounding both maximum line weight and half the total. Then the volume theorem on yV+sK gives clearance c_v/2 on every row with its given start.
Otherwise the heavy line has at least five rows since 4(2/11+4/99)<1. With ≤8 rows clear it at 1/9 on its primitive character by padding,
since absolute coefficients are distinct and c_v/2≤1/9. With nine rows the common ratio K_v/v is integral by Step 2, hence 0 or 1.
Then |z_v| is proportional to v there, M lies outside, and the second largest bounds all nine by 1/55. Use clearance 1/10.
On the connected circle fiber the other rows are uniform and their total width is <1. Round s to integer l and take time y+(s−l)t, losing at most |z_v|/2 since lK is integral. This contradiction gives M≤15487963315898.

## Intersecting lifts

Step 5 [2, OBJ_W74D_CRT]. For Q=55,121,125 separately suppose no stationary row vanishes modulo Q. Put P=11,11,5 respectively.
There is a stationary unit at Q. For 55, otherwise every stationary row passes at every unit numerator since its order is 5 or 11.
A mover can also pass by choosing the unit numerator to give raw phase zero or the reciprocal of its order, by the Chinese remainder theorem.
Scale by any stationary unit inverse, center signs and test numerators 1 through floor(Q/2) by reflection. At denominator D the test for numerator i and slope v is 11 times the centered magnitude of 2iv+hD modulo 2D at least 2D.

Step 6 [5]. ‘Sieve’ fixes a stationary 1. At 55 and 125 sort eight more positive stationary slopes. With no mover reserve one stationary
multiple of P last. At 121 reserve a stationary multiple of 11 in slot 8 (zero based), sorting just the seven following 1 before that slot.
All five possible reserved values have identical masks, so expand them after testing. In each case minimize the sorted block including 1
over reanchoring at its units. Its prefixes of lengths four and six must also be minimal under their own unit anchors since adding rows
can only decrease the first order statistics. ‘rec’ imposes these two filters, intersects last-row loss masks on passing bits, allows zero only
for the mover and imposes the P count and at 55 also the five count of Step 2. ‘canon’ minimizes again over all stationary units.

Step 7 [6]. Retain only misses admitting misses at both 2Q and 3Q. The common scaling lifts to a unit at either modulus.
‘binary’ tests odd numerators with all parity patterns of weight ≥2 (representatives v or Q−v). ‘third’ tests numerators prime to three,
assigning residues mod three with ≥3 nonzeros. First residue 0 or 1 suffices by choosing the scaling modulo three.
Pack the last four residues into 81 bits, least significant trit first. For each numerator passing the first six intersect the choices with
the union of suffix loss masks. The canonical and retained counts for zero and one mover respectively are

    55    10320 → 3256      66110 → 20022
    121    2500 → 0         18045 → 1
    125   78156 → 32734    481763 → 137140

Step 8 [7]. At 121 ‘last’ tests all 5¹⁰ lifts v+121a over 605 with ≥5 units at five. None fails.
At D=55,275 and separately 125,625 lift to 5D keeping the first 1 by lifting its inverse, taking all centered v+Da independently elsewhere.
‘Search’ tries six digits and packs the last three as a+5b+25c as in Step 7. Counts at 275,1375 are 8,0 and 146,0. At 625,3125 they are 1,1 and 14,11. Thus stationary multiples of 55 and 121 are forced.

Step 9 [8]. At B=3125 minimize the maximum centered magnitude over unit multipliers. Each template W is positive with maximum ≤100
and first entry prime to five. Lift the scaling keeping that entry exact. Perpetual persistence forces proportionality by cross multiplication
at unbounded powers. Repetitions are impossible and ‘departure’ tests distinct templates at elevenths. At first departure the scaled signed rows
are W+Dz mod 5D for D≥B, first digit zero, code nonzero. For every code the replay finds i mod B and a=1 or 2 with
‖iW_v/B+a z_v/5+h_v/2‖≥1/11+W_v/(2B) throughout. Round i/B to a numerator congruent to a mod five over 5D, at cost ≤1/(2D) before multiplying by W, and absorb scaling into time. Thus a stationary multiple of 125 is forced too.

## Simultaneous heavy tests

Step 10 [definitions]. A list requires passage on all listed multiples of y with starts unchanged. Write T=(1,…,7), A=(1,2,3,5), B=(1,2,3,7).
Any two distinct speeds with ≤1 mover pass T. Their raw phases fill ax=bz mod one for coprime distinct positive coefficients by Bézout.
Each phase has a good interval of length ≥3/77, namely [1/11,10/77] stationary or [0,9/154] moving. At coefficient ≥26 fix the other phase and use the grid. Otherwise ‘pairs’ intersects the two projected good sets in 27720ths.
Also for any positive H,G some y passes T on stationary H with ‖5Gy‖≥5/11. Reduce H and 5G to coprime b,g. First use the grid if b≥11 or g≥26.
In the remaining range use elevenths if 11∤g and the replay on 27720ths for g∈{11,22}.

Step 11 [definitions]. Three distinct speeds with ≤1 mover pass A, and also B at a possibly different time. Additionally for q=2,5 and h=0,1
allow two stationary rows on (1,q) and a third with tests (1,h),(q,0),(q,1),(q²,1−h), where (n,j) tests raw phase x by ‖nx+j/2‖≥1/11.
For primitive maximum ≤2160 ‘small’ normalizes the smaller of the two ordinary stationary speeds to 1 modulo the checked prime 2203.
Try both other signed magnitudes 1,…,1101 and numerators through half. Only A with a mover misses (eight pairs). Undo scaling with each
possible first speed, trying both signs on each other row and respecting bounds, ordering and distinctness. Tested times (22j+2+11h)/(22nv) in one period from rows v and tests (n,h) suffice.

Step 12 [11]. Otherwise take differences among the maximum c times j/c, 0≤j<c, using boxes in the other two coordinates.
Use 40 bins and radius r=8 in 600ths per coordinate, except for q=5 with 18 bins and r=18 on ordinary rows and 120 bins and r=3 on the third.
There are ≤2160 boxes. A collision gives a nonzero rational displacement by primitivity, fixing c. Rounding real steps to integer costs
at most (r−1/2)/600 on each varying phase. With two varying phases continuous steps fill ax+bz=C mod one after signing, with coprime positive a,b. Mark centers i/600 with extra nr/600 on each test.

Step 13 [12]. A run of m marks includes intervening segments since gaps on a test are ≥2/(11n)>1/600. At coefficient ≥ceil(600/(m−1))
on this phase fix the other at a mark and use the grid. Below both cutoffs ‘lines’ checks that sums ai+bj of marked indices miss ≤130 classes,
covering zero except possibly at a=b=1 for mixed A or B where distinct speeds preclude constant C. Nonconstant C is uniform in initial time.
Requiring its nearest class covered costs ≤130/600, below the mass passing on c by adjacent center counts without margins.
Correct one mark by ≤1/1200 then round. With one varying phase clear both fixed phases by the zero-class test on their actual ratio, then reach a mark on the varying one. This proves Step 11.

Step 14 [11–13, THM_W72D_DEFECT1_NINE, THM_W73D_DEFECT2_NINE]. Four speeds with ≤1 mover pass (1,q) for q=2,5,
and for q=3 if stationary. Expand each v to v,qv keeping the bit. Merge equal magnitudes with equal bits and pad to nine.
There are at most two half starts. If opposite bits coincide, bundle the original pair u,qu into the third row of Step 11.

## Five to seven lights

Step 15 [9–14, OBJ_W74D_CLASSES]. At base t=25 call multiples of t heavy and others light. Let s count heavies changing at 5t,
so at least one fixed heavy is stationary. Fix a stationary unit light anchor with inverse r mod 125, signing lights so w=rv mod 25 is 1,…,12.
Write W=rv mod 125 and X=vy+h/2. At ny+ir/D for D=t,5t use phase nX+(1−n)h/2+iW/D. On a closed X cell of width b
mark i if the left phase modulo one lies in [1/11,10/11−nb]. Common marks clear all lights. At 125 each changing heavy spoils at most
one class i mod five. When all heavies pass at ny class zero suffices. Translating by r/25 multiples and reversing puts anchor X in [0,1/50].

Step 16 [15]. For six lights choose all heavies on (1,2), then independently on (1,5) (modes 3,4). For seven use A (mode 0).
Start with cells centered at z/25 of width 1/25. Stationary nonanchors precede a mover, ordered by units first then w,z.
For six duplicate the first stationary nonanchor in slots 1,2 with identical choices throughout. For seven minimize sorted stationary slopes
over stationary unit anchors and use the first-five prefix filter of Step 6 with units ranked first. At least four stationary lights are units.
‘solve’ indexes ordered final pairs by every subset of anchor digits 3,…,22 jointly spoiled at one, looking up common marks of the first five. Apply ordering and unit counts, test other multipliers and bisect through fiftieths.

Step 17 [16]. ‘lift’ tries W=w+25a independently off the anchor and duplicate. Test first the intersection of both halves at n=1,
then surviving halves on the chosen list, using class zero or >3 common classes for six lights, zero or >2 for seven.
Bisect further to denominators 100,200,400 respectively in modes 3,4,0. Retain slope keys of misses, removing the duplicate and minimizing
sorted centered magnitudes mod 125 over stationary unit anchors with mover last. With zero or one light mover respectively the counts are 359,463 for mode 3, then 18,55 in mode 4 restricted to those keys. Mode 0 gives 4,10.

Step 18 [15,17]. On fixed heavies alone choose (1,2), A, T or (1,…,10) for four, three, two or one fixed respectively (use an eleventh for one).
For seven lights with a light mover and s=2 choose T instead, imposing ‖5Gy‖≥5/11 for a changing stationary G by Step 10. It spoils no class at one. Translate by ir/125 so all heavies pass at one, then normalize as in Step 15.
‘scan’ retries surviving keys, sorting labels among equal nonanchor stationary slopes. At one the only possible losses are the five consecutive residues centered at zero, costing ≤5 digits even at slope 5 or 10.
‘refine’ bisects through denominator 400 testing 125 digits, accepting class zero at one or >s classes at any listed test
(>s−1 at one in the special case). No keys remain except at s=0, one for six with light mover and two for seven without. Retry these on (1,3) and B respectively by Steps 11,14. None remains.

Step 19 [15,18]. For five lights all are units. If s=0 clear heavies by padding to nine and use 125 digits, losing ≤23 per light.
Otherwise use Step 18 (use T at s=4). At 25 a miss at one requires five disjoint losses of size five.
‘five’ enumerates these sorted as in Step 16 and tries all four lift digits with Step 18 refinement. Only s≥2 with every w=1 is skipped.
There disjointness forces labels congruent mod five since five consecutive losses tile 25 cyclically. A fixed pair difference of X must lie
within 1/25 of a fifth, also before normalization since slopes agree mod 25. This costs mass 2/5 by distinctness, below the mass ≥1−2(5−s)/11 clearing fixed heavies. Hence there are eight or nine lights.

## Eleven classes

Step 20 [8,10–15]. Now take t=11 with lifts to 121. Suppose exactly six units at eleven, using these as lights and all others as heavies.
Use Step 15 with slopes 1,…,5 and s changing heavies, each spoiling ≤2 classes mod eleven. Choose fixed heavies by Step 18's ordinary lists.
Translate by ir/121 to clear changing heavies at both 1 and 2. Each stationary costs ≤3 classes jointly. Its nearest translate at one
also fails at two if closer than 1/22, and at equality the doubled grid loses only one. One mover costs ≤4. Normalize anchor X into [0,1/22] by elevenths and reversal.

Step 21 [20]. ‘eleven’ orders stationary nonanchors by slope then label, mover last. Use cells [z,z+1]/11. At two bisect stationary cells,
keeping the first anchor half, and cut a mover at the quarter and three-quarter points. Each row spoils at most two digits at each
corresponding level since scaled phase intervals stay in a single eleventh. Counts missing at one, then also two, are 5670,462 without
light mover and 28350,2150 with. Try 11⁵ lifts. At 121 requiring ≤6 common classes at both tests leaves 6051,26160 respectively.
Require ≤2s at each fixed test and no class zero at 1,2. Bisect three times, four at s=3, retaining the original widths in numerator units as the denominator doubles.
At s=0 retry misses on (1,5), then also (1,3) with a light mover, regenerating all labels at one with the same lifted slopes and bisecting from denominator 44 to 352.

Step 22 [21]. At s=3 from the second bisection collect all (n,class) needing a heavy loss. For each bit and signed heavy slope 1,…,5
after dividing by 11 and scaling, ‘prepare’ tabulates possible losses on each closed raw phase cell of width 1/27720 using Step 15's mark rule.
If maximum stationary intersection size twice plus maximum over permitted third masks falls short of the request count, reject. With a light mover require a cover
by three stationary masks, testing a first mask covering ≥1/3 then a second covering ≥1/2 of the remainder, possible by averaging in any cover. No case survives. Thus at least seven speeds are units modulo eleven.

Step 23 [1–22, THM_W72D_DEFECT1_NINE]. Additionally with eight lights at 25 and heavies H,G of gcd d divisible by 125,
apply the nine-speed grid conclusion to the lights and stationary d. At its witness d has nonzero tenth phase. Thus failure excludes H/d
prime to ten with H stationary and G/d prime to ten if stationary or even if moving. With nine lights and sole heavy H exclude any same-bit signed coincidence
modulo 10H leaving ≥5 units at five after deletion, by the same grid conclusion on H and the remaining lights.
OPEN_W74D_TEN_LIGHTS retains precisely the necessary conditions of Steps 2,4,8,9,19,22,23. The unrestricted inequality remains open.

Step 24 [replay bounds]. Phase numerators are nonnegative with the indicated offsets. Signed 32-bit phase products are below 10⁸ except triple
endpoint speed products ≤2160·1188000 evaluated in signed 64 bits before reduction. Bit positions are below 32,64,128 in corresponding words.
Trailing-zero calls require nonzero limbs. Quinary search counters in 128 bits are bounded by 300⁶·15625·128⁴, eleven counters by
55⁵·48·11⁵ in signed 64 bits. Tree job counts are bounded by the reported canonical counts or fixed batch sizes. Worker outputs are disjoint.
