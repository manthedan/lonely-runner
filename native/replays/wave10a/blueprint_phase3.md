# Wave 14A (Phase 3) Blueprint — Mixed Saturated Case 1 Sprint (`C <= 12/5`)

Target: settle **Mixed Saturated Case 1** (`mu(S_1) > 0`, `mu(B) > 0`, `0 < b_* < 2 - eps_0`, `T = empty`) on `[0, C] x Z_hat` at `C <= 12/5` (`C = 7/3` first): Path A (macroscopic closure) vs Path B (explicit finite-conductor survivor of mass `<= 1`).
Base graph: `base_native_cbe85a81/` (`cbe85a81`, `140` claims, `79` objects).
Verification: [verify_phase3.py](/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-ca28f981/verify_phase3.py), [reproduce.sh](/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-ca28f981/reproduce.sh) (`python3 -OB`, `0` floats, `-O`-safe `ValueError` checks).

## 0. Honest Outcome (Barrier-First Gate)
- **Path A (full `Z_hat` Mixed Saturated Case 1 closure at `C = 7/3` or `12/5`):** **NOT YET CLOSED.**
  Exact gap: `THM_TWO_SIDED_NEAR_UNIT_SAT` yields `f = 1` on `P_sat = (2 - eps_0, 2 + eps_0) x Omega_{eta_0}` (tiny `mu(Omega_{eta_0})`), and Wave 8A §8 Theorem C forces positive-measure saturation with unbounded `sum_{p>H, p|b} 1/p` in every unit coset `a mod P!` on `(2 - eps, 2)` — neither forces `g(y) = int_G f(y, r) dr = 1`, leaving `e(g) = 0` on general `Z_hat` (as in `EX_HALF_TWO_SIDED_SAT`).
- **Path B (explicit finite-conductor mixed-saturated survivor of mass `<= 1` at `C <= 12/5`):** **NOT FOUND.**
  All tested finite conductors `Q in {1, 2, 3, 6, 12, 15}` (plus `Q = 30` external exploratory search, `22,907` nodes, `Q = 23#` primorial test) fail at mass `<= 1`.
- **Two new pure-analytic theorems + exact finite obstructions proved below** (all phase-1 & phase-2 files intact):
  1. `THM_FINITE_CONDUCTOR_FULL_UNIT_SAT` — EVERY finite-conductor (mod `Q`) Case-1 weak-* limit at `2 < C < 4` satisfies `f = 1` a.e. on `(2 - eps_0, 2 + eps_0) x G_Q` (from `DOUBLE_AUDITED` `THM_TWO_SIDED_NEAR_UNIT_SAT` + Markov alone, zero dependency on Wave 8A Theorem C!).
  2. `THM_Q1_SLIVER_LT3` — extends Wave 8A §9 Theorem D from `C = 2` to ALL `2 < C < 3` with two-sided saturation, unconditionally killing maximal left-sliver width `e in [eps_0, min((32/51)*(2 - C/2), 3 - C - eps_0, 2/3 - eps_0)]` AND `e in [C/3, 1)` (at `C = 7/3`: `[eps_0, 80/153]` and `[7/9, 1)`; at `C = 12/5`: `[eps_0, 128/255]` and `[4/5, 1)`).

