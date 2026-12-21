# Wave 11A · Square circulation, cosine minimax, finite fields and equivariant paths

## 0. Definitions and gate

Step 0.1 [uses OBJ_L_V, oracle.py] Let V consist of k distinct positive integers, H=max V, q=k+1 unless varied, T=R/Z, e(x)=exp(2πix), d(x)=dist(x,Z), Gδ={t: min_v d(vt)≥δ}. The seed leaves Φ unspecified. For its cosine question take Φ(x)=cos(2πx). Distinguish **M** (arbitrary probability), **C** (pooled coloring probability after deleting DC and renormalizing), and **D** (one atom). No global LRC proof or priority claim. All proof cards are unaudited.

Step 0.2 [uses PROTOCOL.md] Ran the supplied graph and oracle before proofs. The finite suite includes every CANONICAL_SETS entry, EX_COPRIME_1347 and random.Random(1157) samples in data.py. k=15 on EX_SQRT_GRIDS_4x4, irrespective of its oracle N=16. EX_G2_BARRIER and EX_F_KILL pass the supplied checks. EX_239_240 has only a summary in objects.yaml, no oracle implementation. Its stated mass is checked arithmetically, not its omitted construction. None of the three has type finite speed set, coloring or path. No step imports a density estimate from them.

Step 0.3 [uses OBJ_L_V] A positive maximum of min d(vt) has opposite active one-sided slopes +u and −v, possibly u=v at a cusp. Then (u+v)t is integral. Thus checking a/(u+v), 1≤a≤(u+v)/2, gives exact L, including isolated equalities. D=cos(2πL) by monotonicity. More generally M≤D, so the direct cosine inequality gives an **upper** bound on L. For the different test Φδ=(δ−d)_+, the minimum is zero iff Gδ is nonempty by nonnegativity and compactness.

## 1. Two spectral optimizations and a rigidity theorem

Step 1.1 [uses 0.1] Write X for proper q-letter colorings on Z, Σ for circular colorings of separation 1/q. Rounding f∈Σ to floor(qf) gives X and every X coloring lifts by division by q. These maps commute with shifts. An invariant distribution on X gives unit spectral measures σ_m with Fourier moments E e(m(f(n)−f(0))/q), by the spectral theorem for the shift. For periodic words these are squared normalized DFT magnitudes. The pool σ=(Σ_{m=1}^{q−1}σ_m)/(q−1) satisfies
`σ̂(n)=(q Pr[f(n)=f(0)]−1)/(q−1)`.
In particular the v moments are all −1/k. Removing mass z at 0 gives common value (−1/k−z)/(1−z). For circular inputs round **first**. Raw continuous harmonics need not obey the seed, e.g. q=3, V={1,4}, rotation 2/5 with uniform intercept gives pooled cosine −1/4.

Step 1.2 [uses 1.1] In the graph of proper H-words, edges shift by one and append any legally available letter. Each state extends both ways by greed. A stationary finite-block law is a circulation, hence a mixture of uniform directed cycles. Let R be the maximum of Σ_a p_a² for the letter frequencies on a simple cycle. The invariant projection of each harmonic is its conditional mean given the invariant σ-field. Fourier orthogonality gives z=(q EΣ_a p_a²−1)/(q−1) using conditional letter frequencies p. Conditional block laws are circulations a.s., so convexity bounds EΣ p_a² by R, with equality on a maximizing cycle. Thus **C=−R/(1−R)** over all invariant laws, including rounded Σ. At larger block lengths the same cycle argument recovers the whole space of pools before DC deletion as the weak closure of mixtures of periodic pools (all fixed lags are recovered). This does not identify C with M.

