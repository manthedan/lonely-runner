# Wave 82C — K=1 Adelic Lattices Closed for All n ≥ 6 and Master Cubic Sweep (n = 4, 5)

Scope. Attack on OPEN_W81C_RESIDUAL_COUNT_JOIN at threshold c = 16049/10000. Outcome A/B (qualitative new object + two closures + relaxation barrier witnesses): introducing the unfolded primitive-vector antipodal void count OBJ_W82C_PRIMITIVE_VOID (Z_x) and a one-line master cubic sweep P_3^{(j)}(k)=k(k−j)(k−j−1)/j closes K=1 copies of EX_W35A_ADELIC_LATTICE_ND from I₃ at c for ALL n≥6 and ALL bounded measurable S⊂ℝ^{n−1} (shrinking open K=1 dimensions from {3,4,5,6,7} to {3,4,5}), while cutting >37.5% of n=4 ([14330,16049]/10⁴) and >75.2% of n=5 ([12600,16049]/10⁴) with zero enumeration. Exact rational primal witnesses at m=11469/10000 exhibit barriers for the tested single-window X (deg≤5) and degree-4 Z_x moment relaxations (without claiming global optimality beyond them).

## THM_W82C_K1_CUBIC_SWEEP

Step 1 [definitions, THM_W79C_COUNT_TRANSPORT]. For every integer j≥2 and k∈ℤ_{≥0}, set
P_3^{(j)}(k) = k(k−j)(k−j−1)/j = (j−1)k − (2(j−1)/j)(k)_2 + (1/j)(k)_3.
Check: P_3^{(j)}(0)=P_3^{(j)}(j)=P_3^{(j)}(j+1)=0; for k≥j+2 every factor is positive so P_3^{(j)}(k)>0; for 1≤k≤j−1 the exact algebraic identity P_3^{(j)}(k)−(j−k) = (j−k)²(k−1)/j ≥ 0 gives P_3^{(j)}(k)≥j−k. Hence for every law p on ℤ_{≥0} with E[X]=m, E[(X)_2]=m², and E[(X)_3]≤m³+e₃m²,
Σ_{1≤k<j}(j−k)p_k ≤ (j−1)m − (2(j−1)/j)m² + (1/j)(m³+e₃m²).

Step 2 [1, THM_W80C_K2_ADELIC_ALL_N, THM_W77D_THRESHOLD, BARRIER_W77D_INJECTION]. Take K=1 of EX_W35A_ADELIC_LATTICE_ND with any integer n≥3, m>0, and bounded measurable S⊂ℝ^{n−1} of volume m (B=S×[−1/2,1/2]). By THM_W80C_K2_ADELIC_ALL_N Step 9, E[(X)_3]≤m³+3(ζ(n−1)/ζ(n)−1)m². For fixed n=4,5,6 use the exact ratio upper bound e₃(n)=3(ζ_ub(n−1,40)/ζ_lb(n,40)−1), where ζ_lb(s,K)=Σ_{k=1}^K k^{−s} and ζ_ub(s,K)=ζ_lb(s,K)+1/((s−1)K^{s−1}); for all n≥7 use the manifestly nonincreasing bound e₃_mon(n)=3(Σ_{k=2}^{40}(k−1)/k^n + 1/((n−2)40^{n−2}))≤e₃_mon(7) (since ζ(n−1)/ζ(n)−1=(Σ_{k≥2}(k−1)/k^n)/ζ(n)<Σ_{k≥2}(k−1)/k^n). Comparing the Step 1 upper bound against I₃ transport (j−m)(m+1−c) via adaptive pure-Fraction cell certification (splitting to width 1/10000, bounding monotone terms at cell endpoints) excludes EX_W35A_ADELIC_LATTICE_ND from I₃ at c=16049/10000 for ALL bounded measurable S⊂ℝ^{n−1} on:
- n=4 (j=4): all m∈[14330/10000, c] (worst margin >7/10⁵; cuts 1719/10⁴ of [11468,16049]/10⁴);
- n=5 (j=3): all m∈[12600/10000, c] (worst margin >8/10⁶; cuts 3449/10⁴, >75.2% of [11468,16049]/10⁴);
- n=6 (j=3): all m∈[12150/10000, c] (worst margin >17/10⁵);
- all n≥7 (j=3): all m∈[11990/10000, c] (worst margin >15/10⁵).

