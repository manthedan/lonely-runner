# Wave 75E — Divisor charges across grid budgets and score-free twelfth multiples

Step 1 [notation]. Write [x]={1,…,⌊x⌋}. For n−1 distinct positive integers V let L=max_t min_{v∈V} ||vt|| with distance to integers.
Strict failure means L<1/n. Write p_n(U) for the circle probability of clearing every u∈U strictly above 1/n.
Grids are positive real dilates of [2n]. At integer anchor g write v/g=a/b reduced and P_D(g)={v∈V:b≤D, a≤Dn}.

## THM_W75E_ORDER_CHARGES

Step 2 [1]. Fix integers D≥2,J≥1 and κ,λ>0. Merge grids meeting V by reduced step numerator, enlarging to integer grids.
Suppose ≤J designated merged grids cover ≥(1/2+κ)n speeds. Set C=D lcm([D]). There exist B>D and c>0 such that
under strict failure ≥cn speeds lie outside the original family for large n if at each designated g both tests hold.
Among originally covered speeds ≤cn lie in P_B(g) minus P_D(g), and ≥λn orders of Step 4 divide no reduced numerator
in the covered P_D(g). This allows linear compact mass on arbitrary far steps, and untested labels outside P_B.
For example the entire band (5n/2,3n] at g=1 avoids these orders since each lies below that band and twice it lies above.

Step 3 [1]. A quantitative version uses any integer h≥1, any fixed C≥2 and ≥n−1−εn speeds in h[Cn].
There exist ε,c>0 depending only on C such that under strict failure, for all large n and every integer 1≤M≤cn/log n,
the following holds. Reduce grid steps relative to h as A/D' (discard grids missing V). Allow all A supported on primes
≤min(2n,(2M)^8), plus M other distinct A with arbitrary denominators. At least cn/log(2M) speeds lie outside these grids
and they require ≥cn/log n additional distinct step numerators relative to h. The small tail of speeds can have arbitrary heights.
In particular this applies with h=g/gcd(g,lcm([D])) if P_D(g) misses ≤εn speeds, taking C as in Step 2.

Step 4 [2–3, THM_W68E_THICK_ESCAPE]. Take d∈(0,1/100) from thick escape at C. Use orders
2n<q<(2+d²/2)n with 1−φ(q)/q<d² and all prime factors >C. For U⊆[Cn], hU⊆V, p_n(U)≤d under strict failure,
each such q dividing no u∈U has ≥dn units ℓ with a sign σ for which ℓ/q+σx/(nq) clears U throughout d≤x≤2d.
Intervals from distinct reduced fractions are disjoint by spacing ≥1/(9n²). Thus p_n(U)→0 implies only o(n) such free orders.

Step 5 [4]. Uniformly for Z₀≤Z≤n^(1/16), ≫_C n/log Z orders remain with prime factors >Z, for large fixed Z₀.
Use products m of primes in (Z,n^(1/8)] with probability proportional to 1/m, including 1 and allowing repetitions.
The normalizing sum is ≍log n/log Z by Mertens. Exponents are independent geometric with mean 1/(p−1).
Thus E log m≤(1/8+o(1))log n by partial summation of prime counting and expected totient loss is ≤Σ_{p>Z}1/p².
By Markov at least half the weight has m≤√n and loss <d²/2 for Z₀ large. Multiply each by a prime in
(2n/m,(2+d²/2)n/m), with ≫_C n/(m log n) choices uniformly by the prime number theorem. That prime is recoverable
as the unique factor >√n and adds loss <d²/2. This proves the bound. The strip itself has ≫_C n/log n primes.

