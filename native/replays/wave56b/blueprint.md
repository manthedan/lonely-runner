# Wave 56B · Multiplicative bands and delayed block tests

**Step 1** [scope]. Unaudited. For distinct positive real speeds write P(d) for the limiting proportion of t in [0,T] with every ||vt−α_v||>d as T→∞. L is supremal minimum distance. Unshifted means α_v=0. Integer speeds use uniform circle time. Bad intervals are closed, endpoints immaterial. Logs are natural unless indicated.

**Step 2** [1]. Means exist for finite Boolean combinations of interval tests. Continuous torus functions have time means by uniform trigonometric approximation, since a character has mean 1 exactly at integral relations and 0 otherwise. Each coordinate is uniform, so approximate near the finitely many endpoints from both sides. The same argument proves convergence of the means along rational approximations preserving all relations and eventually excluding each fixed nonrelation. Approximate inside the real kernel of a finite basis of the integral relations by Gaussian elimination, then clear denominators by common time rescaling. Strict order persists.

## THM_W56B_BANDS

**Step 3** [definition]. Let N→∞ through integers. Allow any finite set of positive integer labels v. Give the centers j/v a Boolean selector nonincreasing under divisibility of gcd(j,v), with mean α(v) over residues mod v. Require at most one selected label per center. Write M(U)=2∑_{v∈U}α(v)/N and assume M(all)≤A for fixed A>0. Cardinality and height are unrestricted. Intervals have radius 1/(Nv) at selected centers. Freeze selectors on restriction. Miss is measure outside the selected intervals.

**Step 4** [3, theorem]. There exist D>1, 0<η<1, c>0 and N₀ depending only on A such that for N≥N₀,

    sup_{B>0} M([B,DB]) ≤ 1+η implies miss ≥ c.
If sup_B M([B,2B])→0 then liminf miss ≥ exp(−limsup M(all)). The constants D, η, c and N₀ are existential. Step 18a also proves sharpness of the diffuse bound.

**Step 5** [3, THM_RETAINED_PAIRS Steps 1–2]. For v=ga,w=gb with g=gcd(v,w), set H=max(a,b), l=gab. Write P_vw(D) for the fraction among the g solutions of am−bj=D modulo (j,m)↦(j+v,m+w) passing both selectors. Put

    E_vw(n)=sup_{H/n≤T₀≤l, 0≤T≤T₀} |∑_{1≤D≤T}P_vw(D)−Tα(v)α(w)|/T₀.
The cited result gives ∑E_vw(n)=o(n²) when ∑α=O(n) and sup_d ∑_{v∈d[Cn]}α(v)=o_C(n) for each fixed C, where d is a positive integer and [x]={1,…,⌊x⌋}. Apply its self-separation implication by center uniqueness, then its prefix bound.

**Step 6** [5, thinning]. For ANY integer n with √N≤n=o(N), the original list satisfies ∑E_vw(n)=o(N²). Sample labels independently with probability p=n/N, keeping selectors fixed. Call a sample good if its total α-weight is ≤(A+2)n and each grid d[Jn] has sample weight ≤n/J, J=⌊(N/n)^(1/4)⌋.

**Step 7** [6]. Good probability tends to one uniformly even conditional on including any specified pair. For other labels a sum Z of sampled weights with mean μ satisfies E exp(Z)≤exp((e−1)μ) by convexity. This handles total weight (μ≤An/2, forced cost ≤2). A grid has μ≤pJn≤n/J³. Its failure probability is at most (exp((e−1)μ)−1)/(exp(n/J−2)−1) by Markov on exp(Z)−1. Sum the numerators using ∑_d μ_d≤pJn∑α=O_A(Jn²), since each label belongs to at most Jn grids. The sum of failure probabilities is o(1) as J→∞ and J≤N^(1/8).

**Step 8** [5–7]. Good samples satisfy Step 5 asymptotically, uniformly by choosing worst samples. The expected discrepancy sum on good samples (zero otherwise) is o(n²), and at least (1−o(1))p²∑E_vw(n) by nonnegativity, including diagonal terms. This proves Step 6 without a cardinality factor.

