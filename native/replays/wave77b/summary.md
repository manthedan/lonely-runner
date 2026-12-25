# Wave 77B · Conditional Poisson transference for G ⊔ R

Naive conditional Poisson transference says that adding speeds R with zero relative energy multiplies the grid clearance by the Poisson factor. In symbols, p_N(G ⊔ R) ≥ p_N(G)(1−2/N)^|R|. It is false, already at zero arithmetic relative energy B_T(R|G) and in the limit as every conditional single and pair hit moment tends to its Poisson value. The exact replay finds violations in 231 of 896 single-speed cases and 103 of 120 prime chains for N ≤ 30.

**Right energy.** The relative reduced-ratio energy B_T(R|G) only sees multiplicative heights. For translated blocks conditional pair interaction depends on additive differences through the kernel K_N(d|G), with |K_N(d|G)| ≤ 4I(Ω)/(N²|d|p_G). For G = {1} and R = {M, M+1}, B_T vanishes for T < M, but the clearance tends to p_G(1−2/N)² − (3N−8)/N³.

**Pair theorem sharp in the abstract moment LP at Poisson data (THM_W77B_TRANSFERENCE).** Let κ₁ and κ₂ be the first and second conditional factorial-moment defects of the hit count, and put Δ_N(R|G) = κ₁ − (2/n)κ₂. Then p_N(G ⊔ R) ≥ p_G[(N−2)(N+2−2n)/N² − Δ_N(R|G)]. The peeling identity makes κ₁ exact and gives |κ₁| ≤ 2(1−2/N)I(Ω)Σ1/r/(Np_G). The conditional floor is the exact abstract moment LP minimum at Poisson single and pair data for 2n < N+2, with an exact dual certificate.

**Exact ceiling (BARRIER_W77B_PAIR_CEILING).** With pair data alone, positivity is forced iff 2n < N+2. That is exactly one speed beyond the union-bound threshold N/2. Above it an exchangeable law with Poisson singles and pairs covers the space. For every W76C upper cap θ the largest permitted integer tail exceeds this ceiling for N ≥ 6, so W76C cannot come from the first two conditional moments alone.

**True conditional law (THM_W77B_FIBER).** For blocks R_M = {s_iM + d_i} at separated scales, the clearance measure is ∫_Ω ∏_b ρ_b + O(Σ_b(5D_b + 2Σ_{c>b}D_c + 2I_{b−1})/M_b), where ρ_b are fiber densities. Lacunary singletons are Poisson. Dilated blocks factor exactly when N·lcm(G) divides M. Translated progressions give covering densities.

**Persistent triple barrier (BARRIER_W77B_NAIVE_POISSON).** For N ≥ 6 the progression {M, M+L, M+2L} with N·lcm(G) | 2L has all relative pair energies tending to zero. Its limit is p_G(1 − 6/N + 10/N²), which sits below Poisson by p_G(2/N²)(1 − 4/N) and above the circle-measure floor p_G(N−2)(N−4)/N². For any G the deficit survives once L is large compared with I(Ω)/p_G. At N = 8, G = {1,2}, L = 8 and M = 12903 the analytic defect is nonzero and the exact measure is 1092822764723/4304368775454 < 135/512.

**Peeling (THM_W77B_PEELING).** μ(Ω∖H_r) = (1−2/N)μ(Ω) − β_r(Ω) exactly, with |β_r| ≤ I(Ω)·2(1−2/N)/(Nr). The bound is attained by r ≡ −1 (mod N) over G = {1}. A lacunary corollary adds any number of speeds with an explicit product lower bound. As a finite benchmark, on the isolation grid [1,11]∖{5,7} at n = 12 it gives 13 speeds with positive clearance.

Cards: three theorems and two barriers, all AI-audited after revision, at most two per wall. The walls are OPEN_W68C_LARGER_TAIL (fiber, transference), OPEN_W69C_REMAINDER (peeling, pair ceiling) and OPEN_STRUCT_VS_RAND_ALL_V (naive Poisson). Three family counterexamples and two proto-definitions go into the object graph. No OPEN card is added, since the remaining beyond-pair question is OPEN_W68C_LARGER_TAIL itself.

Replay: `python3 -OB native/replays/wave77b/verify.py` runs in about 12 s with exact `Fraction` arithmetic only. The limit statements are proved in `blueprint.md`. The replay checks the finite identities, the explicit error bounds at concrete heights, the exact limit values and the LP certificates.