## THM_W82C_K1_ADELIC_NGE6

Step 3 [definitions, THM_W35A_ADELIC_LATTICE, OBJ_W82C_PRIMITIVE_VOID]. Let n≥6, m∈[11468/10000, 12500/10000], S⊂ℝ^{n−1} bounded measurable of volume m, and B=S×[−1/2,1/2]⊂ℝ^n (vol m). Unfolding translation w∈ℝ^n/gℤ^n onto the unique hit x∈B gives
p₁ = E_g ∫_B 1((x+gℤ^n\{0})∩B=∅)dx = m·E_{x~Unif(B)}[Pr_g((gℤ^n\{0})∩(B−x)=∅)].
Define the origin-symmetric set U_x=(B−x)∪(x−B) of volume V_x=2m−v(x)=m(2−α_x), where v(x)=vol((B−x)∩(x−B))=vol(B∩(2x−B)) and α_x=v(x)/m∈[0,1]. Define the primitive-line void count
Z_x = (1/2)|gℤ^n_prim ∩ U_x| = |{L∈gℤ^n_prim/{±1} : L⊂U_x}| ∈ ℤ_{≥0}.
Since gℤ^n_prim∩(B−x)⊂(gℤ^n\{0})∩(B−x) and U_x=−U_x, we have (gℤ^n\{0})∩(B−x)=∅ ⇒ Z_x=0, hence p₁ ≤ m·E_x[Pr_g(Z_x=0)]. Furthermore, an elementary change of variables z=2x−y (x=(y+z)/2, dx=2^{−n}dz) gives
E_x[α_x] = (1/m²) ∫_B ∫_B 1_B(2x−y)dy dx = (1/(2^n m²)) ∫_B ∫_{ℝ^n} 1_B((y+z)/2)1_B(z)dz dy ≤ 2^{−n}.

Step 4 [3]. Exact full-rank moments and |supp|=3 reduction. Put μ_x = V_x/(2ζ(n)). For any 1≤k≤n−1, Möbius inversion on d_j=gcd(v_j) together with Rogers' full-rank integration formula (Rogers 1955, Acta Math. 94, 249–287, Thm. 1; E_g[Σ_{rk(W)=k} F(gW)]=∫F, absolute convergence since Σ|μ(d_j)|d_j^{−n}<∞ for n≥2) gives
E_g[Σ_{v₁,…,v_k∈ℤ^n_prim, rk(V)=k} ∏_{j=1}^k 1_{U_x}(gv_j)] = V_x^k / ζ(n)^k.
Hence (dividing by 2^k for ±1): E_g[Z_x]=μ_x; E_g[(Z_x)_2]=μ_x² (since distinct primitive vectors mod ±1 always have rank 2); E_g[(Z_x)_3]=μ_x³+R_2^{(3)}; and E_g[(Z_x)_4]=μ_x⁴+R_3^{(4)}+R_2^{(4)} (valid for all n≥5, so k=4≤n−1).
Partition R_3^{(4)} = R_3^{(4),supp=3} + R_3^{(4),supp=4} by the support size of the unique (mod ±1) primitive linear relation λ·(v₁,v₂,v₃,v₄)=0 (|supp|∈{3,4}, since pairwise independence precludes |supp|=2). For a codimension-one RREF matrix D with primitive normal relation λ, the sublattice index satisfies e_D|det D_{\widehat i}|=|λ_i| for every coordinate i (where D_{\widehat i} drops column i), so eliminating x_i yields Jacobian factor e_D^{−n}|det D_{\widehat i}|^{−n}=|λ_i|^{−n}. For |supp|=3, choose the unique zero entry j₀ (4 ways); the remaining 3 vectors have rank 2 and pairwise independence, while v_{j₀}∈ℤ^n_prim\span_ℚ(others). Applying Möbius inversion on (d₁,d₂,d₃,d₄)∈ℤ_{≥1}⁴, the RREF block form D'=diag(D,1) has e_{D'}=e_D and splits off ∫1_{U_x}(d_{j₀}y)dy = V_x/d_{j₀}^n. Writing the rank-2 relation as λ₁x₁+λ₂x₂+λ₃x₃=0 (all λ_j≠0), eliminating x_i gives bound V_x²/((d₁d₂d₃/d_i)^n|λ_i|^n), whose geometric mean over i∈{1,2,3} is V_x²/((d₁d₂d₃)^{2n/3}|λ₁λ₂λ₃|^{n/3}); thus Fubini/DCT holds unconditionally for all n≥4 (since 2n/3>1 and n/3>1). Summing μ(d_{j₀})d_{j₀}^{−n} gives 1/ζ(n), yielding
R_3^{(4),supp=3} = (1/16)·4·(V_x/ζ(n))·(8 R_2^{(3)}) = 4 μ_x R_2^{(3)}.

