# Wave 77D — Countable charts, the effective-cover threshold and the dilation void gap

Scope. Target one asked to raise THM_EFFECTIVE_COVER from 1.504 to 16049/10000 by THM_W41D_DIL_BOUND or the
Wave 70C–75C packet bounds. This is not achieved. Steps 12–16 prove that the present Step 8 window, even with
W41D at its only applicable face, has ceiling at most 15041/10000, and they isolate the missing joint constraint.
Target two, the countable-chart Shepp test on OPEN_ADELIC_JOINING, is settled for the chart layer in Steps 1–4.

## THM_W77D_SHEPP

Step 1 [definitions]. Let E_i be countably many independent events, p_i=Pr(E_i), x_i=1−p_i, s=Σx_i and
H={i: p_i<1/2}. Then |H|<2s when H is nonempty, and Pr(∩E_i)=∏p_i ≥ 4^(−Σ_{i∉H} x_i)·∏_{i∈H} p_i.
Indeed 1−x ≥ 4^(−x) on [0,1/2], because the right side is convex with equality at 0 and 1/2.
The inequality fails on (1/2,1), and every factor in H has x_i>1/2. Countable products pass to the limit.

Step 2 [1, THM_ADELIC_ATLAS, THM_RANKED_ATLAS]. In a cardinality atlas extraction the marked charts are
independent and chart i has letter intensity σ_i times Haar on ℝ×𝔸_f. The standard gate [−1,1]×K has Haar
mass 2, as does every [−d,d]×dK. So the chart miss probabilities satisfy x_i ≤ 2σ_i by the first moment,
s ≤ 2M_C for the raw chart mass M_C=Σσ_i, and |H|<4M_C unless H is empty. For the simultaneous chart miss P this gives
P ≥ 4^(−Σ_{i∉H} x_i)·∏_{i∈H} p_i, with |H|≤3 when M_C≤1 and |H|≤1 when M_C<1/2.
If M_C<1/2 and H is empty then P ≥ 4^(−2M_C) > 1/4. If H={h} then Σ_{i≠h} x_i ≤ 2M_C−x_h < 1/2, so P ≥ p_h/2.
A chart family of finite mass therefore never reaches the divergent Dvoretzky–Shepp regime.
When M_C≤1 the chart layer covers a gate only when one of at most three heavy charts covers it alone.

Step 3 [2, THM_W32A_FIRST, THM_W32A_STRIP]. Take an almost cover with |V_N|≤N and no covering chart.
The remainder ratio satisfies r ≤ 1−M_C, so THM_W32A_STRIP gives 1−2M_C ≥ 2r−1 ≥ P²/2 > 0. Hence M_C<1/2.
If no chart has miss below 1/2 then 1−2M_C ≥ 4^(−4M_C)/2. Both sides decrease in M_C. An exact comparison
on cells of length 1/1000 excludes 483/1000 ≤ M_C < 1/2, and at 482/1000 the inequality holds.
With one heavy chart h instead, 1−2M_C ≥ p_h²/8. Outside the one-heavy case the GAIN55 floor P ≥ 10^(−14)
becomes P>1/4, and the mass margin 1/(5·10^28) of THM_W32A_STRIP widens to 17/1000.

Step 4 [1–3]. Screens. The same bound holds for any independent superposition of layers. A remainder
independent of the charts would therefore give total gate miss p_W·P, positive unless one layer covers alone.
EX_W32A_SHEAR blocks this extension: its conditional remainder law given chart miss is not translation
invariant. In its finite members at N=10,15,20,25 the exact joint miss is below half the product of the chart
and block misses. Steps 1–3 use only chart independence and chart first moments. The remainder joining,
the content of OPEN_ADELIC_JOINING, is untouched.

## THM_W77D_THRESHOLD

Step 5 [definitions, THM_EFFECTIVE_COVER]. For c>0 let EC(c) be THM_EFFECTIVE_COVER with 1.504 replaced by c.
Let PZ(c) assert P=lim∫F=0 for every extraction of its Steps 2–4 under limsup 2k_eff(V_N)/N ≤ c.
Let SP(c) assert that no almost cover with limsup 2k_eff(V_N)/N ≤ c is height-sparse. Height-sparse means
sup_g |V_N ∩ g[NT_N]| = o(N) for some T_N→∞, with g[L]=g{1,…,⌊L⌋}.

Step 6 [5]. PZ(c) implies EC(c) for every finite c. Steps 9–11 there use only P=0, the finite bound
Σ_i(1−p_{i,j}) ≤ M(V) ≤ c+o(1) of Step 10 and convergence of this sum. Further EC(c) implies SP(c).
Indeed a sublist U_N of reduced height ≤ NT_N lies in gcd(U_N)[NT_N], so |U_N|=o(N) for a height-sparse cover.
The union bound p_N(U) ≥ 1−2|U|/N then contradicts almost coverage. For comparison, the packet cards give
cost thresholds 159/100 at band ratio three and 15061/10000 uniformly in the band, both below 16049/10000.
Only the narrower bands reach 809/500 and 13/8.

