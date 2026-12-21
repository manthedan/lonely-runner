# Wave 23A Blueprint: `THM_PRIME_FIBERS` Barrier & Effective `THM_COPRIME_SHELLS`

Base DAG: `main/native/` @ `46bff82e4d1af7a9354d04d1fe9c45d45d39ea56` (`265` claims, `164` objects).
Strikes: (1) sharp `1/log n` barrier on single-modulus fiber deductions in `THM_PRIME_FIBERS`; (2) `4x` sharpened, zero-`polynomial-height` effective shell theorem `THM_COPRIME_EXP_SHELL` + honest effective-cutoff barrier `BARRIER_EFFECTIVE_COPRIME_SHELL`.

---

## Strike 1 — `BARRIER_PRIME_FIBERS_SINGLE_MOD` (`OBJ_MULTISCALE_PRIME_PACK`, `EX_PRIME_FIBERS_PACK`)

**Goal.** Test whether replacing primes `p in [Y, X]` in `THM_PRIME_FIBERS` Step 7 by composite / `z`-rough squarefree moduli `m in [Y, X]` (where `Q/phi(Q) = O(R)`) eliminates the `1/log n` loss in `S_g(h) >= (n/(h log n)) exp(-K R^3)`.
**Verdict.** **NO — sharp `1/log n` barrier.** Even covering **100%** of all `z`-rough squarefree `m in [Y, X]` (`z = (log n)^4`) AND all but `o(1)` weight of **all** integers `m in [Y, X]` (no roughness or squarefree restriction) requires only `O_eps((W+1) n / (h log n))` multiples `h d <= n^{1+eps}` (for any fixed `eps > 0`, a fortiori `n^{C+4}` with `C >= 1`).

1. **Step 1.1 [uses THM_PRIME_FIBERS].** Fix `eps > 0` (take `eps = C + 3 >= 4` for `a <= n^{C+4}`), `h >= 1` with `h <= n^{eps/2}` and `X = n/(4h) >= n^{delta_0}` (fixed `delta_0 > 0`), `W >= 1`, `Y = X e^{-W}`, and `z = (log n)^4` (for `n` sufficiently large). Put `delta = 1/2` and partition `[log z, log X + 1/2]` into bins `J_k = [t_k, t_k + 1/2)` with `t_k = log z + k/2` and prime sets `P_k = {p prime : log p in J_k}`.

2. **Step 1.2 [uses 1.1, OBJ_MULTISCALE_PRIME_PACK].** For each integer `1 <= s <= s_max := floor(log n / (4 log log n))` and bin `k`, define block size `b_{s,k} = max(1, floor(eps log n / (4 s (t_k + 1/2))))`. Partition `P_k` into `Q_{s,k} = ceil(|P_k| / b_{s,k})` disjoint blocks `B_{s,k,1}, ..., B_{s,k,Q_{s,k}}` of size `<= b_{s,k}`. A sorted bin-multiset `k = (k_1 <= ... <= k_s)` is valid if `log Y - s/2 < sum_{i=1}^s t_{k_i} <= log X`. For every valid `k` and block-index tuple `j = (j_1, ..., j_s)` (`1 <= j_i <= Q_{s,k_i}`, nondecreasing within equal bins), include `d(k,j) = lcm(bigcup_{i=1}^s B_{s,k_i,j_i})` in `D_s`, and set `D = bigcup_{s=1}^{s_max} D_s`.

3. **Step 1.3 [uses 1.2].** **100% coverage & height.** Every squarefree `z`-rough `m = p_1 ... p_s in [Y, X]` (`z < p_1 < ... < p_s`) satisfies `s <= s_max`; its bin tuple `k` satisfies `sum t_{k_i} <= log m <= log X` and `sum t_{k_i} > sum (log p_i - 1/2) >= log Y - s/2`, so `k` is valid, and its block indices `j` give `m | d(k,j)`. For height, `log d(k,j) <= sum_{i=1}^s b_{s,k_i}(t_{k_i} + 1/2)`. Terms with `b_{s,k_i} = 1` sum to `<= sum (t_{k_i} + 1/2) <= log X + s/2`; terms with `b_{s,k_i} >= 2` each pay `<= eps log n / (4s)`, summing to `<= (eps/4) log n`. Since `s/2 <= log n / (8 log log n) <= (eps/4) log n` for large `n`, `log d(k,j) <= (1 + eps/2) log n`, hence `h d(k,j) <= n^{1+eps}` (since `h <= n^{eps/2}`).

