# Wave 79C — Exact Count Transport and Haar-Averaged Adelic Lattice Exclusion

Scope. Attack on OPEN_W77D_COUNT_JOIN at threshold c = 16049/10000 (Track 77A lift 0.752 -> 0.80245/k).
Outcome B (positive theorem, partial closure of I₃): we prove exact count-transport duality, exclude
Haar-averaged EX_W35A_ADELIC_LATTICE_ND (n=2, default box S=[0,m)), exclude all Poisson/compound-Poisson/ID
laws (lifting 81/50 to 42/25), independent sums with max_i Pr(X_i≥1)≤7/20, all K≥3 i.i.d. superpositions
of arbitrary 𝒟-laws, and all B≤3 bounded-multiplicity laws. A sub-Poisson all-orders moment barrier proves
the stated relaxation with q≥e^(−m) cannot reach c. The residual I₃ window remains OPEN_W79C_RESIDUAL_COUNT_JOIN.

## THM_W79C_COUNT_TRANSPORT

Step 1 [definitions, OBJ_W77D_VOID_BUDGET, OBJ_W79C_COUNT_TRANSPORT]. Let p=(p_k)_{k≥0} be a probability law
on ℤ_{≥0} with finite mean m=Σ_{k≥0} kp_k≥1 (finite or infinite support). Seek a coupling (X,1_A) with X~p,
Pr(A)=P, X≥1 on A, and E[X·1_A]=mP, equivalently 0≤a_k≤p_k (k≥1), Σ_{k≥1}a_k=P, Σ_{k≥1}(k−m)a_k=0.
Define P_max(p,1)=p_1 and, for m>1, P_max(p,m)=inf_{j∈ℤ, j>m} Σ_{1≤k<j}(j−k)p_k/(j−m).

Step 2 [1]. Exact duality and greedy attainment. For any feasible (a_k) and any j>m,
(j−m)P = Σ_{k≥1}(j−k)a_k ≤ Σ_{1≤k<j}(j−k)p_k, giving P≤P_max(p,m). At m=1, E[(X−1)1_A]=0 forces a_k=0
for k≥2, so P_max(p,1)=p_1. For m>1, if p_0=0 then Σ_{k≥1}(k−m)p_k=0 and a_k=p_k attains P=1=P_max(p,m)
(since Σ_{1≤k<j}(j−k)p_k−(j−m)=Σ_{k≥j}(k−j)p_k≥0, with equality in the limit as j→∞, requiring an infinite filling threshold for infinite support). If p_0>0, put r₀=⌊m⌋ and
S(r)=Σ_{k=1}^r(k−m)p_k. Since S(r₀)≤0 and lim_{r→∞}S(r)=mp₀>0, let j*≥r₀+1 be the first integer with
S(j*)≥0 (if S(r₀)=0, set a_k=p_k for 1≤k≤r₀ and 0 otherwise, attained at j=r₀+1). Otherwise set a_k=p_k
for 1≤k<j*, a_{j*}=−S(j*−1)/(j*−m)∈[0,p_{j*}], and a_k=0 for k>j*. Then Σ(k−m)a_k=0 and
(j*−m)Σa_k=Σ_{1≤k<j*}(j*−k)p_k, matching the j* bound. Scaling (a_k) realizes every P∈[0,P_max(p,m)].
The complement b_k=p_k−a_k automatically satisfies 0≤b_k≤p_k, Σb_k=q=1−P, and Σkb_k=mq.
The LP dual inf_{λ∈ℝ} Σ_{k≥1}p_k(1−λ(k−m))_+ equals P_max(p,m): λ<0 gives ≥(1−p₀)−λmp₀≥1−p₀,
λ=0 gives 1−p₀, and λ>0 substitutes t=m+1/λ∈(m,∞], minimizing a ratio of piecewise-linear functions whose
kinks lie at integers j>m. As an infimum of linear functionals in p, P_max(·,m) is concave at fixed m.