Step 5 [3–4]. Quartic polynomial family Q_r and convexity reduction. For integer r≥4 define
Q_r(k) = (k−1)(k−2)(k−r)(k−r−1)/(2r(r+1)) = 1 + c₁k + c₂(k)_2 + c₃(k)_3 + c₄(k)_4.
Clearly Q_r(0)=1, Q_r(1)=Q_r(2)=Q_r(r)=Q_r(r+1)=0, and Q_r(k)>0 on all remaining integers k≥0 (all 4 factors same sign for 3≤k≤r−1 and k≥r+2).
- For n=7 choose r=5: Q_5(k)=1−k+(1/2)(k)_2−(2/15)(k)_3+(1/60)(k)_4.
- For n=6 choose r=6: Q_6(k)=1−k+(1/2)(k)_2−(5/42)(k)_3+(1/84)(k)_4.
Writing f_r(u)=1+c₁u+c₂u²+c₃u³+c₄u⁴, exact checks verify: (i) f_r''(u)=12c₄u²+6c₃u+2c₂>0 for all u∈ℝ (negative discriminant), so f_r is globally strictly convex; (ii) f_r'(13/10)<0, so f_r is strictly decreasing on [0,13/10]; (iii) c₃+4c₄c<0, so for all μ_x≤m/ζ(n)<c the total |supp|=3 contribution (c₃+4c₄μ_x)R_2^{(3)} is nonpositive for all M≥1 and is discarded.
By convexity of f_r on [μ_max/2, μ_max] (μ_max=m/ζ(n)≤13/10), α_x∈[0,1], monotonicity of f_r, and E_x[α_x]≤2^{−n} from Step 3:
E_x[f_r(μ_x)] ≤ (1−2^{−n})f_r(μ_max) + 2^{−n}f_r(μ_max/2) ≤ (1−2^{−n})f_r(u_lb) + 2^{−n}f_r(u_lb/2)
for any u_lb≤μ_max (taking u_lb=m_lo/ζ_ub(n,30) on each cell [m_lo,m_hi]). Therefore
p₁ ≤ m·E_x[f_r(μ_x)] + m·c₄·(E_x[R_3^{(4),supp=4}] + E_x[R_2^{(4)}]).

