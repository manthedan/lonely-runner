# Wave 12D Blueprint: Audit of Lemma A2.0 and Sharp Finite-`V` Ceiling of `T_p(V; mu, m)`

## Verdict
- **Step 1 (Audit):** Wave 8C `Lemma A2.0` and `Corollary A2` are **VALID**; the core pairing inequality for arbitrary real cutoff `ell` is **already Lean-verified** in `formalize-coprime-clearance/coprime-clearance/lean/CoprimeClearance/Cover.lean:pairing`.
- **Step 2 (Barrier-First Gate):** **PATH B** triggers for ALL finite `V` (`n >= 2`). Wave 8C Conjecture A (`mu = 13/10`, `c = 0.65`) and the `c = 0.70` grid finding are **FALSIFIED** with exact `Fraction` proofs over **all real `(p, m) in (0, 1/2] x (0, mu]`** (not just grids!).
- **Sharp proved ceiling:** `mu_max <= 14/11` (`c_max <= 7/11 = 0.63636...`), via `EX_FREE_CUTOFF_KILL = {27,60,72,160,192,270,720}` (`n = 7`, `T_p > 1.03` at `mu = 14/11 + 10^{-5}`); 3-cube `EX_CUBE_13` reaches `0.992978` at `mu = 5/4`.
- **Pivot:** Stop proving `T_p(V; mu, m) < 1` for all `n >= 2` above `14/11`; the surviving regime is **large `n`** (`OPEN_FREE_CUTOFF_LARGE_N`), where `S = ceil(2n/mu)` ratio graphs appear sparse.

## Step 1 — Audit of `Lemma A2.0` and `Corollary A2`
1. **Step 1.1 [uses `THM_COPRIME_3Q`]:** Inspect `Cover.lean` lines 101–107 (`formalize-coprime-clearance`). Theorem `pairing (ℓ : ℝ)` proves, for every finite `V subset Z_{>0}`, `c > 0`, `D = 2c/n = mu/n`, `p > 0` with `D(1+p) < 1`, and **arbitrary** `ℓ : ℝ`:
   `1 <= |U_c(V)| + (mu - sum_{v in V} v * min(D/v, ℓ)) + p^{-1} sum_{v in V} sum_{0<=i<v} |U_c(V) cap wing_{v,i}| + sum_{v!=u} C_ℓ(v, u)`.
   The Lean proof never invokes `sum v A_v = 1`; it uses only `D(1+p) < 1` and `cover_bills` + `bill_bound`.
2. **Step 1.2 [uses `Step 1.1`]:** Check `d = j/u - i/v > 0` and seam folding: `Cover.lean:fold_le` folds `z > R` by `R+1-t` with zero measure loss; for `z > 0`, `pz - b <= r` gives `r + b >= pz > 0`, and averaging with `r >= -z >= -a` yields `2d = (2r + b) + a > 0`, while `u = v` is impossible since `D(1+p) < 1`.
3. **Step 1.3 [uses `Step 1.1`]:** Check the wing second-moment bound for `0 < p <= 1/2` and `D < 1` (automatic from `D(1+p) < 1`): distinct retained centers satisfy `0 < R` and `R + p a_v <= 1 - 1/v + (1/2+p) a_v < 1`, diagonal contributes `<= sum_v v p a_v = p mu`, and off-diagonal overlap requires `|d| <= max(a_v, a_u)` (at most `2 P max(a_v, a_u)` pairs each of overlap `<= p min(a_v, a_u)`), contributing `<= 2 p mu^2`. Thus `int Y^2 <= p mu + 2 p mu^2`, independent of `m`.
4. **Step 1.4 [uses `Step 1.3`]:** Apply `2 L 1_U Y <= L^2 1_U + Y^2` to get `p^{-1} int_U Y <= (L/(2p))|U| + (mu + 2 mu^2)/(2L)`. Set `sigma = 1 - T_p(V; mu, m) > 0` and `L = (mu + 2 mu^2)/sigma > 0` to obtain `|U_c(V)| >= p sigma^2 / (2 p sigma + mu + 2 mu^2) > 0`. Result: **`AUDIT_FABLE_A2_0` PASS**.
5. **Step 1.5 [uses `Step 1.1`]:** Note admissible range sharpening: `Cover.lean` requires only `D(1+p) < 1` (i.e. `mu(1+p) < n`), which for `n >= 2` and `mu < 2` is implied by `c(1+p) < 1`; for `p > 1/2`, only the `Y^2` constant changes (`2p(1+2p)mu^2`).

