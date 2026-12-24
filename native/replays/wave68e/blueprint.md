# Wave 68E — Individual orders at twice the target denominator

## THM_W68E_THICK_ESCAPE

Step 1 [definitions]. V consists of k=n−1 distinct positive integers, L(V)=max_t min_v ||vt|| with distance to the nearest integer and t uniform modulo one.
Write p_n(U) for the probability all u in U clear strictly above 1/n, [x]={1,…,floor(x)}. Assume L(V)<1/n through Step 17, except when explicitly discussing a counting example. Let g be any positive integer, gU⊆V, U⊆[Cn], C≥1 fixed.
Call q free in U when it divides no u in U. A window of sign σ=±1 at a unit ℓ mod q means y=ℓ/q+σx/(nq) throughout d≤x≤2d.
For some d=d(C) in (0,1/100), all large n, if p_n(U)≤d and q is free with |q/n−2|<d² and 1−φ(q)/q<d²,
at least dn distinct units admit a sign whose whole window clears U strictly. In particular U=V,g=1 precludes even one such free order.

Step 2 [1, THM_QUADRATIC_ISOLATION, THM_REPLACEMENT_RIGIDITY]. Suppose otherwise along d→0, n→∞. No integer step G can have r=|G[n−1] minus V|=o(n)
even on a subsequence. For r=0 use t=1/(Gn). For 1≤r≤n/(101(1+log₂ n)) use replacement rigidity. Above this range r−log* n→∞ and isolation contradicts p_n(V)=0.

Step 3 [1–2, THM_CASE2_ALL_HEIGHT, THM_TWO_SIDED_NEAR_UNIT_SAT]. Extract a weak limit of the counting measures on (u/n,u mod every fixed modulus), divided by n.
Compactness and interval residue counts give a profile bounded by one relative to length times profinite Haar. This is an actual almost cover since p_n(U)→0.
The two audited cases split on existence of a unit shift tiling the signed profile at real spacing two (Case 2 if it exists).
In Case 2 the audited theorem gives |U Δ M[n]|=o(n) for an integer M, violating Step 2 with G=gM. In Case 1 take fixed ε,η>0 from the second theorem.
All but o(n) integers b with |b/n−2|<ε, 1−φ(b)/b<η divide a member of U. We upgrade this density statement at the single order q.

Step 4 [1,3]. Set z(u)=#{v in ±U with v≡u mod q}, e(u)=1 when z(u)=0 and zero otherwise. Eventually q is odd. On residues modulo q put
R(2h)=z(2h)−1+e(2h)−e(h). Then ΣR=2|U|−q≤o(n), and negative entries equal −1 and require z(h)=0, z(2h)≤1.
Discard nonunits h and those with least absolute residue of 2h at most 2dn, costing o(n). Every other negative entry gives a window at ℓ=h⁻¹.
Indeed a hit requires a signed v in ±U with ℓv≡j mod q and |j+σxv/n|≤q/n for some integer j. Zero is excluded by freeness, ±1 by z(h)=0,
and |j|≥3 by 3−2Cd>2+d² eventually. Reflect to j=2. If present the unique v has |v|>2dn, so σ=sign(v) excludes it. By the assumed failure Σ|R|=o(n).

Step 5 [3]. Take integer H>C+1. For some fixed λ>0 almost every positive integer w≤λn (up to o(n) exceptions) has jw∈U for some j≤H.
To see this take Q/n in (H+1/4,H+1/2), gcd(Q,w)=1. At w⁻¹/Q modulo one a hit even at radius (1+γ)/n requires v≡jw mod Q with |j|≤H,
for small fixed γ>0. Taking Hλ<1 leaves only positive jw. Each failing pair gives a strict interval of radius γ/(2Cn²) by the speed bound.
These have bounded overlap by reduced fraction spacing and w<Q, hence there are o(n²) pairs. Each w supplies nφ(w)/(4w)+O(2^ω(w)) choices by inclusion-exclusion.
Here ω counts distinct prime factors, 2^ω(w)≤2√w by divisor pairing, and Σ_{w≤n} w/φ(w)≤n∏_{p prime}(1+1/(p(p−1)))=O(n) by expansion.
First restrict w/φ(w) to any fixed bound then send it to infinity.

