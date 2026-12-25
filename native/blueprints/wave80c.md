# Wave 80C — Sliding-Window Contiguous Support, Barriers, and K=2 / B=4 Closure

Scope. Attack on OPEN_W79C_RESIDUAL_COUNT_JOIN at threshold c = 16049/10000. Outcome B (partial closure +
sharp barriers): continuous sliding-window ±1 jumps kill EX_W79C_SUBPOISSON_ATOM inside 𝒟 and force
p₀,p₁,p₂,p₃,p₄>0 for every surviving law; discrete 2-gate matching and perturbed sub-Poisson atoms prove
sharp barriers against closing I₃ from those invariants alone; a one-line cubic identity closes K=2 i.i.d.
superpositions up to E[(X₁)_3]≤(147/50)m₁³ (separating K=2 from K=1 at E[(X)_3]≤m³), closes K=2 with B₁≤3
(total B≤6), and excludes K=2 copies of EX_W35A_ADELIC_LATTICE_ND for all n≥3 (arbitrary bounded measurable S)
and n=2 (default S=[0,m/2)); B=4 shrinks to m<15556/10000.

## THM_W80C_CONTIGUOUS_SUPPORT

Step 1 [definitions, OBJ_W80C_SLIDING_WINDOW, THM_W35A_HARMONIC_COLLAPSE]. Let Φ be a stationary simple point
process on ℝ (or ℝ×ℤ̂ projected to ℝ) with finite intensity m>0 and exact pair measure α^(2)=m² dx₁ dx₂
(automatic for every Φ∈𝒟). Write N(I)=Φ(I) and X(t)=N((t,t+1]) (càdlàg). Since α^(2)({|x₂−x₁|=1})=0, a.s. no
two points lie at exact distance 1, so every jump of X(t) is +1 (point entering at t+1) or −1 (point departing
at t). Moreover Var(N([0,T)))=mT for all T>0, so by Chebyshev and Borel–Cantelli lim_{j→∞} N([0,2^j))/2^j = m
a.s. (no ergodicity assumed), and E[(X(0)−X(1))²] = 2 Var(X(0)) = 2m.

Step 2 [1]. Contiguous support (no gaps). Let p_k=Pr(X(0)=k). For any integer k≥m, if p_{≥k+1}>0, then on
{X(0)≥k+1} we have lim N([0,2^j))/2^j = m < k+1 a.s., so a.s. some t>0 has X(t)≤k. Because X is càdlàg with
only ±1 jumps at discrete times, X must occupy {k} on a nonempty open interval, giving E[Leb({t>0: X(t)=k})]>0;
by stationarity and Fubini, p_k>0. This includes k=m integral, since staying above m contradicts the dyadic limit. Symmetrically, if k≤m and p_{≤k−1}>0, then p_k>0. Hence supp(X(0)) is a
contiguous subset of ℤ_{≥0} containing m (if m∈ℤ) or {⌊m⌋,⌈m⌉} (if m∉ℤ). In particular EX_W79C_SUBPOISSON_ATOM
(p₂=0 with p₀,p₁,p₃,p₄>0) cannot arise from any such process, hence not from any Φ∈𝒟.

Step 3 [1–2]. Exact pair-transition floors. Let r_k be the expected rate per unit time of maximal visits
(entries) of X(t) into {k}, and c_k the rate of maximal visits entered from k−1 and exited to k+1 (up-crossings).
Alternating excursions between {X≤k−1} and {X≥k+1} imply down-crossing visits (k+1→k→k−1) have the same rate
c_k. Every up-crossing visit (t₀,t₁) of length ≤δ>0 maps injectively to an ordered pair of distinct points
(y₀,y₁)=(t₀+1,t₁+1) with 0<y₁−y₀≤δ (expected count m²δ for t₀∈[0,1)); every short down-crossing visit maps
injectively to (x₀,x₁)=(t₀,t₁) with 0<x₁−x₀≤δ (expected count m²δ). Charge the two directions separately, allowing the same pair in both counts. Thus by Campbell/mass
transport p_k ≥ δ(2c_k−2m²δ)_+ for all δ>0. Taking δ=c_k/(2m²) gives p_k ≥ c_k²/(2m²) for all m>0 and k≥1 (no
δ<1 restriction needed). For general (including non-crossing) visits of length ≤δ<1, entry and exit come from
distinct points in four cases: (p−1,q−1) and (p,q) with q−p∈(0,δ], (p,q−1) with q−p∈(1,1+δ], and (p−1,q) with
p−q∈[1−δ,1), total rate ≤4m²δ. Thus p_k ≥ r_k²/(16m²) whenever r_k/(8m²)<1 (automatic for m≥1 since r_k≤2m).