4. **Step 1.4 [uses 1.2].** **Block-rounding control (PNT only, zero short-interval inputs).** For large `n`, `e^{t_k} >= z = (log n)^4` gives `|P_k| = pi(e^{t_k+1/2}) - pi(e^{t_k}) >= e^{t_k} / (4 t_k)` (since `e^{1/2} - 1 > 1/4`). If `b_{s,k} = 1`, `|P_k|/b_{s,k} >= (log n)^4 / (16 log log n)`. If `b_{s,k} >= 2`, `b_{s,k} <= eps log n / (4 s t_k)`, so `|P_k|/b_{s,k} >= s e^{t_k} / (eps log n) >= s (log n)^3 / eps`. Since `s <= log n / (4 log log n)`, `s^2 / min_k(|P_k|/b_{s,k}) = o(1)`. Letting `m_k` be the multiplicity of bin `k` in `k`,
   `prod_k binom(Q_{s,k} + m_k - 1, m_k) <= prod_k (|P_k|/b_{s,k} + s)^{m_k} / m_k! <= (1 + o(1)) prod_k (|P_k|/b_{s,k})^{m_k} / m_k!`.

5. **Step 1.5 [uses 1.4].** **Exact Stieltjes simplex bound.** For all `x > 0`, `1/max(1, floor(x)) <= 2/x`; hence for `p_i in P_{k_i}` (`t_{k_i} + 1/2 <= 2 log p_i` since `z >= 3`), `1/b_{s,k_i} <= 16 s log p_i / (eps log n)`. Multinomial symmetry over ordered tuples `(k_1, ..., k_s)` and `p_1 ... p_s < e^{s/2} X` give
   `|D_s| <= (1 + o(1)) (e^{s/2} X / s!) (16 s / (eps log n))^s sum_{p_1,...,p_s > z,\ e^{-s/2} Y < p_1...p_s < e^{s/2} X} prod_{i=1}^s (log p_i / p_i)`.
   By Mertens (`|sum_{p <= t} (log p)/p - log t| <= C_M`), for `log z >= 2 C_M` we have `S(t) = sum_{z < p <= t} (log p)/p <= log t` for all `t >= z` (and `S(z) = 0`). Define `A_k(U) = sum_{p_1,...,p_k > z,\ p_1...p_k <= U} prod (log p_i / p_i)`. By induction, `A_k(U) <= (log U)^k / k!` with zero error term: for `k >= 2`, Abel summation gives `int_z^U (log U - log x)^{k-1} dS(x) <= (k-1) int_1^U (log x)(log U - log x)^{k-2} dx/x = (log U)^k / k`.

6. **Step 1.6 [uses 1.5].** **Super-exponential convergence.** Fixing `p_1, ..., p_{s-1}` with product `P < e^{s/2} X`, `p_s in (e^{-s/2} Y/P, e^{s/2} X/P)` has log-ratio `W + s`, so `sum_{p_s} (log p_s)/p_s <= W + s + c_1` (Mertens, including `e^{-s/2} Y/P < 2`). Using `log(e^{s/2} X) <= 2 log n` gives `A_{s-1}(e^{s/2} X) <= (2 log n)^{s-1} / (s-1)!`. Therefore
   `|D| = sum_{s=1}^{s_max} |D_s| <= (1 + o(1)) (X / log n) sum_{s=1}^{inf} (W + s + c_1) * 2^{s-1} * e^{s/2} * (16 s / eps)^s / (s! (s-1)!) = O_eps((W + 1) n / (h log n))`.
   Setting `A_h = {h d : d in D} subset [1, n^{1+eps}]` gives `S_1(h) = |A_h| = O_eps((W + 1) n / (h log n))` while `S_1(h m) >= 1` for **100%** of all `z`-rough squarefree `m in [Y, X]`.

