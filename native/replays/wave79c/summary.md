# Wave 79C

**Outcome B — Positive partial closure of `OPEN_W77D_COUNT_JOIN` (not full closure of all `I₃`).**
Each family excluded below fails `I₃` at `c = 16049/10000` with margin,
while a new sub-Poisson moment barrier shows that the stated relaxation with `q ≥ e^(−m)` and factorial moment upper bounds cannot
cross `16049/10000`.

## Certified results (`AUDITED`)

- **`THM_W79C_COUNT_TRANSPORT`:** Exact primal–dual characterization of one-gate coupling:
  `P_max(p, 1) = p₁` and `P_max(p, m) = inf_{j>m} Σ_{1≤k<j}(j−k)p_k/(j−m)` for `m > 1`, attained by
  greedy filling from `k = 1` upward (LP dual `inf_λ Σ_{k≥1} p_k(1−λ(k−m))_+`, concave in `p`).
  At `c = 16049/10000`, at `q=c−m` active packing `(B)` is strictly slack on `[m_-(c), c]`, so `I₃` feasibility for some `q` reduces
  to `m ∈ [m_-(c), c]` and `P_max(p, m) ≥ m + 1 − c` (forcing `p₁ ≥ (2−m)(m+1−c)` at `j=2`).
- **`LEM_W79C_LATTICE_LIPSCHITZ`:** `|p₁(Λ, A) − p₁(Λ, B)| ≤ Area(A △ B)` for unimodular `Λ ⊂ ℝ²`,
  giving exact scaling (`|m − m_c|`), rotation (`≤ m_c tan|φ|`), and 2-strip stretch bounds.
- **`THM_W79C_LATTICE_EXCLUSION`:** Certified Haar-averaged exclusion of `EX_W35A_ADELIC_LATTICE_ND`
  (`n = 2`, default box `S = [0, m)`) from `I₃` at `c = 16049/10000` for all `m ≥ 1`. Using 4-fold
  symmetry, reflection `(x, θ) ↔ (−x, π/2−θ)`, exact cusp `3/(16π²)` (`r ≤ 1/2`), exact 1-line and
  180°-symmetric pure-`int` adaptive 2-line bounds with exact `x`-convolution, all 9 subintervals
  covering `[11468/10000, 16049/10000]` satisfy `p₁(m) < (2−m)(m+1−c)`.
- **`THM_W79C_SUPERPOS_AND_MULT`:**
  - Independent sums with `max_i Pr(X_i ≥ 1) ≤ δ`: `p₁ ≤ θ(δ)(−p₀ ln p₀)`, certifying
    `m + q ≥ 42/25 = 1.68` for all Poisson/compound-Poisson/ID laws on ℤ_{≥0} (`δ → 0+`, lifting Wave 77D's `81/50`),
    `m + q ≥ 1611/1000` for `δ ≤ 1/3`, and `m + q ≥ 1606/1000 > 16049/10000` for `δ ≤ 7/20`.
  - All `K ≥ 3` i.i.d. superpositions of any law in `𝒟` (no `g₃` or intensity cap, including `K ≥ 3`
    copies of `EX_W35A_ADELIC_LATTICE_ND` for all `n ≥ 2` and bounded `S`): `m + q ≥ 1618/1000`.
  - Bounded multiplicity `B ≤ 3` (`X ∈ {0,1,2,3}` with `E[X(X−1)] = m²`): `m + q ≥ 1611/1000`.
- **`LEM_W79C_EXCESS_FLOOR`:** Non-covering `THM_W41D_DIL_BOUND` Step 2 cell identities yield positive
  `E[(X_{[0,1)}−1)_+] ≥ (mn/2−1)/(n+n²(n²−1)/12)` for `mn > 2` and explicit void floors
  `v(1) ≥ ((L−1)/((1−a)L))(1−amL−C_D(mL)²)` (`ε(16049/10000) > 4/10¹⁰`, `v(1) > 36/1000` at `11468/10000`).
- **`BARRIER_W79C_MOMENT_CEILING` (`EX_W79C_SUBPOISSON_ATOM`):** Exact witness at `m = 29/25`,
  `q = 543/1250`, `m + q = 1993/1250 = 1.5944 < 16049/10000`, satisfying `E[(X)_r] = m^r` for `r=1,2,3`,
  `E[(X)_4] < m^4`, `E[(X)_r] = 0` for `r ≥ 5`, anchor `(A)`, at `q=c−m` active packing `(B)`, `q ≥ e^(−m)`, and exact coupling.

## Open bridge (`OPEN`)

- **`OPEN_W79C_RESIDUAL_COUNT_JOIN`:** Remaining `I₃` window at `m + q ≤ 16049/10000`: non-Poisson,
  non-`K≥3`-i.i.d., non-`δ≤7/20`-superposition laws in `𝒟` with `B ≥ 4`, `m ∈ [m_-(c), c)`,
  `ε(c) ≤ q ≤ c − m < 4581/10000`, and `P_max(p, m) ≥ m + 1 − c`. Other one-dimensional transverse sections at `n=2`, separate non-product planar windows, `n ≥ 3`
  adelic lattices, and `K = 2` superpositions remain uncertified.
