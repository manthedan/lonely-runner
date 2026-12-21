# Wave 30B Phase 2 — `THM_UNIT_PRESSURE` / `THM_THIRD_PAYMENT` Closure of `r > 1/2` & `[5/3, 2)` Duals

1. **Upstream sync & scope audit (`674f37db`, `DOUBLE_AUDITED`).**
   - `THM_THIRD_PAYMENT` (`C = 9/4`, `|V_n| <= n + o(n)`): absolute `eta > 0` forces all but `o(n)` labels with `5/3 - eta <= q/n < 2` and `rho(q) > 1 - eta` to occur (`2 \nmid q` since `eta < 1/2`, so **odd** near-units only; NO even-label saturation).
   - `THM_UNIT_PRESSURE` (`2 < C < 3`, `a_0 = (3 - C)/3`, `L = log(2/a_0)`): absolute `c > 0` forces all but `o(n)` labels to occur on `[2 - a_0, 2]` with `rho > 1 - c a_0/L^2`, on `[2, 2 + c a_0/L^3]` with `rho > 1 - c a_0/L^3`, and on `[2 - a_0 - c a_0/L, 2 - a_0/6]` with `rho > 1 - c a_0/L`.
   - `THM_SIX_CONTACT` (`C <= 5/2`, mod-12 unit persistence on `(5/4, 2)` and `(2, 9/4)`): forces `f = 1` a.e. for `(r, 6) = 1` on `(2 - 1/30 - eps_0, 2 + 1/6 + eps_0)`; combined with `THM_THIRD_PAYMENT`, `[5/3 - eta, 13/6 + eps_0)` (`bins 40..51`).
   - Note: `674f37db` already merged all 12 `*_W28B_*` cards as `PROVED_UNAUDITED`/`OPEN`; `delta_claims.jsonl` upgrades the 10 `PROVED_UNAUDITED` cards to `AUDITED` (4 `OBJ_W28B_*` to `audited`) and appends all new `*_W30B_*` cards with zero ID collisions.

2. **Theorem (`THM_W30B_R_GT_HALF_CLOSURE`) — 100% closure of `r > 1/2` for all `2 < C <= 9/4`.**
   - *Hypotheses:* Actual almost-cover `V_n \subset [1, Cn]` (`2 < C <= 9/4`, `|V_n| <= n + o(n)`, `p_n -> 0`) with weak limit `f`; any set `S` of odd primes with `r = prod_{p in S}(1 - 1/p) > 1/2`. On every open subinterval of `(7/4, C)`, positive missing mass on odd marks avoiding `S` (`U`) entails positive missing mass with `rho > 1 - eta` for every `eta > 0`. (Includes arbitrary dependence on `2` and `S` on odd marks of `(7/4, C)`; **unrestricted even labels everywhere and unrestricted marks below `7/4` on all of `Z_hat`**.)
   - *Proof [uses `THM_UNIT_PRESSURE`, `THM_THIRD_PAYMENT`, `THM_W28B_NEXT_INTERVAL`, `THM_CASE2_ALL_HEIGHT`]:*
     1. Assume Case 1. Put `a_0 = (3 - C)/3`. Since `C <= 9/4`, `a_0 >= 1/4 >= C - 2` (equality at `C = 9/4`, where `THM_THIRD_PAYMENT` even extends the left strip to `[5/3 - eta, 2)`).
     2. By `THM_UNIT_PRESSURE` Step 1, `f = 1` a.e. on `[2 - a_0, 2) x {rho > 1 - c a_0/L^2}` and on `(2, 2 + c a_0/L^3] x {rho > 1 - c a_0/L^3}`. Since `2 - a_0 <= 7/4` and `r > 1/2 > 0` (`sum_{p in S} 1/p < inf`), `S`-detection on `(7/4, C)` forces `f = 1` a.e. on `(7/4, 2) x {odd, U}` (left width `a_full >= 1/4`, and `> 1/3` at `C = 9/4`) and maximal right width `b` satisfying `0 < b <= C - 2 <= 1/4`.
     3. Hence capped left width `a = min(a_full, b) = b`, giving **`A = a/b = 1`** and `T = 2`. At `q_R = 2n + D` (`D/n -> b <= 1/4^+`, covered by `THM_W28B_NEXT_INTERVAL` Step 3), `2D <= n/2 < q_R/2`, `h <= bn <= n/4 < 3n/8`, and for even `h in (bn/2, bn)` we have `q_R - 2h in (2 - b, 2) \subset (7/4, 2)` (strictly inside `[5/3, 2)` at `C = 9/4`).
     4. By `THM_W28B_NEXT_INTERVAL` Steps 4–5 (which use only `q_R`, not `q_L`), `r(3 + A) <= 2`, hence `4r <= 2`, hence `r <= 1/2` — contradiction! Apply `THM_CASE2_ALL_HEIGHT` to obtain `|V_n triangle m[1, n]| = o(n)` for some `m in {1, 2}`.
   - *Exact prime sets closed (`verify_phase2.py`):* `S = {3}` (`2/3`), `{3, 5}` (`8/15`, **100% of `Z_2 x Z_3 x Z_5`** — zero small-`b` exception, zero `non-U = 0` assumption!), `{3, 7}` (`4/7`, **100% of `Z_2 x Z_3 x Z_7`**!), `{3, 11}` (`20/33`), `{3, 5, p}` for all `p >= 17` (`>= 128/255`), `{3, 7, p}` for all `p >= 11` (`>= 40/77`), `{3, 11, p}` for all `p >= 7` (`>= 40/77`), and `{5, 7, 11, 13, 17, 19}` (`165888/323323`). Shatters Wave 28B's `20/33` and Astra's `(sqrt(5065)-37)/56 ≈ 0.61015` down to `1/2` (and `r != 1/2` for every finite set of odd primes by 2-adic valuation).