Step 6 [4–5]. Bounds on R_3^{(4),supp=4} and R_2^{(4)}.
(a) Rank s=3, |supp|=4 (R_3^{(4),supp=4}): dropping gcd(v_j)=1, each D∈𝒟*_{3,4} maps injectively to a primitive ±λ∈(ℤ\{0})⁴ (normalize λ₁>0); by e_D|det D_{\widehat i}|=|λ_i|, eliminating a coordinate i attaining |λ_i|=M(λ)=‖λ‖_∞ gives factor M(λ)^{−n}. Exact pure-int enumeration gives counts 8 (M=1), 112 (M=2), 512 (M=3), 1280 (M=4), 2944 (M=5). Expanding 1_{U_x}(v_j)≤Σ_{s_j∈{±1}}1_B(x+s_jv_j) (substituting w_j=x+s_jv_j) turns λ·v=0 into Σ_{j=0}^4 c_j w_j=0 with w₀=x, c_j=λ_js_j (j≥1), c₀=−Σ_{j=1}^4 c_j. Averaging over x∈B (factor 1/m) and setting C=max_j|c_j| bounds each (λ,s)-term by (1/16)·m³/C^n (dropping 1_B(w_{i*}) for |c_{i*}|=C).
- Product refinement on B=S×[−1/2,1/2]: the 1D factor is (1/C)·Pr[|Σ_{j≠i*} c_j V_j|≤C] (V_j~Unif[−1,1] i.i.d.). Discretizing W_j=⌊B_d(a_jV_j+a_j)⌋∈{0,…,2a_jB_d−1} (a_j=|c_j|, S_a=Σa_j, k=len(rest)) gives |Σa_jV_j|≤C ⇒ B_d(S_a−C)−k+1≤ΣW_j≤B_d(S_a+C), yielding a strictly certified pure-int DP upper bound f₁D(c) (used at B_d=16 for n=6; sanity check on (−2,−1,0,1,2) exceeds exact 5/6).
- For C=1 (only (|c|)=(0,1,1,1,1), 1D factor 2/3): (n−1)D integral is ‖1_S*1_S‖₂². At n=7 use Beckner's sharp Young bound (4/(3√3))⁶ (zero Riesz, zero 1D bound on C≥2). At n=6 (d=5, odd!) the unit 5-ball cap volume ratio is the exact polynomial cap₅(u)=(15/8)∫_u^1(1−t²)²dt=1−(15/8)u+(5/4)u³−(3/8)u⁵, giving exact rational integrals via Riesz rearrangement / Brascamp–Lieb–Luttinger (Riesz 1930; Brascamp–Lieb–Luttinger 1974, J. Funct. Anal. 17, 227–237, Thm. 3.4; origin-symmetry of 1_{B₅} preserves all signs):
  - (0,1,1,1,1): ‖1_S*1_S‖₂²/m³ ≤ 5·2⁵∫₀¹u⁴cap₅(u)²du = 502/3003;
  - (0,1,1,2,2): 2⁵m^{−3}∫(1_S*1_S)(z)(1_S*1_S)(2z)dz ≤ 5·2⁵∫₀¹r⁴cap₅(r/2)cap₅(r)dr = 23735/48048 (times f₁D(c)/2⁶);
  - (1,1,2,2,2): 2⁵m^{−4}∫(1_S*1_S*1_S)(z)(1_S*1_S)(2z)dz ≤ m^{−2}h₃(0;B₅) = 5∫₀¹r⁴cap₅(r/2)dr = 159/512 (by Hardy–Littlewood rearrangement since h₃(z)≤h₃(0), times f₁D(c)/2⁶).
