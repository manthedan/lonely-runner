# Removing an entire residue class from the high blockers

Sprint 3, written against commit fd415a45. A single low omission supplies disjoint rows along chains of common difference x. A second calculation on doubling chains limits how many omissions can have too few such rows. The first calculation retains the two end positions of each chain. Their possible coincidence after doubling matters.

**Step 1. Statement.** Let n→∞, H=⌊9n/4⌋. Use the full set of integer labels [1,H]. A test at t has row {v: ‖vt‖<1/n}. Use 0≤a<q, gcd(a,q)=1. P2 means t=a/q with n<q≤2n. S1 means t=(a+1/n)/q with q≤n.
For g=0 or 1 set
     
    G_g = {h∈(n,2n] : h≡4g (mod 8)}.
     
Let M_g(x) be the largest number of P2 or S1 rows which meet [1,n] only at x, avoid G_g, and whose nonempty high parts above n are pairwise disjoint. For any nonempty A⊆[1,n/2] containing no pair x,2x, simultaneously for both g and all sufficiently large n,
     
    max_{x∈A} M_g(x) ≥ (1000/999)|A|.                                  (1)
     
In particular take any S⊆[1,n] containing no pair x,2x. Write A=S∩[1,n/2], B=S∖A and let b_g count y∈B outside 2g mod 4. Residual packing as in sprint2_packing Step 1 then gives
     
    ν ≥ (1000/999)|A| − min(b_0,b_1).                                 (2)
     
Thus if all upper omissions are multiples of four, or all are 2 mod 4, even allowing |A|/999 exceptions, complete doubling forces a clearing test at size below n. There are also approximate and continuous consequences in Steps 12–14. No explicit threshold for n in (1) is claimed.

**Step 2. Row rules.** Put t=x/n, λ(x)=∏_{p odd prime,p|x}(1−1/p). All lists below omit x and are clipped at H. For any coprime center h in (n,2n], use
     
    h>n+x                         P2, q=h, ax≡1         h−x,h,h+x,2h−x,2h,2h+x
    h≤n+x, 2h+x≤3n, h+x<2n        S1, q=h−x, ax≡−1     h,h+x,2h,2h+x.
     
Congruences use the indicated q. The first row follows by residues 0,±x. In the second the conditions are v≡ix mod q and |v−in|<q for i=1,2,3. Inserting the residue gives x,h then h+x,2h then 2h+x, since h+2x≤3n−q. The neighboring lifts fail their band or exceed H. This is the calculation of sprint2_four with no parity restriction. Every trial index recovers x and h, by ordinary inversion or by x∈(n−q,n] in the shifted case.

For even x take odd 2n−x<h≤2n. Only h−x,h,h+x survive and they are disjoint across centers and odd. This gives exactly φ(x) rows, hence M_g(x)≥nλ(x)t/2. Also odd h>max(n+x,(H+x)/2) through 2n have the same three candidates. Taking the largest color ⌊h/x⌋ mod 3 avoids intersections since a collision would require difference x or 2x. This gives M_g(x)≥nλ(x)/12−O(√n) by inclusion-exclusion. All interval counts below, including a fixed class modulo eight for odd x, cost O(2^ω(x))=O(√n) rounding error per interval, by counting multiples of squarefree divisors. Here ω counts distinct primes.

**Step 3. Odd holes.** We prove M_g(x)≥nλ(x)c_g(t)−o(n) uniformly on fixed compact subintervals of 0<t≤1/2 for odd x. The coefficient is
     
    1/4+(3+g)t/16                      if 0<t≤1/8,
    1/4                                if 1/8<t<1/4,
    the formula in Steps 6–7           if 1/4≤t≤1/2.
     
At every t≤1/4 the bound 1/4 follows using all h≡2 mod 4 in Step 2. Inside (n,2n] no candidate is a multiple of four. The odd h±x are separated by residue and at most 2n+x. Odd 2h±x exceed 2n+x, with the two signs separated. The even images h,2h are disjoint. This also handles arbitrarily small t without a compactness restriction.

