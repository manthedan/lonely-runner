# Replication bounds at fixed prices and when disjoint batches have the sharp rate
**1 [setup].** Take any nonempty finite hypergraph H of nonempty rows of size ≤r, with positive weights w_i.
A payment is a nonempty subset S priced w[S]=∏_{i∈S} w_i. Minimize Σ_S x_S w[S] subject to Σ_{S⊆B} x_S≥1 on every row B.
Write K for binary payments and m for nonnegative real payments. By finite LP duality m maximizes Σ_B u_B over u≥0 with Σ_{B⊇S}u_B≤w[S] for all nonempty S. Allowing the empty payment caps either answer at 1.
Write F(t) for the chance of containing a row using independent inclusion probabilities 1−exp(−tw_i), and h(t)=−log(1−F(t)).
At 0<w_i≤1, independent Bernoulli sampling at w_i has hit probability ≥F(1). All logs here are natural unless marked.

**2 [answer].** Start with full sets of bases of arbitrary positive-rank matroids, or arbitrary graphs (rank two).
Allow any finite formula using OR (union of families) and AND (all unions of one row from each child), on disjoint grounds at each node.
Put c(t)=1−exp(−t), a_r(t)=−log(1−c(t)^r), c=c(1). Then for 0<t≤1,

    h(t) ≥ m a_r(t),                 K ≤ (8r²+1) m.

The first inequality is exact for an OR of disjoint copies of r batches, each of total weight one, requiring one choice per batch.
At time 1 with avoidance ≥1/2 the supremum of either cost has r-th root tending to 1/c in this class, also with distinct odd prime reciprocals.
The second bound holds for **all** hypergraphs (Steps 11–13). Step 9a proves fixed-rank rigidity for a matroid. Steps 16–18 separate K from m.
Step 14 places the unrestricted upper exponential rate in [1/c,2] and reduces its value to one codegree question. No general Lonely Runner conclusion follows.

**3 [1, tensor rule].** Substitute disjoint families H_i for vertices i of an outer hypergraph G, taking one inner row at each vertex of a chosen outer row.
Then m of the result equals m(G) with prices m_i=m(H_i). Substitute products of inner fractional covers into an outer cover for ≤. For ≥, sample inner rows independently from optimal dual weights normalized by m_i, retaining the outer dual mass on each outer row.
For a payment meeting precisely blocks I, the outer mass on rows containing I is ≤∏_{i∈I}m_i, cancelling the inner normalizations.
In particular OR adds m and K. AND gives m=min over nonempty J of ∏_{i∈J}m_i. K need not obey the latter identity.

**4 [3, fixed tensor].** For n-fold disjoint AND, m_n=min(m,m^n), and m_n≤K_n≤(1+n log |H|)m_n where |H| counts rows.
Indeed greedy set cover on N rows costs ≤(1+log N)m. With j rows left, averaging a fractional cover gives a payment costing ≤m/j per newly covered row.
Charge those rows and sum harmonically. Thus K_n^(1/n)→min(1,m) for fixed H. Replicate these powers by OR up to avoidance 1/2.
Since the hit probability is F(1)^n, the maximal copy count is Θ(F(1)^(−n)). The cost per rank in the sense of (nr)-th roots tends to (min(1,m)/F(1))^(1/r). Thus beating 1/c by this route is equivalent to min(1,m)>F(1)c^(−r), excluded in Step 2’s class since 1−(1−x)^m≥min(1,m)x.

**5 [matroid preliminaries].** Use standard matroid rank ρ on V, discarding loops. A flat contains every element whose addition preserves its rank.
Write W(A)=Σ_{i∈A}w_i. For a rank-r matroid let d=min_{ρ(A)<r} W(V∖A)/(r−ρ(A)), attained at a flat.
When d≥1 there is a random basis with Pr(S contained)≤w[S]/d^|S|. Here are details to avoid any representation hypothesis.
Maximize Σ x_i for 0≤x≤w/d and x(A)≤ρ(A). Tight sets are closed under intersection and union by submodularity.
Their union U contains all coordinates not at their upper bound. Thus the total is ρ(U)+W(V∖U)/d≥r, hence exactly r.
Randomized pipage rounding gives the claimed law. In detail, forget the upper bounds w/d, keep nonnegativity and rank constraints. Between consecutive sets in a maximal chain of tight sets, if fractional coordinates occur then there are at least two by integrality of the sums.
No tight set separates two in that difference, else intersecting and adjoining the smaller chain set refines the chain. Vary a fractional pair by (+z,−z) to the two feasible endpoints with probabilities giving mean z=0. Each branch gains a tight inequality, retains all old ones and every product of coordinates is concave along the move.
After finitely many steps this gives basis indicators and no product increased in expectation. The same argument rounds any feasible vector of total r.