## 1. Theorem P3-1 — Finite-Conductor Full Unit-Coset Saturation (`THM_FINITE_CONDUCTOR_FULL_UNIT_SAT`)
- **Step 1 [uses `THM_TWO_SIDED_NEAR_UNIT_SAT`]:** Fix `2 < C < 4`, Case 1 (`T = empty`), weak-* limit `f: [0, C] x G -> [0, 1]` factoring through `Z/QZ` (`Q >= 1`). Let `eps_0, eta_0 > 0` be from `THM_TWO_SIDED_NEAR_UNIT_SAT`, so `f = 1` a.e. on `(2 - eps_0, 2 + eps_0) x Omega_{eta_0}`.
- **Step 2 [CRT unit lift]:** Fix `P' > max(Q, 4/eta_0)`. For any unit `u mod Q`, CRT yields `a' equiv u (mod Q)` with `a' equiv 1 (mod p)` for every prime `p <= P'`, `p nmid Q`; hence `gcd(a', P'!) = 1` and `a' + P'!G subset u + QG`.
- **Step 3 [union + Tonelli]:** For every `b in a' + P'!G`, no prime `p <= P'` divides `b`. For every finite cutoff `K`, induction gives `1 - prod_{p<=K, p|b} (1 - 1/p) <= sum_{P'<p<=K, p|b} 1/p`; taking `sup_K` yields `1 - phi(b)/b <= sum_{p>P', p|b} 1/p`. By Tonelli, `E[1 - phi(b)/b | a' + P'!G] <= sum_{p>P'} 1/p^2 < sum_{n=P'+1}^inf (1/(n-1) - 1/n) = 1/P' < eta_0/4`.
- **Step 4 [Markov + `Q`-periodicity]:** `mu((a' + P'!G) \ Omega_{eta_0}) / mu(a' + P'!G) <= 1/(P'*eta_0) < 1/4`, so `mu((u + QG) cap Omega_{eta_0}) > 3/(4*P'!) > 0`. Since `f(y, b)` is constant on `b in u + QG`, `f = 1` a.e. on `(2 - eps_0, 2 + eps_0) x G_Q`. `QED`.
- **Remark:** Wave 8A §8 Theorem C (read-only external ref) independently forces positive-measure saturation with unbounded `sum_{p>H, p|b} 1/p` on `(2 - eps, 2) x (a + P!G)`, confirming `G_Q`-saturation is necessary (not artificially strong) for every finite-conductor Path B test.

## 2. Theorem P3-2 — `Q = 1` Maximal Sliver Exclusion for ALL `2 < C < 3` (`THM_Q1_SLIVER_LT3`)
- **Step 1 [setup, uses `THM_FINITE_CONDUCTOR_FULL_UNIT_SAT`, `THM_HUNTER_WORSLEY_8TREES`]:** Fix `2 < C < 3`, `0 < eps_0 < min(C - 2, (3 - C)/4, (56/153)*(2 - C/2))`, measurable `f: [0, C] -> [0, 1]` with `int_0^C f <= 1`, obeying `B1` (blocker `y` + lifts `{x} U {my : m>=2} U {|my +- x| : m>=1}` up to `C`) and `HW` at `y -> 3^-` (`f(u) + f(2u) >= 1` a.e. on `(0, (3 - C)/2)`). By Theorem P3-1 (`Q = 1`), `f = 1` a.e. on `(2 - eps_0, 2 + eps_0)`. Set `e := ess sup {s > 0 : f = 1 a.e. on (2 - s, 2)}` (`>= eps_0`, attained by countable exhaustion), `t := 2 - e`, `z := e + eps_0`. Necessarily `e <= 1 - eps_0`.
- **Step 2 [Range 1: `e >= C/3`]:** Integrating `f(u) + f(2u) >= 1` on `(0, (3 - C)/2)` gives `(3/2) int_0^{3-C} f >= (3 - C)/2`, so `int_0^{3-C} f >= (3 - C)/3`. Since `3 - C < 1 < 2 - e`, `(0, 3 - C)` and `(2 - e, 2 + eps_0)` are disjoint, yielding `int_0^C f >= (3 - C)/3 + e + eps_0 >= 1 + eps_0 > 1`. Contradiction.
- **Step 3 [Range 2 budget: `e <= min((32/51)*(2 - C/2), 3 - C - eps_0, 2/3 - eps_0)`]:** Here `z < t/2`, `z <= 3 - C`, `2t > C`, and `t - z > 0`. Set `I_B := (t - z, t)`, `A := int_{I_B} f`, `L(z) := int_0^z f`. By maximality of `e`, pick good `y_k ↑ t` with `f(y_k) < 1`. For any `delta > 0` and `y_k > t - delta`, on `x in (z + delta, t/2)` the 4 images `x, y_k - x, y_k + x, 2y_k - x` are pairwise disjoint with `y_k + x > 2 + eps_0` and `2y_k > C` (and `3y_k - x > C`). `B1` at `y_k` yields `int_z^{t-z} f + int_{2+eps_0}^C f >= t/2 - z = 1 - 3e/2 - eps_0` (as `y_k ↑ t, delta ↓ 0^+`). Adding `int_t^{2+eps_0} f = z` yields `L(z) + A <= e/2`.
- **Step 4 [Range 2 doubling bounds]:** Since `z <= 3 - C`, `f(u) + f(2u) >= 1` a.e. on `(0, z/2)`. If `f = 1` a.e. on `(0, a)`:
  - (i) Always `L(z) >= z/3`.
  - (ii) `a >= z/4`: `(a, z/2)` and `(2a, z)` are disjoint, so `int_a^z f >= z/2 - a` and `L(z) >= z/2`.
  - (iii) `0 <= a <= z/4`: `int_a^z f >= int_a^{z/2} f + (1/2) int_{z/2}^z f >= z/2 - a - (1/2)(z/2 - 2a) = z/4`, so `L(z) >= z/4 + a`.
  - (iv) `a >= z/16`: combining `I_0 >= z/16` (wt `1`), `I_1 + I_2/2 >= z/16` (wt `1`), `I_2 + I_3/2 >= z/8` (wt `1/2`), `I_3 + I_4/2 >= z/4` (wt `3/4`) on dyadic slices `(0, z/16, z/8, z/4, z/2, z)` has coeffs `(1, 1, 1, 1, 3/8) <= 1` and RHS `(3/8) z`, proving `L(z) >= (3/8) z`.
