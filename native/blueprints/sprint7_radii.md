# The ordinary bands at two and three under the prime filter

External Sprint 7 draft at fd415a45. Steps 1–7 are a finite classification. Steps 8–16 give the application and include the analytic reduction so that no earlier theorem is assumed. The interval argument is adapted from Sprint 6 general §§2–4, rough §§2–4 and astra-general-review §§3–4. The example and its tests come from Sprint 6 dilation §§1–4. See manifest.json for provenance.

**Step 1. Finite theorem.** Let L≥1 be integral. Let R_i≥0 be real and L-periodic on ℤ with R₀>0. Active means R_i>0. For every unit u modulo L, require the following on the real line, equivalently on its quotient by L.
* At active positions j (those with R_{ju}>0), the cells of center j and length R_{ju} tile in order. Equivalently consecutive active positions j<k have R_{ju}+R_{ku}=2(k−j).
* Let A(u) be the union over active j of their closed middle intervals |x−j|≤R_{ju}/3. For every real x, either x or 2x belongs to A(u).

Then g=R₀ is a positive integer dividing L. Every active label is divisible by g and the sequence R_{gi}/g is either identically one or
```
                         (1,1,0,3,0,1) repeated.                         (W)
```
No reflection assumption is needed. Both words work at every scale g with a compatible period. For W units act by ±1 modulo six after scaling. The gaps on [0,3] have closures [1/3,2/3] and [4/3,2], whose doubles lie in A, and reflection gives the rest. For the constant word only the first gap is needed modulo one.

**Step 2 [1]. A fact about any such real partition.** Fix u and divide all coordinates and lengths by R₀ so the origin cell is [−1/2,1/2]. At a cut c between cells of lengths s,t the gap in A has closure [c−s/6,c+t/6]. Thus
```
               [2c−s/3,2c+t/3] ⊆ one closed middle interval.          (D)
```
Indeed the image of the open gap is covered, distinct middle intervals are separated, and endpoints follow by closure. Call the corresponding whole cell the target. Its length is at least (s+t)/2. Targets are nondecreasing with the cuts, by the order of the doubled gaps.

**Step 3 [2]. The target at 1/2 is the very next cell.** Write the target as [a,a+z]. It contains 2/3 in its middle interval, so a≥1/2 and z≤4−6a. Suppose a>1/2. Then z<1<2a and the cut a has 2a+z/3>a+5z/6. Its target is later and has length at least z/2. Hence 2a≥a+z+z/12 since that later middle interval starts at least z/12 past the end of this cell. Thus z≤12a/13.

Let c≥1/2 be the last cut targeting [a,a+z] and w>0 the length of the cell following c. Such a last cut exists since the partition is locally finite and a targets later. The next cut c+w targets a later cell of length at least w/2. By (D)
```
      1+w/3 ≤ 2c+w/3 ≤ a+5z/6,             2c+5w/3 ≥ a+z+w/12.
```
Subtracting gives z≤15w/2. Using z≤4−6a and z≤12a/13 separately in the first inequality gives 12a+w≤7 and 1+w/3≤23a/13. Thus w≤1/15, z≤1/2 and a≤7/12, contradicting 1+w/3≤a+5z/6≤1.

Now a=1/2 and (D) gives 1/2+z/6≤2/3 and 1+z/3≤1/2+5z/6, so z=1. Undoing the scaling, the next center is g=R₀ for every u. Thus g is integral and R_{gu}=g.

**Step 4 [1,3]. Arithmetic restriction.** For active i,j,
```
                       R_i+R_j ≤ 2 gcd(i−j,L).                          (G)
```
For d=gcd(i−j,L) lift (i−j)/d modulo L/d to a unit u modulo L by the Chinese remainder theorem (CRT). In this direction the labels at positions j/u and j/u+d modulo L are j,i. Use disjoint cell interiors d steps apart. This includes equal residues by periodicity. Taking i=g,j=0 gives g|L.

For each i one may choose a unit u with gcd(i−gu,L) dividing 2 gcd(i,g), even dividing gcd(i,g) if the 2-adic valuations differ. At each prime with equal valuations below its exponent in L, divide out the common prime power and avoid the resulting unit ratio modulo the prime, or differ from it by two modulo four at 2. Unequal valuations already give the smaller one. Apply (G) with j=gu. For active i put r=g/gcd(i,g). If r is even we obtain R_i+g≤2g/r, impossible. Otherwise R_i+g≤4g/r, leaving r=1 or 3.

