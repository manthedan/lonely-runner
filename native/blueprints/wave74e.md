# Wave 74E — Composite orders, prime obstructions and averaged unit costs

Step 1 [notation]. Write [x]={1,…,⌊x⌋}, V a set of k=n−1 positive integers and L=max_t min_{v∈V} ||vt|| with distance to integers.
Strict failure means L<1/n. Write p_n(U) for the probability on the circle of clearing every u∈U strictly above 1/n.

## THM_W74E_COMPACT_DEFECT

Step 2 [1]. A grid is any positive real dilate of [2n]. Merge grids meeting V by reduced step numerator u, enlarging to u[2n].
Fix integers J≥1, M≥0 and κ>0. Suppose ≤J designated merged grids cover ≥(1/2+κ)n speeds.
At anchor g write v/g=a/b reduced and P_B(g)={v∈V:b≤B, a≤Bn}. Under strict failure there exist B≥1,c>0 depending only
on J,M,κ such that for large n some designated g has ≥cn speeds in P_B(g) outside **any** M grids.
Thus if at each anchor all but ≤cn/2 of the originally covered speeds in this aperture lie on M grids, ≥cn/2 speeds
are outsiders. This includes any assignment with ≤M near grids and ≤cn/2 compact far labels per anchor.
No restriction is needed on the other labels. In particular this excludes even o(n) outsiders.
Step 3 [1, THM_W68E_THICK_ESCAPE]. A block g' U⊆V carried by boundedly many grids g' h[2n], h bounded positive integers,
cannot have p_n(U)→0 under strict failure. Indeed take C twice the bound on h and d from thick escape.
In (2n,(2+d²/2)n) there are Ω(n) orders q avoiding all primes ≤P for fixed large P>C and satisfying 1−φ(q)/q<d².
Among integers in this interval congruent to 1 modulo P!, the mean loss is ≤Σ_{p>P}1/p²+o(1) by counting multiples
with O_P(1/n) probability error per prime and weighting by 1/p. Choose P>2/d². These orders divide no hm with m≤2n.
Each supplies ≥dn units ℓ with a choice of sign clearing U on ℓ/q±[d,2d]/(nq). Reduced fractions have spacing ≥1/(9n²).
The intervals are disjoint and total length is bounded below, a contradiction.
Step 4 [2–3, THM_ADELIC_ATLAS, THM_W32A_FIRST, THM_POLYNOMIAL_HEIGHT_MAJORITY]. Otherwise take B→∞, c→0, n→∞
with M exceptional grids at each anchor leaving o(n) speeds of its aperture. The cardinality atlas remainder meets each linear
grid in o(n) uniformly, so raw chart mass exceeds half. The first moment theorem gives a tight almost covering chart list,
of size >.51n eventually by polynomial majority. After extraction some designated g overlaps this list in positive proportion.
Each fixed chart aperture lies in a linear grid with step of bounded height to the chart step, and apertures lose arbitrarily
little proportion. Two linear grids intersect in O(n/H) at relative height H=max(u,w)/gcd(u,w) by cancellation.
Thus g has bounded height to the chart, so each fixed aperture lies inside P_B(g) eventually.
Step 5 [4, THM_W73E_DISPERSED_GRIDS for comparison]. Enlarge the M grids to integer steps as in Step 2 and extract each ratio to g as fixed or escaping in height.
Escaping grids meet each fixed aperture in o(n). The fixed ones therefore contain all but o(n) chart speeds by tightness.
Use their step gcd as g' and divide the covered speeds by g' to get U. The step quotients are bounded by fixed ratios.
The union bound gives p_n(U)→0, contradicting Step 3. This proves Step 2.
The old vanishing-cost partitions imply compact sparsity. For fixed B, P_B lies on a linear grid by clearing denominators.
Use Wave 73E Step 8's intersections and diagonal bounds there, since each compact label has 1/b,min(1/b,n/a)≥1/B.
Step 6 [2]. Here is a sufficient test entirely on steps. For all sufficiently large R, at each anchor set aside M arbitrary grids.
Write A/D=u/g reduced for each other step. Allow A/D≤1/R or A>Bn without limit. Also allow A in ≤ε log log R
dyadic bins [X,2X) with R≤X≤n/R, and additionally any distinct numerators of total reciprocal sum ≤ε.
For ε small depending only on B,c this implies ≥cn/2 outsiders. Indeed tiny ratios give a≤2Bn/R inside P_B,
and A|a. Large A are impossible there and the reciprocal allowance costs ≤B²εn distinct speeds.
Step 7 [6]. Put Z=R^(1/4), H=Σ_{p≤Z prime}1/p. On [Y] with Y≥R, the number of distinct such prime factors
has mean H+O(Z/R) and variance O(H) by expanding pairs with O(1/R) error. Thus outside O(Y/H) exceptions it lies
between .9H and 1.1H. In a bin a=A t≤Bn count in [2X]×[Bn/X]. Pairs with an exceptional factor cost O_B(n/H).
Pairs sharing ≥H/2 small primes cost O_B(n/H) by summing 1/p². Every other product has ≥1.3H factors, costing
O_B(n/H) distinct a by the same variance bound. Sum over bins and b≤B, using H∼log log R. This proves Step 6.

