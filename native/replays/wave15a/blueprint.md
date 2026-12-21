# Wave 15A | Quotient windows and translated progressions
Step 01 [uses OBJ_L_V, OBJ_P_N]. V has n distinct positive integers, δ=(1+η)/n, 0<η≤1/200, P=p_{1/δ}(V), [x]={1,...,⌊x⌋}. Take n≥3 and all asymptotics as n→∞. Letters are local to each section.
Step 02 [uses OBJ_BT_B3]. The pinned pair statistic B_T counts ordered distinct pairs of reduced height ≤T divided by n². Each first label has ≤T² partners, so fixed T never gives positive limiting mass.
Use T=λn for every fixed λ>0. The pinned owner card is THM_OWNER_B3_1003. No formula for its B_3 is pinned. Step 16 tests distinct winning triples directly.

## Barrier first | EX_W15A_TRANSLATED_FAREY
Step 03 [uses 01]. Let r→∞ through powers of two, s=r or 2^r, n=4rs, L_j=lcm([j]), M=n^7, D=n^10 L_r.
F={D u/d : d∈[r], u∈[s], gcd(u,d)=1}. Its size f=Σ_{d≤r} #{u≤s:(u,d)=1} lies in [rs/4,rs] by uniqueness and Σ_{k≥2}1/k²<3/4.
Step 04 [uses 03]. Optional padding B=∅ or the following compressed divisor cover. Given ANY function U(n)→∞, take z maximal with z≤√(log₂ n) and z!≤U(n), J=L_z, k=⌊√(Σ_{i≤z}1/i)⌋, E={h≤n:gcd(h,J)<k}, B=J[n/k] ∪ E.
J≤z!≤U(n), with log(z!)=o(log n). E misses all primes in [k,z] as factors. By periodicity its density is ≤J/n+∏_{k≤p≤z}(1−1/p)≤J/n+k/(Σ_{i≤z}1/i)=o(1), by the Euler product and telescoping.
Thus |B|=o(n). For each q≤n the padded version contains q itself or J q/gcd(q,J), a multiple of quotient ≤J.
Step 05 [uses 03,04]. Put m=n−f−|B|, A=M+[m], V=A ∪ B ∪ F. The three ranges are disjoint and gcd V=1. For fixed C≥15 the exact S_1(h) is
⌊(M+m)/h⌋−⌊M/h⌋ + |E∩hℕ| + ⌊n gcd(J,h)/(kh)⌋ + Σ_{(u,d) in F} 1_{h|D u/d, D u/d≤n^{C+4}},
omitting both padding terms when empty. The F term drops out for s=r by L_r≥2^{r−1} (THM_COPRIME_SHELLS Step 2). For s=2^r all speeds are polynomial since L_{2j}/L_j divides binom(2j,j) (each new prime power contributes a carry), hence L_r≤4^r.
Step 06 [uses 05, THM_PRIME_FIBERS]. S_1(h)≥⌊m/h⌋. Thus all hp≤n/4 pass with zero exceptional mass, and the full lower law holds since m≥2n/3 for large n. More than 51n/100 speeds are ≤n^C.
Even the padded witnesses of Step 04 have quotient o(W/n) at EVERY integral majority cutoff W for g=1. Any g≥2 divides ≤m/2+1+n−m<51n/100 speeds.
Step 07 [uses 02–05]. For T=n all F pairs count since reduced height ≤rs. No cross-block pair counts by separation by factors >n. No A pair counts since gcd≤m. Exactly
n² B_n=f(f−1)+e(e−1)+j(j−1)+2Σ_{h∈E,i≤j} 1_{Ji≤n gcd(h,Ji)}, where e=|E|, j=⌊n/k⌋ (both zero and sum empty without padding).
For every fixed λ>0, restricting F to u≤min(s,⌊4λs⌋) gives B_{λn}≫_λ1 by the same coprimality count.
Step 08 [uses 03–05]. Uniformly in g'≥1, A meets g'[H] in ≤1+mH/M since any intersection requires g'≥M/H. Let l=g'/gcd(D,g'), Z=D/gcd(D,g').
If D u/d ∈ g'[H], then ld|Zu with gcd(l,Z)=gcd(u,d)=1, so l|u and d|Z. Also Z≤l r H/u≤rH. Thus ≤s max_{Z≤rH} τ(Z) labels of F occur, τ the divisor count.
Step 09 [uses 08]. For s=r and H=n^α with fixed 1≤α<7 this is o(n) by τ(Z)=Z^{o(1)}. Replacing 7,10 by any larger fixed integer exponents separated by 3 extends the range accordingly (enlarge C too).
In fact for s=r and arbitrary fixed α>0, F alone always contributes o(n) at H=n^α. The A bound for unchanged M requires α<7.
Step 10 [uses 08]. For s=2^r and H=Kn (fixed K), pass to a subsequence with l→∞ or l bounded. In the first case l|u gives ≤rs/l. In the second discard u≤εs at cost εrs, then Z≤4lKr²/ε gives τ(Z)=o(r). Let ε↓0.
Thus both families have o(n) in every dilated linear box, excluding the majority-grid hypothesis of THM_MEDIANT_HYBRID at N≈n. The s=r case also excludes every n^{1+ε} box for 0<ε<6.
Step 11 [uses 04,06,09,10]. The padded set supplies q-multiples of quotient ≤U(n) for ALL q≤n with arbitrarily slowly diverging U. The sharp converse appears in Steps 38a–38c.
Step 12 [uses 05]. Put X(t)=number of hits at radius 1/n from A winning their center in V (least speed wins).
Step 13 [uses 12]. Take 2≤b≤√n, 1≤a<b coprime to b, 1≤d≤m/(2b), i≤m/2 positive. These triples i,i+ad,i+bd are distinct as triples by reduction.
If ||dt||≤1/(4bn) and ||(M+i)t||≤1/(4n), all three hit by the triangle inequality. The first event has length 1/(2bn) on ≤d+1 intervals. The second has density 1/(2n) with total clipping error ≤2(d+1)/M.
Step 14 [uses 05,13]. Any smaller competing speed shares at most n² centers with a given A speed (difference ≤m inside A, max B≤n²). Thus per triple loss ≤6n²/M by a union bound over labels and center arcs.
Step 15 [uses 13,14]. The surviving probability is ≫1/(bn²) per triple. Winning centers are automatically distinct. There are ≫n²/b triples per (a,b). Hence E binom(X,3)≫Σ_{2≤b≤√n} φ(b)/b²≫log n.
Step 16 [uses 03,15]. Indeed Σ_{b≤x}φ(b)≫x² by the coprime square count and symmetry, then partial summation. Independent marginal products sum to O(1). This divergence survives deleting o(n) labels since each deleted index spoils O(n/b) triples per (a,b).
Step 17 [uses 03,05, oracle]. Finite unpadded specialization r=s=2, M=50, D=128 gives V=[51,63]∪{64,128,256}, B_16=7/64, L=1/3 at 1/96, p_16=17215046792153139/141936461211184640. Exact center sweep gives E binom(X,3)=204329163738547613/479035556587748160.