Step 3 [2, THM_W77D_THRESHOLD, THM_W77D_VOID_GAP, BARRIER_W77D_INJECTION]. Exact I₃ threshold equivalence.
Restrict to 1≤m≤c. At c=16049/10000, write s=2c−3=2098/10000 (4580/10000 < √s < 4581/10000). Anchor (A) at P=m+1−c is
2(m−1)−(m+1−c)²=s−(c−m)²≥0, holding iff m≥m_-(c)=c−√s∈(11468/10000,11469/10000). For packing (B)
with μ=53/100, e₀=461/10⁵, b=m−μ, the gap Q(m)=(m−1)(1−e₀/μ)+b²/2−b(m+1−c) is strictly concave
(m² coeff −1/2) and positive at both 11468/10000 and 153/100 (where b=1, above which (B) is inactive).
Since P≤P_max(p,m)≤1−p₀ automatically implies q≥p₀=Pr(X=0), for a window law p from 𝒟 some q makes I₃ feasible
with m+q≤c iff m∈[m_-(c),c] and P_max(p,m)≥m+1−c (take q=c−m since decreasing P relaxes both constraints). For prescribed q require 0≤q≤1, m+q≤c, anchor (A), packing (B) when active, and 1−q≤P_max(p,m). In particular j=2 forces
p₁≥(2−m)(m+1−c) (>4623/10000 at 11468/10000, peaking at (3−c)²/4 at m=26049/20000, 3951/10000 at c),
j=3 forces 2p₁+p₂≥(3−m)(m+1−c), and j→∞ forces p₀≤c−m.

## LEM_W79C_LATTICE_LIPSCHITZ

Step 4 [elementary]. Let Λ⊂ℝ² be unimodular and A,B⊂ℝ² bounded measurable; write N_A(t)=|(Λ+t)∩A| and
p₁(Λ,A)=Pr_{t∈ℝ²/Λ}(N_A(t)=1). Since {N_A=1}△{N_B=1}⊆{N_{A△B}≥1}, unfolding gives
|p₁(Λ,A)−p₁(Λ,B)|≤E[N_{A△B}]=Area(A△B). By translation invariance center squares as Q_s=[−s/2,s/2)² of area m=s² and rotate counterclockwise, ignoring null boundaries.
- Scaling: |p₁(Λ,R_θ(Q_s))−p₁(Λ,R_θ(Q_{s_c}))|≤|m−m_c|.
- Rotation by 0≤φ<π/2: four protruding triangles yield Area(R_φ(Q₁)△Q₁)=(cosφ+sinφ−1)²/(cosφ sinφ)
  =(1−tan(φ/2))²tanφ≤tanφ, so error ≤m_c tan|φ|.
- Stretch D=diag(λ,1/λ), λ≥1: writing M=R_{−θ}DR_θ=[[a,b],[b,d]] with a=λcos²θ+λ⁻¹sin²θ,
  d=λsin²θ+λ⁻¹cos²θ, b=−(λ−λ⁻¹)cosθ sinθ, volume preservation yields Area(D(R_θ(Q_{s_c}))△R_θ(Q_{s_c}))
  ≤2m_c(strip(a,b)+strip(b,d)), where strip(p,q)=Pr_{u∈[−1/2,1/2]²}(|pu₁+qu₂|>1/2) (exact closed form:
  order absolute coefficients p≥q≥0, then 0 if p+q≤1; (p−1)/p if q=0 or p−1≥q; else (p+q−1)²/(4pq)).

For radial cells with 0≤θ≤π/2 the strip sum is nondecreasing with λ≥1. Inversion swaps the diagonal entries. Put t=tanθ and B=|b|, treating the second row by t↦1/t.
For t≤λ both a and B increase and the strip formula is coordinatewise nondecreasing. For t>λ, a<1 and
(a−1)/B=(λ−t²)/((λ+1)t) has derivative (1+t²)/(t(λ+1)²)>0. In the triangular case the strip is (B/a)(1+(a−1)/B)²/4,
increasing since B/a=t(λ²−1)/(λ²+t²) increases. The zero and 1−1/B regimes agree at transitions. Axes follow by continuity.

## THM_W79C_LATTICE_EXCLUSION

