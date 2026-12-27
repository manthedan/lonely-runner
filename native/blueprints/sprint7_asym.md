# When one ordered direction forces centering

**Step 1 [claims and hypotheses].** Fix 2≤C<∞ and 0<α<1. Let n→∞ and V be distinct positive integers through Cn+o(n), |V|≤n+o(n). An ordinary hit at reduced a/q means ‖va/q‖≤1/n for some v∈V. Assume o(n²) total misses on the two open bands m−α<q/n<m for m=2,3. No shifted tests are used.

Assume a fixed L≥1 and L-periodic signed intervals I_i⊆[−C,C], empty or closed of positive length, with I_{−i}=−I_i and I_0=[−g,g], g>0. Up to o(n) edits V consists of the positive integers v with v/n∈I_v. A fixed unit modulo L can multiply the residue names throughout, so the distinguished direction is 1. Assume D_i=2i−I_i tile ℝ in increasing order of the active indices, with endpoints shared.

* For C<4 every I_i is centered at zero. Direction −1 also tiles in order. Only the two bands above are needed.
* At every fixed height, more than half the unit classes unblocked just below two also forces centering. The threshold one half is exact.
* For arbitrary fixed height the unconditional centering implication is false. At C=48 an asymmetric example with n−1 speeds, gcd one and positive liminf of strict-clear measure hits **strictly** at every reduced fraction through 3n. It admits a free k<2n, k/n→2 and φ(k)/k→1 with no misses. This gives no claim of optimal failure height.

**Step 2 [1, local tests].** Use real coordinates y,x corresponding to q/n,h/n with integer h inverse to the numerator modulo q, in residue names q↔b, h↔c where gcd(b,c,L)=1. Take y in an open band. Necessarily at every real (x,y) there is a hit of the form
```
    X=kx+jy ∈ I_{kc+jb},    k,j integers,    0≤k≤floor(y),    j>0 if k=0.   (T)
```
Indeed the signed least residue of av may be made nonnegative by negating v, giving v=kh+jq. At k=0 use positive multiples. Failure persists on an open rectangle by local finiteness. A bounded subrectangle of positive widths away from y=0 contains Ω(n²) coprime pairs in the indicated classes. Sieve the primes not dividing L through P by CRT and use the positive product of 1−1/p², with tail O(n²/P+n log n) for larger primes. A unit relabeling preserves the compatibility condition. Reuse of a fraction is bounded since h lies in a bounded scaled interval. For each nonzero form kh+jq each speed edit affects O(n) pairs. Thus failure contradicts the miss bound.

**Step 3 [1, cuts].** Put d_i equal to the right endpoint of the last active D_j with j≤i, so cuts repeat across skipped labels. Write R_i=d_i−2i. For C<4,
```
    R_0=g,  −2<R_i<4,  R_i≥R_{i−1}−2,  I_i⊆[−R_i,2−R_{i−1}].        (1)
```
Indeed d_i lies between 2(i+1)−C and 2i+C by the next and last active labels. Equality of intervals holds for active i, and for inactive i the bracket is a singleton.

**Step 4 [2–3, normalize].** Suppose R_1≥2. Then R_2≥0. Upper endpoints of active I_1,I_2,I_3 are bounded above by 2−g,0,2 respectively (bounds on all points, even if empty). Apply (T) at b=2,c=1 with y↑2 and x=1. The multiple y misses I_2. The other possible limiting signed values up to reflection are 1 in I_1 and 3 in I_3. Hence g≤1.
If g<1, take b=1,c=0, y↑3 and g<x<(1+g)/2. Multiples fail. For k=1,2 we have g<kx<1+g<2, missing I_0, and 3−kx>2−g misses I_1. Also 3+kx>2−g and all further lifts exceed the height in absolute value. Thus g=1.

**Step 5 [2–4, six local tests].** Use y=Y−t² and x=X±t, t↓0. In the table a token i:z± means the point approaches z from the indicated side in I_i. Reflect negative labels first. The list includes every possibility of limiting absolute value <4. A token z+ needs −R_i≤z<2−R_{i−1}, and z− needs −R_i<z≤2−R_{i−1}. The last column gives necessary alternatives after g=1, R_1≥2, R_2≥0.
```
 b   c  Y   X±      tokens                                      alternatives
 3  −2  2    0−     3:2−  5:2+    2:0+    1:2−                  R2≤0 or R4<0
 4  −3  3   −2+     4:3−  3:2−    1:1+    2:1−    2:2+          R3≤−1 or R2≤0
−2  −3  3    2−     2:−3+ 1:1+    3:−2+   2:2+    4:−1+         R2≥3 or R3≥2 or R4≥1
−1  −2  3    2−     1:−3+ 1:1+    2:−2+   2:2+    3:−1+         R1≥3 or R2≥2 or R3≥1
 1  −2  3   −1+     1:3−  2:1−    1:−2−   4:2−    3:−1−         R1>2 or R3≤0 or R3>1
 3  −2  3 −1/2+     3:3−  5:7/2−  2:1/2−  1:5/2+  4:1−  1:−2−  R4≤−3/2 or R3≤1 or R1>2
```
All pairs b,c are coprime. To generate the list take k=0,…,Y−1 and |kX+jY|<4 in (T). For k>0 the sign before reflection is that of the perturbation of X. For k=0 it is minus. Finiteness permits passage along a fixed token on a subsequence.