Step 4 [1, 3]. Quantitative p₂ lower bounds.
(a) Bounded multiplicity B=4 (X∈{0,1,2,3,4}): {X(0)≤1, X(1)≥3} forces an up-crossing visit to {2} starting in
(0,1), and symmetrically for down-crossings, so Pr(opp)≤2c₂. On {0,…,4}², (x₀−x₁)²≤1+15·1_{opp}+3·(1_{x₀=2}+
1_{x₁=2}), giving 2m≤1+30c₂+6p₂. For m∈[11468/10000,16049/10000], (2m−1−6p₂)/m=2−(1+6p₂)/m increases in m,
certifying p₂≥(c₂/m)²/2≥7/10000 (assuming p₂<7/10000 gives c₂/m≥(2m_-−1−42/10⁴)/(30m_-), contradiction).
(b) EX_W79C_SUBPOISSON_ATOM (p₂=0, m=29/25, p₄=841/46875): on {0,1,3,4}², (x₀−x₁)²≤1+8·1_{opp}+7·(1_{(0,4)}+
1_{(4,0)}), giving 2m≤1+16c₂+14p₄, hence c₂>66/1000 and p₂≥c₂²/(2m²)>16/10000, contradicting p₂=0.
(c) Unbounded support, 1<m<3: for integer T with d₁=(m−1)(T−1)−1>0 and d₂=(3−m)T−m>0, X(t)≤1 on [0,T] gives
N([1,T))≤T, while X(t)≥3 on [0,T] gives N([0,T+1))≥3T. By Cantelli's one-sided bound on Var(N([1,T)))=m(T−1)
and Var(N([0,T+1)))=m(T+1), r₂≥(1−p₂−P_a(T)−P_b(T))_+/T, certifying p₂≥3/10⁶ at m=11468/10000 (T=41),
p₂≥39/10⁷ at m=29/25 (T=37), and p₂≥54/10⁶ at m=16049/10000 (T=10).

## BARRIER_W80C_TWO_GATE_AND_PERTURB

Step 5 [2–4, THM_W79C_COUNT_TRANSPORT, BARRIER_W79C_MOMENT_CEILING]. Two sharp barriers show what fails:
(a) EX_W80C_DISCRETE_2GATE_ATOM exhibits an exact symmetric law (A,B)=^d(B,A) on {0,1,2,3}² with
A+B~EX_W79C_SUBPOISSON_ATOM, E[A]=E[B]=m₁=29/50, E[A(A−1)]=E[B(B−1)]=E[AB]=m₁², E[(A)_3]=m₁³, and E[(A)_r]=0
for r≥4 (plus a second-order realization (E[(A)_3]=34481/125000≠m₁³) with Pr(4,0)=Pr(0,4)=p₄/2 and Pr(2,1)=m²/16). Thus discrete 2-gate moment
matching cannot kill EX_W79C_SUBPOISSON_ATOM; continuous ±1 jumps are needed.
(b) EX_W80C_PERTURBED_SUBPOISSON moves EX_W79C_SUBPOISSON_ATOM along the exact r=1,2,3 moment line at m=29/25
to p₄=p₄,min+(1/20)(p₄,max−p₄,min) (p₄,min=(m³−m²)/12, p₄,max=m⁴/24). It is strictly positive on {0,1,2,3,4}
with p₂>172/10000 (>24× the Step 4(a) floor 7/10000), satisfies E[(X)_r]=m^r (r=1,2,3), E[(X)_4]<m⁴, E[(X)_r]=0
(r≥5), anchor (A), packing (B), q≥e^(−m), and greedy coupling with m+q<1595/1000<16049/10000. Contiguous
support, crossing-rate floor, and all-orders sub-Poisson moments still cannot close I₃.