Step 5 [3, THM_W35A_ADELIC_LATTICE, EX_W35A_ADELIC_LATTICE_ND]. Reduction to SL₂(ℝ)/SL₂(ℤ). At n=2 with default section S=[0,m),
the adelic coordinate satisfies n₀+c(v)∈ℤ̂ identically for all v∈ℤ², so X=|(w+gℤ²)∩([0,m)×[−1/2,1/2])|.
After centering by translation and applying diag(s⁻¹,s)∈SL₂(ℝ) (s=√m), X has the same Haar-averaged law as |(w+gℤ²)∩Q_s|. The fundamental domain
is x∈[−1/2,1/2], θ∈[0,π), y≥√(1−x²). Rotation R_{π/2} preserves Q_s (restricting θ∈[0,π/2)), and
reflection (X,Y)↦(−X,Y) maps (x,θ)↔(−x,π/2−θ), reducing to x∈[0,1/2], θ∈[0,π/2) with lattice basis
v₁=(r,0), v₂=(−xr,1/r), r=y^(−1/2)∈(0,(1−x²)^(−1/4}], and normalized Haar density
(12/π²) dx dy dθ/y² = (24/π²) r dx dr dθ.

Step 6 [4–5]. Certified upper bound on p₁(m). For r≤min(s/2, 1/(√2 s)) (hence all r≤1/2 for m∈[1,2]),
at most one horizontal lattice line (spacing H=1/r) hits R_θ(Q_s) and the middle chord length satisfies
L_mid=s/max(cosθ,sinθ)≥2r, giving exact p₁(Λ,Q_s)=r²sin(2θ) and Haar contribution 3/(16π²) (weight 3/(4π)).
For 1/2<r≤r_1line (2r_1line² m_c≤1), exact closed-form 1-line integration over d∈[0,H) gives p₁(r,θ,s_c).
For r_1line<r≤r_end=1075/1000 (r_end⁴≥4/3 exhausts the cap x₀=√(1−r⁻⁴)≥1/2; m_c r_end²≤2 ensures
w_⊥=s_c(cosθ+sinθ)<2H so at most 2 lines hit), d∈[w_⊥−H,H] uses exact 1-line integration and d∈[0,w_⊥−H]
uses central 180° symmetry p₁(−x,d)=p₁(−x,w_⊥−H−d) to integrate d∈[0,(w_⊥−H)/2] times 2, with exact
x-convolution of the 2-line hit-1 indicator in pure int arithmetic (SCALE=10⁷, shifts in {−S,0} since
a_i+L_i≤S and 0≤x≤S/2) and adaptive d-refinement. The lower estimate only guides refinement. The two-line range check is a regression.
Radial cells partition [1/2,r_end] at r_1line and 1 with stretch ≤max(r_c/r₀,r₁/r_c) on [r₀,r₁]. The cap starts at √(1−r⁻⁴), bounded below by rounding down at r₀≥1.
The contiguous tan(θ/2) cells from 0 to 1 enclose the quadrant using upper arctangent differences for widths and deviations. Thus geometry gives coverage, with wt≥1 only a diagnostic. Applying LEM_W79C_LATTICE_LIPSCHITZ over a 9-subinterval
cover of [11468/10000, 16049/10000] certifies p₁(m)<(2−m)(m+1−c) on every interval:
[2867/2500,23/20]: <4596/10000 vs 4623; [23/20,29/25]: <4616 vs 4633; [29/25,59/50]: <4641 vs 4662;
[59/50,61/50]: <4694 vs 4715; [61/50,129/100]: <4747 vs 4797; [129/100,139/100]: <4724 vs 4789;
[139/100,3/2]: <4433 vs 4475; [3/2,621/400]: <3939 vs 4240; [621/400,16049/10000]: <3758 vs 3951.
Combined with Step 3, EX_W35A_ADELIC_LATTICE_ND (n=2, default S=[0,m)) fails I₃ at c for all m≥1.

## THM_W79C_SUPERPOS_AND_MULT