Step 1.3 [uses 1.1] For a≥0, Σ_v a_v=1, put P_a(x)=Σ_v a_v T_v(x), with T_v(cos θ)=cos(vθ). Separating the compact convex hull of the moment curve from the open lower orthant below its minimax level gives
`M=min_ν max_v ∫Φ(vt)dν=max_a min_{−1≤x≤1} P_a(x) ≤ C ≤ −1/k.`
An optimal ν never charges 0 since deleting it strictly improves any negative value. Any optimal ν lives on the contacts of **every** optimal dual polynomial. Equivalently minimize c over real PSD Toeplitz matrices (r_|i−j|) indexed 0..H with r_0=1, r_v≤c. Indeed realize the Gram shift from vectors 0..H−1 to 1..H as an isometry, extend it to a unitary, and take the spectral law of vector 0. Symmetrization gives the converse. This is the unrestricted cosine SDP.

Step 1.4 [uses 1.2] If V=g[1..k], each residue strand mod g repeats a permutation of the q colors by the consecutive clique constraint. Hence discrete entropy is zero. For [k], Fejér's identity
`|Σ_{j=0}^k e(jt)|²=q+2Σ_{v=1}^k(q−v)Φ(vt)`
gives M=−1/k after normalization and likewise under dilation. The symmetric optimum for [k] is uniform on j/q, 1≤j≤k, by the zero set and Fourier inversion. Exactly φ(q)/k of this mass is lonely at 1/q. Indeed q consecutive points must be equally spaced and a nonunit numerator repeats a point. The coloring is unique only up to permutation.

Step 1.5 [uses 1.2] Otherwise some positive u−v with u,v∈V is absent (closure under positive differences forces all multiples of the least element up to H). Precolor positions H−u,H−v alike. Fill the other H-word positions in increasing order. Each has at most k−1 earlier neighbors because H is unavailable. All later precolored neighbors together forbid at most one additional letter because they have the same color. Thus the fill works and the resulting state branches.

Step 1.6 [uses 1.5] A sink strongly connected component without branching is a cycle. Every predecessor fan n−V along it uses k different colors, hence every successor fan n+V also does, since their pair differences coincide. Each cycle state therefore has just one incoming edge in the **whole graph**. Such a component is isolated. A branching state must consequently reach a branching sink. A stationary Markov chain positive on its edges has positive entropy (equivalently, concatenate two distinct return walks of equalized length).

Step 1.7 [uses 1.3,1.4,1.6] If M=−1/k the untrimmed pool of this chain is optimal and supported on finitely many dual contacts. Its first harmonic then has finite spectral support too. A monic polynomial annihilating these eigenvalues makes the next letter a deterministic function of finitely many past letters almost surely, impossible for the branching chain. Thus
**M=−1/k iff X has zero entropy iff V=g[1..k]**.


Step 1.8 [uses 1.3] For V={1,3,4,7}, the dual weights (1,2,2,1)/6 satisfy
`6(P_a+1/3)=4(x+1)(2x−1)²(2x²−1)².`
The 8-periodic word 01012323 is proper even with one unused color out of five. Its equal-letter probabilities at lags 0, ±2, other nonzero lags mod 8 are 1, 1/2, 0 respectively. After DC removal its masses at ±1/8, ±3/8 are each 1/6 and at 1/2 are 1/3. Thus M=C=−1/3. Every dual contact (also ±1/6) violates at least one 1/5 constraint, although L=1/5. **Every optimizer, including every optimal rounded coloring pool, gives G_{1/5} zero mass.** Conversely some invariant pool charges Gδ for δ=1/q whenever it exists. Round a rational witness a/P in lowest terms. The fundamental Fourier coefficient is nonzero since each quantization phase error is in [0,1/q), an open semicircle after centering the finite list. Thus maximum possible positive support on Gδ and optimization of the cosine objective are different questions.

## 2. A local test for linearization