**Step 5 [4]. Remove the factor-three exception.** Whenever all active positions are multiples of h|g, rescale to S_i=R_{hi}/h of period L/h. Both tests persist since all units lift and the other positions are empty. We may enlarge the new period to any multiple, as units reduce to units.

Suppose r=3 occurs. Use h=g/3, and a period M divisible by 12. Then S₀=S_{3u}=3 for every unit. All active lengths are odd integers by consecutive sums along step one. Step 4 with g now three gives lengths ≤9, with lengths ≤1 at positions not divisible by three and none at even positions prime to three.

For any integer b let J(b)=b−i where i is the center of the cell containing b in its interior. Odd lengths give uniqueness and |J|≤4. For prime p≥5 with p^e exactly dividing M, vary b over a fibre modulo D=M/p^e with 3∤b. Only four values of J are possible, namely zero and the three integers in [−4,4] congruent to b modulo three. Indeed J≠0 requires a length ≥3.

If two offsets differ by t≠0, their centers differ by ±t modulo D. Their lengths sum to more than 2|t| by interior containment. By (G) the centers must agree modulo p, since the gcd with D divides t. If J varies, comparing each point with one of a differing pair shows that all centers agree modulo p. But b runs through p digits and J=b−i would have at least p values. Thus J is constant on each such fibre.

An active position with 3∤b is odd and has J=0. Change the coordinates for each p≥5 in turn to make b a unit. It stays active with length one. This is impossible since an active unit b would give an active center at position one in direction b, before position three.

**Step 6 [4,5]. The remaining word.** Rescale by h=g, with period M a multiple of 12. Now S₀=S_u=1 for units. Active lengths are odd integers, at most one on even positions and at most three on odd ones by Step 4. Put H_i=1_{S_i=3}, B_i=1_{S_i>0}. For every unit u,
```
                          H_{i−u}+H_{i+u}=1−B_i.
```
Indeed integer positions in a length-three cell are its center and its two neighbors, and a length-one cell contains only its center. For a nonzero Fourier coefficient of H at a character with value ζ of order m on 1, the identity forces ζ^u+ζ^{−u}=ζ+ζ^{−1} for every unit. All units modulo m lift, so all are ±1 and φ(m)≤2. By the prime-power formula m∈{1,2,3,4,6}. Hence H has period dividing 12. Only 3 and 9 modulo 12 are eligible since even positions are excluded and every unit modulo 12 lifts. At i=2 compare steps 1 and a lift of 5 to get H₃=H₉. The equation for B now gives exactly the two words.

**Step 7 [1–6]. Scope.** It suffices to test x or 2x in A(u) on the **single interval [R₀/3,2R₀/3]** for every unit u. In Step 3 the gap starting at 1/3 still gives a target containing 2/3 by closure. If a>1/2 all gaps used from the first cut through a end by a+z/6≤2/3. If a=1/2 we already know z≤1 and the first gap again ends by 2/3. The rest only uses the tilings and the conclusion R_{gu}=g with no earlier positive active center. Unit tiling alone permits alternating c,2−c with 0<c<1. The W word shows that the doubled-gap test cannot by itself force constant lengths after rescaling.

**Step 8. Application.** Fix real C≥1, 0<α<1, n→∞ and distinct positive integer speeds V through Cn+o(n), |V|≤n+o(n). A free order divides no speed. A reduced a/q is hit if some v∈V has ‖av/q‖≤1/n. Define R as follows, independently of the length notation. Among (2−δ)n<q<2n avoiding all primes ≤P, take the fraction dividing some v∈V. Require its limsup in n, then liminf as δ↓0, then liminf as P→∞ to be zero.

The following are equivalent, counting every reduced numerator at each indicated order.
1. R and o(n²) total misses on the two open bands m−α<q/n<m for m=2,3.
2. R and o(n²) total misses through 3n, allowing omission of orders n and 2n.
3. Distance in symmetric difference o(n) to the nearest member of
```
     g[1,n],  1≤g≤C integral,       or       gW_n,  16|g,  g>0,  3g≤C,
     W_n = {1≤v≤n : v mod 6 in {0,1,5}} ∪ {1≤v≤3n : v≡3 mod 6}.
```
Thus the first failing height for grid stability with R is 48. Adding the band 3<q/n<3+ε for any fixed ε>0 leaves only grids. None of these implications removes R.