- **Step 5 [Range 2 `x`-star & case split]:** Set `A_- := int_{I_B cap (0, C/2)} f`, `A_+ := int_{I_B cap (C/2, t)} f`, `M := 3A_+ + A_- <= 3A`, `w := 2 - C/2 - e`. For a.e. `x in (0, z/2)` with `f(x) < 1` and `y in (max(t - z + x, (C + x)/2), t - x)`, `2y - x > C` and `x < z/2 < y` leave only leaves `y - x, y, y + x in I_B` (integral `<= M`). Interval length is `min(z - 2x, w - 3x/2)`, forcing `f = 1` a.e. on `(0, a)` for `a := min(a_1, a_2)`, `a_1 := (z - M)/2 <= z/2`, `a_2 := (2/3)(w - M)`. Note `eps_0 < (56/153)(2 - C/2)` gives `w >= (3/8) z` (so `a_2(M=0) >= z/4`).
  - `a >= z/4`: `L(z) + A >= z/2 = e/2 + eps_0/2 > e/2`.
  - `a = a_1 in [z/16, z/4)`: `M > z/2 => A > z/6`, so `L(z) + A > (3/8) z + z/6 = (13/24) z > e/2`.
  - `a = a_1 < z/16`: `M > (7/8) z => A > (7/24) z`, so `L(z) + A > z/3 + (7/24) z = (5/8) z > e/2`.
  - `a = a_2 in [z/8, z/4)`: (iii) gives `z/4 + (2/3) w - M/3`, min at `M = w - 3z/16`, yielding `w/3 + (5/16) z`.
  - `a = a_2 in [z/16, z/8)`: (iv) gives `(3/8) z + M/3`, min at `M = w - 3z/16`, yielding `w/3 + (5/16) z`.
  - `a = a_2 < z/16` (incl. `a_2 <= 0`): `M > w - 3z/32 => A > w/3 - z/32`, so (i) gives `w/3 + (29/96) z`.
  - Since `e <= (32/51)(2 - C/2)`, `w/3 + (29/96) z = (2 - C/2)/3 - e/32 + (29/96) eps_0 >= e/2 + (29/96) eps_0 > e/2`. Contradiction in ALL cases. `QED`.