Step 6 [2,4, THM_ADELIC_ATLAS, THM_W32A_FIRST, THM_POLYNOMIAL_HEIGHT_MAJORITY]. Otherwise diagonalize B→∞, c→0, n→∞
with o(n) outsiders. In the cardinality atlas the remainder meets each linear grid in o(n) uniformly, hence raw chart mass
exceeds half. The first moment theorem gives a tight almost covering chart list, eventually larger than .51n by polynomial
majority. After extraction it overlaps one designated g in positive proportion. Each fixed chart aperture lies on a linear
grid at bounded height to its chart step, and such apertures lose arbitrarily little proportion. Two linear grids intersect
in O(n/H) at reduced step height H (maximum of numerator and denominator) by cancellation. So g has bounded height to
the chart step and each fixed aperture eventually lies in P_B(g). By the annulus test the covered P_D(g) omits o(n)
chart speeds. Divide by h from Step 3 to obtain U. Its indices are a times (g/h)/b, an integer factor ≤lcm([D]).
By the union bound and invariance under dilation p_n(U)→0. Orders of Step 4 are coprime to these factors, contradicting Step 2's second test.

Step 7 [3–4]. Let hU=V∩h[Cn], E its complement in V. Then p_n(U)≤2ε by strict failure. Reduce v/h=a/b.
Give a speed charge at q only for q|a and a<n². Charge 1 on hU and min(1/b,n/a) on E. For ε small enough
the sum is ≥δ(C)>0 at every Step 4 order. Indeed if no u is divisible by q, use all escaping units with their signs
at t=(i+ℓ/q+σx/(nq))/h, i uniform integer in [0,h), x uniform in [d,2d]. Every sample needs an E hit.
Step 8 [7]. A hit needs b|ai+j and |aℓ−qj+σax/n|≤qb/n. Each nonzero aℓ−qj is a multiple of f=gcd(a,q)
of size O(b+a/n), with ≤f pairs ℓ,j. Each pair has probability ≤min(1/b,O_d(n/a)) by lifting and interval length.
Thus all nonzero terms cost O_d(1) per speed summed over units. Zero needs q|a by coprimality, and costs O_d(1)
if a≥n², otherwise O_d(n) times the charge. Taking ε small absorbs all O_d(1) terms against dn, proving Step 7.