7. **Step 1.7 [uses 1.3, 1.6, EX_PRIME_FIBERS_PACK].** **Extension to ALL `m in [Y, X]` (zero roughness / squarefree cutoff).** Put `T = exp(sqrt(log n))`. For each dyadic range `[U, 2U)` with `U = 2^j <= T`, group integers in `[U, 2U)` into `ceil(U / b_0)` blocks of size `b_0 = max(1, floor(eps log n / (4 log(2U))))` (taking `L = lcm` of each block, so `log L <= (eps/4) log n`), and multiply by `D(Y/(2U), X/U; z, eps/2)`. Total size:
   `O_eps((W+1) X / log n) sum_{j=0}^{floor(sqrt(log n)/ln 2)} (8(j+1) ln 2 / (eps log n) + 2^{-j}) = O_eps((W+1) n / (h log n))`,
   with `h L d' <= n^{1+eps}`. Uncovered `m in [Y, X]` either have `p^2 | m` for some `p > z` (weight `<< (W+1)(log n)/(z log z) = o(1)` in `(log m)/m`) or `z`-smooth part `m_{<=z} > T`. With `theta = 1/(4 log log n)` (`p^theta <= e` for `p <= z`), Rankin gives
   `sum_{u > T, P^+(u) <= z} 1/u <= T^{-theta} prod_{p <= z} (1 - p^{theta-1})^{-1} << (log log n)^{2e} exp(-sqrt(log n)/(4 log log n))`,
   so total uncovered weight in `sum (log m)/m` is `o(1)` (even for `W = K_0 R^3 = O((log log n)^3)`).

8. **Step 1.8 [uses 1.6, 1.7].** **Scope & escape route.** `BARRIER_PRIME_FIBERS_SINGLE_MOD` kills the Step 6->7 single-modulus fiber deduction for any `z in [2, X^{1/2}]`, fixed or growing `h <= n^{min(eps/2, 1-delta_0)}`, and height exponent `1 + eps` (including `C + 4 >= 5`). It does **not** assert `p_n(V) < n^{-C-3}` for `V = V_odd U A_h` (the barrier is on the implication "`S_g(hm) >= 1/1000` on almost all `m` => `S_g(h) >= c n/h`"). Breaking past `n/(h log n)` requires shrinking the denominator cutoff from `n^{C+4}` to `O(n)` (where `b_{s,k} = 1` forces failure of packing) or exploiting multi-modulus / core-hitting measure directly (e.g., `THM_HEIGHT_MILL_2001` / `THM_CASE2_ALL_HEIGHT`).

---

## Strike 2 — Effective `THM_COPRIME_EXP_SHELL` & `BARRIER_EFFECTIVE_COPRIME_SHELL`

**Goal.** Eliminate the ineffective `THM_POLYNOMIAL_HEIGHT_MAJORITY` black box from `THM_COPRIME_SHELLS` (`OPEN_COPRIME_EXACT_LRC`), or sharpen the effective dichotomy and pinpoint the exact bottleneck for an explicit `N_0`.
**Verdict.** **Path B + `4x` sharpened Path A reduction.** We eliminate `THM_POLYNOMIAL_HEIGHT_MAJORITY` under exponential (not polynomial) height `A <= 2^{-J} * 2 L_h`, slash `J` from `800` to `99` (for `51n/100`), lower the majority cutoff to `floor(n/2) + 3` (`L > 1/n`) and `ceil(n/2) + 1` (`L > 1/(n+1)`), and isolate the exact barrier preventing an unconditional explicit `N_0`.

9. **Step 2.1 [uses OBJ_EXP_SHELL_THRESH].** **Exact centered excess lemma.** For any `n >= 5`, `r in {1/n, 1/(n+1)}`, `alpha in {0, 1/2}`, and real `T >= 0`,
   `E_alpha(T) := int_{alpha}^{alpha+T} (1_{||u|| <= r} - 2r) du <= r(1 - 2r)`.
   *Proof.* `E_alpha` is 1-periodic. For `alpha = 0` and `s in [0, 1]`, `E_0(s) = s(1-2r)` on `[0, r]`, `r - 2rs` on `[r, 1-r]`, and `(s-1)(1-2r) <= 0` on `[1-r, 1]`; max is `r(1-2r)` at `s = r`. For `alpha = 1/2`, `E_{1/2}(s) = -2rs <= 0` on `[0, 1/2-r]`, `s - 1/2 + r - 2rs` on `[1/2-r, 1/2+r]`, and `2r(1-s)` on `[1/2+r, 1]`; max is `r(1-2r)` at `s = 1/2 + r`.

