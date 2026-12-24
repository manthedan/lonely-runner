# Wave 75D · Eight lights with a missing translation class

Step 1 [THM_W74D_TEN_REDUCTION]. For ten distinct positive integer speeds put L(V;β)=max_y min_v ‖vy+β_v‖ with distance to the nearest integer.
A corner has starts h_v/2 with bits all zero (stationary) except possibly one 1 (moving). Passage means all distances ≥1/11.
Divide out the gcd by surjectivity. On failure the cited theorem leaves one or two multiples of 25 including a stationary H divisible by 125.
The other rows (lights) include at least five units modulo five. We exclude the entire two-multiple case and restrict the other one.

## A phase lemma independent of the heavy speeds

Step 2 [OBJ_W75D_CLASSES]. Take eight slopes v nonzero modulo 25, at least four units modulo five, with arbitrary phases X modulo one.
Allow no moving light (N=7) or exactly one (N=8). For 1≤n≤N mark i modulo 125 if every light satisfies

    ‖nX + (1−n)h/2 + iv/125‖ ≥ 23/250.

Group digits i by class modulo five. For some n there is a mark in class zero or marks in at least two classes,
with the further option of a single mark anywhere at n=1 when N=8. Steps 3–10 prove this assertion.

Step 3 [2]. Permute rows, sign each (v,X) together and multiply all slopes by any common unit modulo 125.
These preserve the assertion by self-negation of half starts and permutation of classes fixing zero.
Choose a unit anchor, scale by its inverse and sign slopes so w=v mod 25 is in 1,…,12. Write W=v mod 125 as w+25a,
with a=0,…,4 and anchor W=1. Translate X by jW/25 simultaneously, then negate all X if necessary to put the anchor in [0,1/50].
Translation adds 5nj to digit indices and negation reverses them, both preserving the assertion.

Step 4 [3]. The replay adapts the Wave 72D orbit search. ‘gen’ takes sorted w starting with 1 and minimizes over all unit anchors
by multiplying by their inverses modulo 25, centering signs and sorting. This gives 7394 orbits.
For each orbit choose one representation with the anchor followed by five sorted slopes and a sorted pair.
‘greedy’ maximizes remaining orbits per prefix label assignment, with binomial(24+m,m) choices for multiplicity m.
Recomputing the orbits from the selected splits verifies equality with the full set. There are 258 groups by five-slope prefix.
Any tied anchor works since the lift digits, bits and phases on other rows are unrestricted.

Step 5 [3–4]. Start nonanchor X in cells centered at z/25 of width 1/25, z=0,…,24. Sort labels within tied slopes separately
in the prefix and the pair. For a closed cell of width b mark a digit on this row if the phase at the left endpoint
modulo one lies in [23/250,227/250−nb]. Thus a common mark suffices throughout the box. Up through hundredths phase
endpoints are multiples of 1/500, so the code's test at 1/11 is equivalent since ceil(500/11)=46.
Use the same rule on the 25-grid with digit i adding iw/25, corresponding to digit 5i at 125.

Step 6 [5]. At odd n masks are bit-independent. Index rows by 25(w−1)+z. At n=1 the anchor marks exactly digits 3,…,22
on the 25-grid. Store each sorted pair in P under every subset of these digits that it jointly spoils.
‘solve’ looks up the common marks of anchor and prefix at one. The low 40 bits of each entry hold the pair's common marks
at 3,5 in the same digit range, containing all anchor marks there. Reject an intersection at either n.
Require pair slope membership for this group, then test 7.

Step 7 [6]. ‘test’ tries no mover and each single mover, testing even n through N. Bisect the seven nonanchors and test 2 through N.
‘pack’ runs the first three half choices in eight lanes at 2,3,5. A nonzero lane gives a common digit at some such multiplier.
After the first surviving half choice, ‘lift’ uses the original cells at one, shared across halves and across mover positions within each mode.
On the 100 digits outside class zero, try all four prefix lift digits a₁,…,a₄ and pack the last three into bit a₅+5a₆+25a₇.

Step 8 [7]. For each digit passing the anchor and first four, ‘lose’ is the union of the last three loss masks on these bits.
With a mover intersect them all, grouping some intersections in fours. Without one take intersections Y separately by class.
Initially x and partial contain all codes. Replace partial by (partial ∩ Y) ∪ x and x by x ∩ Y, using old values.
They thus allow at most one and zero classes respectively with a common mark so far. Keep partial after four classes.
An empty lift list finishes that mode for this box. Otherwise test retained lifts on surviving halves at all n through N on 125 digits.
‘hit’ takes second argument zero to accept any mark, otherwise requires class zero or two distinct classes.