Step 9 [7–8]. Each charge is ≤Cn/a, hence each speed pays ≤C in total by counting the integers a/q≤a/(2n).
On a prime order positive charge from a grid requires p|A<n² since a=Ar with r=m/gcd(m,D')≤2n for grid index m.
So each A pays on at most one prime, and smooth A of Step 3 on none. By Step 5 for c sufficiently small, ≫_C n/log n
primes need outsider payments, proving the additional numerator bound and the speed bound whenever log M≫log n.

Step 10 [5,7–9]. Put Z=Z₀(2M)^8. If Z>n^(1/16) use Step 9. Otherwise restrict to the orders of Step 5.
Assign covered speeds once. At an incidence q|Ar put j=gcd(q,A). Since q/j divides r≤2n we have j>Z.
For fixed A and j|A above √A there are ≤3n/j orders, so after capping this numerator's payment per order at δ≤1
these j cost ≤3nτ(A)/√A in total, τ counting divisors. For j≤√A, each speed pays on ≤rj/(2n) orders for this j
by counting r/(q/j). At cost ≤Cn/(Ar) each, these j together cost ≤Cnτ(A)/√A over all speeds assigned to A.
Thus the M exceptional numerators cost O_C(nM Z^(−1/4)) by τ(A)≪A^(1/4), and smooth ones cost zero.
Enlarge Z₀ so this is below half the required ≫_C n/log Z uniformly in M. Capping preserves the required lower bound.
Step 9 now gives ≫_C n/log(2M) outsider speeds. Decrease c to meet all conclusions simultaneously.

## THM_W75E_APERTURE_CEILING

Step 11 [1]. Uniformly for fixed D≥2 and 1≤M≤n, any P_D(g) leaves O_D(n/log(2M)) speeds uncovered by some M grids.
Indeed use steps gp/b for b|g, b≤D and primes D<p≤Y=min(M/D,n^(1/8)). These cover any corresponding numerator
divisible by p since a/p≤2n. Bounded M is trivial. Count the remaining numerators up to Dn as follows.
Step 12 [11]. Sum μ(s)c_s(a)/φ(s) over squarefree s≤Y supported on primes >D, including 1. Here μ is Möbius and
c_s sums the additive characters of exact order s. For sifted a this equals H=Σ1/φ(s) by CRT. H≫_D log Y since
every integer ≤Y factors as a [D]-smooth integer times a square times such an s, and the first two reciprocal sums converge.
The complete-period mean square is H by character orthogonality. On [Dn] its error is O(Y⁴/n) since each pair has
period ≤Y² and modulus ≤1 after normalization. This proves Step 11 by the second moment and summing over b.

Step 13 [5,9–12]. The order of magnitude is sharp for 1≤M≤cn/log n even on I=(2n,9n/4)∩ℤ alone at g=1,D=3.
Indeed I contains all Step 4 orders. Give each q there its own unit charge at q alone, so Steps 9–10 apply without
strict failure. Every q∈I itself hits strictly throughout t=ℓ/q+x/n², |x|≤1/3. Filling by initial indices to n−1
leaves a majority on step 1 and clearance at 1/n by residues. At n=32 the oracle gives L=1/25 at 1/25.
Step 14 [13]. For fixed M the minimum uncovered count on I alone is asymptotic to |I| times ∏_{i≤M}(1−1/p_i)
for the first M primes. Every useful grid has numerator ≥2 and is dominated on I by a prime divisor's grid.
Inclusion-exclusion costs O(2^M) uniformly and the first primes minimize the product. The exact-cover budget lies between
the prime count in I and that count plus π(√(3n)), by least prime factors. Even retaining only numbers in I divisible
by a prime in (R,√n] preserves all but o(n) indices for R→∞ sufficiently slowly, by fixed-prime sieving and Mertens
(first fix R and take the upper prime cutoff arbitrarily large, then diagonalize). These retained indices use o(n/log n)
far grids with minimum step tending to infinity, yet keep the same fixed-M defect asymptotics. Fill as in Step 13.
The same fixed-M and far-grid arguments apply in (5n/2,11n/4) instead. This band even passes Step 2 at D=3
with the initial fill on step 1, no annulus load and λ small by Step 5. At n=32 the filled full band has oracle
L=1/25 at 1/25. This separates Step 2 from requiring sparse compact mass outside a fixed number of grids.

## THM_W75E_TWELVE

Step 15 [1]. Suppose max V≤20(n−1). Let r count holes q<n with 12q absent, so r counts insertions outside 12[n−1].
Let o count speeds off 12ℤ. For all large n, L≥1/n in any of the ranges (r/n,o/r)≤(1/14,6/17),(1/16,1/2),(1/25,1)
coordinatewise. No score or count tests apply. If r=0 use 1/(12n). Call q free if no multiple of 12q occurs.
Above 5n/9 a nonfree hole requires insertion 12·2q by height, hence q≤5n/6. Write e for their count.

Step 16 [15]. At a hole put y=q/n, M=12q. Test units a mod M at (a+x/n)/M. A strict hit needs m≡−av mod M
and |m−vx/n|<12y. For 1/2≤x≤max(1/2,1−y) zero is impossible since any multiple is at least 2M.
For v=12j only m=12 is possible, requiring jx>n−q and gcd(j,q)=1, costing fraction ≤1/φ(q) by projection.
If y≤1/2 retained indices cannot hit. Otherwise at x=1/2 keep only units with −1/a mod q represented by i in
[n−q,2(n−q)). These classes are distinct and i is the largest representative below n, again excluding retained indices.
The fraction kept is (1−y)/y+o(1) uniformly by inclusion-exclusion with error ≤2^ω(q)/φ(q)=o(1) by divisor bounds.
At even q all e paired insertions are ineligible. At x=1/2 and y≤1/6 even the largest insertion index cannot hit.

Step 17 [16]. An off-grid speed pays ≤f units per eligible m, where f=gcd(v,M) divides m and 12∤m.
At x=1/2 the unit costs through y=1/6,1/4,1/2,5/9,5/6 are respectively 11,11,15,16,19.
For one sign bound by the largest absolute candidate <10+12y excluding multiples of 12. For both signs use the span
<24y since zero is omitted. At free holes above 5n/9 take x=0 instead. Only off-grid speeds hit at cost ≤24y units each.
Step 18 [16]. For y≤1/10 average x uniformly on [1/2,1−y]. Insertion indices cost ≤5y/φ(q) each by interval length ≤2y.
For off-grid speeds the average unit cost is ≤24y(1−y)/(1/2−y)≤54y. Indeed extend integration to [0,1−y] for
nonzero multiples of f. Fold signs to integrate on [−(1−y),1−y] for positive multiples. The integrated indicator
of |m−vx/n|<12y is decreasing for m≥0 by interval overlap. Its right sums with mesh f are bounded by its half-line
integral 24y(1−y) by symmetry and Fubini.

Step 19 [15–18, THM_W67E_LINEAR_EDITS]. Along strict failures extract r/n→ρ≥2^(−60), o/r→u, e/r→z with u+z≤1.
In counting q, y has limiting uniform law independent of prime marks (p|q) of probability 1/p by periodicity.
Write g,X,Y for products of p/(p−1) over marked primes in [2,3],[5,23],[29,∞) respectively. Then q/φ(q)=gXY
and M/φ(M)=3XY in law. Truncating inverse products above P costs ≤Σ_{p>P}1/p² in mean, justifying convergence
since the limiting inverse is positive almost surely by summable expected losses. Use closed limiting inequalities.
Step 20 [19, verify.py]. E Y^j=∏_{p≥29}(1+((p/(p−1))^j−1)/p) by monotone convergence. For j=1,40 bound factors
above 10000 by ((p−1)²/(p(p−2)))^b with b=1,80 respectively by the mean value theorem, telescope over integers
and enumerate smaller primes. Thus E Y<1.009, E Y^40<2. Bound Pr(wY≥1) by P(w)=min(51w/50,2w^40)
using Markov through w=50/51 and the trivial bound thereafter. For intervals starting at l bound expected length up
to wY by F(w,l)=(w−l)₊+.009w since Y≥1.

Step 21 [16–20]. Set A=ρ(1−u−z·1_{2|q})gX, B=ρuX. For y≤1/10 failure requires 1≤(5A+27B/2)Y.
For successive bands from 1/10 to the five endpoints of Step 17 failure needs y≤wY through 1/2, then 1−y≤wY.
Here w=A+price·B/4 omitting A on the first band. This follows by dividing the unit bounds by φ(M)=4q/(XY)
and using the retained fraction of Step 16. In the last band count only nonfree holes. Free ones anywhere above 5/9
need 1≤6BY. Thus ρ is at most the sum of the following averages over g,X, capping the last band alone by ρz
after averaging. Use P(5A+27B/2)/10, 4P(6B)/9 and the five F(w,l) with l=1/10,1/6,1/4,4/9,1/6 respectively.
Step 22 [21, verify.py]. After division by ρ every term is nondecreasing in ρ. Use its allowed maximum. Bisect the
rectangle of u,z starting with their respective allowed maximum and 1 as upper bounds and both lower bounds zero.
Discard lower corners with sum >1, trim each upper endpoint by one minus the other lower endpoint. Use lower endpoints
in A, upper in B and the cap. Split the longer side at midpoint (u on ties) until the sum is strictly below ρ.
The three sweeps close in 17,12,4 terminal boxes, a contradiction.

Step 23 [15, verify.py]. For (n,r,o)=(238,17,6),(128,8,4),(200,8,8) delete the first r−o indices above 2n/3 and
first o above 3n/10. Double the former as replacement indices and fill with the first o positive odd speeds.
Every hole has index 2q present and φ(12q)>22o, so none counts under Wave 74E (each off-grid unit price is ≤22
by counting signed multiples of the gcd below 12). The oracle checks clearance at 13/(12n).
Step 24 [open]. Arbitrary compact loads under only a designated majority and the larger edit regimes remain open.
