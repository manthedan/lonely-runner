# Wave 10B — Cross-Audit of Wave 9D & Dual-Lattice Escalations

Target: `/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-e9570922/` (`report.md`, `verify.py`, `structural.py`, `reproduce.sh`, `results.txt`).
Protocol: `PROTOCOL.md` (zero decimal-grinding, barrier-first, oracle-first, compressed proof DAGs, exact `Fraction`/`int` checks).
External reference checked: Regev–Stephens-Davidowitz, *A reverse Minkowski theorem*, *Annals of Mathematics* 199 (2024), 1–49 (arXiv:1611.05979), Theorem 1.2: $\det(\mathcal L')\ge 1\ \forall \mathcal L'\subseteq\mathcal L\implies \sum_{y\in\mathcal L}e^{-\pi t_d^2\|y\|_2^2}\le 3/2$ with $t_d=10(\log d+2)$ ($\log = \ln$).

---

## 1. Mission 1 — Audit Scorecard on Wave 9D

| Section / Result | Verdict | Key Verification / Defect |
|---|---|---|
| §1 Certificates, zonotope volume, parity test, odd girth | `PASS` | `L_p^* = Lambda`, `K^circ = {||m||_1 <= 2}`, `det Lambda = ||v||_2`, lift minimax, `L^2` Parseval convergence, `g=inf <=> L=1/2` verified. |
| §2 Thm 1 (Phase-defect law) & `1/2 - k/(2g) < L(v) <= 1/2 - 1/(2g)` | `PASS-WITH-MINOR-FIX` | Exact Dirichlet ground state `c'_i = pi/(2h_i)`, distributional jump `c'_i/(4 pi h_i)(delta_{-h_i/2}+delta_{h_i/2})`, absolute convergence via `O((1+|r|)^{-2})`. Minor fix on corollary `g >= k+3 => L(v) > 1/(k+1)`: holds for all `k >= 3` (`k=3`: `k+3=6=k(k+1)/(k-1)` with strict inequality; `k>=4`: `k+2+2/(k-1)<k+3`). At `k=2`, `g=5=k+3` (e.g. `(1,4)`) gives only `L > 3/10 < 1/3` from (76), though `L((1,4))=2/5 > 1/3`. |
| §3 Deletion Lemma (1) & (2) | `PASS` | `0 <= A_D <= 1+1/D`, `A_D(u) <= 20 D^2 ||u||^2`, `|a(b)| <= exp(-b^2/D^2)` for `D>=3` (since `1/3 < e^{-1}`), `F_M(t) <= 1/(4M||t||^2)`, `deg(Q) <= M-1`, `|Q_hat(q)| <= Q_hat(0)`. |
| §4 Thm 2 (`>= (1/2 - eps)k` odd relations, `||m||_2 <= C_eps sqrt(k)`) | `PASS` | `N=floor(k^{2/5})`, `(N+1)^4/(4M+1) ~ k^{3/5}/(4A) > N+1`, line bound `<= N+1`, `4NR+N = O(k^{2/5} sqrt(log k)) = o(sqrt(k))`, `p_j <= 3`, `|a(b_i)| <= 1/D <= 1/3 < 1/2`, odd-basis upgrade via `m_0` (`n/(n-2) <= 3 < 6 <= 2D`). |
| §5 Thm 3 (`b_Lambda(T) >= k/2 - O(k/log k)`, `T = O(log^5 k)`) | `PASS` | Saturation (torsion-free quotient), eq. (3), RSD17 Thm 1.2 (Annals 2024), shifted Gaussian, `z >= 3`, `D = z^2 >= 9`, `delta+eta <= 4/9 < 1/2`, `2M eta = 2z >= 6`, `T/(4D) = 25z^3 >= 20z(z+2) >= 2z t_d`, `(1-pi/16)R^2/D^2 = (16-pi)z^2 > 4 ln n`, `2^{8z} > 1+8z^3 n`. Odd-basis upgrade valid for large `k` (`r = Omega(k)` so `(n sqrt(k)/(n-2))^{1/(r+1)} = O(1)`). |
| §6 Lemma 4, Coalescence, Thm 5 (`||v||_2 <= k^{(1/2+o(1))k}`) | `PASS-WITH-MINOR-FIX` | `Gamma_W^* = L_p cap U`, one-sided covering comparison, Poisson `Z(x')/Z(x) <= 3`, MGF + Markov `6k exp(-pi b^2/s^2) = 1/2`, antipodal ray-sum coalescence, telescoping (5). Minor fixes: (a) repeat `primitive v` explicitly inside Thm 5; (b) specify `log = ln` in RSD17. |
| §7 Thm 6 (Odd signed block cost & Schur triples `k >= 18`) | `PASS` | Fourier coeff `(-1/2)^s (1+(2s-k)w)`, path tridiagonal eigenvalue `cos(pi/(b+1))`, `(1+cos t)/(1-cos t) = cot^2(t/2)`, Schur block `D_j = 3/4, J_j = 15/4`, `5m tan^2(pi/(3m+1)) < 1` for `m >= 6`, odd signed count `(3^m - (-1)^m)/2`. |
| §8 Dyadic layers, dyadic partition, `B_h` base-`a`, flows | `PASS` | All proofs valid (`C_{l,u} < 1` shifted, `t = 2^{-1-max e_i}` unshifted, `d_i | m_i`, Cayley odd-walk compression, TU polytope vertex rounding). |
| §8 Lacunarity (`report.md:334`: `v_{i+1} >= q v_i, q > 1 => d = (q-1)/(2(q+1))`) | `FAIL` | **Real proof bug for all `1 < q < 3`:** nesting condition `(1-2d)/v_i >= (2-2d)/v_{i+1}` requires `q(1-2d) >= 2-2d`, which at `d = (q-1)/(2(q+1))` is `2q/(q+1) >= (q+3)/(q+1) <=> q >= 3`. Fails for `1 < q < 3` (e.g. `q=3/2: 6/5 < 9/5`; `q=2: 4/3 < 5/3`; `q=5/2: 10/7 < 11/7`). **Repair:** exact nesting solves to `d = (q-2)/(2(q-1))` for all `q > 2` (equals `1/4` at `q=3`, strictly beats `(q-1)/(2(q+1))` for all `q > 3`, and gives exact shifted LRC for `q > 2 + 2/(k-1)`). Regime `1 < q <= 2` is NOT proved by nesting. |
| §9 BCS witnesses, tents, `reproduce.sh` | `PASS` | Re-executed `reproduce.sh` (read-only): `ALL CHECKS PASSED`. |

---

## 2. Mission 2 — Compressed Proof DAGs (Barriers, Sharpenings, Bridges)

### 2.1 `BARRIER_HALF_RANK_SHIFTED` (Exact `floor(k/2)` ceiling for shifted/repeated-speed Thms 2 & 3)
- Step 1 [setup]: Fix `k >= 2`, `n = k+1`, `p = floor(k/2)+1`, `b = k-p`, any `T >= 2`, and integer `R > 2*sqrt(p*k)*T^k`. Set `v = (1,...,1 [p times], R, R^2, ..., R^b)` and `s = (0, 2/n, ..., 2(p-1)/n, 0, ..., 0)`.
- Step 2 [uses Step 1]: Closed bad arcs `[(2j-1)/n, (2j+1)/n]` (`0 <= j <= p-1`) span `[-1/n, (2p-1)/n]`. Since `2p = 2*floor(k/2)+2 >= k+1 = n`, total span `(2p)/n >= 1`, covering `R/Z`; thus `C_v + s` misses `(1/n, 1-1/n)^k` (`L(v, s) <= 1/n`).
- Step 3 [uses Step 1]: Let `W_0 = {m in span(Lambda_v) : m_{p+1} = ... = m_k = 0}`, so `dim W_0 = p-1 = floor(k/2)` and `Lambda_v cap W_0 = {sum_{i<=p} m_i = 0, m_{>p}=0}` has `det = sqrt(p)`.
- Step 4 [uses Step 3]: For any `m in Lambda_v \ W_0`, let `j* = max{j > p : m_j != 0}`, `q = j* - p >= 1`, `S = sum_{i<=p} m_i = -sum_{j=p+1}^{j*} m_j R^{j-p}`, and `y = pi_{W_0^perp}(m)` (coords `S/p` on `[p]`, `m_j` on `j > p`). If `sum_{j=p+1}^{j*-1} |m_j| >= R/2`, Cauchy–Schwarz gives `||y||_2 >= R/(2*sqrt(b)) >= R/(2*sqrt(p))`. Else `|S| >= R^q - (R/2)R^{q-1} >= R/2`, giving `||y||_2 >= |S|/sqrt(p) >= R/(2*sqrt(p))`. Hence `lambda_1(Gamma_{W_0}) >= R/(2*sqrt(p))`.
- Step 5 [uses Step 4]: For any sublattice `J <= Lambda_v` of rank `r >= p`, `J cap W_0` is saturated in `J` (`det(J cap W_0) >= 1` since integer lattice) and `L = pi_{W_0^perp}(J) <= Gamma_{W_0}` has rank `r_1 >= 1`. By Minkowski's 1st theorem `lambda_1(L) <= sqrt(r_1) (det L)^{1/r_1}`, so `det(J) = det(J cap W_0) det(L) >= (R/(2*sqrt(p*k)))^{r_1} >= R/(2*sqrt(p*k)) > T^k >= T^r`.
- Step 6 [uses Steps 2, 5]: Thus `b_Lambda(T) <= floor(k/2)` (and `= floor(k/2)` for `T >= sqrt(p)`), and taking `R` above the ball radius gives short-ball rank `= floor(k/2)` exactly. **No proof valid for shifted repeated-speed orbits can exceed rank `floor(k/2)`.** QED.

### 2.2 `BARRIER_POLYLOG_T_RIESZ` & `THM_THM3_SHARPENED_LOG` (Exact determinant floor of Wave 9D Thm 3)
- Step 1 [barrier, uses `AUDIT_9D_THM3_DET`]: In §3 Deletion Lemma (1) with `delta=1/n`: `2M eta > 1` and `eta = O(1/n)` force `M = Omega(n)`; subset-sum `2^{h_0} > M` forces `h_0 = Omega(log n)`; `(1+1/D)^{h_0} = O(1)` forces `D = Omega(h_0) = Omega(log n)`. Even optimal Reverse Minkowski `t_d = Omega(sqrt(log d))` forces `T = Omega(D t_d) = Omega((log n)^{3/2})`, and the support cutoff `s_0 = Omega(log n / log D)` with `R = D sqrt(s_0)` forces `T > h_0 R = Omega((log n)^{5/2} / sqrt(log log n))`.
- Step 2 [sharpening, uses `AUDIT_9D_THM3_DET`]: For `D >= 2` and `1 <= |b_i| <= D`, `|a(b_i)| <= 1/D = D^{-1/2} D^{-1/2} <= D^{-1/2} exp(-pi/(16 D^2) b_i^2)` (since `2^{-1/2} < exp(-pi/16)`). Setting `s_0 = ceil(8 ln n / ln D)` and `R = D sqrt(s_0)`, any `b in [-D,D]^C` with `||b||_2 > R` has `|supp(b)| > s_0`, hence `|a_C(b)| <= D^{-s_0/2} exp(-pi ||pi_U b||_2^2 / (4D)^2) <= n^{-4} exp(-pi ||pi_U b||_2^2 / (4D)^2)`.
- Step 3 [uses Step 2]: With `z = ceil(log_2(2n)) >= 3`, `h_0 = 4z` (`2^{4z} > 1 + 4z M`), `M = n D`, and `T = max(h_0 R + 1, 80 D (z+2))`:
  - `D = z^2` yields `r >= k/2 - O(k/log(2k))` with `T = O((log k)^{7/2} / sqrt(log log k))`.
  - `D = ceil(C_eps z)` yields `r >= (1/2 - eps)k` with `T = O_eps((log k)^{5/2} / sqrt(log log k))` (matches Step 1's floor!). QED.

### 2.3 `THM_UNCOND_PEELING_GAIN55` (Unconditional peeling strictly past `k/2` for unshifted distinct speeds!)
- Step 1 [setup]: Primitive `v in Z_{>0}^k` (distinct), `s = 0`, `L(v) <= 1/n`, `c = 211/400 = 0.5275` (`THM_GAIN55`, Lean-verified; conditional variant `c = 0.5355` via `THM_GAIN71`), fixed `eps in (0, c - 1/2)`.
- Step 2 [coalescence + `THM_GAIN55`]: For any lattice subspace `W subset E` with `dim W <= floor((c-eps)n) - 1`, `W^perp` is rational of dim `k - dim W` with no identically zero coordinate (contains `v`). By Wave 9D Coalescence Lemma, there exists `z in W^perp cap Z^k` with all `z_i != 0` and `s <= dim W + 1 <= (c-eps)n` distinct values of `|z_i|`.
  - If `s = 1`, set `t = 1/(2|z_1|)` giving `||t z_i|| = 1/2`; since `eps < c/4`, `1/2 - 1/n >= 1/6 > 1/9 > eps/((c-eps)n)`.
  - If `s >= 2`, `THM_GAIN55` yields `t in R` with `min_i ||t z_i|| > c/s >= c/((c-eps)n)`, so `||t z_i|| - 1/n >= h := eps/((c-eps)n) > 0`.
  In both cases `x = t z mod Z^k in S_W` satisfies `B(x, h) subset (1/n, 1-1/n)^k`, hence `C_v cap B(x, h) = empty`.
- Step 3 [Part (a), elementary, no RSD17, uses Step 2 + `AUDIT_9D_THM1_GIRTH` + `AUDIT_9D_THM2_RANK`]: Start at `W_0` from Thm 2 (rank `>= (1/2-eps)k`, odd basis norm `O_eps(sqrt(k))`). Repeatedly apply Wave 9D Thm 1 on `B(x, h)` (line 80) to get `m in Lambda_v \ W` with `||m||_2 < sqrt(k)/(2h) = (c-eps)n sqrt(k)/(2 eps) = O_eps(k^{3/2})` (add `m_0` from Thm 1 if even to stay odd) and set `W <- W + R m`. Stops at `r_1 = floor((c-eps)n)` independent odd relations (strictly past `k/2`, no LRC induction hypothesis!).
- Step 4 [Part (b), with RSD17 + Lemma 4, uses Step 2 + `AUDIT_9D_THM3_DET` + `AUDIT_9D_THM5_CUTOFF`]: Start at `W_0` attaining `b_Lambda(T)` (`r_0 >= k/2 - O(k/log k)`). While `dim W <= floor((c-eps)n) - 1`, Lemma 4 gives `J <= Gamma_W` of rank `b >= 1` with `(det J)^{1/b} <= G_k / h = (c-eps) G_k n / eps`; enlarge `W <- W + span(J)` and saturate. Stops at some `r >= floor((c-eps)n)` with `det(Lambda_v cap W) <= T^{r_0} ((c-eps) G_k n / eps)^{r - r_0}`. (Remark: in Wave 9D Thm 5, this removes the smaller-size LRC assumption for sizes `s <= (c-eps)n`.) QED.

### 2.4 `THM_FINITE_CUTOFF_BINOM` (Exact binomial tightening of Wave 9D Thm 5)
- Step 1 [uses `AUDIT_9D_THM5_CUTOFF`]: In Theorem 5, keep `(n-d)` in `Delta_d = d/(n(n-d))` so `G_k / Delta_d = G_k n (k+1-d)/d`. Since `i -> (k+1-i)/i` is strictly decreasing on `[1, k]`, `((k+1-d)/d)^b <= prod_{i=d-b+1}^d (k+1-i)/i`.
- Step 2 [uses Step 1]: Telescoping from `d = m = k-1-dim W` down to `1` yields `||v||_2 <= det(Lambda_v cap W) * (G_k n)^m * C(k, m)`, strictly tighter than `(G_k n^2)^m / m!` for every `1 <= m < k` (since `C(k, m) = k(k-1)...(k-m+1)/m! < n^m / m!`). QED.

### 2.5 `THM_BH_ZERO_PADDED_EXACT_LRC` & `THM_RATIONAL_GEOM_EXACT` (Exact LRC via Odd-Girth Transference)
- **Zero-padded `B_h`:**
  - Step 1: Assume `V U {0}` is `B_h` (`|V|=k`, `V subset Z_{>0}`), i.e., all sums of `<= h` elements of `V` (with repetitions) are distinct.
  - Step 2: For any `0 != m in Lambda_v`, set `P = sum_{m_i>0} m_i >= 1`, `N = sum_{m_j<0} (-m_j) >= 1` (both `>= 1` since `v_i > 0`). Disjoint-support equality forbids `max(P, N) <= h`, so `max(P, N) >= h+1`, hence `||m||_1 = P+N >= h+2`, giving `g(V) >= h+2` (or `inf`).
  - Step 3 [uses Step 2 + `AUDIT_9D_THM1_GIRTH`]: `L(V) > 1/2 - k/(2(h+2))`. Thus `h >= k+1` (`k >= 3`) gives **strict exact LRC `L(V) > 1/(k+1)`**; `h >= 2k-2` (`k >= 2`) gives **constant clearance `L(V) > 1/4`**. QED.
- **Rational geometric progressions `V = {b^{k-1}, a b^{k-2}, ..., a^{k-1}}` (`gcd(a,b)=1, a > b >= 1`):**
  - Step 1: If `a, b` both odd, all `v_i` odd so `L(V) = 1/2`.
  - Step 2: If `a+b` odd, `m = (a, -b, 0, ..., 0) in Lambda_v^odd` gives `g(V) <= a+b`. Conversely, any `0 != m in Lambda_v` yields `f(x,y) = sum m_i x^i y^{k-1-i}` with `f(a,b)=0`; by Gauss's lemma `f = (bx-ay)h` (`0 != h in Z[x,y]`). Extreme `x`-degrees `j_min <= j_max` of `h` give distinct indices `j_min < j_max+1` with `|m_{j_min}| >= a` and `|m_{j_max+1}| >= b`, so `||m||_1 >= a+b`; hence `g(V) = a+b`.
  - Step 3 [uses Step 2 + `AUDIT_9D_THM1_GIRTH`]: Upper bound `L(V) <= 1/2 - 1/(2(a+b))`. Lower bound: pick `u in Z` with `u b^{k-1} == (a+b-1)/2 (mod a+b)` (exists since `gcd(b, a+b)=1` and `a+b` odd); using `a == -b (mod a+b)` gives `u v_i/(a+b) == (-1)^i (a+b-1)/(2(a+b)) (mod 1)`, hence `L(V) = 1/2 - 1/(2(a+b))` exactly. QED.

### 2.6 `THM_UNIT_ANCHOR_COPRIME` (Bridging Wave 9D to `OPEN_COPRIME_EXACT_LRC` + Wave 9B §8)
- Step 1 [setup]: `k >= 3, n = k+1, V = {A} U V_odd` (`A` even, `v_2,...,v_k` odd; subsumes all pairwise-coprime sets with `L(V) < 1/2`), `L(V) <= 1/n`, `a = (n/(n-2))^2`.
- Step 2 [uses Step 1 + `AUDIT_9D_THM1_GIRTH`]: Reducing `m . v = 0 (mod 2)` forces `m_A` odd on all of `Lambda_v^odd = supp(rho)`, so `m_A^2 >= 1 + 8 * 1_{|m_A| >= 3}`. From `E_rho[m_A^2] < a`, `q := P_rho(|m_A| >= 3) < (a-1)/8 = (n-1)/(2(n-2)^2) =: q_max <= 3/8`.
- Step 3 [uses Step 2]: On `{|m_A| >= 3}`, `sum_{i>=2} m_i^2 >= 1` (since `v_i > 0`). Thus `E_rho[sum_{i>=2} m_i^2 | m_A = +-1] < ((k-1)a - q)/(1-q) <= ((k-1)a - q_max)/(1-q_max)` (strictly increasing in `q` since `(k-1)a = n^2/(n-2) > 1`), which equals `k + 7/2 + O(1/k)`. Negating if `m_A = -1` yields `c in Z^{k-1}` with `sum c_i` even, `A = sum_{i>=2} c_i v_i`, and `||c||_2^2 < ((k-1)a - q_max)/(1-q_max)`.
- Step 4 [codim-1 slice, uses `AUDIT_9D_THM3_DET`]: Let `W` attain `b_Lambda(T)` (`r >= k/2 - O(k/log k)`), `W_odd = W cap {m_A = 0}`. If `W subset {m_A = 0}`, `W_odd = W` (`dim = r`, `det <= T^r`). Else `m_A(Lambda_v cap W) = d Z` (`d >= 1`), `dim W_odd = r-1`, and extending a basis of `Lambda_v cap W_odd` by `u_r` with `m_A(u_r) = d` gives `det(Lambda_v cap W) = det(Lambda_v cap W_odd) * d / ||pi_W(e_A)||_2`, hence `det(Lambda_{V_odd} cap W_odd) <= det(Lambda_v cap W) <= T^r`.
- Step 5 [pairwise-coprime synthesis]: Combining with Wave 9B §8: every pairwise-coprime `V` with `L(V) <= 1/n` satisfies `D_* = prod_{p <= k/2} p^{floor(log_p k)} | A`, `gcd(v_i, D_*) = 1` for `i >= 2`, `# {i >= 2 : v_i > (k/2-1)A/R} >= (n/2)(1-1/R)^2`, AND must admit the short unit-anchor representation `A = sum c_i v_i == 0 (mod D_*)` of Step 3 plus the rank-`k/2 - O(k/log k)` even sublattice `W_odd` of Step 4. (Note: does not yet close `OPEN_COPRIME_EXACT_LRC` because `#{c in {-1,0,1}^{k-1}} = 3^{k-1} ~ e^{1.099k} >> D_* ~ e^{0.5k}`.) QED.

### 2.7 `BARRIER_LOW_DET_NOT_ADDITIVE` & `THM_STRUCT_DUAL_FREIMAN` (Dual-Lattice -> `OPEN_STRUCT_VS_RAND_ALL_V`)
- Step 1 [barrier, `EX_COPRIME_POW2_SHIFT`]: For `k >= 4`, set `D = lcm(1..k)`, `W = lcm(D, {2^j - 2^i : 0 <= i < j <= k-2})`, `V = {W*D} U {1 + 2^i W : 0 <= i <= k-2}`. Pairwise coprime (`B_T(V) = 0`): two non-anchor terms share a prime only if it divides `2^j - 2^i | W`, impossible since `== 1 (mod W)`; anchor primes divide `D | W`. Additive energy `E(V) = 2k^2 - k` (mod `W` kills `WD` pairings since `W >= 6`; binary expansion kills non-trivial `2^a+2^b = 2^c+2^d`), `|V-V| = k^2 - k + 1` maximal, unbounded height. Yet `m^{(i)} = 2 e_{i+1} - 3 e_{i+2} + e_{i+3}` (`0 <= i <= k-4`) are `k-3` independent relations of norm `sqrt(14)` (`det <= 14^{(k-3)/2}` after saturation), so `b_Lambda(sqrt(14)) >= k-3`. Kills inferring `E(V) >> k^2`, `|V-V| <= Kk`, `B_T > 0`, or `max V <= Ck` from low-det relation rank.
- Step 2 [exact duality, uses `AUDIT_9D_THM3_DET`]: For any saturated lattice subspace `W subset R^k` of rank `r`, `J = Z^k cap W` saturated implies `1 = det(Z^k) = det(J) det(pi_{W^perp}(Z^k))`. Since `(pi_{W^perp}(Z^k))^* = Z^k cap W^perp =: L_0` inside `W^perp`, `det(L_0) = det(J)` identically.
- Step 3 [uses Step 2]: By Wave 9D Thm 3, `L(v) <= 1/n` forces `v in L_0` with `rank(L_0) = m = k-r <= k/2 + O(k/log(2k))` and `det(L_0) <= T^{k-m}` (`v = U c`, `U in Z^{k x m}`, `det(U^T U)^{1/2} <= T^{k-m}`, `c in Z^m`). By Vaaler's theorem (`vol_r(W cap [-1,1]^k) >= 2^r`) and Minkowski's 2nd theorem, the `l_inf` successive minima of `J` satisfy `(lambda_1^inf ... lambda_r^inf)^{1/r} <= T = O(log^5(2k))`. QED.

---

## 3. Files & Verification
- [blueprint.md](file:///home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-76b9272f/blueprint.md)
- [delta_claims.jsonl](file:///home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-76b9272f/delta_claims.jsonl)
- [delta_objects.yaml](file:///home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-76b9272f/delta_objects.yaml)
- [reproduce.sh](file:///home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-76b9272f/reproduce.sh)
