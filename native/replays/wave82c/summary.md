# Wave 82C Executive Summary

Wave 82C attacks the remaining `K = 1` dimensions `n ∈ {3, 4, 5, 6, 7}` of `EX_W35A_ADELIC_LATTICE_ND` on
`OPEN_W81C_RESIDUAL_COUNT_JOIN` at threshold `c = 16049/10000`. All finite certificates and numerical bounds
are verified in pure `int`/`Fraction` arithmetic with zero floats, `math`, or `assert` (strict AST clean).

## Key Results

1. **`THM_W82C_K1_CUBIC_SWEEP` (one-line master cubic polynomial, zero enumeration, zero degree ≥ 4 moments):**
   - For every integer `j >= 2` and `k >= 0`, `P_3^{(j)}(k) = k(k-j)(k-j-1)/j = (j-1)k - (2(j-1)/j)(k)_2 + (1/j)(k)_3`
     satisfies `P_3^{(j)}(k) - (j-k) = (j-k)^2(k-1)/j >= 0` on `1 <= k <= j-1` and vanishes/stays positive elsewhere.
   - Combined with `THM_W80C_K2_ADELIC_ALL_N` Step 9 (`E[(X)_3] <= m^3 + 3(zeta(n-1)/zeta(n)-1)m^2`), this excludes
     `K = 1` `EX_W35A_ADELIC_LATTICE_ND` for **all bounded measurable `S ⊂ ℝ^{n-1}`** on:
     - `n = 4` (`j = 4`): **`[14330, 16049]/10^4`** (`>37.5%` of `[11468, 16049]/10^4`, margin `> 7/10^5`);
     - `n = 5` (`j = 3`): **`[12600, 16049]/10^4`** (`>75.2%` of `[11468, 16049]/10^4`, margin `> 8/10^6`);
     - `n = 6` (`j = 3`): **`[12150, 16049]/10^4`** (margin `> 17/10^5`);
     - all `n >= 7` (`j = 3`): **`[11990, 16049]/10^4`** (margin `> 15/10^5`, manifestly monotone bound).

2. **`OBJ_W82C_PRIMITIVE_VOID` & `THM_W82C_K1_ADELIC_NGE6` (closes ALL `K = 1, n >= 6` and ALL bounded measurable `S`):**
   - Unfolding translation `w` onto the unique hit `x ∈ B` gives `p_1 <= m E_x[Pr_g(Z_x = 0)]`, where
     `Z_x = (1/2)|gℤ^n_prim ∩ U_x|` and `U_x = (B-x) ∪ (x-B)` has volume `V_x = m(2 - alpha_x)` with
     `E_x[alpha_x] <= 2^{-n}` (one-line Fubini inequality).
   - Drops required moment degree from 5 to 4 (`k = 4 <= n - 1`), removes all rank-1 terms and `M = 1` rank-2 terms,
     and restricts rank-2 `GL_2(ℤ)`-HNF to `a = 1, d = M, gcd(b, M) = 1` (`phi(M)` matrices; exact Pick count `4M + 5`).
   - Exact codimension-one determinant identity `e_D|det D_{\widehat i}| = |lambda_i|` yields
     `R_3^{(4),supp=3} = 4 mu_x R_2^{(3)}` (unconditionally convergent for `n >= 4`), so the total `|supp| = 3`
     contribution is **nonpositive** (discarded) for all `M >= 1` under the globally strictly convex, decreasing
     quartics `Q_r(k) = (k-1)(k-2)(k-r)(k-r-1)/(2r(r+1))`.
   - **`n = 7` (`Q_5`, zero Riesz, zero 1D bound):** pure Beckner + `1/C^7` + exact counts with ceiling bounds
     `r_3 <= 5639/5000 = 11278/10^4`, `r_2 <= 1717/10^4` closes `[11468, 12500]/10^4` (margin `> 3174/10^5`),
     overlapping `THM_W82C_K1_CUBIC_SWEEP` (`[11990, 16049]/10^4`) by `510/10^4`.
   - **`n = 6` (`Q_6`, exact `B_5` rational polynomial integrals):** Riesz/BLL on `d = 5` (odd!) yields exact Fractions
     `502/3003` (`(0,1,1,1,1)`), `23735/48048` (`(0,1,1,2,2)`), and `159/512` (`(1,1,2,2,2)`), paired with exact pure-`int`
     discrete 1D DP upper bounds (`B_d = 16`), shell tail `4(M^4-(M-1)^4)/M^6`, exact `a = 1` HNF `r_2` counts
     (`0, 48, 384, 576` for `M = 1..4`; primitive-line bounds `240, 90, 660, 438` for `M = 5..8`), and ceiling bounds
     `r_3 <= 16311/10^4`, `r_2 <= 5517/10^4`, closing `[11468, 12200]/10^4` (margin `> 526/10^5`), overlapping
     `THM_W82C_K1_CUBIC_SWEEP` (`[12150, 16049]/10^4`) by `50/10^4`.
   - Combined with `THM_W81C_K1_ADELIC_NGE8`, **all `K = 1, n >= 6`** copies of `EX_W35A_ADELIC_LATTICE_ND` are excluded
     from `I_3` at `c = 16049/10000` for **all bounded measurable `S ⊂ ℝ^{n-1}`**.