There is also a separate filtered equivalence. Restrict both bands in 1 to q coprime to L of Step 9, still requiring R. This is equivalent to 3 with **all positive integral g** allowed in the second family subject to 3g≤C.

**Step 9 [8]. Start with the filtered version of 1, which follows from 1.** Put K=⌈C⌉+5, N=2K+1, L=lcm(1,…,N) times the product of primes through N. For P_i≥N increasing to infinity choose δ_{ij}↓0 as j→∞ with inner upper fractions ≤e_i→0. These bounds persist on every extraction. For each fixed such filter and window the retained density among integers is w_i=∏_{p≤P_i}(1−1/p). Conditional mean loss 1−φ(q)/q is at most 1/P_i+o(1) by bounding by the sum of 1/p over prime divisors above P_i, counting in the fixed progressions with error O_{i,j}(log n/n).

By Markov and averaging misses, on a diagonal choose k<2n dividing no speed with k/n→2, φ(k)/k→1, o(n) misses and k a unit modulo L. Indeed for any prescribed small tolerances first fix i large and j with narrow window, then take n large. On a further extraction fix κ=k mod L. Normalize class r to mean κr modulo L.

Put W_l(x)=1_{x−lk∈±V} for integers x,l. On all bounded t=x/n intervals take joint weak limits by diagonal extraction in each class, mass L/n per point, obtaining densities w_{l,r}∈[0,1]. For |t|<4 only |l|≤K matter, also for x−lq with q/n near two by |l|≤(4+C+o(1))/(q/n). At k the only possible hits for inverse x are signed representatives of x, since k is free. Thus k−o(n) residue classes have representatives and their total count is at most 2n+o(n)=k+o(n). All but o(n) classes have exactly one. With bounded repetition this gives ∑_l w_{l,r}=1 a.e. on (−4,4) for every r.

**Step 10 [9]. Determinism.** Fix a common Lebesgue point t∈(−3,3). Put h=δ_{ij}/5, A=4K+3. Count pairs |x/n−t|<Ah, 0<s<4hn with q=k−s avoiding primes ≤P_i. There are ∼8Aw_i h²n² at fixed i,j. As n→∞ then j→∞ the average of
```
                          T(x,s)=∑_{|l|≤K} W_l(x+ls)
```
tends to one in the sense of vanishing limsup absolute error. For each s the translated x intervals remain within (A+4K)h of t. Weak convergence gives uniform interval errors o(n) by fixed-mesh approximation. Differentiation therefore gives the mean over r of w_{l,r}(t) for each l up to a vanishing error. Sum in l and use Step 9.

For each i take j sufficiently large throughout to lie in the band at two with |x/n|<4. The upper limiting fraction T=0 is ≤5e_i/4+1/P_i. Indeed q lies in the specified window eventually and is a unit modulo L. When q is free and gcd(x,q)=1, a hit at the inverse of x requires a signed representative x−lq counted by T. Inverse trials have bounded reuse, and the common-prime loss for (x,q) above P_i is at most ∑_{p>P_i}p^{-2} by CRT through a fixed cutoff B followed by the tail O(n²/B+n log n), sending B→∞ before j→∞. Thus the collision fraction T≥2 has the same upper bound by 1_{T≥2}≤T−1+1_{T=0}.

For l<m in the choice range use y,z of normalized class r with y/n∈(t−2h,t−h), z/n∈(t+h,t+2h). Set s=(z−y)/(m−l), x=y−ls. This injects into the rectangle after imposing z−y≠(m−l)k modulo N<p≤P_i, since s is integral and divisible by all primes ≤N by the factors of L, and k is a unit there. The retained pair count is asymptotic to
```
                    h²n² L^{-2} ∏_{N<p≤P_i}(1−1/p),
```
a fixed positive fraction independent of i,j. On the residue blocks for those extra primes, the conditional transition is uniform off one translate at each prime. Marginals are asymptotically uniform for fixed i,j. The operator on mean-zero functions has norm ≤1/N. Each prime acts there as minus a translation divided by p−1, and tensor products split into constants and their orthogonal complements in each factor.