- Tail M≥6: tuples in (ℤ\{0})⁴ with λ₁>0 and max|λ_j|=M number ((2M)⁴−(2M−2)⁴)/2 = 8(M⁴−(M−1)⁴)≤32M³. With V_x³≤8m³ and factor 1/16, each M contributes ≤4(M⁴−(M−1)⁴)m³/M^n ≤ 16m³/M^{n−3}. Sum explicitly to M=49 (n=6, tail ≤16/(2·49²)) and M=39 (n=7, tail ≤16/(3·39³)).
(b) Rank s=2 (R_2^{(4)}): each D∈𝒟*_{2,4} maps bijectively to a GL₂(ℤ)-orbit C∈M_{2×4}(ℤ) with primitive row lattice, primitive columns (since v_j∈ℤ^n_prim), and pairwise linearly independent columns (v_i≠±v_j). Pick a pair J₀={j₀<j₁} (6 ways) attaining M=max|det C_{J₀}|≥1 and put (c_{j₀},c_{j₁}) in unique left-GL₂(ℤ) HNF [[a,b],[0,d]] (ad=M, 0≤b<d). Primitivity of c_{j₀} forces a=1, d=M; primitivity of c_{j₁} forces gcd(b,M)=1 (φ(M) matrices). Each remaining column p=A(α,β) satisfies |α|,|β|≤1, i.e. p∈A([−1,1]²)∩ℤ², a parallelogram of area 4M with boundary lattice points B=2gcd(2,0)+2gcd(2b,2M)=8 (B/2=4). By Pick's theorem |A([−1,1]²)∩ℤ²|=4M+5 exactly (verified for M≤15). Excluding 0,±(1,0),±(b,M) leaves 4M points, giving ≤6φ(M)·4M(4M−2)/16 = 3φ(M)M(2M−1) ≤ 6M³ per M (after 1/16). Exact pure-int deduplicated RREF enumeration gives 0 (M=1), 48 (M=2; cross-checked against brute force), 384 (M=3), 576 (M=4); undeduplicated primitive-line |det|≤M upper bounds (divided by 16) give 240 (M=5), 90 (M=6), 660 (M=7), 438 (M=8). Sum Pick bound to M=49 (n=6, tail ≤6/(2·49²)) and M=39 (n=7, tail ≤6/(3·39³)); multiply by V_x²≤4m².

Step 7 [2, 5–6, THM_W81C_K1_ADELIC_NGE8]. Pure-Fraction cell certification (step 10/10000) using valid ceiling upper bounds on r₃ and r₂ proves p₁<(2−m)(m+1−c) on:
- n=7: all m∈[11468,12500]/10⁴ (r₃≤5639/5000=11278/10⁴, r₂≤1717/10⁴, worst margin >3174/10⁵; zero Riesz, zero 1D bound!), overlapping Step 2's [11990,16049]/10⁴ by 510/10⁴;
- n=6: all m∈[11468,12200]/10⁴ (r₃≤16311/10⁴, r₂≤5517/10⁴, worst margin >526/10⁵), overlapping Step 2's [12150,16049]/10⁴ by 50/10⁴.
Combined with THM_W81C_K1_ADELIC_NGE8 (all n≥8), EX_W35A_ADELIC_LATTICE_ND fails I₃ at c=16049/10000 for ALL K=1, ALL n≥6, and ALL bounded measurable S⊂ℝ^{n−1}.

## BARRIER_W82C_K1_N345_CEILING