**Step 6 [3–5].** If R_2>0, the first two rows force R_4<0 and R_3≤−1, whence R_2≤1 by (1), contradicting the third row. Thus R_2=0 and R_1=2. Rows four and five give R_3≥1 then R_3>1. But then R_4≥R_3−2>−1, contradicting row six. This proves R_1<2.

**Step 7 [2,6, centering].** For b=−1, c=0 no multiple is available just below two, since I_{−1} has upper bound R_1<2 and the second multiple exceeds C. Thus the cells jy−I_{−j} cover the line in coordinate −x. Pass to y=2 by closedness and local finiteness. Total length per period is 2L by the original tiling, so interiors are disjoint. Adjacent cells must have increasing labels. A reversed pair opens a gap at its junction for y slightly below two, as all other cells stay away. Both tilings have the same active indices. For consecutive i<j, writing I_i=[A_i,B_i], the junction equations are B_j−A_i=B_i−A_j=2(j−i). Thus A_i+B_i is constant, zero at the origin.

**Step 8 [independent construction].** Let U consist of all positive odd integers through n, multiples of six through n, and labels 5 modulo six through 3n, without repeats. At n=6a+5 this has (3a+3)+a+(2a+1)=n−1 labels. The signed intervals for U are
```
    J_0=J_3=[−1,1],  J_1=[−3,1],  J_5=[−1,3],  J_2=J_4=∅    (period six).
```
For 16U take L=96, I_{16j}=16J_j, other classes empty. Before scaling the consecutive cuts for labels 0,1,3,5,6 are 1,5,7,11, repeated with translation 12. Hence the required ordered tiling holds. Direction −1 fails since 2−J_5=[−1,3] overlaps J_0 in positive length. The asymmetry persists under any unit renaming. On the pair of classes ±16 mod 96 the positive tails above 16n differ by n/3+O(1) labels. On any common refinement with a centered periodic model of fixed height, counted through a common linear cutoff, its opposite classes have equal tail counts up to O(1) per class. Thus o(n) edits cannot restore centering, even with a different fixed period. In particular this excludes every fixed grid.

**Step 9 [8, ordinary tests].** Reduce 16a/q to b/Q with Q=q/gcd(q,16). For q≤3n even Q gives 3Q≤9n/16 and 6|3Q, so use 3Q in U. Odd Q≤n or Q≡5 modulo six is itself selected. Otherwise Q is odd, Q>n, Q≡1 or 3. Choose 0<h<Q/2 with bh≡±1 modulo Q.
* If h>n, then Q>2n and 0<Q−2h<n is odd, of cost 2/Q.
* If h≤n use h at cost 1/Q unless h≡2 or 4 modulo six. In these exceptions one of Q−h, Q+h is in class 5. Use Q−h if it is in that class. Otherwise use Q+h for Q<2n, or Q−2h for Q>2n, since 6|3h. These are positive through 3n and have costs 1/Q or 2/Q respectively.
Thus all hits are strict. This works for every n≥2, with no need to omit endpoint orders.

**Step 10 [8–9, primitive version and a free order].** Take t a positive multiple of 30030, n=t+5. Replace 16t in 16U by 1, giving size n−1 and gcd one. In Step 9 the even-Q choice is smaller than t. All other choices except h itself are odd. If h=t then gcd(Q,t)=1 and Q>2t. For Q<2n use Q−t, an odd label ≤n unless 5<Q−2t<10. For Q>2n use Q−2t, an odd label ≤n unless 5<Q−3t≤15. Each exception is impossible since every integer 6 through 15 shares a prime with t.

For primes p→∞ take k=p² and t the first multiple of 30030 above k/2. Then 3n/2<k<2n eventually, k/n→2, φ(k)/k=1−1/p, k≡1 modulo six. No multiple of k occurs since k is coprime to 16, k∉U and 2k>3n. The insertion does not affect this. Also multiplication by k preserves the model's residue names on active classes modulo 96.

