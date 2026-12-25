# Wave 81C Executive Summary

Wave 81C attacks `OPEN_W80C_RESIDUAL_COUNT_JOIN` at threshold `c = 16049/10000` on both the count-law side
(`EX_W35A_ADELIC_LATTICE_ND` at `K = 1, n >= 3`, and `B = 4` inside `𝒟`) and the Step 8 realization side
(`THM_W80D_COMPLETION` + `THM_EFFECTIVE_COVER` Step 8). The verifier checks finite certificates and numerical bounds in pure
`int`/`Fraction` arithmetic with zero floats, `math`, or `assert`. Analytic estimates and joint-limit arguments are proved in the blueprint.

## Key Results

1. **`THM_W81C_K1_ADELIC_NGE8` (closes `K = 1` adelic lattices for all `n >= 8` and all bounded measurable `S`):**
   - Uses the degree-5 falling-factorial polynomial `P(k) = 2C(k,1) - 3C(k,2) + 3C(k,3) - 2C(k,4) + (3/4)C(k,5)`
     (nonnegative excess over `2·1_{k=1} + 1_{k=2}` proved via nonnegative forward differences at `k = 6`).
   - Combines Siegel/Rogers MVT (`k = r - 1 <= n - 1`), Beckner's sharp Young constant `4/(3√3)` on the 15 rank-3
     `M = 1` parallelograms, exact pure-`int` `M = 2` counts (`r₃ = 140`, `r₂ = 135`, with `M = 1` empty in `r₂`),
     Pick's theorem (`|A(T) ∩ ℤ²| <= 3M + 3`) for `r₂` tails, and integral tails past `M = 20`.
   - Excludes `EX_W35A_ADELIC_LATTICE_ND` from `I₃` at `c = 16049/10000` for **all `K = 1, n >= 8`** and **all
     bounded measurable `S ⊂ ℝ^{n-1}`** (worst margin `> 10/1000` at `m = 11468/10000`; zero-enumeration bounds
     already certify all `n >= 9` with margin `> 6/1000`). Open `K = 1` dimensions drop from all `n >= 3` to `n ∈ {3,4,5,6,7}`.

2. **`THM_W81C_B4_TIGHT_BOUNDS` & `BARRIER_W81C_B4_5SYM_SHARPNESS` (sharp 3- and 5-interval `B = 4` laws + `j = 4` cutoff):**
   - **Length-agnostic 3-interval `p₀` floor (55 states):** Requires the product ordered factorial measure on marked
     intervals and `B = 4` on coverage counts (taking `s → ∞` at `m = 1/3`): `p₀ >= (3m² - 12m + 13)/18`. Void budget
     `p₀ <= c - m` alone forces `m < 15092/10000`; adding `j = 4` transport (`q >= 4p₀/(4 - m)`, `q <= c - m`) forces
     **`m < 14354/10000`** even for variable-length exact-pair `B = 4` processes.
   - **Unit-length 5-interval `p₀` floor + `j = 4` transport (315 states, Identity A):** `p₀ >= (4m² - 16m + 17)/20` for
     `m > 1/2`. Void budget `p₀ <= c - m` alone forces `m < 15062/10000`; adding `j = 4` transport
     `(4 - m)P <= 3p₁ + 2p₂ + p₃ = 4 - m - 4p₀` forces `(4 - m)(c - m) - (4m² - 16m + 17)/5 >= 0`, which is
     `-19561/125000000 < 0` at `14244/10000` (and strictly decreasing on `[0, c]`), shrinking unit-length `B = 4` in `I₃`
     and `𝒟` from `[11468, 15556)/10⁴` to **`[11468, 14244)/10⁴`** (`1312/10⁴` cut, `> 32%` of the Wave 80C window,
     excluding `m = 3/2`).
   - **Unit-length 5-interval `p₂` and `p₂ + p₄` floors (315 states, Identity B):** `p₂ >= (4m² - 3E[(X)_3])/42`,
     giving `p₂ >= 10933/656250 = 43732/2625000 > 166/10000` on `EX_W79C_SUBPOISSON_ATOM` (10× Wave 80C's `16/10000`
     kill, with no `±1` jump hypothesis), eliminating `t ∈ [0, 650/13461)` (`> 96.5%` of `[0, 1/20]`), and substituting
     `E[(X)_3] = m² - 2p₂ + 12p₄` to yield the moment-free floor **`p₂ + p₄ >= m²/36`**.
   - **Exact tightness inside `OBJ_W81C_FIVE_INTERVAL_B4`:** `EX_W81C_5SYM_P0_TIGHT` (22 states, `m = 3/2, h = 1/6`)
     attains `p₀ = 1/10 < c - m` under the void budget alone (its `P_max = 21/25 < 8951/10000` fails `j = 4` transport);
     `EX_W81C_5SYM_P2_TIGHT` (25 states, `m = 29/25, h = 1/12`) attains `p₂ = 10933/656250` and `p₂ + p₄ = m²/36` (with
     a different marginal); and `EX_W81C_PERTURBED_5SYM` (27 states, `m = 29/25, h = 1/12`) realizes the exact
     `EX_W80C_PERTURBED_SUBPOISSON` marginal verbatim.