**6 [5, dense case].** For d≥1 multiply that law by d in the dual. Paying 1/(r−ρ(A)) on each singleton outside a minimizing flat A proves m=d, K≤rd. Run independent Poisson clocks of rates w_i. At rank j the next increase has rate ≥d(r−j), using the flat spanned so far.
By memorylessness the spanning time is stochastically at most a sum of independent exponentials of rates dr,…,d, the maximum of r independent rate-d exponentials. Thus h(t)≥a_r(dt)≥d a_r(t) since a_r(0)=0 and
a'_r(t)=r c(t)^(r−1)/(1+c(t)+⋯+c(t)^(r−1)) is increasing (nondecreasing for r=1).

**7 [5–6, reduction].** If d<1 maximize W(A)−ρ(A) over subsets A. A maximizer is a proper flat since weights are positive and some set beats V.
If the maximum is positive, s=ρ(A)>0. On A the restricted matroid has d≥1 by maximality. The quotient M/A has rank r−s
and outside A every set D satisfies W(D)≤ρ(A∪D)−ρ(A), its quotient rank. Its m'≤1 by paying all singletons fractionally at 1/(r−s).
Every basis projects to a spanning set outside A, and every basis of A joins every quotient basis to a basis of M.
Hence K≤K', m=m'. For the lower bound multiply the quotient dual by Step 5's probability on A, using m'≤1 for payments wholly in A.
For the hazard bound use induction in the quotient. Set g_b(x)=1−(1−x)^b. Independence gives F(t)≥c(t)^s g_m(c(t)^(r−s))≥g_m(c(t)^r) by convexity for m≤1 and g_m(0)=0.

**8 [5, sparse case].** It remains to consider W(D)≤ρ(D) for all D. Write W=W(V)≤r. Then m≤W/r and W≤r−1+m. Indeed extend w coordinatewise to a feasible x of total r (otherwise the union of tight sets leaves an augmentable coordinate).
Round x by Step 5, thin each chosen vertex independently with probability of retention w_i/x_i and keep only intact bases.
This dual has mass at least 1−Σ(x_i−w_i). Rank one has h(t)=tm. Induct for r≥2. For an optimal dual u put b_i=Σ_{B∋i}u_B/w_i≤1. In M/i the projected weights on these bases divided by w_i are dual feasible.
By induction its hit probability at time v is ≥g_{b_i}(c(v)^(r−1))≥b_i c(v)^(r−1). Conditioning on the first arrival and using Σ w_i b_i=rm gives

    F(t) ≥ rm ∫₀ᵗ exp(−W(t−v)) c(v)^(r−1) dv ≥ m y E[exp((1−m)D)],     y=c(t)^r,

where D=t−v has density in v proportional to r exp(−r(t−v)) c(v)^(r−1), of total mass y before normalization (differentiate exp(−r(t−v)) c(v)^r).

**9 [8, scalar check].** With L=−log(1−y), g_m(y)/(my) is the average of (1−z)^(−(1−m)) over z in [0,y].
By concavity of the power 1−m it is ≤(L/y)^(1−m)≤exp((1−m)L/2), since 2sinh(L/2)≥L. Thus Jensen in Step 8 yields F(t)≥g_m(y) if E D≥L/2.
Putting x=c(t)≤19/30 (e<30/11), integration by parts and u=(exp(v)−1)/(exp(t)−1) give E D=∫₀ᵗ ((exp(v)−1)/(exp(t)−1))^r dv=x∫₀¹ u^r/(1−x+xu) du.
For r≥3 use E D≥x/(r+1) and L≤y+y²/(2(1−y)). The comparison is worst at x=19/30,r=3 since (r+1)x^(r−1) decreases in r there.
For r=2 truncate the geometric series inside the integral to obtain E D≥Σ_{j=0}^5 2x^(j+1)/((j+1)(j+2)(j+3)).
Divided by x² this lower bound decreases (multiply the derivative by x² and bound positive powers by 1), whereas L/x² increases.
At 19/30 the lower bound exceeds 257/1000 and L/2<257/1000 by summing through y^6 and bounding the tail by y^7/(7(1−y)). This proves Step 2's hazard for bases.