## Shifted prime fibers | OBJ_W15A_QUOTIENT_WINDOW
Step 18 [uses OBJ_PRIME_FIBERS]. Fix arbitrary integer g≥1, v/g=a/b reduced, q≥1. Sample t=(k+ℓ/q+x)/g as in THM_PRIME_FIBERS Step 3, x uniform on [ρA,A], 0<ρ<1, 0<A<1.
Write Q=q/gcd(q,a), N=bQ, T=aAQ, U=Nδ, H_Q=φ(Q)/Q. With y uniform on [ρT,T], the hit probability is Σ_{j∈ℤ,(j,Q)=1} Pr(|j+y|≤U)/(NH_Q) by unfolding the grid. Since δ<1/2 at most one translate per residue contributes at each y.
Step 19 [uses 18]. For j≠0, extend y to [0,T] at cost 1/(1−ρ) and drop coprimality. Pairing ±j gives lengths w(j)=|[−T,T]∩[j−U,j+U]| for j>0.
w is nonincreasing there, Σ_{j≥1}w(j)≤∫_0^∞w(z)dz=2TU. Thus nonzero hits cost ≤2δ/((1−ρ)H_Q). They vanish if T+U<1.
Step 20 [uses 18]. j=0 requires Q=1 and v/g≤δ/(ρA). Its probability is ≤1/b. Define Z_g(q,Y)=Σ_{q|a, a/b≤Y}1/b. This uses physical height, without a numerator cutoff.
Step 21 [uses 18–20]. If >51n/100 speeds have b=1,a≤W, take ρ=1/1000, q≤n/2, A=1/(4qW). These speeds have T+U<1. If H_q≥199/200 then
P/((1−ρ)A) + Z_g(q,5000 qW/n) ≥ 1−(98/100)(201/200)/((1−ρ)H_q)>1/200
since H_Q≥H_q and sampling density ≤1/((1−ρ)A). This is pointwise even for unrestricted tails. With g=1, failure to find one multiple of quotient ≤5000 W/n gives P≫1/(qW).
Step 22 [uses THM_POLYNOMIAL_HEIGHT_MAJORITY, THM_PRIME_FIBERS]. Now take C,η from the pinned proof (C enlarged to ≥15), P<n^{−C−3}. Fix ANY such majority g,W with W≤n^C. Set R=2+log log(3h), X≤n/(4h), X≥(log n)².
Step 23 [uses 18–22]. With q=hp, ρ=1/1000 and COMMON A=1/(4hXW), for primes (log n)²≤p≤X mark those with Z_g(hp,5000 hXW/n)<1/1000. Their total log p/p weight is O(R³).
Step 24 [uses 23, THM_PRIME_FIBERS Steps 2–5]. Proof. The core is silent except j=0. For outsiders Q=1 use Step 19, charging all j=0 to Step 20. For Q>1 use the pinned full-[0,T] upper bounds divided by 1−ρ.
For a>n^{C+4} one has T≥n³. Otherwise p|a costs O(δR) summed per speed by Σ_{p|a}log p/p≤log a/(log n)² and H_Q^{-1}≪R.
Step 25 [uses 24]. For p∤a, max(T,U)=p h max(aA,bδ)/gcd(h,a). The intermediate range [1/2,exp(cR²)] costs O(δR³) per speed by prime weights and Step 19. Below it Q>1 is silent, above it the pinned Bonferroni bound is 2δ(501/500)/(1−ρ).
Sampled avoidance is ≤P/((1−ρ)A)≪n^{−2}. Thus for marked weight m' one has (1−O(1/n))m'≤[(98/100)(201/200)(501/500)/(1−ρ)+1/1000]m'+O(R³), proving Step 23.
Step 26 [uses 23–25, THM_PRIME_FIBERS Step 7]. Uniformly for X≥(log n)² exp(K R³), large absolute K, unmarked primes in [X exp(−K R³),X] have weight ≥1. Ignore b>2000n at cost ≤1/2000 per prime.
Remaining a≤2000n·5000 hXW/n≤n^{C+2} for large n. Each pays prime weight ≤(C+2)log n exp(KR³)/X. Therefore
Z_g(h,5000 hXW/n) ≥ X exp(−K R³)/(2000(C+2)log n). For each h this forces multiples down the whole range of heights, at the SAME g.
Step 27 [uses 21,26, THM_PRIME_FIBERS]. Each of these exclusions separately gives P≥n^{−C−3} for large n, also after any common integer division by Haar invariance.
(i) Some h≤n^{1−ε} divides ≤(n/h)n^{−γ} speeds (fixed 0<ε<1, γ>0). In particular max gcd of any r distinct speeds ≤n^{1−ε} with 2≤r≤n^{ε−γ}, taking h=⌊n^{1−ε}⌋+1 and slightly reducing exponents.
(ii) o(n/log n) multiples of a fixed h, including all-odd sets. (iii) Some prime 200≤p≤n/2 divides no speed, including P⁺≤n^{1−ε} by Bertrand for large n. (iv) Failure of Step 26 for every eligible normalization.
Step 28 [uses THM_POLYNOMIAL_HEIGHT_MAJORITY]. Also excluded is multiplicative energy ≥n^{2+γ} on every subset larger than 51n/100. On the normalized core each product has ≤max_{j≤n^{2C}}τ(j)=n^{o(1)} ordered representations.