For the proportions selecting W_l(y), W_m(z) on these blocks, the joint count is a product on each allowed block pair. Proportion variances are at most Bernoulli variances, so Cauchy–Schwarz gives
```
  liminf_{j→∞} liminf_{n→∞} (conditional fraction selecting both)
                   ≥ ab−√(a(1−a)b(1−b))/N,       a=w_{l,r}(t), b=w_{m,r}(t).
```
These are collisions. Sending i→∞ gives N²ab≤(1−a)(1−b). For a largest entry a≥1/N all others are ≤(1−a)/(1+(N²−1)a), whose denominator exceeds N−1. Therefore a=1.

**Step 11 [9,10]. Intervals.** For one fixed large i keep hn<s<2hn with s≡0 mod L and q=k−s retained, free and φ(q)/q≥1/2. Before the latter two requirements the count is asymptotic to hn w_i/(L∏_{p≤N}(1−1/p)). The limsup in n of the nonfree count divided by hn w_i is ≤5e_i and the same tail mean estimate applies on this progression. Choose i with 5e_i L∏_{p≤N}(1−1/p)+2/P_i<1. Thus a positive proportion remains at each fixed sufficiently large j. Extract weak limits of the retained shifts s/n with weight 1/n simultaneously for these j and choose σ_j in each support.

For σ=σ_j, ∑_l w_{l,r}(t+lσ)≥1 a.e. where all |l|≤K arguments lie in (−3,3), summing only over this range. Otherwise choose a simultaneous Lebesgue point of zeros. In |x/n−t|<η of class r and |s/n−σ|<η/(K+1) there are ≫ηn/L coprime x per retained s by inclusion-exclusion with error O(2^{ω(q)})=O(√q), since q is a unit modulo L. Each selected argument has count o_η(η)n+o_n(n) by differentiation on the 2η neighborhoods, since s≡0 modulo L preserves r. The bound holds per shift, with η small after fixing j and n large last. Thus Ω(n²) trials miss since the open shift window has positive limiting mass and bounded reuse.

Subtract equality at zero shift, integrate against nonnegative smooth compactly supported ψ, divide by σ and let σ→0. Changing variables gives −∫ψ′J_r≥0 for J_r=∑ l w_{l,r}. Thus the unique index J_r is nondecreasing up to null sets by mollification. The identity W_{l+1}(x+k)=W_l(x) translates limits by (r,t)↦(r+1,t+2), increasing J by one. The overlapping translates give a globally nondecreasing index and the zero set describes the support of ±V in each class. Hence in actual residue names the signed list agrees up to o(n) edits with one interval I_i⊆[−C,C] per class, empty or closed of positive length. This follows by counting inside and outside the binary limit intervals. We have I_{−i}=−I_i and ∑|I_i|≤2L.

**Step 12 [8,11]. Transfer to the two spacings.** For any unit b modulo L and positive m, I_{mb} cannot reach 2m from the left in positive length. Otherwise in every sufficiently short fixed filter window almost all q of class b have mq selected up to o(n) edits. Their relative proportion is 1/φ(L) at each fixed i, impossible for e_i smaller. Thus multiples are excluded in the model for unit classes just below two by finiteness of relevant m.

Every open bounded rectangle of positive width for (h/n,q/n), q/n positive and bounded away from zero, with h≡0, q≡b modulo L, contains Ω(n²) coprime pairs by the CRT and tail argument of Step 10 (the product ∏_{p∤L}(1−1/p²) is positive). Inverse numerators of h have bounded reuse. Each edited speed costs O(n) fractions on fixed bounded order bands away from zero. It has boundedly many divisor orders there and each nonzero residue k with |k|≤q/n costs at most gcd(v,q)≤|k| numerators when solvable.

For real y just below two the closed intervals jy+I_{−jb}, j∈ℤ, therefore cover the line in the coordinate h/n, with y representing q/n. A gap persists on an open rectangle by local finiteness, excluding every signed hit. At y=2 coverage persists by closure. Total length per period 2L is ≤2L, so interiors are disjoint. Tiles are in increasing j order. A reversed neighboring pair opens a gap at y=2−η for small η>0, while other tiles remain away from that endpoint.