**9a [6–9, rigidity].** For one matroid at fixed r≥2, h(1)/(m a_r(1))→1 forces r independent parallel classes (rank-one flats)
of weights tending to one, with total remaining nonloop weight o(1). Indeed m,d→1. For d≥1 use strict convexity in Step 6.
For d<1 we have m≤d<1 by Step 6's singleton cover. In Step 8 the strict margin E D−L/2>0 forces m→1
(the bound on F exceeds g_m(y) by a factor ≥exp((1−m)(E D−L/2))). In Step 7 the ratio of the last two bounds is strictly above one
for 0<m<1, even in the limit m→0 by strict convexity of −log(1−x). There are finitely many s, and −log(1−x)/x increases, so relative improvements persist for h.
Thus F(1)→c^r. In Step 6's clock comparison, valid for every d>0, W(V)→r: an excess ≥ε in the first rate above dr would strictly raise the limiting probability, by replacing just that rate by dr+ε in the independent sum.
The first class C has probability W(C)/W(V) independently of that waiting time. Its next rate W(V)−W(C)≥d(r−1) likewise has o(1) probability of excess ≥ε. So all classes weigh ≤1+o(1), and those below 1−ε have total weight o(1).
Fix ε<1/(r+1). Exactly r classes remain and they are independent by d→1 applied to their union. This includes equality by constant sequences.

**10 [3,6–9, formula hazard].** OR adds hazards and a_r decreases in r. In a binary AND with child ranks i,j set x=c(t)^i, y=c(t)^j, costs b,d.
If b≤1≤d, g_b(x)g_d(y)≥y g_b(x)≥g_b(xy). If b,d≤1, convexity twice gives
g_d(g_b(xy))≤g_d(y g_b(x))≤g_b(x)g_d(y). If both ≥1 take z=min(b,d). Then g_z(x)g_z(y)≥g_z(xy)
since x g'_z(x)/g_z(x) decreases, its reciprocal being ∫₀¹ ((1−ux)/(1−x))^(z−1)du. Integrate on [xy,x] versus [y,1] in log scale.
This proves the hazard rule. Even substitution into a rank-k matroid of disjoint children of common rank j preserves the fractional hazard bound,
by applying the outer theorem at time a_j(t)≤t and Step 3, since a_k(a_j(t))=a_{kj}(t). This applies recursively at such gates, extending the sharp rate by Step 13.