## THM_W74E_PRIME_BARRIER
Step 8 [1, THM_W72E_LIFT_UNIONS]. For all primes 2n<p<3n, all units ℓ and |x|≤1/3 sample t=(i+ℓ/p+x/n²)/g
over all lifts 0≤i<g integral. To block all samples (some ||vt||≤1/n each time) by o(n) speeds needs at least
one distinct [2n] grid per prime in any cover, for large n. Indeed sum union probabilities over ℓ with uniform x,i.
Without a label p|a, a<n² at this prime the sum is O(Δ)=o(n) by lift unions (Δ≤size by summing 1/b), instead of p−1.
On a grid of reduced ratio A/D relative to g such a label has a=A m/gcd(m,D), m≤2n, so p|A<n², unique per grid.
Step 9 [8]. Equality holds with just gp per prime. Each such speed hits strictly throughout its own row because p·abs(x)<n.
Thus even reweighting samples or taking higher moments cannot produce a clearance on this support.
At g=1 also take all jp, 1≤j≤⌊(log n)/8⌋, on steps p. Complete either construction by initial indices on step 1.
Products are distinct and 1/n clears V by residues. The larger block has limiting fraction 1/8 by prime counting,
but only O_B(n/log n) speeds in each P_B. This separates Step 2's test from Wave 73E on the displayed assignment.
Step 10 [9]. Indeed b=1 forces both energy pieces to have o(n) labels under vanishing thresholds by the diagonal,
and Δ equals size. Shell I uses O(n^(1−γ)) steps with O(log n) labels each, and in II each load is ≫1/log n
so only deletions fit. There are boundedly many shells. At n=16 with single labels the oracle gives L=1/12 at 1/12.
This is an obstruction to the row method alone. Without compact control even a linear number of singleton grids at
height just above 2n is allowed. The unrestricted implication under strict failure remains open.

## THM_W74E_UNIT_COST