**Step 4. Progressions.** For n<u≤n+x, gcd(u,x)=1 write h=u+jx, j=0,…,m−1 with m=1+⌊(2n−u)/x⌋. Set z=(u−4g)x⁻¹ mod 8. The positions among 0,…,m−1 with z+j=0 mod 8 are forbidden. A chosen center uses its position and both neighbors within the progression. At j=0 use S1 when its conditions hold, and at j≥1 use P2. Choose centers at least three positions apart within a progression.
     
The only possible extra collision is between 2u for a chosen first center and u'+m'x for a chosen last center, possibly in the same progression. Indeed the latter image lies in (2n,2n+x]. The odd 2h±x exceed 2n+x and cross only at center difference x. Doubles 2h for j>0 exceed 2n+x, and all doubles are distinct. The ordinary images h,h±x belong to their own progression including its one right extension. To repair all collisions, delete the first center of each conflicting pair. Each deleted center is charged at most once. Only pairs with 2u≤min(H,2n+x) need attention.

**Step 5. At least eight positions (t≤1/8).** Here m≥8. A string of seven positions between forbidden ones supplies two centers (the five interior choices spaced by three). The initial run of l positions before the first forbidden one supplies ⌈(l−1)/3⌉ centers from its first l−1 positions, with zero if l=0. Use the first position only if necessary, i.e. l=2,5. At the final run reverse this procedure. For each m the total over all eight z is 2m+2. Indeed the initial and final run totals are 9 each, and the total number of interior runs is m−8. The first center occurs only for z=3,6 and the last only for z+m≡3,6 mod 8.
     
If 2u=u'+m'x, then z'+m'≡2z+4g mod 8. Hence only g=0, z=3 can cost a deletion. The affected interval has length at most x/2. The sum of m over all integer u in (n,n+x] is n. Split by m (at most two values), apply the residue counts, and subtract at most λ(x)x/16+O(√n) for g=0. This proves the first coefficient in Step 3.

**Step 6. Two to four positions (1/4≤t≤1/2).** Use the following table. A dash means no center. A pair 03 means both 0 and 3.
     
    z       0   1   2   3   4   5   6   7
    m=4     2  03  03  03  03   1   0   3
    m=3     2   1   1   1   1   1   0   -
    m=2     -   *   *   *   *   *   *   -
     
At * use 0 if 2u>H and 2u+x≤3n, otherwise 1. In particular no first center at m=2 creates a double within support. Coprimality excludes u+x=2n except possibly x=1. For m≥3, u≤min(n+x,2n−2x) gives 2u+x≤3n. Thus all chosen centers are legal. The table avoids forbidden positions.
     
In normalized units the lengths occupied by m=4,3,2 respectively are
     
    A=(1−3t)₊,     B=min(t,1−2t)−A,     D=t−A−B.
     
Here A,B are local length variables only. Before deleting conflicts this gives coefficient (12A+7B+6D)/8.

**Step 7. Collision cost.** Write s=u/n−1. For t≤1/3, the partner length m' is 3 or 4. At m'=3 the necessary z'=0 is impossible by parity. For m'=4 one needs s>2t−1/2 and s≤1/8. Substituting z'=2z+4g−4 mod 8 in the table, there are 2+g possible starting residues at m=4 and g at m=3. Hence for t≤1/3 the subtraction from the previous coefficient is at most
     
    [(2+g)·(min(1/8,1−3t)−(2t−1/2))₊ + g·(1/8−max(1−3t,2t−1/2))₊]/8.
     
For t>1/3 only m=3 with z=6 can start a conflict, and only m'=2 can end one. Thus s≤min(1/8,1−2t), with u'/n=2+2s−2t≤1+t. The partner chooses 1 only if 2u'+x>3n or 2u'≤H, i.e. s>(3t−1)/4 or s≤t−7/16. Since s≤(3t−1)/2, subtract at most
     
    min(1/8,1−2t,(3t−1)/4+(t−7/16)₊)/8.
     
Define c_g by subtracting these upper bounds. Endpoint errors are absorbed by the interval estimates. The coefficients are ≥1/4 and piecewise affine, with breakpoints 1/4, 7/24, 3/10, 5/16, 1/3, 7/16, 9/20, 1/2 on this range.