## THM_W80C_K2_EXCLUSION

Step 6 [definitions, THM_W79C_COUNT_TRANSPORT]. Let X=X₁+X₂ for i.i.d. window counts X₁,X₂ of any Φ₁∈𝒟
(mean m₁=m/2, E[(X₁)_2]=m₁², u_k=Pr(X₁=k), so p₀=u₀², p₁=2u₀u₁). Cubic identity: for every α∈[0,2] and
k∈ℤ_{≥0}, Q_α(k)=(k−3)(k−4)((2−α)k+α)/12 satisfies Q_α(0)=α, Q_α(1)=1, Q_α(2)=(4−α)/6>0, Q_α(3)=Q_α(4)=0, and
Q_α(k)≥0 for all k≥5. Expanding in falling factorials yields
u₁ + αu₀ ≤ (m₁−m₁²) + α(1−m₁+m₁²/2) + ((2−α)/12)E[(X₁)_3] + ((4−α)/12)m₁².
For α=3, E[(X₁−2)(X₁−3)/2]≥0 yields the moment-free bound u₁+3u₀ ≤ 3−2m₁+m₁²/2. If E[(X₁)_3]≤R, Bonferroni
bounds give u₀∈[1−m₁+m₁²/2−R/6, 1−m₁+m₁²/2] and u₁≤m₁−m₁²+R/2, alongside u₀≤√(target−m) and u₁≤1−u₀. Note
E[(X)_3]=2E[(X₁)_3]+6m₁³.

Step 7 [6, THM_W77D_THRESHOLD, BARRIER_W77D_INJECTION]. Adaptive exact rational cell certification over
[1,target] using α∈{86/100,1,3/2,2,3} and maximizing the concave quadratic 2u₀ min(1−u₀,u₁,cap,B−αu₀) against
j=2 requirement (2−m)(m+1−target) proves: (a) E[(X₁)_3]≤(147/50)m₁³ (equivalently E[(X)_3]≤(297/200)m³) forces
m+q>16049/10000; (b) E[(X)_3]≤m³ (equivalently E[(X₁)_3]≤m₁³) forces m+q≥167/100>16049/10000, separating K=2
from K=1 (15944/10000); (c) sharpness: EX_W80C_K2_BURST gives a contiguous-support law u on {0,1,2,3,4} at
m=11469/10000 with u₂=1/1000 and E[(X₁)_3]=3m₁³ whose convolution u*u satisfies the mean and second factorial moment identities, anchor (A), packing (B), q≥e^(−m) and greedy coupling with m+q<16049/10000, so
the moment-only K=2 cubic threshold lies in (147/50, 3].

Step 8 [6, 2, THM_W79C_SUPERPOS_AND_MULT]. Factor multiplicity B₁≤3 (total B≤6). If X₁∈{0,1,2,3}, then
u₂=m₁²/2−3u₃, u₁=m₁−m₁²+3u₃, u₀=1−m₁+m₁²/2−u₃ with 0≤u₃≤m₁²/6. For m<2 (m₁<1), d/du₃(u₀u₁)=3u₀−u₁=
3−4m₁+(5/2)m₁²−6u₃ ≥ (3−m₁)(1−m₁)>0, so 2u₀u₁ is maximized at u₃=m₁²/6, giving p₁≤2(1−m₁+m₁²/3)(m₁−m₁²/2)
and p₀≥(1−m₁+m₁²/3)². Exact cell certification proves m+q≥81/50=1.62>16049/10000, doubling B≤3 to B≤6 for
K=2 i.i.d. superpositions. Unconditionally, any residual K=2 law in 𝒟 at m+q≤c satisfies m∈[m_-(c),c), B₁≥4,
E[(X₁)_3]>(147/50)m₁³, contiguous support containing {0,1,2,3,4}, Pr(X₁≥2)<39/1000 and E[X₁(X₁−1)|X₁≥2]>8 on
[m_-(c),14/10] (by AM–GM (u₀+u₁)²≥2p₁≥2(2−m)(m+1−c)), and Pr(X₁≥2)<112/1000, >4 on [14/10,c).