Step 11 [1]. Through Step 24 assume max V≤20k, G∈{2,4,6,12}. The r holes q≤k with Gq absent count insertions outside G[k].
Let o count off-G speeds (G∤v). A free Q≤k has no multiple of GQ in V. Maxima over empty lists are zero.
Put M=1,9,300,5336100 respectively. For d=gcd(q,M), c=gcd(v,GM), f=gcd(c,Gd) put
C(d,c)=2 #{1≤j<G:gcd(j,Gd)=f} φ(Gd)/φ(Gd/f). Set R(q)=Σ_{off-G v} C(d,c)/φ(Gq).
Count a hole when R(q)≥1 or R(q)≥R(Q) for some free Q. Every hole with a free multiple counts.
For large n, L≥1/n if ≥max(r/20,17o/6) holes count. Thus o≤6r/17 works with all counted,
or o≤r/3 with just 17r/18 counted. No scores are needed when that many holes have free multiples.
Step 12 [11]. At a free Q test units modulo GQ at a/(GQ). A strict hit requires an off-G speed and a signed residue j
with 0<|j|<G. For each j this costs φ(GQ)/φ(GQ/f') units if gcd(j,GQ)=f'=gcd(v,GQ), zero otherwise by unit projection.
Replacing v by c can only add candidates since GM contains for every prime p<G a power ≥G. For c the formula reduces
exactly to C by truncation since any matching f<G has smaller valuations than those powers. Thus failure forces R(Q)≥1.
For each c and signed j the hit probability for this congruence decreases under taking multiples of the order by projection.
Hence all free-multiple holes count and every counted hole has R(q)≥1 under failure.

Step 13 [11–12, THM_W67E_LINEAR_EDITS]. Along strict failures extract r/n→ρ≥2^(−60), o/n→β and limits of counts
of each off-G type c divided by n. Uniform q≤k has limiting q/n uniform and independent of fixed divisibility marks by periodicity.
The latter come from independent prime valuations with Pr(ν_p≥j)=p^(−j). Write X_m for the product p/(p−1) over marked
primes p≥m (positive valuation). Truncating 1/X_m at P has mean error ≤Σ_{p>P}1/p² by summing expected omitted deficits. Their finite total expectation gives a positive limiting inverse product almost surely, so continuity of reciprocation gives the law of X_m.
Use closed limiting inequalities throughout, with length endpoints null. By monotone convergence
E X_m^j=∏_{p≥m}(1+((p/(p−1))^j−1)/p). Above 10000 bound factors by ((p−1)²/(p(p−2)))^b with b=1 for j=1
or 2j otherwise by the mean value theorem, then telescope over all integers. The replay gives E X_11<207/200,
E X_11^20<17/5, E X_11^35<26, E X_29<1.009 and E X_29^40<2.
Step 14 [12–13, verify.py]. In law q/φ(Gq)=d X_max(3,G)/φ(Gd) since d captures all primes below G except possibly those dividing G.
Thus the limiting upper density of counted holes is ≤β E X_max(3,G) times the maximum over c|GM, G∤c of
Σ_{d|M} φ(M/d)d C(d,c)/(M φ(Gd)), by bounding the allowed length by its endpoint and averaging before maximizing.
The maxima are 2,5/2,53/20,84323/30800 respectively. Including the independent tail each is <17/6.
This contradicts Step 11 also at β=0. For n=18 take indices 1 through 11 and 18 through 21 on G plus 1,3 off G.
All six holes are free and the oracle gives L=1/12 for each G.

## THM_W74E_PARTIAL_SCORES

Step 15 [11]. For G=2 allow o≤13r/50. Write t=r/n. Strip primes 2,3,5,7 to get core c(q), put X(q)=c(q)/φ(c(q))
and call products of the stripped primes smooth. The following tests imply L≥1/n for some absolute η>0 and all large n.
Test holes q∤n except on ≤ηn cores. Take largest smooth u≤n/q. At high holes uq>10n/11 require
max(2o,max_free φ(2Q))≥32n/(77X(q)) if t<.68, and ≥φ(2uq) otherwise. A free uq suffices as uq/φ(2uq)≤35X(q)/16.
Step 16 [15]. For t≥.68 stop here. Else let E count insertions 2j with even j. Call n/2<Q<n admissible if
dx≥1 whenever 2dQ∈V, where x=min(1−Q/n,(2−Q/n)/10). Let S maximize φ(2Q)−o·1_{3|Q} on admissible even Q.
Let U maximize φ(2Q) on admissible odd Q with dx≥2 whenever odd dQ∈V.
On remaining holes take i=1 for u=1 and largest even smooth i≤u otherwise. For odd iq=q require φ(2q)≤max(U,r).
For even iq require φ(2iq)−o·1_{3|iq}≤max(S,2(r−E)) only when
t<1/4, or 1/4≤t<.557 and 2≤u≤6. In particular no even top score on (n/2,10n/11] is needed for t≥1/4.
Step 17 [13,15–16]. Otherwise diagonalize with η→0, E/n→e and fixed branch. Ignored holes cost o(n) by truncating
smooth factors since their reciprocal sum is finite, and n has ≤2√n divisors. Failure forces each free φ(2Q)≤2o.
At admissible Q test units a at (a+x/n)/(2Q). A hit needs j≡−av mod 2Q with |j−vx/n|<2Q/n, hence −2<j<4
and zero excluded. Even v=2m requires j=2, hence m≥n by x≤1−Q/n and gcd(m,Q)=1. For even Q this costs ≤2 units,
excluding even m. Odd v allows at most two odd residues by interval length, with nontrivial gcd only for j=3 and gcd three.
Thus S≤2(r−E). For U use a twice a unit mod Q. Zero is again excluded, only j=2 remains and costs ≤1 per insertion.
Retained speeds still cannot hit. Hence U≤r.

Step 18 [13,17]. For consecutive smooth u,v the nonhigh gaps are (l,h]=(1/v,10/(11u)] in q/n when 11u<10v.
Enumeration through 80 gives fifteen gaps with 2i≥v and total length J=1825/2772, none beyond 40 by doubling [40,80].
For w≥0 and random Y≥1 bound E min(h−l,(wY−l)₊) by the minimum of h−l, (w−l)₊+w E(Y−1)
and (w/j) E(Y^j)((j−1)w/(jl))^(j−1) for j>1, by maximizing (x−1)₊/x^j.
Step 19 [18, verify.py]. For t≥.68 bound ρ by J+1/80 plus high contributions for consecutive smooth pairs up through 80.
Use Step 18 on (max(1/v,10/(11u)),1/u] with Y=X_11, j=20 and w=2αρd/φ(2ud), α=13/50, averaging d=gcd(q,105).
Indeed Step 17 forces q/n≤wY in the limit. Starting at 1 gives successively <3/4 and <.68, impossible.
Otherwise high holes require X≥16/(77αρ), costing at most H=26(1−J)(77αρ/16)^35 by independence and Markov.
Step 20 [17–19]. Write A,C for odd, even gap holes at u=1 respectively, B for all later gaps.
For tested gaps set d=gcd(q,3·5·7·11·13·17·19·23), w=T d/φ(2id), T=ρ in A or 2(ρ−e)+αρ·1_{3|id} elsewhere.
Then q/n≤w X_29 in the limit. Average min(h−l,(w−l)₊+.009w) over d, with half weight in A,C.
Count untested gaps by full lengths with the same parity rule. For 1/4≤t<.557 free C have w=2αρd/φ(2d)
as an alternative bound. Step 18 at ρ=.557, Y=X_29, j=40 with half weight bounds their density by .00302.
Step 21 [20]. In this middle range bound C also by e+9/44−.1076+.00302. Write all potential even indices there as 2cs,
stripping primes ≤19 from q/2 to leave c. At z=5n/c keep smooth parts s≤1800 supported on primes ≤19 with 11s≤z<20s.
Nonfree holes use insertions of index dq<10n with 2≤d≤19 determining c uniquely. Assign weights 0,1/2,1 to s
with total ≤1 per product ds<z (d≥2), zero elsewhere. Nonfree weight costs at most E and free weight is bounded by Step 20.
Step 22 [21, verify.py]. Cut z at ds for retained s and 11≤d≤20. On each cell (a,b) connect active s sharing a product
below b with multipliers ≥2. Pick minimum current degree (largest s on ties), delete closed neighborhood and repeat.
Give picks weight one. Twice visit picks in order, releasing half if positive and adding half to each feasible neighbor
in increasing original degree then increasing s, rolling back unless ≥2 gain. Check all product constraints directly.
By periodicity on c the weight density sums cell weight times 5(1/a−1/b)∏_{p≤19 prime}(1−1/p), endpoints negligible.
There are 1990 cuts and the density in millionths floors to 107614. Missing weight costs at most 9/44−.1076 as claimed.

Step 23 [19–22, verify.py]. Thus ρ≤H plus the three gap bounds, using the lesser bound for C in the middle range.
Each tested term changes slope at w=l,h/1.009 if 1.009l<h, otherwise only at (h−l)/.009.
Through ρ=1/25 use e=0. All w≤l<h/1.009 and after division by ρ the bound peaks at 1/25 below one.
Bisect each remaining ρ range with e=0 except in the middle where e∈[0,.557]. Split the longer side (ρ on ties),
skipping boxes entirely above e=ρ. Use upper ρ, lower e in scores and upper e in Step 21. All bounds fall strictly
below lower ρ in 3,1537,8 terminal boxes respectively, contradicting failure.
Step 24 [16–17]. Delete all even C indices and the first ⌊13|C|/37⌋ indices above n/3. Insert indices 2q for C
except Q replaced by 11Q, filling with initial odd speeds. At (n,Q)=(100,82),(1000,842) the low indices have u=2
and 2q≤Q−2. Only Q is admissible, with S=Q−2. The skipped even scores at 86,886 respectively exceed both bounds.
No free order exists. The oracle verifies clearance at 150059/8200000 and 15000579/8420000000 respectively.
Likewise choose Q∈(.83,.86)n and a skipped order in (.87,.90)n, both twice primes by prime counting.
Then t→(9/44)(50/37) and twice the last low index is <.82n. At Q the only multiple 2dQ is inserted with d=11 and 11x≥1. Every other top order has a retained d=1 or inserted d=2 speed failing admissibility. Thus S=φ(2Q)=Q−2.
Step 25 [open]. Removing the compact restriction in Step 2 and removing the remaining edit tests in Steps 11,15–16 are open.
