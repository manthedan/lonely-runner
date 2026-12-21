# Wave 12D Phase 2 Blueprint: Large-`n` Asymptotic Ceiling `mu_inf` of `T_p(V; mu, m)`

## Verdict
- **Outcome (Path B, strict `< 3/2` barrier):** `mu_inf <= 299/200 = 1.495` (`c_inf <= 0.7475`), rigorously proved on the explicit infinite family `EX_FREE_CUTOFF_LARGE_N` (`1-interval [7/10, 7/5] + equidistributed primes`) using **`k = 1` coprime pairs only** and exact integer-scaled branch-and-bound over **all real `(p, m) in (0, 1/2] x (0, 299/200]`**.
- **Crucial asymptotic finding (`OPEN_FREE_CUTOFF_LARGE_N`):** Unlike Phase 1's small-`n` ceiling (`mu_max <= 14/11`), **NO** large-`n` adversary came close to `1` at `mu = 1.20` (`<= 0.729`), `1.25` (`<= 0.774`), `1.35` (`<= 0.863`), `1.40` (`<= 0.915`), or `1.45` (`<= 0.972`). Float scans put `mu_inf` near `1.48`–`1.495` (`c_inf ~ 0.74/k`, `+38%` past `gain71`).
- **Pivot:** Proving `T_p(V; 5/4, m) < 1` for **large `n >= n_0`** remains the highest-leverage open route to `0.625/k` (shattering `gain71`); it requires bounding `sigma_{-1}`-weighted near-tangent pairs for arbitrary zero-density `g`-correlated sets `V` (where `Q`-rough density bounds do not apply).

## Step 1 — Explicit Family `EX_FREE_CUTOFF_LARGE_N`
1. **Step 1.1 [uses `OBJ_ONE_SIDED_CUTOFF_CERT`]:** Fix `mu = 299/200 = 1.495` and let `M` range over primes `M > 400`. Put `n = 299 M`, `N = 200 M`, `D = mu/n = 1/(200 M)`.
2. **Step 1.2:** Define `A_M = [140 M, 280 M) cap Z` (`|A_M| = 140 M`, normalized interval `I = [7/10, 7/5]`, length `L_A = 7/10`).
3. **Step 1.3:** Let `S_M = {k in {0, ..., M-1} : (400k + 1) mod M != 0}` (`|S_M| = M - 1`). For each `k in S_M`, `gcd(400k + 1, 400 M) = 1`; by Dirichlet's theorem pick `159` distinct primes `u in [N^4, 2 N^4]` with `u == 400k + 1 (mod 400 M)`, plus `159` extra distinct primes in `[N^4, 2 N^4]`. Let `B_M` be their union (`|B_M| = 159 M`, `m_B = 159/200`). Set `V_M = A_M U B_M` (`|V_M| = 299 M`).

## Step 2 — Uniform `O(log M / M)` Convergence Over ALL Real `(p, lam)`
1. **Step 2.1 [uses `Step 1.3`]:** Check `cnt = 1` identically on `B_M x B_M` and `A_M x B_M` (`g = 1`): for `v, u in V_M` with `u in B_M`, `v/u <= 2`, so any displacement `d_k = k/(vu) <= (a+b)/2 + pa` satisfies `k <= D(u/2 + v/2 + pu) < v` when `v > u` (and `< u` when `v <= u`); the only congruence `k == u (mod v)` has `k = u`, giving `d_u = 1/v > D(1/2 + v/(2u) + p)/v >= (a+b)/2 + pa` since `2D = 1/(100M) < 1`. On `A_M x A_M`, `k = 1, g = 1 <= 140 M <= u` gives `cnt = 1` identically.
2. **Step 2.2 [uses `Step 1.3`]:** For `m <= m_B = 159/200`, `A_M` is truncated to `lam = O(N^{-4})`, contributing `o(1)`, and `B_M` carries mass `m`. For each ordered pair `(v, u)` in `B_M^2` (`v != u`), Fubini gives `f_v(t) = int_0^a #{k in Z : k - t in I_z} dz >= vu * area(1+p, a, b) - a`, where `a = D/v < D/N^4`. Summing over `B_M^2` yields `>= (1+2p)/(2(1+p)) m^2 - O(M^{-3}) >= m^2/2 - O(M^{-3})`, uniformly for ALL `p in (0, 1/2]`. Hence `T_p >= mu - m_B + m_B^2/2 - O(M^{-3}) = 81281/80000 - O(M^{-3}) = 1.0160125 - O(M^{-3})`.
3. **Step 2.3 [uses `Step 1.3`]:** For `m > m_B`, `B_M` is untruncated (each `u in B_M` retains full weight `D`), and `A_M` carries mass `m_A = m - m_B` via rescaled cutoff `lam_hat = N^2 lam in (0, 10/7]` with `m_A = exact_mA(lam_hat) + O(1/M) = int_{7/10}^{7/5} min(1, lam_hat x) dx + O(1/M)`.
   - **`B_M x B_M`:** contributes `>= (1/2 + p/(2(1+p))) m_B^2 - O(M^{-3})`.
   - **`A_M x B_M`:** for each `v in A_M`, `t_j = {D u_j/2} = k_j/M + 1/(400M)` hits `M - 1` points of a uniform `1/M` grid; since `|I_z| = D v min(1, (1+p)z/b) <= 7/5`, `|(1/M) sum_{k in S_M} #(Z cap (I_z + t_k)) - |I_z|| <= 2/M`. Integrating over `z in [0, A_v]` and summing over `v in A_M` yields `sum_{v in A_M, u in B_M} C_lam(v, u) >= m_B * exact_mA(lam_hat) - O(1/M)`, **uniformly for ALL `p in (0, 1/2]`** (even `p -> 0^+`)!
   - **`B_M x A_M`:** drop (`>= 0`).