## THM_W80C_K2_ADELIC_ALL_N

Step 9 [6–7, THM_W35A_ADELIC_LATTICE]. All n≥3, all bounded measurable S⊂ℝ^{n−1} of volume m₁=m/2, K=2. Put
B=S×[−1/2,1/2]⊂ℝ^n (vol m₁). Unfolding w gives E[(X₁)_3]=E_g[∑_{v₁≠v₂∈ℤ^n\{0}} vol(B∩(B−gv₁)∩(B−gv₂))]. For
rank-2 pairs (v₁,v₂), the rank-two term of Rogers’ integration formula (Mean values over the space of lattices, k=2, n>2) gives
exact contribution m₁³. For rank-1 pairs, write v₁=au, v₂=bu uniquely up to ±u with u∈(ℤ^n)_prim and distinct
a,b∈ℤ\{0}; Siegel's primitive formula, halved for the simultaneous sign, gives (2ζ(n))^(−1)∑_{a≠b}∫_{ℝ^n}vol(B∩(B−ay)∩(B−by))dy. Sorting {0,a,b} as
p₀<p₁<p₂ and setting M(a,b)=p₂−p₀=max(|a|,|b|,|b−a|), B∩(B−ay)∩(B−by)⊆(B−p₀y)∩(B−p₂y) and z=M(a,b)y bound
each integral by m₁²/M(a,b)^n (equality for convex S). Since 6(M−1) ordered pairs have M(a,b)=M≥2,
E[(X₁)_3] ≤ m₁³ + 3(ζ(n−1)/ζ(n)−1)m₁². Integral tails give 3(ζ(2)/ζ(3)−1)<1106/1000, and for all n≥4,
ζ(n−1)−1≤2^(1−n)+2^(2−n)/(n−2)≤1/4 gives 3(ζ(n−1)/ζ(n)−1)≤3/4<1106/1000. Step 7 certifies failure at c for all m≥1.

Step 10 [6, LEM_W79C_LATTICE_LIPSCHITZ, THM_W79C_LATTICE_EXCLUSION]. Dimension n=2, default S=[0,m/2), K=2.
Use reduced bases (r,0),(rx,1/r) rotated by θ. Folding by square symmetries gives Haar density 12/π² in d(r²) dx dθ for 0≤θ≤π/4, 0≤x≤1/2, x²+r⁻⁴≥1.
For r>1 round the lower cap √(1−r⁻⁴) down at the left endpoint of each radial cell, up to r=1.075 beyond the domain.
Intersect each line with the rotated square, scaling horizontal coordinates by 1/r. Round possible chords out and guaranteed chords in at scale 10⁶, splitting wrapped intervals modulo one.
For each pair of phase intervals test whether the summed count bounds contain 0 or 1. Integrate their difference over the shear interval and its translate by −1 by clipping the rectangle with diagonal strips.
Since {N_A=0}△{N_B=0}⊆{N_{A△B}≥1}, LEM_W79C_LATTICE_LIPSCHITZ gives |p₀(Λ,A)−p₀(Λ,B)|≤Area(A△B) with the same
scaling, rotation, and stretch bounds as p₁. On m₁∈[5734/10000,8025/10000] (covering m=2m₁∈[11468,16050]/10⁴),
r_cusp=3/8 satisfies 2r_cusp≤s_c and 2r_cusp²m_c≤1, giving exact cusp integrals p₀: 3r_c²/π−8s_cr_c³/π²+
3r_c⁴/(2π²) and p₁: 3r_c⁴/π². Exact 1-line (p₀,p₁) formulas on [r_cusp,r_1line] and simultaneous pure-int
2-line hit-0/hit-1 bounds (SCALE=10⁶, 180° central symmetry, exact x-convolution) on [r_1line,1075/1000]
certify 2u₀_ub u₁_ub < (2−2m₁)(2m₁+1−c) on all 11 subintervals (all /10000): [5734,5867]: <4581 vs 4623;
[5867,6000]: <4580 vs 4699; [6000,6300]: <4742 vs 4760; [6300,6600]: <4697 vs 4847; [6600,7000]: <4705 vs 4770;
[7000,7250]: <4454 vs 4648; [7250,7500]: <4370 vs 4475; [7500,7675]: <4177 vs 4324; [7675,7850]: <4104 vs 4149;
[7850,7938]: <3953 vs 4052; [7938,8025]: <3923 vs 3950. Combined with THM_W79C_SUPERPOS_AND_MULT (K≥3),
EX_W35A_ADELIC_LATTICE_ND fails I₃ at c for all K≥2, n≥3 (arbitrary bounded measurable S), and all K≥1, n=2
(S=[0,m/K)).