3. **`THM_W81C_ZERO_TSPLIT_BRIDGE` & `BARRIER_W81C_STEP8_REALIZATION` (Step 8 realization analysis):**
   - **Positive conditional bridge:** For almost-covering `V_N = S_N ⊔ W_N` with centered-grid sparse fixed-band
     `W_N ⊂ [B_N, RB_N]` satisfying `THM_W80D_COMPLETION` Step 2 and grid-separation for retained/internal masks,
     `H_T = λ` (zero `T`-splits), `Σ_{p∉T} 1/p < ∞`, and `m_Y + q <= c` (`m_Y = 2λ/∏_{p∉T}(1-1/p)`), passing to the
     packet limit jointly with `F_N` and `(X_N, X_{enl,N})` (discrete original count, null fixed enlarged-window boundary), coupling completion through Π and taking extra `U`-shells independently
     of the entire joint law yields `Y ∈ 𝒟` satisfying full `I₃` unconditionally (nonempty summable-reciprocal `U` is
     allowed; `U = ∅` with `v/B_N → 1` is needed only for `X_Y = X` a.s.). For finite `δ = 2(H_T - λ) <= 56/1000`,
     a relaxed scalar estimate (sharp cutoff `644983/11452500` for that scalar relaxation, not the full coupling problem)
     excludes `B_Y <= 3` without any `F`-coupling estimate on split centers.
   - **Four limitations of the available estimates for unconditional lifting:**
     (a) unbounded completion price (`{2,3}` at `s = 1/20` keeps `m_orig + q = 15968/10000 < c` yet pushes the completion
     bound `m_Y + q` to `17968/10000`; `s_p ∝ p^{-3}` gives `H_T = ∞`, and `EX_W80D_PAIRS` gives `H_T = ∞` at zero void
     conditionally on Wave 80D's `≤ (1-δ)N` budget-margin hypothesis), (b) band-enlargement inflation (`R = 2` flat profile
     gives `2λ = 17202/10000` at `q = 0`), (c) unbounded-ratio jump-rate blowup (`μ(da) = Ca^{-3/2}da` keeps `m = 2C`,
     `E[X] = m`, `E[(X)_2] = m²` yet sends `λ = ∞`), and (d) split-center covariance gap (`θ ∈ [-δP, δq]`, containing `0`).

## Open Frontier (`OPEN_W81C_RESIDUAL_COUNT_JOIN`)

- Count-law side: unit-length `B = 4` in `m ∈ [11468, 14244)/10⁴` with
  `p₀ >= (4m²-16m+17)/20`, `p₂+p₄ >= m²/36`, `p₂ >= (4m²-3E[(X)_3])/42`, `p₂ >= 7/10⁴`, `p₀..p₄ > 0`;
  `EX_W80C_PERTURBED_SUBPOISSON` (`t = 1/20`) and indecomposable `B >= 4` laws in `𝒟`; heavy-tail `K = 2`; unequal
  independent sums; non-product planar windows; non-interval `S` at `n = 2`; and `K = 1` `EX_W35A_ADELIC_LATTICE_ND`
  for `n ∈ {3,4,5,6,7}` only.
- Separately, variable-length exact-pair B=4 processes satisfy m<14354/10000 under j=4 transport q≥4p₀/(4−m) and budget m+q≤c.
- Realization side: removing fixed-band, `H_T = λ`, and `m_Y + q <= c` (for some `T` with `Σ_{p∉T} 1/p < ∞`) from
  `THM_W81C_ZERO_TSPLIT_BRIDGE`.