**Step 9** [8, averaging]. For a nonempty list V with minimum b and arbitrary lengths 0≤d_v≤2/(Nv), let X count selected centered intervals of those lengths. For finite unions F of arcs with #∂F=o(Nb),

    ∫_F X = |F| E X + o(1), uniformly over lengths and translations of F.
Choose n as in Step 6 with #∂F=o(nb) by letting N/n→∞ slowly. Replace each interval by one of radius 1/(nv) with weight c_v=nvd_v/2≤n/N. The resulting count Y has mean μ=E X≤A.

**Step 10** [9]. In ∫Y² the identical centers cost at most (n/N)μ. For distinct centers the line overlap trapezoid K(x) of the new intervals is even, nonincreasing for x≥0, supported in |x|≤(1/v+1/w)/n, bounded by 2/(n max(v,w)), of integral 4/(n²vw). Its support radius is <1/2 eventually. Positive signed separations are D/l with g representatives. Negative ones contribute equally by reflection.

**Step 11** [5,8,10]. With T₀=(a+b)/n∈[H/n,l] (here a,b are Step 5's reduced labels), partial summation replaces P_vw(D) by continuous density α(v)α(w) on both sides with total error ≤2g c_v c_w K(0) T₀ E_vw(n)=O(E_vw(n)/N²). Real prefix endpoints include the discrete-to-integral error. Main term gl c_v c_w α(v)α(w)∫K=vw α(v)α(w)d_v d_w. Hence Var Y=o(1). Moving each interval's mass bounds ∫_F X between the integrals of Y on the inner and outer 2/(n min V) neighborhoods of F. Both measures are |F|+o(1), proving Step 9 by Cauchy–Schwarz.

**Step 12** [9–11, THM_RETAINED_SIZE]. Suppose |F|→p>0 and M≤1+o(1). The portion of F missed by this list has positive lower limit. Otherwise pass to a subsequence where this portion tends to zero. For full lengths Step 9 forces M→1 and ∫_F |X−1|→0 by |X−1|=X−1+2·1_{X=0}. Fix 0<δ<1/2 and choose 0<h≤2/(N min V) with ∑α(v)min(vh,2/N)=δ by continuity.

**Step 13** [12]. For independent uniform t and u uniform in [h,2h], let K count real intervals containing exactly one of t,t+u. The cited change estimate gives E K≥2δ and E[K(K−1)]≤C_A δ(δ^(1/10000)+N^(−1/10000)). For each u, K=X(t)+X(t+u)−2Z(t+u/2) with centered lengths (2/(Nv)−u)_+ for Z. Step 9 on translated F gives E[1_F(t) K]=|F| E K+o(1).

**Step 14** [12–13]. On t,t+u∈F and both counts one, K is zero or two. The exceptional probability inside F tends to zero by Step 12, translation invariance and 2h #∂F=o(1). Thus 2pδ≤C_A δ^(1+1/10000) by K≤K(K−1)+1_{K=1}. Let δ decrease to zero. This proves Step 12, also trivial for empty lists.

**Step 15** [3–4]. If Step 4's first assertion fails take integral J→∞, N≥J, miss→0 and mass ≤1+1/J in every band of ratio J^(4Jm), m=⌈2A⌉+2. Mark speeds where cumulative mass first reaches each positive multiple of 1/2 up to the total. There are <m marks. For a common i∈{1,…,J} delete the collars J^i<max(v/x,x/v)≤J^(i+1) around all marks x. Some i costs ≤mA/J by summation. Merge intersecting inner bands [x/J^i,xJ^i]. Each merged band has ratio ≤J^(2Jm), hence mass ≤1+1/J. Each complementary interval has mass ≤1/2 since it contains no mark. With no marks take just the whole axis.

**Step 16** [12–15]. Group surviving labels by these bands and complementary intervals. Successive nonempty groups have gap ≥J: a surviving exterior point lies beyond the outer collar of the extreme mark, including when it is in a different merged band. The number of groups is bounded. Extract fixed group count and convergent prefix misses. The previous miss set has ≤2∑_{old} vα(v)≤AN max(old) boundary points. Thus Step 12 propagates positive limiting miss starting from the circle. Deletions cost o(1), a contradiction.

**Step 17** [9,15–16]. For dyadically vanishing mass use marks at multiples of any fixed ε∈(0,1), m=⌈A/ε⌉+2, and let J→∞ slowly so every merged band has mass o(1) by dyadic subdivision. Every group has mass ≤ε eventually. Step 9 and union bound give miss ≥∏(1−M_i)−o(1)≥exp(−M(all)/(1−ε))−o(1). Let ε↓0. This finishes Step 4.

## Consequences for unshifted speeds

**Step 18** [2–4,17]. Elect the smallest speed for each rational center. A smaller w competes iff v/gcd(j,v) divides w, so the selectors meet Step 3 and the union is unchanged. M(U)≤2|U|/N. The resulting raw count conditions extend to real speeds by Step 2: a finite list cannot acquire a new subset of ratio ≤D under sufficiently close approximation if its ratio was >D. Likewise for dyadic counts.

**Step 18a** [17–18, sharpness]. Take m=⌊AN/2⌋ and V={1,N,…,N^(m−1)}, N≥3, m≥1. The first selector retains all centers, subsequent ones exactly the numerators not divisible by N. Thus M=2(1+(m−1)(1−1/N))/N→A with every dyadic band of mass ≤2/N. The first m base-N digits of uniform time independently avoid 0 and N−1 with probability (1−2/N)^m, exactly the miss up to null endpoints. Its limit exp(−A) attains Step 17. In particular k=N=m realizes the sharp exp(−2) lower limit for unshifted dyadically sparse lists.

**Step 19** [18, A=2, N=k]. For all sufficiently large k distinct positive real speeds, at most (1+η)k/2 speeds in each [B,DB] implies P(1/k)≥c. A single gap >D works at EVERY r with |r/k−1/2|≤η/2. No external clearance floor enters. Any groups separated by such gaps also work if each meets this size cap.

**Step 20** [19]. Even (1/2+η/4)k arbitrary violations of consecutive ratio 1+C/k are allowed for fixed C>8 log(D)/η. A band contains at most 1 plus the violations plus log D/log(1+C/k) speeds. This answers Perarnau–Serra Problem 7 subject to audit. For dyadic counts o(k), every fixed a>0 gives liminf P(a/k)≥exp(−2a) by taking N=⌊k/a⌋ and A>2a. Hence kL→∞. This includes the Wave 43C packing example (at most two blocks per dyadic band by direct comparison).

**Step 21** [9,18–19, THM_GAIN55 only here]. One may extend the single-gap upper endpoint to 211/400. For 1/2+η/2≤r/k≤211/400, if no uniform constants work take k→∞ with gap→∞ and miss→0. Work first with integers. Slow miss at 1/k is >10^−14 by the cited floor. Its boundary size is ≤2k v_r. On the fast list M≤1−η, so Step 9 gives total miss ≥η·10^−14−o(1), a contradiction. Step 2 transfers strict gap conditions to reals. Increase D and decrease c for the combined interval. This covers r=⌈0.51834(k+1)⌉ eventually.

## THM_W56B_SHIFTED

**Step 22** [1–2, statement]. For k≥2000 split the ordered real speeds into eight consecutive blocks as equal in size as possible. Allow arbitrary fixed phases. Put

    B(k)=1+min_{m≥1 integer} k^(1/m) 6^m exp(m(1+8a(k))),  a(k)=bit length of ⌈2 log₂ k⌉−1.
If min(block i)/max(block i−2)≥2^34 B(k) for i=3,…,8, then P(1/k)>1/100.

**Step 23** [2,22]. For current block W and old prefix U through block i−2, i≥3, let F be the old good set, d=1/k, δ=1/1024, ε=δ/(2∑_U v). Relax each old radius to max(0,d−vε), omitting vacuous tests, obtaining F' of density ≤|F|+δ. Every translate of F by |s|≤ε lies in F' up to endpoints. If X counts current hits and Y is its uniform shift average over [−ε,ε], then E[1_F X]≤E[1_F' Y]≤2d|W|(|F|+δ)+√(Var Y)/2 by translation and Cauchy–Schwarz. Here |F| denotes time density.

**Step 24** [23, THM_W27A_UNIFORM_PARSEVAL part (a)]. For w,w' in W let l(w,w') be the least positive common integer multiple (∞ for irrational ratio). Nonconstant Fourier coefficients of each hit before smoothing have modulus ≤2d. Smoothing at frequency ξ multiplies by sinc(2πεξ), giving absolutely convergent series. Only common frequencies survive in the covariance. The sum of squared multipliers over nonzero multiples of finite l is ≤1/(2εl) by the cited periodization identity after scaling εl to the unit circle. Thus Var Y≤4d²∑_{W²}1/(2εl), with 1/∞=0.

**Step 25** [22–24, THM_W27A_GCD_SUM_ELEMENTARY]. In each rational-ratio class scale to distinct integers. The cited Γ₁ bound yields ∑_{W²}1/l≤|W|B(k)/min W by monotonicity and summing classes (singleton directly). Therefore Var Y/4≤d²(∑_U v)(∑_{W²}1/l)/δ≤2^−24.

**Step 26** [23–25]. Set q=251/1000≥2⌈k/8⌉/k. For prefix good densities S_i with S_{−1}=S_0=1, union bound after dropping only the immediately preceding block gives

    S_i≥S_{i−1}−q S_{i−2}−1_{i≥3}(qδ+2^−12).
The homogeneous history P with the same initial values is positive through eight with P_8=3720322001/200000000000 (exact recurrence replay). A residual at i enters S_8 with coefficient P_{7−i} by substitution, hence in [0,1]. So S_8≥P_8−6(qδ+2^−12)>1/100. This reproves the needed impulse identity directly.

**Step 27** [22,26]. Consecutive ratios ≥1+16 log(2^34 B(k))/k suffice eventually: there are at least k/8 ratio steps and log(1+x)≥x/2 for 0≤x≤1. Taking m=⌈√(log k/log log k)⌉ gives numerator O(√(log k log log k))=o(log k). The real-time conclusion need not hold on the first unit interval for unnormalized reals.

**Step 28** [26, FALSE_W56B_SEVEN]. Seven equal-block scalar tests with q=2/7 cannot by themselves force positivity even at zero error. The equality history stays positive through six, then gives −5/2401. Replace its last value by zero to obtain nonincreasing feasible survival numbers. This falsifies only the scalar implication.

## Position and replay

**Step 29** [context only]. [Perarnau–Serra v3 §§7.3,11](https://arxiv.org/pdf/2409.20160v3) name Barajas–Serra for ratio 2, Dubickas for eventual 22 log k/k above one and a window test, Czerwiński for a fast-tail relaxation. [Rosenfeld §8](https://arxiv.org/pdf/2509.14111) states (k+1)^(3e/(k+1)) in Corollary 10. Its displayed derivation chooses possibly nonintegral z in an integer theorem. We use none of these results. The [2026 shifted counterexamples](https://arxiv.org/abs/2609.23952) concern unrestricted lists.

**Step 30** [context only]. Earlier internal arguments in archive/legacy/fixed-height/scales.md and uniform-turnover/transfer.md already give speed cutoffs for almost covers and imply related middle-gap conclusions. The grid-or-band dichotomy in scale-mass/README.md also obstructs uniformly diverging ratio numerators: on g[Ak], at most εk speeds have index below εk and the others occupy boundedly many dyadic bands for fixed A,ε. No priority claim. Steps 6–17 treat all frozen selectors and effective mass, even on dense grids. Steps 23–26 combine the Wave 43C delay idea with Wave 27A smoothing for arbitrary shifts.

**Step 31** [replay]. verify.py checks finite identities and examples only. No simulation certifies an asymptotic quantifier, the cited inputs, or a numerical D. The full LRC and a constant numerator for arbitrary phases remain outside these proofs.