Steps 7–9 assume finite mean m≥1, anchor P²≤2(m−1), P=Pr(A)=1−q, X≥1 on A and E[X·1_A]=mP.
Step 7 [3]. Independent superpositions. Let X=Σ_i X_i be a finite or countable sum of independent ℤ_{≥0}
random variables with s_i=Pr(X_i≥1)≤δ<1 and q_i=1−s_i. Since Σs_i≤m<∞ and −ln q_i≤s_i/(1−δ), p₀=∏q_i>0 and
p₁=Σ_i Pr(X_i=1)∏_{j≠i}q_j ≤ p₀ Σ_i s_i/(1−s_i). Writing t=−ln(1−s), (s/(1−s))/(−ln(1−s))=(e^t−1)/t
is strictly increasing on (0,∞), hence ≤θ(δ)=δ/((1−δ)(−ln(1−δ))) on [0,δ]. Summing gives
p₁≤θ(δ)(−p₀ ln p₀). For compound Poisson (hence all infinitely divisible laws on ℤ_{≥0}) with Lévy
measure Σλ_k δ_k, directly p₁=λ₁e^(−Σλ_k)≤−p₀ ln p₀ (θ=1). Since p₀≤q≤target−m and −u ln u increases
on [0,1/e] to global max 1/e (use endpoint only below 367/1000<1/e and global bound thereafter), adaptive rational bisection certifies: θ=1 => m+q≥42/25=1.68 (lifting
Wave 77D's 81/50); δ≤1/3 => m+q≥1611/1000; δ≤7/20 => m+q≥1606/1000 > 16049/10000.

Step 8 [3, THM_W35A_ADELIC_LATTICE]. All K≥3 i.i.d. superpositions in 𝒟. If X=Σ_{i=1}^K X_i for i.i.d. window counts of any Φ₁∈𝒟
(no g₃ or intensity cap, covering all n≥2 and bounded S of EX_W35A_ADELIC_LATTICE_ND), let u=Pr(X₁=0).
Then p₀=u^K≤1−P and p₁=K Pr(X₁=1)u^(K−1)≤p₀·K(p₀^(−1/K)−1). For p₀=0 use p₁=0 directly. Otherwise setting t=−ln p₀, K(e^(t/K)−1)=t(e^(t/K)−1)/(t/K)
decreases in K, so for all K≥3, p₁≤3(1−p₀^(1/3))p₀^(2/3)≤4/9 (attained at p₀=8/27, increasing on [0,8/27]).
Cell certification over [1,1618/1000] yields m+q≥1618/1000 > 16049/10000.

Step 9 [3]. Bounded multiplicity B≤3. If X∈{0,1,2,3} satisfies E[X]=m and E[X(X−1)]=m², then
2p₁+p₂=2(p₁+2p₂+3p₃)−(2p₂+6p₃)−p₂=m(2−m)−p₂≤m(2−m). By j=3 in Step 3, P≤m(2−m)/(3−m) for m<3,
giving m+q≥1+m/(3−m) (increasing on [1,3)). At m≥1139/1000 this gives ≥3000/1861>1611/1000; for
m<1139/1000, anchor (A) gives (m+1−1611/1000)²>2(m−1) (decreasing on [1,1139/1000], positive at 1139/1000).
Hence every B≤3 law in I₃ satisfies m+q≥1611/1000 > 16049/10000.

## LEM_W79C_EXCESS_FLOOR

Step 10 [THM_W41D_DIL_BOUND, THM_W35A_HARMONIC_COLLAPSE, THM_W77D_VOID_GAP]. For any Φ∈𝒟 with m>0
(no coverage assumed), the THM_W41D_DIL_BOUND Step 2 cell identities Y₀²=X₀(X₀−1)−Y₀,
X₀X_k−Y₀Y_k=(Y₀+Y_k+1)C_{0k}, and (Y₀+Y₁+1)C_{01}≤Y₀₁ hold identically, giving
T_k≤E(h)+k²(E(2h)−E(h)) and E(nh)≤(n+n²(n²−1)/12)E(2h) for n≥2. Setting h=1/2 (so 2h=1) and noting
m²E(n/2)=E[(X_{n/2}−1)_+]=mn/2−1+v(n/2)≥mn/2−1 yields E[(X_{[0,1)}−1)_+]≥(mn/2−1)/(n+n²(n²−1)/12)>0
whenever mn>2. Next, rescaling space by 1/L (intensity m₁=mL, L>1, a=41/100, aL<1) preserves exact pairs
and R_d invariance. Exact pairs give Var(X_[0,R))=mR, so either half-line is empty with probability at most 1/(mR) for every R. Thus successive gaps partition the line a.s., giving m²∫₀^∞ t f(t)dt=1 by stationarity without coverage.
For h=23/250, T₃≤9E(2h)−8E(h) on the rescaled law gives ∫₀¹(s−a)f_L≤∫₀¹w f_L≤C_D by the Wave 41D Section 3 shell bound,
where 5(w(s)−s+a)=9(2h−s)_+−8(h−s)_+−(h−|s−3h|)_+ is supported below one. Splitting 1−am₁=m₁²∫₀¹(s−a)f_L(s)ds+m₁²∫₁^∞(s−a)f_L(s)ds, the first term is at most
m₁²∫₀¹w(s)f_L(s)ds≤C_D m₁² (C_D=132761/10⁶, using only z_d≤z_e≤1 on [0,1]), and for s≥1 slope comparison
gives s−a≤((1−a)L/(L−1))(s−1/L), so the tail is at most ((1−a)L/(L−1))·m²∫_L^∞(t−1)f(t)dt≤((1−a)L/(L−1))v(1).
Hence v(1)≥((L−1)/((1−a)L))(1−amL−C_D(mL)²), giving ε(16049/10000)>4/10¹⁰ (L=100001/100000),
v(1)>36/1000 at m=11468/10000 (L=13/10), v(1)>15/1000 at m=13/10 (L=118/100), v(1)>2/1000 at m=15/10 (L=105/100).

## BARRIER_W79C_MOMENT_CEILING

Step 11 [3, BARRIER_W77D_INJECTION]. EX_W79C_SUBPOISSON_ATOM sets m=29/25, P=707/1250, q=543/1250,
p={0:4228/15625, 1:49039/93750, 3:5887/31250, 4:841/46875} (p₂=0). It satisfies E[(X)_r]=m^r for r=1,2,3,
E[(X)_4]<m^4, E[(X)_r]=0 for r≥5, anchor (A), packing (B), q≥e^(−m), and the greedy coupling with
m+q=1993/1250=1.5944<16049/10000. This defeats the I₀ relaxation with q≥e^(−m) and all these factorial upper bounds.

## OPEN_W79C_RESIDUAL_COUNT_JOIN

Step 12 [3, 6–11]. Every remaining feasible point of I₃ at m+q≤16049/10000 satisfies m∈[m_-(c),c),
ε(c)≤q≤c−m<4581/10000 (with Step 10 floor), P_max(p,m)≥m+1−c, B≥4, and is neither Poisson/compound-Poisson/ID,
nor an independent sum with max_i Pr(X_i≥1)≤7/20, nor a K≥3 i.i.d. superposition of any 𝒟-law, nor
EX_W35A_ADELIC_LATTICE_ND (n=2, default S=[0,m)). Other one-dimensional transverse sections S at n=2 remain untested. Non-product planar windows are separate from that family.
Higher dimensions and K=2 remain open in general. Excluding the residual points and realizing the Wave 77D Step 8 count X in 𝒟 would lift THM_EFFECTIVE_COVER
to 16049/10000 (universal ceiling 0.80245/k).

## Replay

verify.py (pure int/Fraction, zero floats/math/assert, strict AST clean) replays 334 oracle controls,
637 finite laws + 5 edge cases for THM_W79C_COUNT_TRANSPORT, EX_W79C_SUBPOISSON_ATOM, Wave 77D regressions,
the 9-subinterval SL₂(ℝ)/SL₂(ℤ) proof, adaptive θ(δ) and K≥3 certifications, B≤3, and Step 10 identities.