10. **Step 2.2 [uses 2.1, THM_COPRIME_PRIME_POWER_TAIL].** **Sharpened half-period dyadic shell (`THM_COPRIME_EXP_SHELL`).** Let `n >= 5`, `V` be `n` distinct pairwise-coprime positive integers, `r in {1/n, 1/(n+1)}`, and `h = floor((n-1)/2)` (for `r = 1/n`) or `h = floor(n/2)` (for `r = 1/(n+1)`). Assume `L(V) <= r`. At `t = 1/2`, a unique even `e in V` exists. For each `1 <= d <= h`, `2d < 1/r`, so `t = 1/(2d)` gives `2d | e`, hence `e >= 2 L_h >= 2^h` (elementary: `h binom(h-1, j) | L_h`).
    Fix integers `J, A >= 1` with `A <= 2^{-J} * 2 L_h` (so `e >= 2^J A`). Sample `j ~ Unif{0, ..., J-1}`, `t = 1/2 + x`, `x ~ Unif[0, a_j]`, `a_j = 2^{-j}/(4A)`.
    - Every `v <= A` is odd (since `e >= 2A > A`) and has `v a_0 <= 1/4 < 1/2 - r` (`n >= 5`), hence hit probability `0`.
    - Every odd `v > A` with `T_j = v a_j < 1/2 - r` has hit probability `0`. On `T_j >= 1/2 - r`, Step 2.1 gives hit probability `<= 2r + r(1-2r)/T_j`. Letting `j_0` be maximal with `T_{j_0} >= 1/2 - r`, `sum_{j=0}^{j_0} 1/T_j < 2/(1/2 - r) = 4/(1-2r)`. The `(1-2r)` cancels identically: `sum_{j=0}^{J-1} P_j(v) < 2Jr + 4r`.
    - For `e`, `T_{J-1} = e a_{J-1} >= 1/2`, so `sum_{j=0}^{J-1} 1/T_j < 4`, giving `sum_{j=0}^{J-1} P_j(e) < 2Jr + 4r(1-2r) < 2Jr + 4r`.
    Union bound over `m_hi = |V cap (A, inf)|` gives total hit probability `< 2 m_hi r (1 + 2/J)`. Thus `2 m_hi r (1 + 2/J) <= 1` contradicts `L(V) <= r` (strict complement measure `> 0`), proving **`L(V) > r`**.

11. **Step 2.3 [uses 2.2].** **Explicit quantitative consequences (completely effective, zero `polynomial-height`).**
    - (a) `r = 1/n`: if `A <= 2^{-J} * 2 L_{floor((n-1)/2)}` and `|V cap [1, A]| >= n - floor(n J / (2(J+2)))`, then `L(V) > 1/n`.
    - (b) `r = 1/(n+1)`: if `A <= 2^{-J} * 2 L_{floor(n/2)}` and `|V cap [1, A]| >= n - floor((n+1) J / (2(J+2)))`, then `L(V) > 1/(n+1)`.
    - **51% core upgrade:** `98/100 * (1 + 2/J) < 1` holds at **`J = 99`** (vs `J = 800` in `THM_COPRIME_SHELLS`, `8.08x` smaller; `J = 98` gives `== 1`). Exact `2 L_{floor((n-1)/2)} >= 2^99 * n^C` holds at `n >= 143` (`C=0`), `147` (`C=1`), `159` (`C=2`), `203` (`C=5`) (down from `1127, 1149, 1171` at `J = 800`).
    - **Minimal majority:** Since `log_2(2 L_h) ~ h / ln 2 ~ 0.721 n`, at `r = 1/n`, `|V cap [1, A]| >= floor(n/2) + 3` (`k = 2` for `n` even) suffices with `J = floor((n-4)/2) + 1`, `A ~ 2^{0.22 n}` (elementary `2^h`: `k = 3`, `J = floor((n-6)/3)+1`, `A ~ 2^{n/6}`); at `r = 1/(n+1)`, `|V cap [1, A]| >= ceil(n/2) + 1` suffices with `J = floor(2(n-2)/3) + 1`, giving `A_max >= 2^{32}` at `n = 400`.

12. **Step 2.4 [uses 2.3, THM_COPRIME_3Q, THM_COPRIME_SHELLS].** **Why `THM_COPRIME_3Q` does NOT drop `50%` to `26%` on `S_*(A, J)`.** On `t = 1/2 + x`, `x in [0, a_j]` with `a_j << 1`, pairwise coprimality forces `B_T(V_hi) = 0` for `T < min V_hi`, yet Fourier modes `h_1 v_i + h_2 v_k` integrate to `~1` on `[0, a_j]` whenever `|h_1 v_i + h_2 v_k| << 1/a_j` (not only `= 0`). For `V_hi = {p_i prime approx M alpha_i}` (`M >> 2^J A`), `p_i/p_k` approximates arbitrary rationals `p/q` (`p, q <= n`) within `O(1/M)`, making the local law on `[0, a_j]` indistinguishable from a constant-shift `1/2` general LRC instance of size `|V_hi|`; `THM_COPRIME_3Q` (`3/4`) does not transfer verbatim to `[0, a_j]`, and applying it on `[0, 1]` caps at `c = 3/4 < 1`.