For b=±1, consecutive active j<k are the same by reflection. Writing endpoints A_i,B_i gives B_j−A_k=B_k−A_j=2(k−j). Thus centers are constant and zero by reflection. Write R_i for the radius or zero when empty. Zero is active since another tile covering zero would reach 2|j| from the left. The tilings now give Step 1's first hypothesis for every unit, and R_{mb}<2m for m>0 by disjoint interiors with the origin cell.

For y just below three no multiple can hit either. With x=h/q, signed lifts are now h−jq or 2h−jq up to sign. Thus x or 2x must belong to the union of intervals j±R_{jb}/y over active j by the same rectangle argument. Taking y↑3 gives exactly Step 1's second hypothesis.

**Step 13 [1–12]. Models.** We obtain a grid or gW_n on this extraction, with the corresponding height bound by its positive-length classes. This gives the forward filtered conclusion by extraction. Now impose the full bands in 1. To remove the wrong dilations write g=ds with d a power of two and s odd. At a/q reduce ga/q to denominator Q=q/gcd(q,g). If Q is even, prime to three and n/3<Q<n, then W_n misses every reduced numerator. Only multiples of Q would work and its even labels are multiples of six through n. The first possible one would be 3Q>n.

For d=2 take q=dQ near 2n from below, for d=4,8 take q=dQ near 3n from below, always with Q even and coprime to 3s. For d=1 and 3|g take q=3Q near 2n from below with Q even prime to 3g. All have the stated reduction and an open subband in the required range. Each costs Ω(n²) misses by primitive progression counting as in Step 12, choosing numerator one modulo 6g and Q in a fixed permitted progression. Edits cannot repair them.

For d=1, 3∤g, use q divisible by six and prime to g near 3n from below. Choose h≡1 modulo six with n<h<q−n and gcd(q,h)=1. Test the inverse of gh modulo q. For W_n the lifts ±h modulo q lie in classes 1,5 and have magnitude >n, the lifts ±2h belong to absent classes 2,4, and multiples are even and too large. Again a fixed rectangle and progressions give Ω(n²) distinct misses. This proves 1⇒3 by further extraction from any subsequence.

**Step 14 [8,13]. Converse.** Grids hit strictly by pigeonholing 0,ga/q,…,nga/q. For 16|g and q≤3n, if Q is even then 16|gcd(g,q), so Q≤3n/16 and 3Q∈W_n. Odd Q divisible by three or ≤n belongs to W_n. Otherwise let h be the smaller signed inverse of the reduced numerator modulo Q. If h>n then Q>2n and Q−2h is positive odd below n and hits at cost 2/Q. If h≤n use h unless h≡2,4 modulo six. In that case for Q<2n one of Q±h is in class 3 below 3n, and for Q>2n one of Q−h,Q−2h is in class 3 through 3n. These hit strictly and Q=2n is impossible.

With q coprime to L, Q=q is odd and the same proof works for every g in the filtered list. All these models satisfy R, since for q near 2n coprime to 6g the base grid and W_n have no multiples. Take P≥max(3,⌈C⌉) and δ<1/2 before the limit in n. An edited label adds O_C(1) nonfree orders there. Step 12 bounds edited trial losses away from zero, and q≤ηn costs O(η²n²), giving 3⇒2 and the filtered converse. Clearly 2⇒1.

**Step 15 [8,13,14]. Sharpness.** W_n has n+O(1) labels by progressions, n−1 when n≡4 modulo six. If g∤k, at least half up to rounding of k[1,n] lies off gℤ. For k=mg divide by g and compare tails above n. W_n has n/3+O(1) there whereas m[1,n] has zero or at least n/2 up to rounding. Thus 16W_n gives sharpness at C=48.

For 0<ε<1 choose q≡1 modulo 6g, 3n<q<(3+ε)n and h≡1 modulo six, n<h<q/3, coprime to q. Test the inverse of gh. Among positive lifts through 3n, h,q−h and q−2h exceed n in classes 1,0,5 respectively, 2h and q−3h are in absent classes 2,4 and 3h exceeds 3n. Multiples are impossible. As before a fixed interior rectangle gives Ω(n²) misses robust under edits, proving the extra-band assertion.

**Step 16. Assurance.** Exact checks in verify.py test the real inequalities, periodic words, arithmetic restrictions, coprime orders, edits and example controls. The infinite argument is a research draft. No unrestricted Case 1 or finite Lonely Runner assertion is made.
