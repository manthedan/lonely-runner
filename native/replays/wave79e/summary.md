# Wave 79E Executive Summary — Conductor-Free Progress Beyond $`C = 9/4`$

Wave 79E attacks Branch IIa (`OPEN_CASE1_ALL_CN`) without conductor, support, or dependence assumptions, combining `THM_UNIT_MEAN`, `THM_ALL_RAYS`, `THM_W76B_MIDDLE`, and exact `int`/`Fraction` totient-law envelopes.

## Key Results (All `AUDITED` unless marked `OPEN`)

1. **`THM_W79E_UNIT_MEAN_EXT` (Unit Mean Extended from $`9/4`$ to $`23/8`$):**
   Every open-region and Step 8 inequality of `THM_UNIT_MEAN` extends verbatim to $`9/4 < C \le 23/8`$ with $`a = (3 - C)/3`$ and $`W_C = (2 - a, 2)`$, proving $`F(q, r) \ge 5/12`$ a.e. on $`W_C \times (\mathbb Z_2 \times \mathbb Z_3)^\times`$ and $`U_C = \int_{W_C,\,6\text{-units}} f \ge 5a/36`$ ($`U_{7/3} \ge 5/162`$, $`U_{5/2} \ge 5/216`$, $`U_{8/3} \ge 5/324`$, $`U_{23/8} \ge 5/864`$). Obstruction-first check: `EX_F_KILL_TWO_SIDED` at $`C = 14/5 \in (8/3, 23/8)`$ satisfies $`F = 1 \ge 5/12`$ on $`W_C`$.

2. **`THM_W79E_ORTHO_CLIFF` (Conductor-Free $`S_r^\perp`$ $`\rho`$-Cliff Law):**
   For any strict `THM_ALL_RAYS` $`3`$- or $`4`$-hit frame of singleton rays (holding a.e. in the strict shear cell and a.e. primitive $`(r, s)`$) with partner coefficients $`d_i`$ units on $`G = \prod_{p \ge 5} \mathbb Z_p`$ ($`d_i \in \{\pm 1\}`$ for single mod-$`2`$/mod-$`6`$ target classes), $`f(x_0, r) < 1`$ implies $`\rho_{\ge 5}(r) \le \sum_{i \ge 1} g_{c_i a + d_i b}(x_i)`$ for a.e. $`r \equiv a \pmod 6`$ and $`\gcd(a, b, 6) = 1`$, hence $`1 - g_a(x_0) \le \Phi_5(T_{a,b}(x_0))`$; the parity projection fixes $`(a \bmod 2, b \bmod 2) \neq (0, 0)`$ with partner coefficients $`d_i`$ units at all odd primes ($`\Phi_3`$). Certified by exact integer DP ($`p \le 499`$, $`K = 1000`$, tail $`1/998`$), inverse moments ($`\mathbb E[\rho_{\mathrm{odd}}^{-4}] \le 4`$, $`\mathbb E[\rho_{\ge 5}^{-6}] \le 5/2`$), and product-Markov chaining ($`\Phi_5(t) \le t + 1/500`$ on $`[0, 1]`$).