## Linear collapse for translated progressions | THM_W15A_AFFINE_MAJORITY
Step 29 [uses 01, OBJ_W15A_OFFSET_MIXTURE]. Fix integer R≥1, 0<κ<1/2, W≥n. Suppose ≥(1/2+κ)n speeds belong to ≤R progressions M_i+g{0,...,⌊W⌋}, common integer step g≥1, arbitrary positive integer starts. The rest are unrestricted.
Step 30 [uses 29]. Take θ=κ/(1000R), η=θ. Use q uniform among integers in [θn,2θn] with H_q≥1−θ. There are ≫_θ n such q.
Indeed first restrict to numbers coprime to all primes ≤Y fixed. Conditional mean of Σ_{p|q,p>Y}1/p is ≤Σ_{j>Y}1/j²+o(1) by periodic counting for each p with error O_Y(1) in counts. Take Y large and use Markov.
Step 31 [uses 18,30]. Set ρ=θ, A=θ/(qW). The mixture has density ≪_θ W/n. Distinct reduced fractions ℓ/q have spacing ≥1/(4θ²n²)>max A, and each interval after lifting has density 1/(#q·φ(q)(1−θ)A).
Step 32 [uses 29]. Write M_i/g=c_i/b_i reduced. If M_i/g<W/θ and b_i<1/θ, the progression lies in (g/b_i)[2W/θ²]. If these progressions contain ≥κn/2 labels, one already gives ≥κn/(2R) in such a box. Otherwise discard them from the core.
Step 33 [uses 30–32]. A hit anywhere in progression i implies ||q M_i t||≤qδ+W qA≤5θ. When M_i/g≥W/θ, variation in x gives a uniform interval of length ≥1−θ, costing ≤10θ(1+1/(1−θ)).
For each retained progression outside this case b_i≥1/θ. Dropping the unit condition costs ≤1/(1−θ). Then kq+ℓ is uniform modulo b_i since b_i|g, costing ≤(10θ+1/b_i)/(1−θ). Total progression cost ≤24Rθ.
Step 34 [uses 19,20,31–33]. Remaining ≤(1−κ)n/2 speeds cost ≤(1−κ)(1+θ)/(1−θ)² on nonzero j, plus Z_g(q,4W/θ) on j=0. Hence unless Step 32 already gave a box,
C_θ · (W/n) P + average_q Z_g(q,4W/θ) ≥ κ/2 for a constant C_θ.
Step 35 [uses 20]. Fix K>0. Each speed contributing to Σ_{θn≤q≤n,H_q≥1−θ} Z_g(q,Kn) has a≤Knb. Its total over q is ≤b^{-1} #{i≤Kb/θ : i|a, φ(a/i)/(a/i)≥1−θ}. This is O_{K,θ}(1) and uniformly o(1) as b→∞.
Step 36 [uses 35]. Proof of decay. Put D=K/θ, choose Y with S=Σ_{p≤Y}1/p arbitrarily large. If primes ≤Y missing from a carry ≥S/2, then i avoids them all, giving ≤Db exp(−S/2)+O_Y(1) choices by periodicity.
Otherwise each eligible i must have Σ_{p≤Y,p|i}1/p≥S/2−log(1/(1−θ)), since Σ_{p|a/i}1/p≤log(1/(1−θ)). The sum over i≤Db of the left side is ≤Db Σ_{j≥2}1/j². Let b then S grow.
Step 37 [uses 30,32,34–36]. Assume W≤Cn for fixed C. Unless P≫_{κ,R,C}1 or Step 32 already succeeds, the sum of Z over q is ≫_θ n. Apply Step 35 with K=4C/θ.
Large b contribute arbitrarily little per speed. Bounded b each contribute O_{C,θ}(1), forcing ≫_{κ,R,C}n labels with bounded b and a≤Knb. Pigeonhole b to get ≥c'n in one (g/b)[C'n] with constants depending only on κ,R,C.
Step 38 [uses 30,32,34]. For W=n^{1+o(1)}, either P≫_θ n/W or a single g'[n^{1+o(1)}] contains n^{1−o(1)} labels. Indeed discard b>n² at negligible average cost, then τ(a)=n^{o(1)}. Total weight ≫n forces n^{1−o(1)} labels with b=n^{o(1)} by truncating at a constant times max τ(a), then pigeonholing.
Step 38a [uses 35,36]. Fix c,U>0. If Z_g(q,qU)≥c on ≥cn moduli q≤n, discard q<cn/4 and H_q<exp(−8/c). At least cn/2 remain since Σ_{q≤n} log(1/H_q)≤n Σ_{p}1/(p(p−1))≤n.
Use Steps 35–36 with K=U, lower endpoint c/4, log bound 8/c. Summing gives ≥c²n/2. Large b cost o(1) per speed uniformly, bounded b cost O(1) each. Hence some bounded b|g has ≫n speeds in (g/b)[O(n)].
Step 38b [uses 20]. Conversely suppose ≥c'n speeds in (g/b₀)[C'n], b₀|g, b₀≤B, B,C' fixed. Their reduced numerators a≤C'n have multiplicity ≤B and denominators ≤B. Fix 0<σ<1.
Let i be the part of a supported on primes ≤Y. Among integers a≤C'n the proportion with i<C' is ≤∏_{C'≤p≤Y}(1−1/p)+o(1). The mean of Σ_{p|a,p>Y}1/p is ≤Σ_{j>Y}1/j². Choose fixed Y large so i<C' or H_{a/i}<1−σ excludes <c'n/(4B) integers.
Step 38c [uses 38b]. Mean log i≤Σ_{p≤Y}log p/(p−1), so i>L excludes <c'n/(4B) more for large fixed L. Take q=a/i≤n. Each q accounts for ≤BL labels, hence ≫n different q have H_q≥1−σ and Z_g(q,qL)≥1/B.
Together with Step 11 this characterizes bounded-denominator linear concentration and shows that allowing ANY diverging quotient bound destroys the implication.
Step 39 [uses 05,09,10,21,26,37]. Apply with g=1, R=C=1, κ=1/8 to A. Both adversaries have P≫1. The shift tests the entire translated block as one event. The padded family passes all anchored small-quotient existence tests of Step 21 for the integral majority, even at q=1. At the Step 23 cutoff, hpJ≤5000hXW/n for every p≤X. Thus all primes are unmarked and Step 26 follows by the same prime count.
Step 40 [uses 06,07,16,39]. Barrier concerns necessary statistics only. Arbitrary polynomial-majority sets without translated structure remain open. No implication from the empirical pair cutoff to an unspecified owner norm is used.