Step 6 [3–5, Wave 10A collision correction]. Let B contain products of primes ≤H with each exponent from 0 to D−1. Put B'=∪_{j≤H} jB.
Take D fixed so |B'|<(1+1/(8H))|B| by enclosing in a box with boundedly many extra layers. Take β>0 with 2β max B'<min(λ,ε/2,1).
Choose h uniformly among multiples of P! in (βn,2βn), P>H large fixed. For each m∈B, b=q−mh lies in the Step 3 strip and avoids primes ≤P eventually.
Indeed q avoids them since φ(q)/q→1. The mean totient loss of b is ≤Σ_{p>P}1/p²+o(1)≤1/P+o(1) by progression counting
(each prime ≤3n costs at most (1/p+O_{P,β}(1/n))/p). Take P>8H/η. Markov and injectivity in h give a multiple in U with probability ≥1−1/(4H) eventually.

Step 7 [4–6]. Sum z(th) over t∈B'. Each such b contributes a negative speed −jb at t=jm, j≤H. These are distinct charges since t and jb=jq−th determine j.
Step 5 at w=mh supplies positive speeds with expected count at least (1−o(1))|B|/H after collisions, since each t=jm has at most H preimages.
But z(u)=1−e(u)+e(u/2)+R(u). In expectation the R terms cost o(1) by bounded multiplicity and Θ(n) choices of h.
The e terms cancel on B⊆B'∩(B'/2), with division modulo odd q. The upper bound is 2|B'|−|B|+o(1), contradicting the two lower counts. This proves Step 1.

## THM_W68E_STRICT_GRIDS

Step 8 [1, definitions]. Partition V into gU, E and T with U as in Step 1 and |U|≥(1/2+κ)n for fixed 0<κ<1/2. Reduce v/g=a_v/b_v.
With τ the divisor count, M(a) the number of speeds in T with numerator a, define
Λ=(log²(2n)/n) Σ_{v∈T} M(a_v)τ(a_v) min(1/b_v,n/a_v).
For fixed C,κ there exist c,δ>0 such that if |E|≤cn and Λ≤c then all but at most δn/(4 log n) orders q satisfying
|q/n−2|<δ and 1−φ(q)/q<δ have q dividing some a_v<n² with b_v<n in gU or E. When T is empty there are no exceptions. All statements hold for sufficiently large n.

Step 9 [8]. At y modulo one average the T hit count (radius 1/n) over t=(j+y)/g, j uniform in {0,…,g−1}, giving a periodic F(y) of mean 2|T|/n.
Let F_w average F over [y−w,y+w], w=s/n² for fixed s>0. Then
∫(F_w−2|T|/n)² ≤ K_s Λ/log(2n).
Indeed a speed a/b contributes only frequencies ar for integers r, since averaging over j keeps multiples br of the circle hit indicator frequencies.
For r>0 its smoothed coefficient is bounded by min(2/n,1/(br)) min(1,1/(war)), hence by O_s(1/n) min(1,J/r), J=n min(1/b,n/a).
Group equal numerators, then apply Cauchy at frequency m first over a dividing m and then within each group. The squared coefficient costs at most
τ(m) times the sum over ar=m of M(a) times individual squared bounds, counting each speed. Use τ(ar)≤τ(a)τ(r) and Parseval.
Indeed Σ_{r≥1} τ(r) min(1,J/r)² ≪ J log(2n) for J≤n by dyadic summation from Σ_{r≤x}τ(r)≤x(1+log x), or Σ τ(r)/r²<∞ for J<1.

Step 10 [8–9]. Uniformly for small enough c we have p_n(U)≤d of Step 1. Otherwise take c→0, n→∞. Choose γ>0 with 2γ<d/2.
Clearance above (1+γ)/n holds on measure ≥d/2 by the union bound. For s<γ/C every corresponding averaging interval misses all U hits.
Since V fails strictly, F_w plus the analogous E average is ≥1 there. The latter has integral 2|E|/n→0 while F_w has mean ≤1−2κ and vanishing variance. Impossible.