Step 2.1 [uses 0.1] Normalize gcd V=1 by division, resetting H. In this section q≥2 is any palette size. On a proper word put d_v(i)=(f(i+v)−f(i)) mod q in [1,q−1]. For circular separation δ use real positive representatives in [δ,1−δ] and replace modulus q by 1. Define
`K_uv(i)=[d_u(i)+d_v(i+u)−d_v(i)−d_u(i+v)]/q`
in the letter convention. This integer belongs to {−1,0,1}. Call a word flat when all available K vanish. A linear rotation is flat, and rounding a rotation of separation 1/q preserves flatness since each edge lift equals floor(q(i+v)t)−floor(qit)−q floor(vt).

Step 2.2 [uses 2.1] Suppose a flat word exists on **0..4H**. Choose a signed walk W from 0 to 1 using ±V in [0,2H−1]. For H>1 walk from 0 to 1 mod H with positive V-steps, subtracting H immediately after any wrap. Such a walk exists by gcd one. For H=1 use +1. Let D(i) be the signed sum of lifts on i+W for i=0..2H−1, with negative steps reversing positive edges. Summing the squares with step v along W telescopes to
`D(i+v)−D(i)=d_v(i+1)−d_v(i)`
for i+v≤2H−1. Parallel equal steps commute tautologically. Therefore
`d_v(i)=c_v+Σ_{j=0}^{v−1}D(i+j)` for 0≤i≤2H−v,
where c_v∈qZ by endpoint telescoping mod q.

Step 2.3 [uses 2.2] Let I_v=[(1−c_v)/v,(q−1−c_v)/v]. For u,v walk by +u modulo u+v starting at 0, realizing each wrap by −v, until return. Each positive edge displacement of the potential with increments D is in u I_u and each negative one in −v I_v. Both total travel lengths agree, so the I's intersect pairwise. Intervals have a common α. Then t=α/q has d(vt)≥1/q. The identical proof with real representatives, c_v∈Z and endpoints δ,1−δ works for arbitrary 0<δ≤1/2. Thus **L(V) is exactly the largest flat-word separation on 4H+1 vertices**. This avoids any period search or asymptotic averaging.

Step 2.4 [uses 2.2] On a P-periodic word use D periodically. Its sum over one period is in qZ, so its mean gives the slope α with α/q=a/P. Conversely round any a/P witness. This proves the same-period equivalence after gcd normalization. On the full shift let cost be Σ_{u<v} K_uv(0)². Its minimum stationary expectation equals the minimum mean edge cost on the graph of length-2H words, with costs evaluated on the extended block. This equals the maximum β admitting potentials h with cost(e)≥β+h(head)−h(tail), by shortest paths after subtracting β. If L<1/q each 4H+1 block contains a defect, giving β≥1/(4H+1) by stationarity. If L≥1/q then β=0. The finite graph uses proper words and legal extensions only, assuming such a coloring exists.

Step 2.5 [uses 2.1–2.4] For circular δ>1/4 each unscaled circulation has absolute value ≤2−4δ<1, hence vanishes. Ordinary circular colorability at this separation forces linear colorability on Z and at a given period (gcd one). At δ=1/4 only a square running around the four equally spaced colors in cyclic order can fail. A proper 4-coloring avoiding all such squares suffices. The threshold is sharp even on Z. The word of Step 1.8 is proper for {1,3,4,5,7,9,11,12}, but Step 0.3 gives L=2/15. Here q is deliberately independent of k+1.

Step 2.6 [uses 2.4] Even with k=q−1, for every q≥4 put P=4 floor(q/2), V=[1..q] minus 2. The coloring f(i)=2 floor(i/4)+(i mod 2) on representatives 0..P−1 pairs vertices at distance 2. No speed is ±2 mod P. A unit numerator a has a signed inverse represented in [1,P/2] other than 2 and gives distance 1/P<1/q. For a nonunit its order divides P and is ≤P/2. Use this order as the speed unless it is 2, then use 4. Thus no a/P works and every P-periodic pool misses G_{1/q}. This is a fixed-period obstruction, not a counterexample on Z.