Step 8 [2, 4, THM_W81C_K1_ADELIC_NGE8]. Two exact rational primal witnesses at m=11469/10000 (where P=m+1−c=271/500, q=c−m=229/500, anchor 2(m−1)−P²=9/250000>0, and packing (B) Q(m)=16379673/10600000000>0) show the tested moment/unfolding relaxations do not exclude the remaining low-m windows of n∈{3,4,5} (no global optimality claim is made against other relaxations):
(a) EX_W82C_K1_MOMENT_BARRIER: contiguous 9-point law on {0,…,8} assigning 1/10⁵ to each of {2,5,6,7} and solving {0,1,3,4,8} for r∈{0,1,2,3,4} with E[X]=m, E[(X)_2]=m², E[(X)_3]=m³+(13/100)m² (below 3(ζ_lb(4,100)/ζ_ub(5,100)−1)m², hence below n=3,4 too), and E[(X)_4]=m⁴. All 9 weights are strictly positive; E[(X)_5]−m⁵ ≤ (5803/2500)m⁴ < (5120/2187)m⁴ (Beckner's M=1 parallelogram bound at n=5, strictly below n=3,4); anchor (A), packing (B), p₀≤q, and transport for ALL integers j≥2 hold strictly (checked directly for j=2..9, and for all j≥9 via the nondecreasing affine tail j(1−p₀−P)−m(1−P) since 1−p₀≥P; 2p₁≈10520/10⁴ rounded down, 2p₁+p₂>10520/10⁴>10043/10⁴).
(b) EX_W82C_ZX_N5_BARRIER: for n∈{3,4} the cited 4th-moment formula of Step 4 is outside its range (k=4≤n−1 fails), which is not claimed as a barrier against other estimates. At n=5, the same dimension-7 counting argument with n=5 exponents yields a bound on E_x[R_3^{(4),supp=4} + R_2^{(4)}] by r₃,₅m³+r₂,₅m². This cap exceeds 16 at m=11469/10000, admitting excess 4. The full fourth-moment excess also includes 4 mu_x R_2^{(3)}, zero in this relaxation since the third factorial moment equals mu_z^3. The exact 5-point law on {0,1,2,7,8} at μ_z=11059595/10⁷ with E[(Z_x)_r]=μ_z^r (r=1,2,3) and E[(Z_x)_4]=μ_z⁴+4 has all weights strictly positive, satisfies 0 < 2(1−μ_zζ(5)/m) < 1/32=2^{−5} strictly via 100-term ζ(5) brackets (in (17420/10⁸, 17422/10⁸)), and achieves m·p₀(Z_x) > 46994/10⁵ (m·p₀(Z_x)≈46994/10⁵ rounded down) > 2311901/5000000 = (2−m)(m+1−c).

## OPEN_W82C_RESIDUAL_COUNT_JOIN

Step 9 [2, 7, OPEN_W81C_RESIDUAL_COUNT_JOIN]. Updates OPEN_W81C_RESIDUAL_COUNT_JOIN: K=1 copies of EX_W35A_ADELIC_LATTICE_ND are now excluded from I₃ at c=16049/10000 for ALL n≥6 (and all bounded measurable S⊂ℝ^{n−1}), plus n=5 on m∈[12600,16049]/10⁴ and n=4 on m∈[14330,16049]/10⁴. Inheriting m_-(c)=c−√(2c−3) from OPEN_W81C_RESIDUAL_COUNT_JOIN, remaining open K=1 adelic lattice windows are: n=3 (m∈[m_-(c), c)), n=4 (m∈[m_-(c), 14330/10⁴)), and n=5 (m∈[m_-(c), 12600/10⁴)). All other Wave 81C residual count laws (B=4 in [m_-(c),14244/10⁴), variable-length B=4 <14354/10⁴, EX_W80C_PERTURBED_SUBPOISSON, heavy-tail K=2, unequal independent sums, non-product planar windows, non-interval S at n=2) and the Step 8 realization gap of THM_W81C_ZERO_TSPLIT_BRIDGE remain unchanged.

## Replay

verify.py (pure int/Fraction, zero floats/math/assert, strict AST clean) replays 334 oracle controls, P_3^{(j)} algebraic factorization and adaptive cell certifications (n=4,5,6 and monotone n≥7), exact B_5 polynomial integrals (502/3003, 159/512, 23735/48048), Q_5/Q_6 convexity/monotonicity/|supp|=3 checks, exact r₃ |supp|=4 (8,112,512,1280,2944) and a=1 HNF r₂ (0,48,384,576) plus primitive-line counts (240,90,660,438), Pick 4M+5 (M≤15), discrete 1D DP bound (B_d=16), ceiling-bounded n=7 and n=6 Z_x cell certifications, and both m=11469/10000 barrier witnesses (including 100-term ζ(5) bracket, anchor/packing, all j≥2 transport with affine tail, and n=5 fourth-moment counting bound).