## Step 2 — Mechanism of Failure: `S = ceil(2n/mu)` Ratio Graphs
1. **Step 2.1 [uses `OBJ_ONE_SIDED_CUTOFF_CERT`]:** For an unordered pair `{v, u}` with `g = gcd(v, u)`, `v_1 = v/g`, `u_1 = u/g`, and `k = 1` displacement `d = g/(vu)`, we have `r = (2 - D(v_1 + u_1)) g / (2vu)`. Whenever `D(v_1 + u_1) = 2 + eps` with `0 < eps` small and `p` small enough that `A_v <= (r+b)/p` and `A_u <= (r+a)/p`, the untruncated pair cost collapses to `g(a_v + a_u + 2r) = 2/(v_1 u_1)`.
2. **Step 2.2 [uses `Step 2.1`]:** Take `S = ceil(2n/mu)` and choose `V` to be a `y`-smooth integer set (or `S`-sum hypercube `prod_{j=1}^d {a_j, S - a_j}`) dense in edges `(v, u)` with `v_1 + u_1 = S`. Each `S`-edge adds up to `2/(v_1 u_1)` at `k = 1`, while remaining pairs contribute the continuum background.
   - Example `EX_FREE_CUTOFF_KILL = {27, 60, 72, 160, 192, 270, 720}` (`n = 7`, `2-3-5`-smooth, `S = 11`): `10` of `21` pairs satisfy `v_1 + u_1 = 11` (edges with `(v_1, u_1) in {(1,10),(2,9),(3,8),(5,6)}`), with `sum 2/(v_1 u_1) = 49/45`.
   - Example `EX_CUBE_13 = {72, 84, 162, 189, 240, 280, 540, 630}` = primitive `{3,10} x {4,9} x {6,7}` (`n = 8`, `S = 13`): hits `0.992978` at `mu = 5/4` and `0.994316` at `mu = 16/13 + 10^{-4}`.
3. **Step 2.3 [uses `Step 2.1`]:** For `n = 2`, `V = {1, 2}` has `S = 3`, `L(V) = 1/3 = (2/3)/2`, and `U_{mu/2}({1,2}) = empty` for all `mu > 4/3`; hence by `Corollary A2`, `T_p({1,2}; mu, m) >= 1` for every `mu > 4/3` and every admissible `(p, m)` (`EX_PAIR_1_2`).

## Step 3 — Exact Continuous-`(p, m)` Barrier Proof (Zero Floats, Zero Grid Gaps)
1. **Step 3.1 [uses `OBJ_ONE_SIDED_CUTOFF_CERT`]:** Reparametrize `m in (0, mu]` bijectively by `lam in (0, D/min V]`. Write `T_p(V; mu, lam) = sum_v (D - min(D, lam*v)) + sum_{v!=u, k>=1} cnt(v,u,k) * max(0, min(a, lam, (r+b)/p) - max(0, -r, r/p))`, keeping only terms with `r+b > 0`, `-a < r < p_hi * a`.
2. **Step 3.2 [uses `Step 3.1`]:** For any exact rational box `p in (p_1, p_2]` (`0 <= p_1 < p_2 <= 1/2`), `lam in [lam_1, lam_2]`:
   - Truncation cost is minimized at `lam_2`: `sum_v (D - min(D, lam*v)) >= sum_v (D - min(D, lam_2*v))`.
   - For `r <= 0`: `lo(p) = -r` exactly and `hi(p, lam) >= min(a, lam_1, (r+b)/p_2)`.
   - For `r > 0`: drop if `p_1 = 0`; else `lo(p) <= r/p_1` and `hi(p, lam) >= min(a, lam_1, (r+b)/p_2)`.
   - On `lam in (0, lam_0]` with `sum_v (D - min(D, lam_0*v)) > target`, drop all pair terms.
   Subdividing until every box satisfies `box_lb > target` yields a finite, exact-`Fraction` proof over **all real `(p, m) in (0, 1/2] x (0, mu]`**.