**Step 8. A density bound.** Let A be double-free as in Step 1, z≥0 fixed. Suppose the following bounds hold off o(n) elements, uniformly for each fixed η>0 on η≤t≤1/2.

    λ(x)t/2 ≤ z+o(1) for x even,     λ(x)c_g(t) ≤ z+o(1) for x odd.

We show limsup |A|/n ≤ (499/500)z. We may take z≤1 as |A|≤n/2. Split by the pattern of divisibility by odd primes p≤P. For a pattern let w be its probability for independent Bernoulli variables with means 1/p, and L the corresponding truncated product for λ. Odd roots y of that pattern have density w/2 with O_P(1) error on every integer interval by the Chinese remainder theorem. The number of x≤n with ∑_{p>P,p|x}1/p>θ is at most n/(Pθ), by summing first over multiples. Else λ(x)≥(1−θ)L. Discard exceptions and x<ηn and set s=(z+η)/((1−θ)L), with 0<θ<1.

For s<1/4 only even labels x≤2sn are possible. On each chain 2y,4y,… with y odd, using every other level from 2y maximizes the number. Summing the counts 2·4^j y≤2sn gives ≤wn·2s/3+O_P(log n). For s≥1/4 all evens through n/2 may be used, with bound wn/6+O_P(log n). An odd root increases capacity by one only when the number of even levels is even, including zero. Such roots satisfy y/n in

    I = ⋃_{j≥0} (1/(4·4^j), 1/(2·4^j)].

They must also satisfy c_g(y/n)≤s. Thus the total is at most wn μ_g(s)+O_P(log n), where μ_g(s)=(2/3)min(s,1/4) plus half the length of the sublevel set c_g(t)≤s on I. Enlarge the union for j≥7 to (0,1/(2·4^7)] in this definition. Endpoint choices contribute only bounded errors on each interval.

**Step 9. Computing the bound.** Write X_P for the random reciprocal 1/L and X for its increasing limit. Its mean is ∏_{p odd}(1+1/(p(p−1)))<13/10 by direct product through 401 and a tail factor ≤401/400 (sum of increments ≤1/401, geometric majorant). In particular X is finite almost surely. Each linear segment of c_g on a component of I, of slope m≠0 and value range [l,h], contributes the ramp min((s−l)₊,h−l)/(2|m|). The sum including the initial term has slope ≤5 by checking the ramp endpoints. Let n→∞, P→∞ and then η,θ↓0 in Step 8. Continuity and bounded convergence give

    limsup |A|/n ≤ E μ_g(zX) ≤ E μ_g(zX_4096) + 65z/40960.

Indeed E(X−X_P) ≤ (13/10)/P by 1−∏(1+δ)⁻¹ ≤ ∑δ with δ=1/(p(p−1)).

**Step 10. Exact finite majorant.** Start 10^35 units of mass at bucket k=M=8192 for L=k/M. For each odd prime p≤4096, process k from 1 to M, moving ⌈mass(k)/p⌉ units to ⌊k(p−1)/p⌋. This rounds L down in stochastic order. Couple the same uniform draw to both processes at each prime. Whenever the ideal process divides by p/(p−1) the rounded process also does so, and may divide more often. The destination has already been processed. Minimum occupied k is 833.

Write d_k for the resulting masses. To bound the mean of a ramp evaluated at zM/k with threshold interval [l,h], take full weight for k≤zM/h, zero for k>zM/l (no cutoff if l=0), and use z⌈Md_k/k⌉−ld_k in between, before multiplying by the slope. Divide by total mass. Below z=1/64 all arguments are ≤1/4, so the ratio to z is constant. Above it take j=10^9/64, y=⌊1001j/1000⌋, evaluate the upper bound at y/10^9 and divide by j/10^9, then set j=y and repeat through z=1. Monotonicity covers the full interval. For both g the exact 4161 intervals give ratio <9961/10000. Adding the Step 9 remainder gives <499/500. At z=0 the bound follows by continuity.

