# Wave 80C

**Outcome B — Partial closure of `OPEN_W79C_RESIDUAL_COUNT_JOIN` + sharp barriers (not full closure of `I₃`).**
The verifier checks the finite calculations using exact `int`/`Fraction` arithmetic in `verify.py` (strict AST clean, zero
binary floats, zero `math`, zero `assert`, `-OB` green).

## Certified results (`AUDITED`)

- **`THM_W80C_CONTIGUOUS_SUPPORT` (`OBJ_W80C_SLIDING_WINDOW`):**
  For any stationary simple point process with intensity `m > 0` and exact pair measure `α^(2) = m² dx₁ dx₂`
  (all `Φ ∈ 𝒟`, no ergodicity assumed), the càdlàg sliding window `X(t) = Φ((t, t+1])` jumps only by `±1` a.s.,
  satisfies `N([0, 2^j))/2^j → m` a.s. and `E[(X(0)−X(1))²] = 2m`, and has contiguous support containing `m`
  (or `{⌊m⌋, ⌈m⌉}`). **Kills `EX_W79C_SUBPOISSON_ATOM` (`p₂ = 0`) inside `𝒟`.** Pair-transition bounds give
  `p_k ≥ c_k²/(2m²)` (all `m > 0, k ≥ 1`) and `p_k ≥ r_k²/(16m²)` (`r_k/(8m²) < 1`), certifying
  `p₂ ≥ 7/10000` for all `B = 4` laws on `[11468/10000, 16049/10000]`, `p₂ > 16/10000` on
  `EX_W79C_SUBPOISSON_ATOM`, and Cantelli floors `p₂ ≥ 3/10⁶` (`11468/10000`), `39/10⁷` (`29/25`), and
  `54/10⁶` (`16049/10000`) for arbitrary unbounded support.
- **`BARRIER_W80C_TWO_GATE_AND_PERTURB`:**
  - `EX_W80C_DISCRETE_2GATE_ATOM`: exact symmetric `(A, B) =^d (B, A)` with `A + B ~ EX_W79C_SUBPOISSON_ATOM`,
    `E[A] = m₁`, `E[A(A−1)] = E[AB] = m₁²`, `E[(A)_3] = m₁³`, and `E[(A)_r] = 0` (`r ≥ 4`), showing discrete
    2-gate moment matching alone cannot kill `EX_W79C_SUBPOISSON_ATOM`. The alternative matches only through second order, with `E[(A)_3] = 34481/125000 ≠ m₁³`.
  - `EX_W80C_PERTURBED_SUBPOISSON`: contiguous-support law on `{0,1,2,3,4}` at `m = 29/25` with `p₂ > 172/10000`
    (`> 24×` the `B = 4` floor), `E[(X)_r] = m^r` (`r = 1,2,3`), `E[(X)_4] < m⁴`, `E[(X)_r] = 0` (`r ≥ 5`),
    and `m + q < 1595/1000 < 16049/10000`.
- **`THM_W80C_K2_EXCLUSION`:**
  - One-line cubic identity `E[(X₁−3)(X₁−4)((2−α)X₁+α)/12] ≥ 0` (`α ∈ [0, 2]`) plus `α = 3` excludes all
    `K = 2` i.i.d. superpositions with `E[(X₁)_3] ≤ (147/50)m₁³` (equivalently `E[(X)_3] ≤ (297/200)m³`) at
    `c = 16049/10000`, and forces `m + q ≥ 167/100` for `E[(X)_3] ≤ m³` (separating `K = 2` from `K = 1` at
    `15944/10000`). `EX_W80C_K2_BURST` (`u₂ = 1/1000`, `E[(X₁)_3] = 3m₁³`, `m + q < 16049/10000`) traps the
    moment-only cubic threshold in `(147/50, 3]`.
  - Factor multiplicity `B₁ ≤ 3` (total `B ≤ 6`) forces `m + q ≥ 81/50 = 1.62 > 16049/10000`.
  - Unconditionally, residual `K = 2` laws satisfy `B₁ ≥ 4`, `E[(X₁)_3] > (147/50)m₁³`, contiguous support
    containing `{0,1,2,3,4}`, `Pr(X₁ ≥ 2) < 39/1000` and `E[X₁(X₁−1) | X₁ ≥ 2] > 8` on `[m_-(c), 14/10]`
    (`< 112/1000`, `> 4` on `[14/10, c)`).
- **`THM_W80C_K2_ADELIC_ALL_N`:**
  Excludes `K = 2` i.i.d. superpositions of `EX_W35A_ADELIC_LATTICE_ND` at `c = 16049/10000` for all `m ≥ 1`
  in (a) all `n ≥ 3` and all bounded measurable `S ⊂ ℝ^{n−1}` (via Rogers' MVT + Siegel's primitive MVT giving
  `E[(X₁)_3] ≤ m₁³ + 3(ζ(n−1)/ζ(n)−1)m₁² < m₁³ + (1106/1000)m₁²`), and (b) `n = 2`, `S = [0, m/2)` (certified
  across 11 `SL₂(ℝ)/SL₂(ℤ)` subintervals covering `m₁ ∈ [5734/10000, 8025/10000]`). Together with Wave 79C,
  `EX_W35A_ADELIC_LATTICE_ND` fails `I₃` for all `K ≥ 2, n ≥ 3` (arbitrary bounded measurable `S`) and all
  `K ≥ 1, n = 2` (`S = [0, m/K)`).
- **`THM_W80C_B4_WINDOW`:**
  Every surviving residual law in `𝒟` has `p₀, p₁, p₂, p₃, p₄ > 0`; `B = 4` shrinks to
  `m ∈ [11468/10000, 15556/10000)` via `(1−m/2)² ≤ p₀ ≤ c−m`, with full support `{0,1,2,3,4}` and `p₂ ≥ 7/10000`.

## Open bridge (`OPEN`)

- **`OPEN_W80C_RESIDUAL_COUNT_JOIN`:** Count-law exclusion remains open for `I₃` examples (unequal independent superpositions, indecomposable `B ≥ 4` laws in `𝒟`, heavy-tail
  `K = 2` laws with `B₁ ≥ 4` and `E[(X₁)_3] > (147/50)m₁³`, `K = 1` adelic lattices for `n ≥ 3` or non-interval
  `S` at `n = 2`, and non-product planar windows) and the globally elected Step 8 count still needs a realization (`THM_EFFECTIVE_COVER` Step 2
  assigns speed-dependent interval lengths `2/(Nv)` across arbitrary heights, so unit-length `𝒟`-membership
  and full `R_d`-invariance of `X_N` do not follow automatically).
