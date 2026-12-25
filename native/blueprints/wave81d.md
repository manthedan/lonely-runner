# Wave 81D · Row tests for a heavy chart, packet spread and equality in the burst test

## THM_W81D_ROW · A local test with no speed-band hypothesis

Step 1 [THM_ADELIC_ATLAS, THM_W77D_SHEPP, THM_W78C_MASTER_REDUCTION, THM_AFFINE_TRACE]. Take ≤N distinct positive integer speeds, N→∞, on an atlas extraction.
Assume V almost covers at 1/N. In IIb-2 the centered charts have positive simultaneous miss, total mass <1/2 and at most one heavy chart.
Write G for the centered charts plus the part of the remainder tight on translated O(N)-term progressions, W for the translated-sparse rest
(THM_AFFINE_TRACE Step 3). Assume lim p_N(G)>0. This holds automatically for just the centered charts and a translated-sparse complement.
Let U be any one centered chart of step g. Write s=lim |U|/N, X=lim(1−p_N(U)), f(x,J) for its horizontal density on
(0,∞)×𝔸_f, x=v/(Ng), f_n(x)=∫_{den(J)=n} f(x,J)dJ, d=f₁ and d₂(x)=∫_{2K} f(x,J)dJ, K=Ẑ of mass one. Put η=∫d₂.
Suppose s>1/4 (automatic for X>1/2). We prove X≥r=√(4s−1) and the averaged Farey test of Step 5, with no denominator hypothesis.
For integral charts (all but o(N) speeds gj, height j/N tight), **2a Σ_{l≥1} d(la) ≥ r for a.e. 0<a<1.**
Furthermore X>1/2 is impossible if the chart is integral with j≤N up to o(N) exceptions (C=1), d and d₂ are nonincreasing
and for each prime p≤31 all but o(N) chart indices divisible by p have their quotient by p in the chart.
This includes all divisor-closed lists of height N with those two monotonicities, at arbitrary conductor. No monotonicity in J is needed.

Step 2 [1, THM_W80D_PARTIAL_SWEEP Steps 11–15, THM_AFFINE_PAIRS, INPUT_DISTINCT_UI]. Write c=lim |G|/N<1/2, b,h,B as in that sweep.
Use the same upper cut on both lists, internal W election of limiting mass m≤2−2c, and time t+u/(NB), 0≤u≤h.
The turnover b is continuous concave from 0 to b(h)=1. For any finite pattern of misses of restricted G of positive limiting probability
including 0, the squared gaps in b between those sites (append 1) sum to at least 3−2m≥4c−1 by the last-reaching-interval bound.
If Ng/B→∞ then the retained U is negligible by tightness away from x=0. Otherwise extract Ng/B→β finite. Tightness of x then leaves only o(N) labels of U above the upper cut J_N B since J_N→∞. U is read from its marked frame,
adding βux to the vertical error. Cylinder boundaries are null. Single-site and finite mesh arguments below use the limiting law.

Step 3 [2, THM_ADELIC_ATLAS Steps 4–7, OBJ_W81D_ROW]. The finite-pattern test holds for U alone with lower bound 4s−1.
Given its marked frame, at each site the other retained G hits with probability ≤2(c−s). Indeed apply chart independence and the conditional
outside first moment to the centered-sparse remainder, retaining the other translated pieces’ sublist indicators as marks, and bound other charts by full hits. At shifted time the U frame is invertibly
sheared with marks unchanged, so the same conditioning works. If U escaped, use no conditioning and prescribe all its sites as misses.
Start with any mesh of U misses containing 0. Delete the sites hit by others, charging energy 1 if 0 is lost. Otherwise the energy is
the probability that two independent uniforms in [0,1] have no surviving cut between them. For pairs initially separated, charge loss to deletion
of the first separating cut. Expected energy increases by at most 4(c−s), including loss of 0. Step 2 gives the assertion. Escape is thus impossible.
A dense mesh also rules out β=0 by freezing U on its positive-probability miss. Hence 0<β<∞. Also X≥r by Wave 80D Step 17.