3. **`THM_W79E_C94_MIDDLE_SPREAD` (Upgraded $`C = 9/4`$ Middle Mass & Mod-$`6`$ Spread):**
   Combining the per-residue `THM_W79E_ORTHO_CLIFF` minimum on $`(0, 1/2)`$ with parity-split $`(1/2, 5/8)`$ (pure on odd $`r`$, `THM_W76B_MIDDLE` Step 3 on even $`r`$) and pure $`(5/8, 1)`$ (dropping even $`(5/8, 2/3)`$) yields a conductor-free joint inequality forcing:
   - $`G_{\mathrm{all}} = \int_{(1, 7/4)} f \ge 1/144`$ ($`2.5\times`$ `THM_W76B_MIDDLE`'s $`1/360`$), via $`H := G_{\mathrm{all}} - \int_{(25/16,13/8),\,3\bmod 6} f`$, $`G_{\mathrm{exc}} \le 2G_{\mathrm{all}} - H`$, partner pairs avoiding residue $`3`$ (threshold $`\le 48H`$), and $`\frac{1}{2}\Phi_5(48H) \le \frac{5}{4}(48H)^6 \le \frac{20}{81}H`$ for $`G_{\mathrm{all}} \le 1/144`$;
   - $`G = \int_{(1, 13/8)} f \ge 1/300`$ ($`1.2\times`$ $`1/360`$, via the $`(0, 15/32)`$ / $`(15/32, 1/2)`$ split);
   - When $`G_{\mathrm{exc}} \le 1/120`$, **9 of 15** mod-$`6`$ pairs — every pair containing $`0 \bmod 6`$, plus $`(1,4),(2,3),(2,5),(3,4)`$ — cannot carry $`M_{\mathrm{mid}}`$ with the remaining $`4`$ classes each $`\le 1/128`$ (only $`(1,2),(1,3),(1,5),(2,4),(3,5),(4,5)`$ escape).

4. **`THM_W79E_C73_MIDDLE` (First Conductor-Free Middle-Mass Bound at $`C = 7/3`$):**
   Combining $`U_{7/3} \ge 5/162`$, strict $`M`$-triples on $`(0, 16/27)`$ inside $`(7/6, 16/9)`$, pure sums on $`(16/27, 2/3)`$ odd and $`(2/3, 1)`$, and a Fubini pigeonhole slice $`y_0 \in (7/6, 127/108)`$ for $`r \equiv 2, 4 \pmod 6`$ on $`(16/27, 35/54)`$ (essential supremum $`0`$ on empty omission fibers) in $`P + T + U_{\mathrm{rem}} + G_{\mathrm{tiny}} \le M_{\mathrm{high}} \le \int_{(0,1)}(1 - f)`$ gives $`2857/486000 \le 5G_{\mathrm{tiny}} + \frac{8}{27}(\Phi_3(54G_{7/3}) + \Phi_3(108G_{7/3})) \le 7G_{7/3} + \dots`$, certifying $`G_{7/3} = \int_{(1, 16/9)} f \ge 1/1600`$ unconditionally. Notes $`C = 12/5`$ as the exact endpoint for this payment geometry.

5. **`THM_W79E_4BAND_COLLAPSE` & `EX_W79E_HALF`:**
   The exclusion applies only to actual Case 1 weak profiles. The list [1,n] gives the Case 2 profile (1,1,0,0). On the parity-only 4-band $`(E_1, O_1, E_2, O_2)`$ model at $`C = 9/4`$ ($`0`$ on $`(2, 9/4)`$, independent of all odd primes), pure doubling and `O/M` `THM_ODD_TRIPLES` force $`E_1 + O_1 + E_2 + O_2 \ge 2`$ (Farkas-verified), with equality solely on Families A $`(s, 1 - s, s, 1 - s)`$ and B $`(s, s, 1 - s, 1 - s)`$ ($`s \in [1/2, 1]`$). `THM_UNIT_MEAN` kills $`(7/12, 1]`$, and `THM_FOUR_RAYS` kills $`[1/2, 2/3]`$, including `EX_W79E_HALF` $`(1/2, 1/2, 1/2, 1/2)`$ (which passes the specified numerical relaxations and Wave 60A Step 3 with budget $`3/32 \le 1/8`$, while failing Wave 60A Step 8 and the strict 3-hit test at $`x = 7/10, y = 9/10`$).

6. **`OPEN_W79E_UNIT_TILING_C94` (`OPEN`):**
   Advancing `OPEN_CASE1_ALL_CN` past `THM_W62E_TRANSFER`'s proved exclusion endpoint $`C = 2 + 1/256`$ remains open for the signed tiling identity $`\sum_{j \in \mathbb Z} F(x + 2j, r + js) = 1`$ a.e. ($`F(x, r) = f(x, r) + f(-x, -r)`$). At $`C = 9/4`$, the 9-of-15 pair reduction assumes $`G_{\mathrm{exc}} \le 1/120`$ and $`G_b \le 1/128`$ outside the pair; at $`C = 7/3`$, exterior folded-doubling laws require a new extension beyond $`C = 9/4`$.

## Verification Gates
All exact checks live in `native/replays/wave79e/verify.py` (no floats, no `assert`, no `math`, strict AST division rule). Discarded exploration candidates (including an earlier $`Q = 4`$ binary sketch and a `K=7` vector missing $`I_7 = 0`$ pure doubling) were rejected during exact rational screening and are NOT claimed.