Step 9 [8]. Each interval is now [x,x+1]/50 with x=0 on the anchor, 2z−1 or 2z elsewhere.
‘split’ bisects all eight through hundredths, intersecting two blocks of four at one before testing larger n.
‘refine’ bisects again through 200 and if needed 400, always applying Step 2. The checked counts in order are

    630741910   prefix label assignments
    506287166   completions after 1,3,5 and pair membership
    399690224   after 7
     99540508   bit choices reaching half tests
     16758414   surviving half choices visited before any empty-list stop
      6385379   lift calls
      1707776   nonempty lists
     77804363   retained codes summed over calls
      2406426   lifted halves sent to split
         1351   hundredth cells sent to refine
           36   cells at denominator 200 needing a final split

Step 10 [9]. No unresolved cell remains. Signed 32-bit phase products and sums are below 10⁷ with nonnegative modular inputs.
Greedy comparisons are at most 7394·25⁵ in signed 64 bits. Masks use at most 25,58,125 bits in 32,64,128 bits respectively.
Trailing-zero calls use nonzero limbs. Counts are bounded by 630741910·45150·9·128·5⁷·256² in unsigned 128 bits.
Workers have separate counters and are joined. This completes Step 2.

## Choosing the base time

Step 11 [definitions]. For two distinct heavies H stationary and G with bit h put d=gcd(H,G), a=H/d, b=G/d.
Their raw phases (x,z) fill bx=az modulo one by Bézout. We can pass both at ny for all n≤8 if h=0 and all n≤7 if h=1.
When h=0 and 5 divides a we may additionally require ‖5z‖≥5/11.
Indeed in units of 1/27720 the H tests admit [2520,3150], the stationary G tests even with the extra condition admit [2520,3024],
and moving G admits [0,1620]. Thus for b or a at least 55 fix the other phase and use the corresponding grid.
Below both cutoffs ‘pairs’ intersects the projections bx and az of passing grid points for every coprime distinct a,b in each case.
All intersections are nonempty.

Step 12 [1–2,11]. With two heavies take y from Step 11. If G is nonzero modulo 125 then 5 divides a.
When a light moves, G is stationary and the extra condition ensures that at n=1 every translate of Gy by fifths passes,
since the least translated distance is ‖5Gy‖/5. Apply Step 2 to X=vy+h_v/2 on the lights.
At ny+i/125 the heavy H stays fixed, G passes in class zero and can spoil at most one class since 2/11<1/5.
Thus some marked digit passes both heavies. This contradiction eliminates two multiples of 25.

## Merging two lights when H is alone

Step 13 [1–2, OBJ_W75D_MERGE]. For any two same-bit lights u,v and either sign let D=|u±v|. Suppose 125 divides D.
Take N=7 without a mover and 8 otherwise, and S_N={x mod one : ‖nx‖≥1/11 for 1≤n≤N}.
If Hy belongs to S_N and ‖Dy‖≤6/(2750N), sign the pair to agree modulo 125 and use the midpoint of their shorter phase arc
as a single X with their common slope and bit. At least four units remain. At ny+i/125 the two actual phases differ from the
predicted phase by at most 3/2750 each in circle distance. Step 2 suffices since 23/250−3/2750=1/11 and H stays fixed.

Step 14 [13]. Write A=D/gcd(D,H), B=H/gcd(D,H). Since A(Hy)=B(Dy) describes the full image, the minimum of ‖Dy‖
under the stated H constraint is min_{x∈S_N} ‖Ax‖/B. For A≥44 it is zero by the interval in Step 11.
For smaller A, ‘merge’ takes runs of good integer indices over 27720. These closed runs give the full set since every boundary
is on the grid and each forbidden gap of a test exceeds one grid step. On multiplying a run by A use distance zero if it meets
an integer, otherwise the nearer endpoint distance. Failure requires 6B < 2750N min_{x∈S_N} ‖Ax‖.
The resulting maximum B for each A is below, omitting A with no positive B.

    N=7  A   1–7   12   13   14   15   23
         B   291  291  116  174  166   41
    N=8  A   1–8   12   13   14   15   16   17   23   24   25   26   34   35
         B   333  333  166  199  333  238  249   66  333  142  166   47   83

Step 15 [1,12–14]. OPEN_W75D_NINE_LIGHTS retains the one-heavy conditions of Step 1's cited reduction and Step 14 for every applicable pair.
This includes the possibility that no pair agrees up to sign modulo 125. The unrestricted ten-speed conclusion remains open.