13. **Step 2.5 [uses 2.3, 2.4, THM_STRUCT_DUAL_FREIMAN, AUDIT_9D_THM3_DET, AUDIT_9D_THM5_CUTOFF].** **Exact bottleneck (`BARRIER_EFFECTIVE_COPRIME_SHELL`).**
    - (i) **High-speed vacuum:** If `e in [M/n, 2M/n]` (`D_* | e`) and `V_odd subset [M, 2M]` with `M >> 2^{10 n}` (every `v_p` for `p <= n` placed in `[M/n, 2M/n]` or `[M, 2M]`), then `THM_COPRIME_DIV_REDUCTION`, `THM_COPRIME_PRIME_POWER_TAIL`, and all `q`-shells (`2 <= q < n`) are satisfied/blocked (`v_q` covers `[1/q - 1/(nv_q), 1/q + 1/(nv_q)]` which contains the safe window `|x| < 1/(q max V)`), and `|V cap [1, 2^{n/2}]| = 0`.
    - (ii) **Lattice/height gap:** `AUDIT_9D_THM3_DET` (effective via RSD17) + `THM_STRUCT_DUAL_FREIMAN` gives `V = U c` with `m <= n/2 + O(n/log n)` and `det(U^T U)^{1/2} <= (O(log^5 n))^r = exp(O(n log log n))`; even `AUDIT_9D_THM5_CUTOFF` (conditional on LRC for `s < n`, open past `0.5275 n`) gives only `||V||_2 <= n^{n/2} exp(O(n log log n)) >> 2 L_{floor(n/2)} = exp((1/2 + o(1)) n)`, missing `THM_COPRIME_EXP_SHELL`'s exponential-height threshold. (Note: `t = 1/2 + 1/(3M)` clears `>= 1/12` only for integer-multiple clusters `M w_i + r_i` with `|r_i| <= M/4`, not general `V_odd subset [M, 2M]`.)
    - (iii) **Ineffectivity locus:** `THM_POLYNOMIAL_HEIGHT_MAJORITY` uses compactness/diagonalization in `torus-lines` Thm A/B (no numerical constants) and a subsequence contradiction in `polynomial-height/remainder.md`. Thus **no explicit finite `N_0`** follows from current DAG theorems for `OPEN_COPRIME_EXACT_LRC`. Closing it requires either (A) effectivizing `torus-lines` + the weighted inverse theorem down to exponential height `A <= 2^{(1/2 - eps) n}` (which plugs straight into Step 2.3!), or (B) proving constant-shift LRC at `c = 3/4` on `[0, a_j]` together with handling `|V cap [1, A]| <= n/4`.

---

## Barrier & DAG Ledger

| Card ID | Kind | Status | Role |
|---|---|---|---|
| `OBJ_MULTISCALE_PRIME_PACK` | `proto_definition` | `proved_unaudited` | Bin-block LCM cover `D(Y,X;z,eps)` |
| `EX_PRIME_FIBERS_PACK` | `family` | witness | Explicit `A_h = {h d}` hitting 100% of `z`-rough `m in [Y,X]` |
| `BARRIER_PRIME_FIBERS_SINGLE_MOD` | `barrier` | `PROVED_UNAUDITED` | Sharp `1/log n` ceiling on `THM_PRIME_FIBERS` Step 6->7 |
| `OBJ_EXP_SHELL_THRESH` | `proto_definition` | `proved_unaudited` | Sharpened half-period dyadic shell `S_*(A, J)` |
| `THM_COPRIME_EXP_SHELL` | `theorem` | `PROVED_UNAUDITED` | Effective exp-height shell (`J=99`, `floor(n/2)+3` / `ceil(n/2)+1`) |
| `BARRIER_EFFECTIVE_COPRIME_SHELL` | `barrier` | `PROVED_UNAUDITED` | Exact bottleneck blocking unconditional explicit `N_0` |