**Step 11 [8–10, immediate failure beyond three].** Fix 0<ε≤1/2. For U take q≡1, h≡3 modulo six with 3+3ε/4<q/n<3+ε, 1+ε/8<h/n<1+ε/4, gcd(q,h)=1. No multiple can hit. For j=1,2,3 the only possible positive lifts of ±jh through 3n are jh and q−jh, since 3h<q and 2q−3h>3n. The first two jh are in classes 3,0 above n, and 3h exceeds 3n. Also q−h and q−3h are in absent class 4, while q−2h is in class 1 above n. Thus inverse times have minimum distance at least 4/q>11/(10n).

Step 2's count gives Ω_ε(n²) distinct fractions. For 16U use numerators a with 16ah≡1 modulo q since q is odd. Step 2's edit bound applies on this band too, so the primitive version has Ω_ε(n²) ordinary misses in every fixed band immediately above three. For U itself take ε=1/2. Intervals of radius 1/(100n²) about the inverse times are disjoint by rational spacing, and still strictly clear by the height 3n. Multiplication by 16 preserves circle measure, deletion cannot reduce clearance, and inserting 1 costs ≤2/n in measure. The resulting strict-clear measure has positive liminf.

**Step 12 [1–2,7–10, sharp half threshold].** For any height call a unit b modulo L blocked if for some positive integer m the active interval I_{mb} contains a left neighborhood of 2m up to the endpoint, i.e. A_{mb}<2m≤B_{mb}. Since only boundedly many m matter, each unit class is either entirely blocked by multiples in the exact model or entirely free throughout a sufficiently short left band at two. Every free class b gives coverage by jy−I_{jb} by (T) with c=0. The length and reversal argument of Step 7 gives an ordered tiling at spacing two. If more than half the units are free, then some b and −b are both free. Relabel by b and apply the junction equations of Step 7 to get centering.

For fixed sufficiently large P and fixed sufficiently small δ>0, among orders (2−δ)n<q<2n avoiding primes ≤P, the limiting fraction dividing some speed equals the blocked fraction of units. Indeed all prime factors of L are screened and each unit has equal weight by CRT. Each edit affects only O_C(1) such orders, one for each possible multiplier. The equality survives successive limits in δ then P. In Steps 8–10 the blocked units are exactly 5 modulo six, since a unit order is coprime to 16 and 2q>3n. They constitute exactly half of the units modulo 96. The example therefore attains the threshold.

**Step 13 [8–9, exact dilation condition for U].** For a fixed positive integer G, the two left bands of Step 1 have o(n²) misses for GU, allowing o(n) edits within any fixed linear height bound containing GU, exactly when 16|G. Sufficiency follows verbatim from Step 9 with 16 replaced by G. Each edit affects O(n) fractions in these bands by Step 2. Write G=Ds with D a power of two and s odd.

If D=2,4,8 take q=DQ approaching respectively 2n,3n,3n from below in a fixed short subband, with Q≡2 modulo 6s. Then gcd(G,q)=D and n/3<Q<n. Only multiples can hit after reduction to denominator Q. Even labels of U are multiples of six through n, so no such multiple exists. These orders cost Ω(n²) fractions by the coprime count of Step 2, taking numerators in class 1 modulo 6G.

For D=1 use q≡4 modulo 6s just below 3n, q/n>29/10, so gcd(q,G)=1. Take h≡1 modulo six with 5n/4<h<3n/2 and gcd(h,q)=1, and test a with Gah≡1 modulo q. No multiple is present. The only positive first lifts within height are h,q−h, in classes 1,3 above n. The second lifts are even, and 2h,|2h−q| are prime to three while 2q−2h exceeds n. Other lifts exceed 3n. These give Ω(n²) misses by the same coprime count (h may be fixed to 1 modulo 6s). This proves necessity within this family only.

**Step 14 [scope].** Sprint 6 missing Step 1 targets grid stability for C<3 given a missing near-unit order. Here Steps 1–7 assume the interval model and prove centering through C<4, with only the two indicated left bands. Steps 2 and 7 adapt Wave 9B §§1,3 and Sprint 7 radii Step 12. Steps 8–10 change the long odd class of the earlier centered word and adapt the even deletion of Sprint 7 deletions §§2–5. Step 13 adapts the dilation test of Sprint 7 radii Step 13. No external draft theorem is required. The verifier uses quarter-grid representatives of all comparisons to half-integers in Step 5, checks the direct alternatives and contradiction, and replays finite test and obstruction controls. The interval 4≤C<48 remains open here for unconditional centering within the model.