**Step 11. From density to packing.** Suppose (1) fails along a sequence. Pass to limits for |A|/n and z=max M_g(x)/n, fixing g. If the former limit is positive, Steps 2–10 give a contradiction since (499/500)(1000/999)<1. Otherwise put a=|A|=o(n). The constructions give M_g(x)≥nλ(x)/12−O(√n) uniformly: Step 2 for even x, Step 3 for odd x≤n/4, and for odd x>n/4 the P2 rows at centers h≡2 mod 4, n+x<h≤2n, gcd(h,x)=1. There only h−x,h,h+x survive since 2h−x>2n+x>H, the odd images collide only at center difference 2x≢0 mod 4, and the count is ≥(n−x)λ(x)/4−O(√n)≥nλ(x)/8−O(√n). Ordering prime divisors gives λ(x)≥1/(1+log₂n). Thus a≫n/log n and λ(x)≪a/n for every x∈A. But ∑_{x≤n}λ(x)⁻²=O(n), by expanding into squarefree divisors with Euler factors 1+((p/(p−1))²−1)/p. This contradicts a(n/a)²≫n with the ratio tending to infinity. For (2), discard every row meeting 2B. The g-class is avoided already and each remaining forbidden label costs at most one row by disjointness. Every retained row needs an extra speed, while [1,n]∖S together with 2B has n−|A| elements.

**Step 12. Approximate version.** Let V⊆[1,H] miss o(n²) indexed P2 and S1 tests. Take S=[1,n]∖V, A,B as before without assuming complete doubling. Write Z_g=(V∩(n,H])∖G_g. Put D=#{x≤n/4:x,2x∈S}. Then for g=0,1,
     
    |A|−D ≤ (499/500)|Z_g| + o(n).                                    (3)
     
Remove the lower endpoint of every such pair to get a double-free A'. Each tested index determines x within its family by Step 2. All but o(n) choices of x have o(n) missed rows, uniformly by truncation. At each such x∈A' the constructed rows therefore require at least their number minus o(n) distinct elements of Z_g. Pass to a subsequence with |Z_g|/n converging and apply Steps 8–10. If in addition the shifted tests S3 at (a+1/(3n))/q through q≤n have o(n²) misses, D=o(n). Indeed at q≤n/4 the only blockers are q,2q by −1<va−bq<1, so each bad q costs φ(q) indices. For q>ηn Cauchy gives their number squared at most o(n²)∑1/φ(q)=o_η(n²), using ∑_{q≤n}q/φ(q)=O(n) from the same product as Step 9 with factor 2 included. Then let η↓0.

**Step 13. Application.** Assume also |V|≤n+o(n), D=o(n). Let b'_g count all upper omissions except those y≡2g mod 4 with 2y selected. If b'_g=o(n) for either g then |V Δ [1,n]|=o(n). Indeed |Z_g|≤|A|+b'_g+o(n) by counting the obligatory doubles. Hence |A|,|Z_g|=o(n). Almost all upper omissions are even. For even y∈B with y≤(1−η)n take odd coprime centers n+y<h≤2n in P2 at inverse y. Only y,h−y,h,h+y are possible since 2h−y>H. The high parts are odd and disjoint for fixed y. The count is ≥ηnλ(y)/2−O(√n). Each index recovers y, and the inverse second moment from Step 11 gives o(n) such y, since all but o(n) have o(n) missed rows. Let η↓0. This proves the assertion by the size bound.

**Step 14. Scope.** For exact covers of all tests with |V|≤n−1, the first-grid gap in sprint2_high Steps 6–7 forces b'_0,b'_1≥cn for some absolute c>0 and all sufficiently large n, by contradiction along subsequences. Under complete doubling, if the number of upper odd omissions is o(n), both even classes must therefore occur linearly often among upper omissions. For sequences with vanishing measure of times with all distances >1/n, sprint2_mixed Step 5 gives o(n²) misses in each test family including equality contacts. Thus (3) and Step 13 also apply there. This last implication only gives proximity to the first grid when an exceptional count is sublinear.