Step 11 [8–10]. Take δ=d². Any order lacking the Step 8 witness is free in U. For fixed such q, sample y=ℓ/q+x with ℓ a uniform unit and x uniform on
[−2d/(nq),2d/(nq)]. Average also over j. Each E speed a/b costs O_d(1/n). Indeed put Q=q/gcd(a,q), D=bQ. The phase is (r+aQx)/D with r uniform
among residues mod D coprime to Q by unit projection and the b lifts. Write Y=2daQ/(nq), B=D/n. A hit requires aQx within B of a center m≡−r mod D.
The overlap length of [−Y,Y] with [m−B,m+B] decreases with |m|. Summing nonzero centers costs at most its integral 4YB.
Divide by 2YDφ(Q)/Q, using φ(Q)/Q≥φ(q)/q. The zero center requires Q=1 and costs ≤min(1/b,B/(YD))=min(1/b,q/(2da)), with b≥n or a≥n².

Step 12 [1,9–11]. At least dn windows miss U throughout. In each take the middle half, of length d/(2nq). On it averaging with s=d/20 stays inside the window.
The E average integrated over these middle halves is at most its integral over all Step 11 intervals, O_d(c/n) per order. Their middle halves total ≫d²/n.
Thus for c small on measure ≫d²/n per order the E average is <κ and F_w≥1−κ. Across orders these pieces are disjoint by reduced fraction spacing ≥1/(9n²).
Step 9 bounds the number of exceptional orders by O_{C,κ}(Λ n/log n), proving Step 8 after decreasing c.

Step 13 [8–12, prime number theorem]. There are (δ/2+o(1))n/log n primes in ((2+δ/2)n,(2+δ)n). Hence Ω(n/log n) have Step 8 witnesses.
Cover V by arbitrary positive real dilates of any subsets of [(2+δ/2)n], allowing up to B₀ arbitrary extra points per grid for fixed B₀.
A grid of scale h carrying a witness at an ordinary label has h/g=A/D rational reduced. Then a_v=A m/gcd(m,D) for that label m.
Since p>m, p divides A<n². Two such primes cannot divide A. Each extra point likewise pays at most one prime. Therefore Ω(n/log n) grids are necessary.
This includes [n] and [2n] with completely independent scales. For V⊆g[Cn] the order for [n] is sharp as a covering estimate whenever strict failure holds:
use p[n] times g for all primes C<p≤Cn and singleton repairs for the O_C((1+log n)^floor(C)) labels supported on primes ≤C, by exponent counting.

Step 14 [8–13]. For g=1 arbitrary speeds above n log⁸(2n) can comprise the entire T. Indeed M=1, and on A<a≤2A one has
Σ_{a∈T∩(A,2A]}τ(a) ≪ √(nA) log^(3/2)(2A) by Cauchy since τ² is bounded by the ordered four-factor count (check each prime power), summed by three harmonic sums.
Thus Λ=o(1) by geometric summation starting at A=n log⁸(2n). This permits nearly half the speeds at arbitrary heights above this gap.

Step 15 [8–13, THM_POLYNOMIAL_HEIGHT_MAJORITY]. Another class permits any number of integer steps g_i with pairwise max(g_i,g_j)/gcd(g_i,g_j)>n^(A+10),
where A≥1 is the majority exponent at tolerance 1/2. Assume all but cn speeds lie in the union of g_i[Cn], reducing c below 1/200 and using κ=1/200.
Two speeds from different grids have reduced ratio height >n^(A+10)/(Cn)² by cancellation. Hence the polynomial majority of >51n/100 speeds meets only one grid, as pair heights within that majority are ≤n^A.
Use its step as g, take that grid's speeds for gU, uncovered speeds for E and remaining speeds for T. Each T speed has numerator or denominator exceeding n^8 eventually.
Since τ(a)≤2√a and M(a)≤n, Λ=o(1) (for b>n^8 split at a=nb). Thus Step 13 applies regardless of how the covering scales relate to the g_i.