Step 4 [3]. On a uniform u mesh of [0,h], total b-increment on U hits at right endpoints must be ≥r−o(1) almost surely.
Indeed shift the first miss to 0 by stationarity, using Step 3 for this fixed translated pattern. For each later miss its final mesh increment
is at least the original by concavity. Removing these increments leaves total gap length ≤hit weight plus one maximal increment ε.
Restoration increases squared gaps by ≤2ε. This also handles a single miss, and absence of misses is trivial.
Thus the same lower bound holds under any bounded absolutely continuous change of frame law at each mesh, without a common density bound.

Step 5 [4, LEM_ADELIC_ROW, LEM_ADELIC_SIEVE, THM_ADELIC_FAREY proof Steps 2–6]. Choose coprime positive integers i,j. Let M(δ,A) be the off-axis
mean of LEM_ADELIC_ROW Step 3 with first column (δ,A), valuations of i,j respectively. For a.e. δ>0 and every compact interval I⊂(j,∞),
**∫_I M(δ,A)dA ≥ r (|I|−βhδ)₊.**
Indeed sample the primitive column over any compact rectangle in δ>0,A>j, with the two finite valuation cutoffs and reciprocal-tail restriction
of THM_ADELIC_FAREY Step 2. This unfolding is absolutely continuous, with bounded primitive counts on compact rectangles by determinant spacing.
At mesh time u the column becomes (δ,A+βuδ), with the completion still uniform by shear (its horizontal coordinate stays fixed).
The central line can only lose hits as u grows, and its initial probability tends to zero by Farey Step 3.
Off-axis expected hits integrated over the rectangle converge to the integral of M(δ,A+βuδ) by Farey Steps 4–6:
the sheared rectangle lies in a fixed compact rectangle and the shear Jacobian is one, the same dominating bound applies, and the kernel converges
under the same cutoffs for each fixed mesh. Neither of those cutoff estimates requires zero miss.
Thus for each mesh the weighted sum of shifted M is ≥r−o(1) a.e. by the union bound, Step 4 and rectangle differentiation.
Take countably many meshes, integrate in A over I shortened at the right by βhδ, and use nonnegativity and weights summing to one.

Step 6 [5]. At i=j=1, M=δ⁻¹ Σ_n φ(n)⁻¹ ∫ f_n(x) Σ_{k≠0,(k,n)=1} 1{|Ax−k/n|<δ} dx.
When Σ_n n∫f_n/φ(n)<∞, send δ↓0 through good values. For fixed x,n each indicator integrates in A to ≤min(|I|,2δ/x),
and at most 2n(x max I+δ) terms occur. This dominates by a constant times the moment integrand.
The normalized integral tends to 2/x for k/(nx) interior to I and zero outside, ignoring countably many endpoints in x.
Substitute x=k/(nA) and differentiate in I. For a.e. 0<a<1 this gives
**2a Σ_n φ(n)⁻¹ Σ_{k≥1,(k,n)=1} f_n(ka/n) ≥ r**, including the integral case.

## THM_W81D_ROW · The unit-height exclusion