Step 7 [5–6, THM_EFFECTIVE_COVER]. The window. Steps 5–7 of THM_EFFECTIVE_COVER use the constant only
through m+q ≤ lim M(V) ≤ c, where q ≤ lim M(S) and m=lim M(W). For P>0 the anchor at b=P ≤ 1 ≤ m gives m−1 ≥ P²/2.
Hence m+q ≥ 3/2+q²/2, and every extraction with P>0 has q ≤ √(2c−3). At c=188/125 this is q<9/100.
At c=16049/10000, 2c−3=2098/10000 and 4581²>20980000, so q<4581/10000, P>5419/10000 and m−1>14/100.
Thus PZ(c) holds for c<3/2. For c ≥ 3/2 it is equivalent to excluding extractions with
1−√(2c−3) ≤ P ≤ 1 and m+q ≤ c.

Step 8 [7]. Single-gate inputs. Use the original global election throughout. Let X_N count retained W hits and F_N denote retained S miss.
Then Pr(X_N=0,F_N)≤p_N(V)→0. Step 6 there gives E[X_N·1_{F_N}]=mP+o(1) and bounded second moments.
Take a joint subsequential limit (X,1_F) on the discrete space. Uniform integrability gives E X=m and
E[X·1_F]=mP. Thus X≥1 on F and Pr(X=0)≤q. No factorial equality follows from this passage alone.

## THM_W77D_VOID_GAP

Step 9 [definitions, THM_W35A_HARMONIC_COLLAPSE]. Let 𝒟 be the laws of OBJ_W32A_DILATION with unit lengths,
finite intensity m and R_d invariance for every integer d ≥ 1. Include the empty process at m=0. Coverage is not assumed. Write
v(Φ)=Pr(Φ([−1/2,1/2]×Ẑ)=0), the probability that 0 is uncovered. Put μ(ε)=inf{m: v ≤ ε} and
ε(m*)=inf{v: m ≤ m*}. By THM_W35A_HARMONIC_COLLAPSE the window count X of Φ∈𝒟 has E X=m and E X(X−1)=m².
Homogeneous Poisson laws lie in 𝒟 at every m, so ε(m*) ≤ e^(−m*).

Step 10 [9]. Compactness. Let Φ_k∈𝒟 have intensities m_k→m'<∞ and voids v_k. The bound
E Φ_k(B)² ≤ m_k|B|+m_k²|B|² gives tightness and uniform integrability on bounded B. A subsequence
converges vaguely in law as counting measures allowing multiplicities. Uniform integrability on compact supports
passes intensity to m' dx dn. For nonnegative continuous compactly supported pair tests, summing over ordered
distinct atom indices is continuous (product integral minus diagonal single integral, even at multiplicities).
Fatou under a realizing coupling keeps the factorial bound m'²(dx dn)², hence zero diagonal mass.
The bound makes the limit simple. Stationarity passes to the limit. R_d is continuous because dẐ is clopen
and (x,n)↦(x/d,n/d) maps ℝ×dẐ homeomorphically onto ℝ×Ẑ. For compact K₀ the event {Φ(K₀)=0}
is open, so the limit has void at most liminf v_k.

Step 11 [10, THM_W41D_DIL_BOUND]. Hence μ(ε) and ε(m*) are attained whenever finite, μ is right-continuous,
and μ(0)=lim_{ε↓0} μ(ε). A void-zero law covers almost surely: local finiteness makes the uncovered set open.
Stationarity gives zero pointwise miss. Fubini on each bounded interval gives a.s. zero uncovered length, hence no uncovered point.
So W41D gives μ(0)>16049/10000 (possibly infinite) and ε(16049/10000)>0, since its bound is strict.
OPEN_W35A_DIL_EXISTENCE is therefore equivalent to finding laws in 𝒟 of bounded intensity with voids tending
to zero. Suppose that in Step 8 the X marginal of that joint limit is the window count of a law in 𝒟.
Then q ≥ ε(c) whenever m+q ≤ c ≤ 16049/10000. THM_W32A_BAND excludes m_Y≤3/2+δ and τ≤δ together only under its atlas almost-cover,
positive chart miss, translated-sparse fixed-band sublist and long miss hypotheses, without dilation.

## BARRIER_W77D_INJECTION

Step 12 [7–9, THM_RANKED_ATLAS]. Ceiling means infimum of m+q over feasible points, q=1−P. I₀ consists of m ≥ 1, the anchor (A) m−1 ≥ bP−b²/2 for 0<b≤m,
the packing step (B) m−1 ≥ bP−b²/2+(m−1)e₀/μ at b=m−μ∈(0,1) with μ=53/100, e₀=461/10⁵, and a count law.
That law is a count X with an event A of probability P such that X ≥ 1 on A, E[X·1_A]=mP, E[X·1_{A^c}]=mq and
E X(X−1)=m², the conditional mean and unconditional pair identities of THM_RANKED_ATLAS.
I₁ adds W41D on its face: q=0 forces m>16049/10000. I₂ keeps m ≥ 1, (A) and (B) and requires only
that X be the window count of a law in 𝒟 with Pr(X=0) ≤ q. The proposed strengthening I₃ adds to I₂ the coupling
X ≥ 1 on A and E[X·1_A]=mP.