Step 15a [13,15]. This gives a restriction on covers alone, with no hypothesis on V beyond Step 1. Allow any number of dilates of subsets of [2n].
Ignore copies supplying no integral speed. Write u for each scale's reduced numerator, so its integral speeds lie in u[2n]. Fix integer D≥1. Suppose for each pair
max(u,u')/gcd(u,u') is ≤D or >n^(A+11). The first relation is transitive eventually by the product bound on ratio heights.
In each class choose representative u₀ and take L the lcm of reduced denominators of u/u₀, so L divides both D! and u₀. The class lies in g_i[2DD!n] for g_i=u₀/L.
These steps satisfy Step 15 since the two lcm factors cost at most (D!)². Let E now be all speeds outside the original copies and use only covered speeds for U and T.
If |E|>cn we are done. Otherwise apply Steps 8–13 and 15. No prime counted in Step 13 can divide a label in the majority class relative to g:
the label is a product of an integer ≤DD! and one ≤2n. Hence Ω(n/log n) distinct speeds lie outside the copies, regardless of their number.
This also permits a bounded number of arbitrary extra points per copy at the cost of requiring Ω(n/log n) copies for a full cover.

## THM_W68E_SEED_COST

Step 16 [1–7]. Let core(v) strip primes 2,3,5,7 and call their products with arbitrary nonnegative exponents smooth. Assume max V≤20k.
Step 1 at g=1, C=20, U=V forces every q just above 2n with totient loss <d² to divide a speed. Its multiplier is ≤9 and smooth. Such q are coprime to 210.
Hence core q itself occurs. In ((2+d²/2)n,(2+d²)n) there are Ω(n) such q by restricting to 1 mod P! and applying Step 6's tail estimate with large fixed P.
For a seed G[N] with smooth G and N≥k the per-core budget is |V∩cS|≤#{s smooth: cs≤N}, S the smooth numbers. Consequently N>(2+d²/2)n.

Step 17 [16]. Let t count cores changed from this seed, including deletions. At each core truncate the seed count at eleven. The total truncated count is
Σ_{s∈{1,…,10,12}} #{c≤N/s: gcd(c,210)=1} = (7591/11025)N+O(1) by periodicity. Unchanged cores retain at least their truncation.
Thus 11t≥(7591/11025)N−k−O(1), giving t≥(4157/121275+ξ)n for some ξ>0 under strict failure eventually. This counts changes from G[N], not holes of G[k].

Step 18 [17]. At N=2n the coefficient 4157/121275 is sharp for budget and size alone, even for G=2 at height ≤20k.
Delete whole cores from smallest upward until the next deletion would reach or pass the required n+1 removals, then finish in that core.
At cutoff c=zN with 1/14<z<1/12 the retained count after whole deletions is (7591/11025−11·(8/35)z)N+O(1), summing the eleven smooth factors above the cutoff.
The target fraction 1/2 occurs at z=4157/55440 strictly inside. Thus the stopping core is zN+O(1) and the number changed is (8/35)zN+O(1).
These are counting examples only. For unrestricted N≥20k every k-set through 20k satisfies the budgets by using its own indices.

## THM_W68E_DENSE_REPLAY

Step 19 [definitions of 16, verify.py]. For 15≤k≤45, G in {2,4,6,12}, every N≥k, require only core 1 unchanged in addition to the budget and height.
The replay proves L≥1/n. Enumerate N until its smooth count exceeds k. Keep exactly the smooth-index seed speeds fixed, skipping impossible heights.
Other candidates are every v≤20k of core 1<c≤N. Allow at most the seed count per c and at most k minus the fixed count overall.
For q=n or nonsmooth q<n test times (2n²a+x)/(2n²Gq) with (a,x)=(1,0). For q<n also test x=n,2(n−q) with 1≤a≤24 coprime to Gq.
At time r/b discard tests hit by a fixed speed. Every other test needs some candidate with (vr+f) mod b≤2f, f=floor((b−1)/n).

Step 20 [19]. Branch on the first chosen element of a shortest surviving clause in increasing speed order. Remove clauses hit, exhaust capacities and exclude earlier choices.
An empty clause or more pairwise disjoint clauses than remaining slots refutes a branch. No branch succeeds. Of 3060 triples, 160 exceed height, one has an empty clause immediately and 2899 enter search.

Step 21 [open]. Arbitrary intermediate scale ratios without Step 8 localization remain open, as do freely translated grids.
For larger seeds Step 16 leaves the general bounded-height problem. The finite search imposes no condition on which other core hits a test.