4. **Step 2.4 [uses `Step 1.2`, `Step 2.1`]:** On `A_M x A_M`, retain only `k = 1, g = 1`. For every axis-aligned sub-box `[x_1, x_2] x [y_1, y_2] subset [7/10, 7/5]^2`, coprime lattice counting gives `#{(v, u) in ([x_1 N, x_2 N) x [y_1 N, y_2 N)) cap Z^2 : gcd(v, u) = 1} = (6/pi^2)(x_2-x_1)(y_2-y_1) N^2 + O(N log N)`. Since `pi < 31416/10000`, `6/pi^2 > 6079/10000 =: C_PI`. On each sub-box, `r(x, y) = (2 - x - y)/(2xy)` is monotone in each variable separately (`dr/dx = (y-2)/(2x^2 y)`), so its exact extrema occur at the 4 corners (`r_min, r_max`).

## Step 3 — Exact Integer-Scaled Branch-and-Bound Proof (0 Binary Floats)
1. **Step 3.1 [uses `Step 2.2–2.4`]:** Combine truncation + `B_M x B_M` + `A_M x B_M` into `base(p, lam_hat) = L_A + m_B^2/2 + (m_B - 1) m_A(lam_hat) + (p/(2(1+p))) m_B^2`. Since `m_B - 1 = -41/200 < 0`, on `[l_1, l_2]` we lower-bound `m_A` by `exact_mA(l_2)`.
2. **Step 3.2 [uses `Step 2.4`]:** On each sub-box (`width = 1/20`, `118` neg + `78` pos/straddling terms) and box `(p_1, p_2] x [l_1, l_2]`:
   - If `r_max <= 0`: `lo(p) = -r <= -r_min` and `hi >= min(1/x_2, l_1, (r_min + 1/y_2)/p_2)`.
   - If `r_max > 0`: drop when `p_1 = 0`; else `lo <= max(0, -r_min, r_max/p_1)` and `hi >= min(1/x_2, l_1, (r_min + 1/y_2)/p_2)`.
   All terms are quantized downward in exact Python `int` arithmetic at scale `Q = 10^9` (`tgt_i = ceil(Q^2)`).
3. **Step 3.3 [uses `Step 3.2`, `EX_FREE_CUTOFF_LARGE_N`]:** Verified by `python3 -O verify_phase2.py` (`require`, 0 binary floats): **all 243 boxes clear `lb > 1.000002`** (`reg1 = 81281/80000 = 1.0160125`). Since finite-`M` error is `O(log M / M) -> 0` uniformly in `(p, m)`, for all sufficiently large primes `M`, `inf_{p in (0,1/2], m in (0,299/200]} T_p(V_M; 299/200, m) > 1`. Result: **`BARRIER_FREE_CUTOFF_LARGE_N` (`mu_inf <= 299/200 = 1.495 < 3/2`)**.

## Step 4 — Phase 2 Large-`n` Scan Summary (Float Exploration, Not Claimed)
1. **Step 4.1:** Worst `inf_{p,m} T_p(V; mu, m)` found across tested large-`n` families:
   - `Q`-rough `A` in `[aN, bN] + B_inf` (`n = 200`, `Q in {1,2,6,30,210}`): `0.705` (`mu=1.20`), `0.760` (`1.25`), `0.805` (`1.30`).
   - Multi-band near `(2k+1)N` (`n = 150`, `K=6, w=0.2`): `0.729` (`mu=1.20`, `p=0.08`), `0.774` (`mu=1.25`, `p=0.08`).
   - Exact `n -> inf` `sigma_{-1}(k)` profile optimizer (`Q in {1,2,6,30}`, `50` bins on `[0.05, 5.05]`): `0.769` (`mu=1.25`), `0.863` (`1.35`), `0.915` (`1.40`), `0.972` (`1.45`), `1.002` (`1.48`, `Q=1` `3`-band-like profile).
   - `3-band{1,3,5}+inf` (`[0.85,1.25] U [2.85,3.25] U [4.85,5.15]`, `N=400`): `0.962` (`1.45`), `0.993` (`1.48`), `1.003` (`1.49`; exact B&B hit `0.999999999998` at `w=1/20` before node cap).
   - `2`-interval `[0.05,0.50] U [1.70,2.50]` (`n=200`, `mu=1.25`): `0.555`. `7`-smooth windows (`n=100`, `mu=1.25`): `0.152`–`0.460`. `2^j [A,B]` (`n=120`, `mu=1.25`): `0.632`. `n=60` SA: `0.667` (`1.25`), `0.837` (`1.40`), `0.858` (`1.45`).
2. **Step 4.2 [uses `OPEN_FREE_CUTOFF_LARGE_N`, `THM_GAIN713`]:** Next highest-upside attack: prove `mu_inf >= 1.20` or `5/4` (or `mu_inf > 1.0713`!) unconditionally for large `n >= n_0` by bounding the `k`-displacement excess `E_{p,m}(V; T)` on near-tangent pairs (combining `p` choice near `0.1`–`0.25` to kill large-`M` `sigma_{-1}(M)` spikes with an `S`-edge sparsity bound on `V`). If a zero-density `g`-correlated large-`n` killer exists below `1.25`, it must evade both `Q`-rough profiles and `p in [0.1, 0.25]`.