Step 7 [1, THM_W80A_UNIT_CELL_SURPLUS Steps 1–3, THM_W79A_PRIMITIVE_RAY_AND_CUSPS Step 4, THM_ADELIC_ATLAS Step 4].
Now C=1 with the prime predecessor property. Put ρ(J)=∏_{p≤31,p|J}(1−1/p). Internal winners require numerator avoiding those primes
by the predecessor property, giving mean packet hits ≤2∫ρf. Two selected primitive columns on the opposite-sign basis patch cost one excess packet.
For points (x,J),(y,I) in (0,1]×K use kernel K₀=(x+y−1)₊/(xy) times the indicator of coprime J,I. Thus
X ≤ 2∫ρf − ∬ K₀ f f. Indeed the basis density carries 1/ζ(2) and primitive-row conditioning cancels it. Distinct lines have pairwise independent
selections given the ordinary frame. This is a positive-miss use of the unit-cell calculation. The zero-miss extension hypotheses are unnecessary.
Step 8 [7, OBJ_W81D_ROW]. Write λ=37/50, w=(ρ−λ)₊. For any symmetric kernel 0≤A≤K₀ with degrees ≤w,
ff'≥1−(1−f)−(1−f') gives X ≤ 2λs − (2λ−1)η + 2∫w − ∬A, since ρ≤1/2 on even indices.
Here 2∫w−∬A < 96/1000. Exact certificate: n=120, S=10⁶, bins i=0,…,n−1 of width 1/n. Use
Kij=floor(S n(i+j−n)₊/(ij))/S (zero for ij=0), a lower bound by separate monotonicity. Take A=Kij times coprimality times F_i(J) F_j(I).
Start D_i=Pr(w>0). Repeat five times: t_i=ceil(S Σ_j Kij D_j/n)/S, F_i=floor(S min(1,w/t_i))/S (at t_i=0 take 1_{w>0}), D_i=∫F_i.
The replay checks final Σ_j Kij D_j/n≤t_i and the claimed bound using ∬A ≥ n⁻² Σ Kij[(1−71/10000)D_iD_j−Σ_{p≤31} D_{ip}D_{jp}],
D_{ip}=∫_{pK} F_i. Use the union bound and Σ_{p>31} p⁻²<71/10000 by summing through 1000 then integrating.
Step 9 [6,8, THM_W78A_HALF_EXTENSION]. For C=1 and 1/2≤t<1 the row test gives 2∫_t^1 d≥r log(1/t).
The half-extension void patch also gives 2∫_t^1 d≥r−1+log²(1/t)/ζ(2) by X≥r and its union bound, without assuming zero miss.
Suppose X>1/2 and d,d₂ nonincreasing. Put d*=d(1/2+), e=2d₂(1/2+)≤4η. Then d*≥r and
2s≥d*+r log 2 by integration over the two halves. Thus 2729/10000<s<1107/4000 using Step 8 and log 2>693/1000
(the ratio r/s increases below 1/2). Test integral bases with matrix rows (a,0),(z,1/a), a↓1/2 from above,
horizontal residue row (R,V) conditioned on R even and V a unit at primes through L. R is uniform with that parity there.
The primitive row on remaining primes differs from independent Haar by total variation ≤Σ_{p>L}1/p².
Columns (l,k) require 0<la≤1 and |alz+k+βula²|<a. Only l=1 enters. Choose az=1/2+2(a−1/2) up to an error <(a−1/2)/2 with a density. In time τ=βu/4 the possible hits
are intervals tending to successive unit cells [j−1,j] of the letters (1,−j), j≥1. Cell zero ends strictly before the origin.
For any finite list of cells, limiting probabilities of selection are e for odd j and 2d*−e for even j as L→∞ by the residue law.
Use successively shrinking a intervals with uniform density and extract the binary law through at least the first three cells
and all cells meeting the sweep plus one on either side. Indeed perturb the upper right entry to t near zero and lower right to (1+tz)/a, using compact patches
with densities. Only finitely many candidates occur by invertibility and nonzero vertical multiples miss strictly. Send t→0 first so cell zero
stays absent. At fixed a interval and L the means pass by L¹ approximation of f since a+kt and R+kV have bounded densities.
Use the single-column marginal of THM_ADELIC_ATLAS Step 4, without requiring joint independence of the selected cells.
Step 10 [3,9]. The first three cells are blank with probability ≥P=1−2d*−e>0 (bounds below). Condition on this event.
On any positive-probability resulting pattern put y_j equal to the b-mass of cell j, cutting at h and extending b constantly beyond.
The Euclidean norm of the b-masses of consecutive selected runs is ≥r. Indeed in finite patches realizing that pattern, any finite mesh
outside the closed selected cells with positive clearance, including 0, is missed. Apply Step 3 and refine these meshes up to the cell boundaries.
The uncovered portions have arbitrarily small mesh gaps. A final selected run uses the appended endpoint 1.
Step 11 [10]. Retain only the first even index in each run. Charge any further even index to the preceding odd index of at least its weight,
since the y_j decrease by concavity. The triangle inequality and conditional expectation give
r ≤ (Σ_{j even≥4} y_j²)^(1/2) + 2(e/P) Σ_{j odd≥5} y_j.
This convex bound is maximized on a uniform prefix of k cells since y is a mixture with weights k(y_k−y_{k+1}).
For s≤276/1000 use (b₀,r₀)=(276/1000,3/10), otherwise (1107/4000,8/25), so s≤b₀, r>r₀.
Set D=2b₀−693r₀/1000, E=(25/3)(37b₀/25+96/1000−1/2), z=E/(1−2D−E).
Then d*≤D, e≤E, 1−2D−E>0. For k≥4, [√floor((k−2)/2)+2z floor((k−3)/2)]/k < r₀.
The replay squares for k<100, and z+1/10<r₀ suffices thereafter. Shorter prefixes cost zero. This contradiction proves the exclusion.
Step 12 [6,7, EX_W81D_ROW]. The scalar obstruction is genuine. Take units mod 30 through N plus all indices through N/20.
Here s=91/300, winner mean 2(5/12+7/240)/ζ(2) by divisor closure and Wave 80D Step 18. Only primitive hits matter and there are at most two.
The two-unit overlap costs (2/ζ(2)−1)/9 by the primitive-row probabilities ∏_{p|30}(p−1)/(p+1). Pairs touching the prefix cost ≤1/400
since K₀≤1 and the two corner triangles have that total area. Thus X>1/2, 4s−1<1/4<X², yet d*=4/15<r.