3. **Theorem (`THM_W30B_LEFT_THIRD_MOD15_MOD21`) — exact `[5/3, 2)` (`b = 0`) full-frame kills.**
   - *Hypotheses:* Height `C = 9/4` weak profile obeying `THM_ALL_RAYS` with fused-ray union bound, `f = 1_{gcd(r, 3p)=1}` on odd marks of `[b0/24, b1/24)` (`p in {5, 7}`), even marks and all positions outside `[b0/24, b1/24)` unrestricted. Uses `THM_W30B_JOINT_PRIME_CONDITIONING` (`2 x 3 x p` retained, single-prime tilt at `{5, 7}\{p}`, `THM_PROJECTIVE_MARGINAL` at all `q >= 11`).
   - *Exact `oracle.verify_lp_dual_exact` certificates (`certs_w30b_p2.py`, scale `10^6`, `verify_phase2.py`):*
     - `CERT_LEFT35_B0` (`[5/3, 2)`, **`b = 0`**, `S = {3, 5}`, `r = 8/15`, `1008` rows): `int f >= 61164653939/60480000000 ≈ 1.01132 > 1`.
     - `CERT_LEFT37_B0` (`[5/3, 2)`, **`b = 0`**, `S = {3, 7}`, `r = 4/7`, `651` rows): `int f >= 294487663/288000000 ≈ 1.02253 > 1`.
     - `CERT_L35_P1` (`[5/3, 2 + 1/24)`, `S = {3, 5}`, `741` rows): `int f >= 37533781961/36960000000 ≈ 1.01552 > 1`.
   - Eliminates even the tiny right-of-2 strip (`b = 0`) for `S = {3, 5}` and `S = {3, 7}` unit strips on `[5/3, 2)`. Exact non-`U` deficit bounds printed by `verify_phase2.py`.

4. **Diagnostic barriers (why linear `Q/D/L` and `(L)+(R)` stop at `r = 1/2` and do not close full `Z_hat`).**
   - On `[5/3, 2)` (`b = 0`) with `non-U` unrestricted (PDHG/Adam exploration, not certified primal survivors), linear `Q/D/L` duals plateau below `1`:
     - `ALL odd = 1` on `[5/3, 2)`: `dual ≈ 0.8845` (`xavg ≈ 0.9319`); `[5/3, 2 + 1/12)`: `≈ 0.9113` (`xavg ≈ 0.9614`).
     - `Z_2 x Z_3` (`3-unit = 1`, `3-div` free) on `[5/3, 2)`: `≈ 0.8742`; with `THM_SIX_CONTACT` on `[5/3, 13/6)`: `≈ 0.9302` (`3-div = 0`: `≈ 0.9626`).
     - `S = {3, 5}` (`U = 1, non-U` free) on `[5/3, 2)`: `≈ 0.8385`; `S = {3, 7}`: `≈ 0.8429`.
     - 4-prime `(2, 3, 5, 7)` conditioning on `S = {3, 5, 7}` (`r = 16/35 < 1/2`, `U = 1, non-U = 0`): `[5/3, 2)` `dual ≈ 0.9102` (`xavg ≈ 0.9443`); `[7/4, 9/4)` `dual ≈ 0.9324` (`xavg ≈ 0.9691`).
   - At `A = 1`, `(R)` alone is sharply tight at `r = 1/2` (`1/6 + r/6 = (1-r)/2`), and pairing `q_L = 2 - a_full` (`a_full = 1/3`) with `q_R = 2 + b` (`b = 1/4`) leaves `-0.375` slack in `L` on `(b, a_full)`.

5. **Residual open bridge (`OPEN_W30B_BELOW_HALF_AFTER_THIRD`).**
   - First unclosed odd prime sets with `r <= 1/2`: `{3, 5, 7}` (`16/35`), `{3, 5, 11}` (`16/33`), `{3, 5, 13}` (`32/65`), `{5, 7, 11, 13, 17, 19, 23}` (`331776/676039`).
   - Also open: `1/2 < r < 2/3` with `S`-detection **only** on `(2, C)` (not `(7/4, C)`), and full `Z_hat` at `C = 9/4` (requiring nonlinear `max = 1 or sum >= 2` / `mod-120` rigidity or sharper `THM_THIRD_PAYMENT` / `THM_UNIT_PRESSURE` contact bounds beyond `(R)` at `A = 1`).