- **Remaining `Q = 1` sliver:** `e in (e_1, C/3)` where `e_1 = (32/51)(2 - C/2)` (`(80/153, 7/9)` at `C = 7/3`, `(128/255, 4/5)` at `C = 12/5`). At `C = 7/3, e = 3/5`, adding unused `HW(3)` on `(e/2, (3 - C)/2) = (3/10, 1/3)` (`+1/30`) flips the `x`-star bound with `y in (1 + x/2, t - x)` from `-1/80` to `+1/48 > 0` (when `B_mid = 0`).

## 3. Exact Finite-Conductor Ledger (Zero Partial Bins, Zero Survivors)
- **`Q = 12`, `C = 7/3`, `M2 = 6`, `sat = (5/3, 7/3) x G_12`:** divisor-symmetric binary (`B0 + B1 + B2 + HW`, multi-offset `{1/7, 3/7, 5/7}`) **UNSAT** (`327` clauses, `171` nodes, verified in `verify_phase3.py`).
- **`Q = 15`, `C = 7/3`, `M2 = 6`, `sat = (5/3, 7/3) x G_15`:** divisor-symmetric binary **UNSAT** (`127` clauses, `2` nodes, verified in `verify_phase3.py`).
- **`Q = 30`, `C = 7/3`, `M2 = 6`, `sat = (5/3, 7/3) x G_30`:** exploratory divisor-symmetric binary run also UNSAT (`22,907` nodes; not replayed in `verify_phase3.py` for runtime).
- **`Q = 2` hole-compensation cancellation:** inserting a hole `(2 - (k+1) eps, 2 - eps) x G_2` in `EX_HALF_TWO_SIDED_SAT` saves `(k/4) eps`, but `B1` at `(2 - (1+delta) eps, 2G)` with `x in (2 eps, k eps)` and `(2 - 5 eps, 2G)` with `x in (0, 2 eps)` forces `f = 1` on `(0, k eps) x G_2` (cost `(k/4) eps`), exact net saving `0` (retaining `+(3/4) eps` excess).
- **`Q = 23# = 223092870` primorial test (`EX_PRIMORIAL_23_KILL`):** `f = 1` on `(0, 2+eps) x G_Q`, `(1, 2) x 2O`, `(2/3, 1) x 2^k G_Q`, `S x (G \ G_Q)` has exact mass `5/6 + phi(23#)/23# = 4043747/4056234 < 1` (first primorial `< 1`; `19#` is `> 1`), passes `B0` on `G_Q U O U 2^k G_Q`, **killed by `B0` at `(3/4, 10)` and by `B1` at `(y=3/2, x=1/4, b=2, c=5)`**.

## 4. Phase-3 Verdict & Next Precision Target
- **Verdict:** Neither Path A (unconditional Case 1 closure on `Z_hat` at `C <= 12/5`) nor Path B (mass `<= 1` mixed-saturated survivor) is reached yet.
- **Exact sharpened frontier (`BARRIER_CASE1_MIXED_S1_B`):** `Q = 1` is now closed except `e in (e_1, C/3)` (and every finite conductor `Q` is forced to satisfy `f = 1` on `(2 - eps_0, 2 + eps_0) x G_Q`). Closing **general `Z_hat`** requires replacing `e(f)` (which equals `0` for `EX_HALF_TWO_SIDED_SAT`) with a **fiberwise / Haar-average rigidity law** coupling `S_1 = {f = 1} \ P_sat` to `B = {f < 1/2}` (e.g. closing `OPEN_CONJ_TWO_SIDED_7D`: `int f >= 1 + (3/2)*eps_0*mu(Omega_{eta_0})`), OR closing the remaining `Q = 1` sliver `((32/51)(2 - C/2), C/3)` to establish `THM_Q1_ALL_LT3_CLOSED` as a stepping stone.