Step 2.7 [uses 2.2] Group-valued comparison. Constant edge residues b_v in an abelian group whose signed sum vanishes on every closed speed walk factor through a homomorphism Z→A (path independence). For A=Z/q this sees only j/q, which fails already on {1,3} at q=3 despite L=1/2. Likewise a totally unimodular matrix on k columns with one-dimensional real kernel has primitive kernel entries in {0,±1} by signed maximal minors of independent rows. It cannot specify a line of distinct positive speeds for k>1. These are precise restrictions on two direct encodings, not on all flow methods. Compare [Bienia et al.](https://www.sciencedirect.com/science/article/pii/S0095895697917706) and [Zhu on circular tensions](https://www.math.nsysu.edu.tw/~zhu/papers/circ/nov-2005.pdf).

Step 2.8 [uses 1.1,2.1–2.4] **The edge spectrum recovers exactly what pooling loses.** For any stationary proper coloring (including unrounded circular inputs), use normalized positive edge lifts Y_v=d_v/q in the letter case and Y_v=d_v in the circular case. Let S be the PSD matrix spectral measure of Y, with nth moment E[Y(n)Y(0)*], τ=tr S and B=dS/dτ. Put a_v(t)=e(vt)−1. The shift spectral theorem and the squared two-by-two minors identity give
`E Σ_{u<v} K_uv² = ∫ (||a||² tr B − a* B a) dτ.`
Indeed at each frequency a square acts on an amplitude y by a_u y_v−a_v y_u up to sign. Sum the squared moduli, then decompose B into positive rank-one terms. For gcd one the integral vanishes exactly when range B⊆span(a) τ-a.e. off 0. At 0 there is no constraint. Zero expectation means every square is flat a.s. by stationarity. Conversely a rotation with uniform intercept realizes zero. Thus the same criterion over **actual stationary laws on Σ** is equivalent to L≥1/q even before rounding. Arbitrary PSD matrices without coloring realizability do not suffice.

Step 2.9 [uses 1.1,2.8] On V=[3], the stationary 4-periodic words 0123 and 0132 have identical entire pooled measures, before and after DC deletion, since every equality indicator agrees. Their mean square costs are respectively 0 and 1 by direct substitution. Thus even all scalar pooled lags fail to decide flatness of a given law. This does not say that the common spectrum cannot occur for some flat realization.

## 3. Exact cosine values

Step 3.1 [uses 0.3,1.3] In the table t is a maximizer. The notation A(name) denotes an **isolated real algebraic coordinate**, defined in Steps 3.3–3.5 by a rational polynomial system and the named integer box in certificates/name.json. Brackets give short rational enclosures via floor(10^6 M), not decimal estimates used as proofs. The last column is omitted for simple fractions.

|name|L|t|M|floor(10^6 M)|
|---|---|---|---|---|
|EX_CONSEC_12|1/13|6/13|−1/12||
|EX_DOUBLES_12|1/13|6/13|−1/12||
|EX_TRIPLES_PLUS1_12|1/12|17/36|−1/11||
|EX_TWOGRID_ZERO|1/4|1/8|−1/3||
|EX_N12_CAP|1/12|5/12|−1/5||
|EX_N32_OUTLIER|3/91|5/91|A(EX_N32_OUTLIER)|−122665|
|EX_V6PP_12|9/41|20/41|A(EX_V6PP_12)|−299817|
|EX_ODDS_2N_12|1/2|1/2|−1||
|EX_COPRIME_POWERS_12|1/6|1/6|A(EX_COPRIME_POWERS_12)|−354412|
|EX_SQRT_GRIDS_4x4|2/17|1/17|A(EX_SQRT_GRIDS_4x4)|−139060|
|EX_COPRIME_1347|1/5|2/5|−1/3||
|RANDOM3 = 4,7,10|3/7|5/14|A(RANDOM3)|−900969|
|RANDOM5 = 3,8,10,12,14|4/11|5/11|A(RANDOM5)|−710115|
|RANDOM7 = 3,4,6,10,16,18,20|3/13|11/26|A(RANDOM7)|−313208|

Step 3.2 [uses 1.3,1.4,1.8] For triples plus 1 use Fejér on 3[11] and equal masses at (1+j/12)/3, j=1..11. For the two grids use Fejér on 2[3] and masses (2,1)/3 at (1/8,1/4). Odds use 1/2. For E12a put weights (303,154,576,427,308,208,213,154,414,24,51,168)/3000 in increasing speed order. Equal masses on the list (1,3,4,4,5)/12 have all moments −1/5. The polynomial 3000(P_a+1/5) divided by [x(1+2x)(4x²−3)]² is nonnegative by exact Bernstein subdivision in rational.py. These primal and dual certificates and Steps 1.4,1.8 give all rational rows.

Step 3.3 [uses 1.3] For each other row let h=1 except h=2 on random rows. Work on U={v/h: h divides v}, variable x=cos(2πht). The JSON fields A,n,e specify active speeds A⊂U, n support points, and e=1 when the last point is fixed at −1. Unknowns in order are (a_v for v∈A, m_1..m_n, x_1..x_{n−e}, c). Set P=Σ_A a_v T_v. The square system F, in order, is
`P(x_i)−c=0 (all i), P'(x_i)=0 (free i), Σ_i m_i T_v(x_i)−c=0 (v∈A), Σ_A a_v−1=0.`
Define A(name) to be the last coordinate of its unique root in the box centered at z/S with sup radius 10^38/S, S=10^82. Multiplication of the moment equations by a_v and summation forces Σ m_i=1 since c<0.

Step 3.4 [uses 3.3] cert.py uses only outward integer intervals at scale S. For the box X, center y, B=JSON.B/S it verifies ||I−B F'(X)||∞<1/2 by row sums and ||BF(y)||∞<radius/2. Hence x↦x−BF(x) contracts X into itself and B is invertible. The isolated root is algebraic. The checker verifies positive weights, distinct nodes in range, inactive moments <c, and nonnegativity of P−c on [−1,1]. Indeed divide by all exact squared free contact factors and the single endpoint factor when present. The remainder vanishes at the root by F. The interval quotient has nonnegative Bernstein coefficients after dyadic subdivision. The initial coefficients use the substitution x=2u−1 and multiplication by degree factorial. Each midpoint split uses positive common scaling. Floating point scouting supplied candidates only.

Step 3.5 [uses 3.4] When h=2 there is one odd speed r. Choose the lift of each x_i giving −sqrt((1+T_r(x_i))/2), possible by adding 1/2. Integer square roots certify the weighted inequality for RANDOM3 and RANDOM7. For RANDOM5 the moment equalities for 4,7 and 5,6 give, writing θ_i=arccos x_i and w_i=m_i sin(11θ_i/2)sin(θ_i/2), both Σ w_i=0 and Σ(1+2x_i)w_i=0 by cosine subtraction. The two distinct nodes force w_i=0, so 11θ_i∈2πZ. Choose t_i with 2t_i=θ_i/(2π) mod 1 and 11t_i integral. The odd speed 3 equals −8 mod 11, matching active speed 4 on U. Thus each c is achieved for the original V and its dual works there too.

## 4. Polynomial, degree and rank tests

Step 4.1 [uses 0.1] Fix odd prime p, p∤∏V, h=(p−1)/2, b=floor((p−1)/q), A={v^(−2) mod p: v∈V}, m=|A|. On the h nonzero squares X=a² the monic polynomial
`P(X)=∏_{z∈A,1≤j≤b}(X−z j²)=Σ_{i=0}^d c_i X^(d−i), d=mb<2h`
is nonzero precisely at 1/q witnesses a/p. If p divides a speed there is no such witness. The direct univariate degree certificate is d<h, giving ≥h−d signed-pair classes. With p=bq+1 and no merging, d=k b versus h=bq/2, failing for every k≥1 (m=k is a conditional assumption). For any h-point domain the threshold is sharp since X^h−1 vanishes here and multiplying by a monic factor realizes every larger degree. Within these products p=q+1 prime ≥5 and V=[1..p−2] gives b=1,d=h and no witness. With the same k and p, speeds 1+jp, 0≤j<k, give witnesses, despite the same *unmerged* degree. This is a ceiling on the direct leading-degree test only. Compare the distinct structured polynomial result in [Sungkawichai–Trakulthongchai](https://arxiv.org/abs/2604.23906).

Step 4.2 [uses 4.1] Let R=P mod (X^h−1). Multiplication by R in F_p[X]/(X^h−1) has rank exactly the number of witness pairs by evaluation at distinct roots. Equivalently the Vandermonde matrix with rows of degrees 0..h−1 and columns at the roots z j² has corank equal to this number (row corank h−rank). For d=h+s, no witness iff
`c_{s+1}=...=c_{h−1}=0 and c_{h+i}=−c_i for 0≤i≤s.`
Indeed R folds the coefficient list once. If the first nonzero middle coefficient is c_{s+r} then deg R=h−r and there are ≥r witness pairs. For W32, p=97 gives b=2, d=62, s=14, c_15=81 mod 97. Exactly one pair survives, ±3. This certifies the target without degree slack.

Step 4.3 [uses 4.1] There is a sharp structural theorem beyond direct degree. Take **any odd M with 2q<M≤3q**, no speed divisible by M. Work on U=(Z/M)^×/{±1} of size h and let m count distinct unit speed classes. Nonunits cannot hit ±1 or ±2 under unit multiplication. Each unit speed forbids exactly the edge {x,2x} with x its inverse. Multiplication by 2 consists of c=h/ℓ cycles of length ℓ=ord_U(2). For any m the exact minimum number of surviving **unit** pairs is
`h−min(h,2m,m+c floor(ℓ/2)).`
Indeed in a cycle r selected edges cover ≤min(ℓ,2r,r+floor(ℓ/2)) vertices. Take disjoint alternating edges across cycles first, then one edge at each remaining odd-cycle vertex, then arbitrary unused edges. The inverse classes lift to distinct integers with additional repetitions mod M if needed. Thus m<c ceil(ℓ/2) suffices uniformly and is sharp for this conductor. This counts unit witnesses only.

Step 4.4 [uses 4.3] For odd d≥5 take M=2^d−1, q=(M−1)/2. Then ℓ=d by size and c≥3. Indeed φ(M)≥sqrt(M) by the prime-power formula for odd M, and sqrt(2^d−1)>4d for d≥13 (check d=13 and step by two). For d=5,7,9,11 the cycle counts are 3,9,24,88. Every k=q−1 set with no multiples of M and
`ceil(h/2)≤m<c(d+1)/2`
has L≥1/q even though 2m≥h. The interval is nonempty. Pick m unit classes and fill out k with distinct arbitrary lifts, giving unbounded heights and k. The conclusion is the exact threshold inequality, not equality of L. This abstracts a modular witness test, without claiming priority over modular sieves.

## 5. Equivariant topology

Step 5.1 [uses 0.1] For q≥3 split each open bad set into arcs centered at j/v of radius 1/(qv). In a nonempty intersection distinct speeds have pairwise sums of arc lengths ≤1, so after lifting one arc each other has a unique intersecting lift. All intersections are contractible. Label an oriented overlap by the integer shifting the second center to the first lift. These labels form a cocycle. It is exact iff the union is proper. Indeed a missed point permits cutting and consistent lifts. Conversely consistent lifts would define a continuous section of R→T over the entire circle if the arcs covered it, impossible by winding. Thus vanishing of this class is **equivalent** to G_{1/q}≠∅. The component nerve has no higher homology by the nerve theorem, whereas the unsplit k-set nerve is always a simplex because of 0. The overlap labels require metric information.

Step 5.2 [uses 0.1] Consider based continuous maps F:T→T^k of degrees v_i satisfying F(t+1/q)=F(t)+V/q. Optionally require F(−t)=−F(t). For the pure rotation symmetry a lift has endpoint V/q on [0,1/q] since the increment is constant mod integers and its q-fold sum is V. In the reflection case the analogous endpoint on [0,1/(2q)] is V/(2q) by reflection. Thus the q-grid, respectively 2q-grid, is fixed. A path on that fundamental interval with the prescribed lifted endpoints extends by the symmetries and has the right degrees.

Step 5.3 [uses 5.2] Define J_v(x)={j mod q: d(x+jv/q)<1/q}. A fundamental path avoids simultaneous separation on every translate iff its J sets cover all q indices at each instant. Reflection preserves this property with j negated. An anchor is a speed divisible by q. Without an anchor the point 1/q already works. An anchor held at an integer guards all translates. With exactly one anchor and all others nonanchors, that anchor must pass 1/2 on the cyclic interval and also on the reflected half interval, so the others must be able to cover all indices simultaneously.

Step 5.4 [uses 5.3] For q≥5 the q−2 nonanchors can always guard all indices at a suitable configuration. If gcd(v,q)≥3, one coordinate selects a fiber of size ≥3, leaving at most q−3 individual indices for the others. Otherwise each nonanchor can select a pair, either an antipodal pair for gcd 2 or an edge of the q-cycle with step v^(−1) for a unit (choose its midpoint). Any first pair leaves a disjoint second pair since a cycle or perfect matching on q≥5 vertices has vertex-cover number ≥3. The rest select single indices as needed. For q=3 one unit cannot guard three. For q=4 the only failure is one unit and one gcd-2 speed, since a neighboring pair cannot complement an antipodal pair. Half-grid enumeration in topology.py tests these assertions.

Step 5.5 [uses 5.2–5.4] Assume no prescribed grid point works. For cyclic symmetry, if two anchors exist move one anchor to its integral endpoint while the other stays put, then move all other coordinates. With just one anchor, first arrange the other coordinates as in Step 5.4, move the anchor to its integral endpoint, then finish. For reflection symmetry, if an anchor has integral endpoint, use the same procedure with it. If all anchor endpoints are half-integers, the nonanchors at their final positions already guard all indices by the grid assumption. Move nonanchors first and anchors last. All moves are in the lifted coordinates and may reverse direction. Thus for **q≥5** the based equivariant degree data force a witness **iff** the corresponding grid has one. For q=3,4 the extra single-anchor impossibilities in Step 5.4 also force a witness. The deformations are equivariantly homotopic to the linear map by interpolating fundamental paths. This rules out a general proof from those data alone. It does not preserve geodesicity.

Step 5.6 [uses 5.5] In the single integral-anchor case, if each nonanchor endpoint is ≥1, choose guards in [0,1). All motions can then be nondecreasing, as in the other successful constructions. Compactness gives a strictly positive avoidance margin, so interpolation slightly toward Vt gives strictly increasing coordinate lifts, still avoiding. Hence even the component counts v_i need not rescue the argument. EX_V6PP_12 is a concrete reflection-grid failure. Here q is 13 and the only anchor is 13, with half-integral endpoint, so the nonanchor-first construction works and the linear curve itself has L=9/41.

## 6. Remaining bridge and replay

Step 6.1 [uses 2.3,2.4,2.8] The unresolved universal step is to construct a proper q=k+1 coloring of [0,4H] with zero circulation on every contained speed square for every normalized V, equivalently to rule out a positive cost potential of Step 2.4. Greedy extension alone omits these constraints. The cosine obstruction does not preclude a higher-order proof.

Step 6.2 [uses 0–5] Run ./reproduce.sh offline with Python 3.9+ and assertions enabled. It validates a temporary logical merge, reruns oracle.py and all integer/Fraction certificates. The JSON boxes and approximate inverse integers are proof inputs, with existence, uniqueness and signs independently checked. The table reports unrestricted M, not an enumeration of every coloring cycle for every large V.