## THM_W80C_B4_WINDOW

Step 11 [2, 4, THM_W79C_SUPERPOS_AND_MULT, LEM_W79C_EXCESS_FLOOR, THM_W35A_BOUNDED_MULT]. Every surviving law
in 𝒟 at m+q≤c=16049/10000 has p₀>0 (LEM_W79C_EXCESS_FLOOR) and p_{≥4}>0 (THM_W79C_SUPERPOS_AND_MULT excludes
B≤3), so Step 2 forces p₀,p₁,p₂,p₃,p₄>0 strictly. Moreover, for B=4 (X∈{0,1,2,3,4}), (m−2)²=E[(X−1)(X−4)]=4p₀−2p₂−2p₃≤4p₀, i.e. p₀≥(1−m/2)². Combined with p₀≤c−m, this gives m²/4≤c−1=6049/10000, hence m<15556/10000
(shrinking B=4 to [11468,15556)/10⁴), with full support {0,1,2,3,4} and p₂≥7/10000 by Step 4(a).

## OPEN_W80C_RESIDUAL_COUNT_JOIN

Step 12 [2–11, OPEN_W79C_RESIDUAL_COUNT_JOIN, THM_EFFECTIVE_COVER]. Remaining feasible laws of I₃ at m+q≤c
satisfy m∈[m_-(c),c), ε(c)≤q≤c−m<4581/10000, P_max(p,m)≥m+1−c, p₀,p₁,p₂,p₃,p₄>0, B≥4 (m<15556/10000 and
p₂≥7/10000 when B=4), excluding all Wave 79C families plus all K=2 i.i.d. laws with E[(X₁)_3]≤(147/50)m₁³ or
B₁≤3, and all K=2 copies of EX_W35A_ADELIC_LATTICE_ND for n≥3 (all bounded measurable S) and n=2 (S=[0,m/2)).
Uncertified: unequal independent superpositions, indecomposable B≥4 laws in 𝒟, heavy-tail K=2 laws (B₁≥4, E[(X₁)_3]>(147/50)m₁³, Pr(X₁≥2)<39/1000
on [m_-(c),14/10]), K=1 adelic lattices for n≥3 or non-interval S at n=2, and non-product planar windows.
Step 8 realization audit: THM_EFFECTIVE_COVER Step 2 assigns speed-dependent lengths 2/(Nv) across arbitrary
heights, so unit-length 𝒟-membership and full R_d-invariance of X_N in THM_W77D_THRESHOLD Step 8 do not follow
automatically; both exclusion of residual count laws and realization of the globally elected count remain required to lift THM_EFFECTIVE_COVER to 16049/10000.

## Replay

verify.py (pure int/Fraction, zero floats/math/assert, strict AST clean) replays 334 oracle controls,
Step 4(a–c) crossing-rate and Cantelli bounds, EX_W80C_DISCRETE_2GATE_ATOM, EX_W80C_PERTURBED_SUBPOISSON,
EX_W80C_K2_BURST, cubic/quadratic identities, K=2 certifications (C=147/50, C=1=>167/100, B₁≤3=>81/50,
n≥3 c₃<1106/1000), the 11-subinterval SL₂(ℝ)/SL₂(ℤ) K=2 cover, and the B=4 window m<15556/10000.