Step 13 [12, THM_EFFECTIVE_COVER]. I₀ and I₁. Step 8 of THM_EFFECTIVE_COVER shows that I₀ forces m+q>188/125.
EX_W77D_FACE_GAP has q=1/100, P=99/100 and m=14941/10000.
(A) holds since bP−b²/2 ≤ P²/2=9801/20000<4941/10000. (B) holds at b=9641/10000 with margin above 8·10⁻⁵.
On A put X∈{1,2} with Pr(X=2|A)=m−1.
On A^c put X∈{0,1,85} with Pr(X=85|A^c)=F_c/(85·84), where F_c=(m²−2P(m−1))/q,
and Pr(X=1|A^c)=m−85·Pr(X=85|A^c).
All constraints hold exactly, and K=85 is minimal for this {0,1,K} construction since K−1≥F_c/m by nonnegativity at 1. Since q>0 the W41D face is inactive.
The scalar inequalities near this lower endpoint are closed on a compact window (B remains active), so the strict exclusion extends to the infimum. Thus the ceilings of I₀ and I₁ lie in (188/125, 15041/10000]. The Step 8 contradiction inequality
already fails at M_*=15041/10000.

Step 14 [12, 9]. I₂. EX_W77D_POISSON_VOID is the Poisson law in 𝒟 at m=63/50 with q=2837/10000.
Its void e^(−63/50) is below q by the Taylor sum of e^(63/50) to 28 terms. (A) holds since
7163²/(2·10⁸)<26/100, and (B) holds at b=73/100. So the ceiling of I₂ is at most 15437/10000<16049/10000.
Marginal dilation information with the void budget, but without the coupling, cannot reach 16049/10000.

Step 15 [12]. Count inequality. If X ≥ 1 on A and E[X·1_A]=mP, then for every integer j ≥ 1
(j−m)P = E[(j−X)·1_A] ≤ Σ_{1≤k<j}(j−k)·Pr(X=k).
For P>0 the case j=1 recovers m ≥ 1. For a Poisson marginal with m<3, j=3 gives P ≤ e^(−m)(2m+m²/2)/(3−m).
Combined with P ≤ √(2(m−1)) from (A), an exact comparison on cells of length 1/2000 over [1,81/50] gives
m+q ≥ 81/50 for every Poisson marginal in I₃, trivially when m ≥ 81/50.
Indeed on [ℓ,h] bound P by both √(2(h−1)) and (2h+h²/2)/((3−h)Σ_{i=0}^{27}ℓ^i/i!).
The replay checks that at least one upper bound is ≤ℓ+1−81/50 in each cell.
EX_W77D_POISSON_VOID violates the j=3 inequality, since (3−m)P exceeds 2·Pr(X=1)+Pr(X=2).

Step 16 [6, 13–15, THM_CP_GAPS, BARRIER_W70C_FLOW]. Barrier. None of I₀, I₁ or I₂ implies m+q>16049/10000.
Pair data without R_d does not either: stationary exact-pair unit covers exist below 16049/10000,
indeed THM_W32A_JITTER realizes 1581/1000<19/12, and ν(2) ≤ 8195/5184 at band ratio two by BARRIER_W70C_FLOW.
Within the Step 8 window, 16049/10000 needs a constraint coupling the chart event to a remainder law with
full dilation invariance, as in I₃. So the lift of Track 77A to 0.80245/k is not obtained here.

## OPEN_W77D_COUNT_JOIN

Step 17 [11–16]. Must every point of I₃ have m+q>16049/10000? Four cases are settled: q=0 by W41D,
q ≥ 4581/10000 by Step 7, q<ε(16049/10000) by Step 11, and Poisson marginals by Step 15.
A positive answer gives PZ(16049/10000), hence EC(16049/10000), for all sequences whose limiting remainder gate
count X from the joint limit in Step 8 has the window law of a process in 𝒟 (use A=F). EX_W35A_ADELIC_LATTICE_ND is the natural test family for
a negative answer, since it lies in 𝒟 at every m with positive void. For 1<m<2 its identity frame has
X∈{1,2} with factorial moment 2(m−1)<m². The cusp frame diag(L,1/L), L>m, has void 1−m/L.
These fixed-frame calculations imply no Haar-averaged moment conclusion.
Its window count law is not computed here.

## Replay

verify.py uses exact Fraction and int arithmetic only, with oracle controls on canonical sets.
It replays the union bound and the void budget, then 1−x ≥ 4^(−x) on all fractions a/b with b ≤ 60.
It checks the product collapse on 4391 factor families and the strip cells, then the window numbers and
the W41D crossing. It also covers the FACE_GAP law with all moments, the Poisson void and its j=3 violation,
2256 count sub-laws and 1240 Poisson cells. The screens are the EX_W32A_SHEAR members and the
EX_W35A_ADELIC_LATTICE_ND frames. No Lean is involved.