3. **Step 3.3 [uses `Step 3.2`, `EX_FREE_CUTOFF_KILL`, `EX_N7_130`, `EX_N6_140`]:** Verified by `python3 -O verify_wave12d.py` (`require`, 0 binary floats):
   - `EX_FREE_CUTOFF_KILL` (`n=7`, `true c = 35/11`), `mu = 14/11 + 10^{-5}` (`c approx 0.63637`): `T_p > 1.030019` (`1088` boxes); strict `j < u`: `T_p > 1.000050` (`324` boxes). Spot-checks at `p = 1, 2, 4` also stay `>= 1.0345`.
   - `EX_N7_130` (`n=7`, `true c = 35/11`), `mu = 13/10` (`c = 0.65`): `T_p > 1.000018` (`946` boxes); strict `j < u`: `T_p > 1.000004` (`1140` boxes). **Falsifies Wave 8C Conjecture A (`FALSE_FABLE_CONJ_A`).**
   - `EX_N6_135` (`n=6`, `true c = 8/3`), `mu = 27/20`: `T_p > 1.000135` (`114` boxes).
   - `EX_N6_140` (`n=6`, `true c = 8/3`), `mu = 7/5` (`c = 0.70`): `T_p > 1.000660` (`216` boxes); `EX_N7_140` (`n=7`): `T_p > 1.000012` (`172` boxes). **Falsifies `c = 0.70` universal claim.**
   - `EX_N10_145` (`n=10`), `mu = 29/20`: `T_p > 1.000015` (`258` boxes).
   - `EX_CUBE_13` (`n=8`, `true c = 48/13`): exact near-miss `0.992978` at `mu = 5/4`, `0.994316` at `mu = 16/13 + 10^{-4}`.
4. **Step 3.4 [uses `Step 3.3`]:** Every killer above has `true c >= 8/3` (`2.67`–`3.69`), far above `0.64`; they defeat the one-sided certificate, not LRC.

## Step 4 — Large-`n` Diagnostic & Recommended Pivot (`OPEN_FREE_CUTOFF_LARGE_N`)
1. **Step 4.1 [float exploration, not claimed]:** Structured large-`n` scans (`n = 20..240`) show finite-`n` `O(1/n)` bumps over the continuum limit `mu - 1/2`:
   - `V = {p_r, (S-1)p_r}` (`n = 20`, huge primes `p_r`) gives `1.0022` at `mu = 1.45` (`0.95 + 0.052`), `0.8399` at `mu = 1.25`, decaying to `mu - 1/2` as `n -> inf`.
   - Contiguous `[A, A+n)` (`n = 240`, true `gcd`): worst `0.616` (`mu = 1.25`), `0.779` (`mu = 1.40`), `0.832` (`mu = 1.45`). Primes (`n = 240`): `0.749` (`mu = 1.25`), `0.899` (`mu = 1.40`), `0.949` (`mu = 1.45`).
   - Ratio-`S` hypercubes `prod_{j=1}^d {a_j, S-a_j}` at `mu = 1.25` peak at `d = 3` (`0.993`) and drop at `d = 4` (`0.936`).
   - Note: `T_p` with `g = 1` forced on `[0.55N, 2N)` (`n = 120`) reaches `1.046` at `mu = 1.45` (`0.819` at `mu = 1.25`), so any proof of `mu = 5/4` for large `n` must use the arithmetic sparsity of `g = 1` (or `S`-edge density `|E(G_S)|`) — not a blind density-1 bound!
2. **Step 4.2 [uses `BARRIER_FREE_CUTOFF_CEILING`, `THM_GAIN713`]:** **Two clean next attacks:**
   - **Route 1 (large-`n` `T_p`):** Bound `|{(v,u) in V^2 : (v+u)/gcd(v,u) = S}|` for `S approx 2n/mu` (or sum `2/(v_1 u_1)` over `S`-edges via multiplicative-energy bounds on `R_S = {a/(S-a) : gcd(a,S)=1}`), targeting `mu = 5/4` (`0.625/k`) for all `n >= n_0`.
   - **Route 2 (non-uniform truncation):** Free individual cutoffs `A_v in [0, D/v]` (already valid in `Cover.lean`!). First test on `EX_FREE_CUTOFF_KILL` and `EX_CUBE_13` in `< 2s`.