**10a [1,10, reduction for arbitrary incidence].** To prove h≥m a_r in general it suffices to handle simple r-uniform systems of weight 1/D (D a positive integer)
where every nonempty k-set lies in ≤D^(r−k) edges. Indeed pad short rows to r using private vertices of weight ≥max(1,m), preserving the dual optimum and only decreasing F.
By continuity take rational prices and a rational optimal dual u. With L clearing denominators of u_B/w[B], replace i by D w_i clones of weight 1/D, choosing D so each count is a multiple of L.
Label them evenly modulo L. Retain just lifts of B whose label sum mod L is below L u_B/w[B]. This cannot increase F and gives m D^r edges.
For fixed 1≤k<r clones from distinct roles S, at least one remaining label is free, hence the number of extensions is D^(r−k) Σ_{B⊇S}u_B/w[S]≤D^(r−k).
Conversely such a system has m=|H|/D^r by giving every row dual mass D^(−r) and paying for all rows.
For r=2 apply [Sah–Sawhney–Stoner–Zhao, Thm 1.5](https://arxiv.org/pdf/1805.04021#page=3) to this graph without isolates at activity exp(t/D)−1.
Their independent-set polynomial bound, divided by (1+activity)^|V|, gives avoidance ≤∏_{ij edge}(1−c(td_i/D)c(td_j/D))^(1/(d_i d_j)) for degrees d_i.
Step 10 with b=d_i/D, d=d_j/D, x=y=c(t) gives h≥m a_2. For r≥3 the normalized inequality remains open here. The graph theorem is used only for graph gates.

**11 [1, fixed-price rounding for every hypergraph].** In full generality K≤(8r²+1)m. Fix an optimal fractional cover x.
For every nonempty U we have Σ_{T⊇U} x_T w[T]≤w[U], else replace those entries by paying for U. Call S active if x_S≥2^(−r−1).
In each row B the active subsets retain total coefficient ≥1/2. Group them into components under nonempty intersection.
Their unions are disjoint in B, so some component has union A of size k≤r and coefficient sum ≥k/(2r). Keep one such A per row, deduplicating.

**12 [11, cost of connected unions].** Each such A can be built from ≤k active sets by starting with any one in its component and successively
adjoining another that meets and enlarges the union (use a path to a missing point). The sum of prices of active starts is ≤2^(r+1)m.
For any current nonempty union D of size ≤r the sum of factors w[T∖D] for active T meeting D is at most 2^(2r+1):
group by U=T∩D to bound each group by 2^(r+1)Σ_{T⊇U} x_T w[T]/w[U]≤2^(r+1). Thus the sum of prices of all retained k-sets is ≤2^(r+1)m Σ_{j=0}^{k−1}2^((2r+1)j)≤2^(3rk)m.

**13 [12].** Independently buy each S with probability min(1,8r² x_S), then buy any retained A still containing no purchase.
Every row is covered. The expected first cost is ≤8r²m. Each k-set A needs repair with probability ≤exp(−4rk), so expected repairs cost ≤m Σ_{k≥1}(8/e⁴)^(rk)≤m. This proves the bound without restrictions on ground size, uniformity or total cost.

**14 [10a,13,15, unrestricted rate].** Let A_r be the supremum of |H|/D^r over the normalized systems of Step 10a with F(1)≤1/2.
It equals the supremum of m for arbitrary weighted rank ≤r under the same condition, also for squarefree divisors at actual prime Bernoulli probabilities.
For approximation first shrink weights slightly (strict slack by positivity), then use Step 10a for one direction or Step 15 for prime realization.
Conversely prime Bernoulli dominates its Poisson version. Thus for the original supremum F_copy(r) of Copies §6,
A_r≤F_copy(r)≤1/2+(8r²+1)A_r: nonsquarefree rows cost <1/2 extra by buying prime squares, as in Copies §1.
Also A_r≤2^r−1. In Step 10a set p=1−exp(−1/D) and Y=Σ_B 1_{B hit}/(Dp)^r. Then E Y=m.
For each B, Σ_C D^(−r)(p^(−|B∩C|)−1)≤2^r−1 by expanding over nonempty subsets of B∩C
and using codegrees and (1/p−1)/D≤1. Thus Var Y≤(2^r−1)m and Cauchy–Schwarz gives m≤2^r−1. This adapts Copies §2.
Thus limsup F_copy(r)^(1/r)=limsup A_r^(1/r) lies in [1/c,2]. Whether it exceeds 1/c remains open here.
Even with powers, for ≤r distinct primes per row, K_div≤(r+1)(8r²+1)m_div for integral and fractional covers by divisors h>1 priced at 1/h.
Use exact-level labels (p,a) of Copies §3 at price (1−1/p)p^(−a). Expand any fractional payment h to all levels ≥its exponents, costing ≤1/h by telescoping.
Round by Step 13 and project useful payments to divisors, paying at most ∏_{p|h}p/(p−1)≤r+1 per unit of label cost since the j-th prime ≥j+1. This uses no independence.

**15 [2,10,13, sharpness in the stated class].** At avoidance ≥1/2 we have m≤log(2)/a_r(1). In the Poisson model take ⌊log(2)/a_r(1)⌋ disjoint copies from Step 2. Replacing any vertex by a batch with the same total weight and lifting each row to all transversals
preserves K and m. Lift payments for ≤. Conversely restrict a cover to one representative chosen per batch independently proportional to weight,
and project, preserving coverage with expected cost at most the lifted cost. To approximate weight w>0 use fresh odd primes, each reciprocal ≤ε,
until the sum first reaches w, by divergence. As ε→0 the probability of any success tends to 1−exp(−w), independently per batch.
Use one fewer copy for strict slack at large r and choose ε small after r. Parallel extension preserves the matroid class and both costs are continuous
(minima over a fixed finite polytope after clipping payments at one). The Chinese remainder theorem realizes independence on squarefree divisors.

**16 [3–4, wrong multiplicativity].** For all r-subsets of n at weight w, m=f_r=min_{1≤k≤r} w^k (n)_k/(r)_k with falling factorials.
Use all k-sets divided by binom(r,k) and uniform dual mass. If f_r≤1 then J-fold AND has m_J=f_r^J. For integers 0≤h≤n−r, take a uniform (r+h)-subset independently in each block. At least h+1 payments of any integral cover lie inside their union:
otherwise deleting one element per such payment leaves a row uncovered. Taking expectations yields K_J≥(h+1)min(1,f_{r+h})^J.
Empty payments invalidate deletion. Allowing them simply caps K_J at one.
A linear gap is easy: w=1, n=⌊3r/2⌋ gives m=n/r, K=n−r+1 by singleton replacement, F(1)→0 since a binomial count of mean nc<r has variance O(r).

**17 [16, a switch under three copies].** Take integer a→∞, s=2^(a^4), n=s³+s², r=s³, w=1−(s²+as)/n, J=a². For h=0 or ⌊s/a⌋ one has log f_{r+h}=−(a+h/s)²/2+o(1).
Indeed the successive quotients are 1−(as+h−(1−w)k)/(r+h−k), starting at k=0. Stop at k=⌈(as+h)/(1−w)⌉=O(as²).
Summing logs gives −(as+h)²/(2(1−w)(r+h))+O((a+1)³/s) by the arithmetic progression, replacing denominators by r+h (relative error O(a/s)) and summing squared decrements O(a³/s²). This gives the stated expansion.

**18 [4,16–17].** The J-fold block has m_J=exp(−a⁴/2+o(a⁴))→0 and K_J≥exp((log 2−1/2)a⁴+o(a⁴))→∞.
Yet the AND of three such blocks has K_{3J}≤(1+3J log binom(n,r)) f_r^(3J)→0 since log binom(n,r)≤s² log n and 2 log 2<3/2.
Both have Poisson hit probability c^(R+o(R)) at total rank R: one factor is between c(w)^r and binom(n,r)c(w)^r, w→1.
Step 15 transfers both statements to squarefree prime batches with arbitrarily small relative errors for each fixed a.
Thus even at the sharp exponential rate, bounded fractional cost need not detect divergent integral cost. At a=4 already m_J<10^(−54), K_J>10^12, K_{3J}<10^(−6), as certified by verify.py.

**19 [sources, scope].** Inputs: Step 10a's graph theorem, standard LP duality, matroid axioms, probability and prime reciprocal divergence. No priority claim.
[Park–Pham (1)–(3), Thm 1.1](https://arxiv.org/pdf/2203.17207v2#page=1) give p_c≤Cq log(max(2,r)) for nontrivial finite increasing families at common p, budget 1/2.
[Park–Vondrák Def 3, Thm 1](https://arxiv.org/pdf/2306.12576#page=1) use product weights in (0,1) and amplify each by 4⌊log₂(2r)⌋+7 independent trials for cost >1/2.
[Frankston–Kahn–Narayanan–Park §1](https://arxiv.org/pdf/1910.13433#page=3) discuss the uniform spread dual. [De Silva–Gao p.13](https://arxiv.org/pdf/2603.13737#page=13) give the product LP with empty set allowed.
[Przybyłowski–Riordan Lemma 3](https://ora.ox.ac.uk/objects/uuid%3Aefa309a5-a434-443d-b979-ae323361e6cd/files/s3b591c14n#page=3) use transversal averaging for equal clones and q_c(H_k)=q_c(H)/k.
[Chekuri–Vondrák–Zenklusen Thm 1.1](https://arxiv.org/pdf/0909.4348#page=4) give negative cylinder correlation from randomized pipage or swap rounding of a point of the matroid polytope.
[Fischer–Person Prop 1.5](https://arxiv.org/pdf/2612.46441#page=3) give q_f≥6q/5 for ≥3 of 1250 and ≥1 of a disjoint 300 at common sampling density. Unlike Step 18, these thresholds vary density.
[Fang–Wang Lemma 1](https://arxiv.org/pdf/2609.30680#page=4) also group payments by intersection, at homogeneous q,r,s∈(0,1) with r+q(1−r)≤s and fractional s-cost <1.
Exact checks in verify.py are finite controls. See the [review map](../../blueprint.md) for the scope of subsequent checks. A limitation of the flat argument is that e.g. the path with edges 12,23,34 lacks basis exchange.