## THM_W81D_SPREAD · A native-packet criterion for finite completion

Step 13 [THM_W80D_COMPLETION, OBJ_W81D_SPREAD]. Use its packet hypotheses with finite letter intensity, center intensity measure κ on packets C,
mass λ. Write M_p,m_p for maximum and minimum numerator valuations (finite a.e. by division). For D=∏p^a put
R_D(C)=∏_{p^a||D} p^{min(a,M_p−m_p)}, and R_T the increasing limit through T-supported D. Then H(D)≤∫R_D dκ.
Step 14 [13]. Fix p^a. Let F≥0 bounded be increasing under adding letters, unchanged by common p-division when all letters survive
and zero on the empty packet. Put G=p^{min(a,M_p−m_p)}F, also zero on empty. Write F',G' for evaluation after P_p.
Then G−G'≥p^{min(a,M_p)}(F−F') by equality when m_p>0 and decreasing spread otherwise.
For L_j=p^j∫_{M_p=j} F dκ one has p^j∫_{M_p=j}(F−F')dκ=L_j−L_{j−1}≥0, L_{−1}=0, by division invariance.
Integrate and telescope to obtain (1−1/p)∫G dκ ≥ Σ_{j≥0}p^{min(a,j)−j}(L_j−L_{j−1})
= (1−1/p)p^a∫_{M_p≥a}F dκ. Iterate over primes with other flag indicators and already inserted spread factors as F.
Step 15 [14]. Conversely if |C|≤K a.s., ∫R_D dκ≤(2^K−1)H(D). Indeed sum over all nonempty subsets A of letter indices.
For any valuation-difference test D′ let ν_b(D′)=∫Σ_{∅≠A⊆C} 1_{diff(A)∈D′} 1_{b divides every numerator in A} dκ.
Then ν_b(D′)=ν_1(D′)/b by P_b, since surviving subsets project bijectively and division preserves differences. Thus conditional on differences the common minima have independent Haar valuation laws.
Consequently D times the conditional probability of J_D on A is R_D(A). Sum and use J_D(A)≤J_D(C). This gives equivalence also at T.
For K=2 exactly H(D)=λ+∫_{|C|=2}(u−1)(v−1)dκ, where u,v are the products of the factors of R_D won strictly by each letter.
Indeed D times conditional J_D minus common-letter survival I_D is uv−(u+v−1) on pairs by inclusion-exclusion, zero on singletons.
Step 16 [14–15, THM_W79D_LCM, BARRIER_W80D_PRICE]. For a centered-grid sparse fixed-band [B,RB] almost cover with ordinary limiting burst Q,
κ{|C|≥2}≤R√(Q−1/3)/2 by the losing-letter bound and Wave 80D Step 7. Thus for α>1
H_T−λ ≤ (∫(R_T−1)^α dκ)^(1/α) (R√(Q−1/3)/2)^(1−1/α). Finite first spread moment alone suffices.
The exponent one for finiteness is sharp without coverage: Wave 80D's isolated prime pairs have K=2 and every smaller positive moment finite,
since pair intensity per type is w_p/(2p), w_p proportional to p⁻², and spread pq≤2p². Mixed centers vanish at fixed levels, with raw tails
bounded by the summable weights. Yet every T with Σ_{p∉T}1/p<∞ has infinite price. This test needs extra mark information beyond ordinary Q.

## THM_W81D_EXCURSIONS · The two-time burst minimum cannot occur at unit length

Step 17 [THM_W37A_TWO_TIME, EX_W81D_ENDPOINTS]. At m=2 and turnover 1/3 the two-time minimum 1/3 is attained by the card's exact law.
Suppose a stationary simple unit interval cover with product pairs attains it. Let Z count coverage, H={2,3,5,6,…}, h=1/6.
Equality forces Z(t),Z(t+h) never both in H for a.e. t, since the proof charges at most one endpoint there.
Jumps are isolated ±1 with no two at distance h by product pairs (same interval endpoints differ by 1).
Thus every excursion from {1,4} back to {1,4} through H lasts <h. These excursions partition the jumps.
Step 18 [17]. Charge pairs of jumps at distance <h weight 1 for opposite signs, 1/2 for like signs, counted in increasing time.
Total rate 3m²h=m by product pairs. An excursion of i up and j down jumps costs ij+[i(i−1)+j(j−1)]/4≥(i+j)/2
since i+j≥2 and |i−j|=0 or 3, with equality only for opposite pairs and same-sign triples
(four times the cost is (i+j)(i+j−1)+2ij).
Jump rate is 2m, so equality is forced and no close pair straddles excursions (exchange counts per unit length by stationarity).
Opposite pairs have rate 2m²h=4/3. Triple starts translate to triple ends one unit later and conversely by the separation just proved.
Step 19 [18]. The remaining intervals link into doubly infinite chains, matching each end with the start in its opposite pair.
Successive start spacings lie in (1−h,1+h). Total start density on dyadic segments tends a.s. to 2 by variance equal to mean and Borel–Cantelli.
Hence there are at most two chains since 3/(1+h)>2. Between excursions each chain contributes one and each triple zero or three,
so the count modulo three forces one chain. Its starts have rate ≤1/(1−h)=6/5 by counting on long segments, contradicting 4/3.
Thus some absolute ε>0 excludes centered-grid sparse almost covers with band ratio ≤1+ε and limiting Q≤1/3+ε.
Otherwise diagonalize on increasing grid tests, miss and Q with R↓1. Wave 80D Step 7 gives Q≥1/3+(2−m)², forcing m→2 and Q→1/3.
By THM_W79D_LCM and THM_W80D_COMPLETION the limit has product pairs. Replacing lengths in [1/R,1] by 1 changes a fixed-time count with probability O(R−1) by bounded intensity. INPUT_DISTINCT_UI gives uniform integrability of squared counts, transferring the quadratic-growth burst expectation to this unit cover, a contradiction. General zero-void splitting stays open.