3. **`BARRIER_W82C_K1_N345_CEILING` (barriers for the tested moment/unfolding relaxations at `m = 11469/10000`):**
   - `EX_W82C_K1_MOMENT_BARRIER`: contiguous 9-point law on `{0..8}` (`1/10^5` on `{2,5,6,7}`, exact solve on
     `{0,1,3,4,8}`) is strictly positive, satisfies `E[(X)_1]=m`, `E[(X)_2]=m^2`, `E[(X)_3]=m^3+(13/100)m^2`,
     `E[(X)_4]=m^4`, strict cap `E[(X)_5]-m^5 <= (5803/2500)m^4 < (5120/2187)m^4` (Beckner `M=1` bound at `n=5`,
     below `n=3,4`), `I_3` anchor `2(m-1)-P^2 = 9/250000 > 0`, packing (B) `Q(m) = 16379673/10600000000 > 0`,
     `p_0 <= q = 229/500`, and transport for all `j >= 2` (checked `j=2..9` plus nondecreasing affine tail `j>=9`;
     `2p_1 ≈ 10520/10^4` rounded down, `2p_1+p_2 > 10520/10^4 > 10043/10^4`).
   - `EX_W82C_ZX_N5_BARRIER`: for `n ∈ {3, 4}`, the cited 4th-moment formula is outside its range (`k = 4 <= n - 1`
     fails), without establishing a barrier against other estimates. At `n = 5`, the dimension-7 counting argument with
     `n = 5` exponents yields a cap above 16 on `E_x[R_3^{(4),supp=4} + R_2^{(4)}]`. The full fourth-moment excess also includes 4 mu_x R_2^{(3)}, zero in this relaxation since the third factorial moment equals mu_z^3. Here an exact 5-point law on `{0,1,2,7,8}` at
     `mu_z = 11059595/10^7` with `E[(Z_x)_4] = mu_z^4 + 4` satisfies `0 < 2(1 - mu_z zeta(5)/m) < 1/32` strictly
     (100-term `zeta(5)` bracket) and achieves `m p_0(Z_x) > 46994/10^5` (`≈ 46994/10^5` rounded down)
     `> 2311901/5000000 = (2-m)(m+1-c)`. No global optimality claim is made against other relaxations.

## Open Frontier (`OPEN_W82C_RESIDUAL_COUNT_JOIN`)

- Remaining `K = 1` `EX_W35A_ADELIC_LATTICE_ND` windows (inheriting `m_-(c) = c - sqrt(2c-3)`): **`n = 3`**
  (`[m_-(c), c)`), **`n = 4`** (`[m_-(c), 14330/10^4)`), and **`n = 5`** (`[m_-(c), 12600/10^4)`). All `n >= 6` are closed.
- All other residual count laws and the Step 8 realization gap of `OPEN_W81C_RESIDUAL_COUNT_JOIN` remain unchanged.
