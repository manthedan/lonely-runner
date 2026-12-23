# Paper 1: the weighted sign inequality and the lower bound `d*(m, r) ≥ c₀ m / log m`

Lean 4 package for Theorem 1.1 (i) and (iii), Theorem 1.2, Sections 2, 3 and 4 without the remarks, and
Proposition 5.4 (ii) of [`manuscript.tex`](../../../paper/fourier-degree-theta-m-over-log-m/manuscript.tex).
Sources are in [`lean/`](lean). Toolchain `leanprover/lean4:v4.37.0`, Mathlib `v4.37.0`
(`b19a33db`), as in the sibling package
[`paper1_fourier_certificates`](../paper1_fourier_certificates). Neither package depends on the other.

## What is proved

All names are in the namespace `Paper1Signs`. The cube is `(Σ j, Fin (n j)) → ℤˣ`: group `j` has `n j`
signs, `S n j` is their sum, and `𝔼 σ` is the uniform average.

### Section 2: the reduction to positivity (`TestDegree.lean`, `Criterion.lean`, `GridCubature.lean`)

| Manuscript | Lean | Statement |
|---|---|---|
| Prop. 2.2 | `criterion` | (a) ⇔ (b) ⇔ (c) for `d < m`, `m = k + 1`: `Λ_m ≥ 0` on nonnegative polynomials of degree `≤ d` on `𝕋^(m-1)`; a Borel probability measure on `⋃ᵢ {xᵢ = 0}` whose Fourier coefficients with `0 < \|n\|₁ ≤ d` vanish; `d*(m, 0) > d` |
| Prop. 2.2, last assertions | `criterion_supplement` | if `d*(m, 0) > d`, then `d*(m, r) > d` for all `r ≥ 0`, and the measure can be taken finitely supported |
| Prop. 2.2, (b) ⇒ (a) | `positivity_of_measure`, `deleted_char`, `factorial_mul_supportFunctional` | deleting a random zero coordinate gives moments `γ_{\|supp n\|}`, and `Λ_m(f)` is an average of values of `f` |
| Lemma 2.1 | `supportFunctional_eq_integral` | `Λ_m(f) = m ∫₀^∞ Ψ_f(t) (1+t)^{-m-1} dt` for `Λ_m` and `Ψ_f` as defined in (2.3) |
| Prop. 2.3, the weights | `gridWeight_nonneg`, `gridWeight_zero`, `sum_gridWeight` | `w_j ≥ 0`, `w_0 = 0`, `∑ⱼ w_j = 1` if `d ≥ 1`, `m ≥ d + 1`, `m(m-1) ≥ d³(d+1)` |
| Prop. 2.3 | `gridLaw`, `gridLaw_cubature` | the law of `x` as described in the manuscript, and property (b) for it |
| Prop. 2.3, last assertion | `succ_le_dStar_of_grid` | `d*(m, r) ≥ d + 1` for all `r ≥ 0` |
| Section 2.3 | `sqrt_le_dStar` | `d*(m, r) ≥ ⌊√m⌋` for all `m ≥ 1`, `r ≥ 0` |
| Section 2.1 | `dStar_mono_radii`, `dStar_zero_le_succ` | `d*(m, 0) ≤ d*(m, r)` and `d*(m, 0) ≤ d*(m + 1, 0)` |
| Section 1.1 | `lt_dStar_iff`, `dStar_lt_top`, `exists_isTest_dStar`, `dStar_zero_le_self` | `d*(m, r) > d` iff no test of degree `≤ d` exists; for `r < 1/2` tests exist and the least degree is attained; `d*(m, 0) ≤ m` |

The proofs differ from the manuscript in form.

- For (b) ⇒ (a) no conditional law is formed. `pick j x` is the probability that the zero coordinate `j` of `x`
  is drawn, and `deleted μ g` is the sum over all orders `π` of the coordinates of
  `∫ pick (π 0) x · g(x_{π 1}, …, x_{π k}) dμ`, which is `k!` times the manuscript's `∫ g dμ'`. The induction
  on `|supp n|` is the same.
- The manuscript compares the joint laws of any `d` coordinates of `x` and of a uniform point of the grid. Here
  `sum_gridWeight_mul_choose` gives the probability `(d+1)^{-u}` that `u ≤ d` given coordinates all vanish, and
  `gridLaw_moment` follows by inclusion-exclusion over the support of `n`.
- The three hypotheses of Proposition 2.3 are inequalities between natural numbers.

`sqrt_le_dStar` is stronger than `dStar_lower_bound` for `m` below about `8 · 10³⁹`, because `c₀` is small.

### The lower bound for all radii (`LowerBound.lean`)

| Manuscript | Lean | Statement |
|---|---|---|
| Thm. 1.1 (i) | `dStar_lower_bound` | `d*(m, r) ≥ c₀ m / log m` with `c₀ = 10⁻¹⁸`, for every `m ≥ 2` and all radii `r ≥ 0` |
| Thm. 1.1 (i) | `dStar_lower_bound_floor`, `degree_gt_of_isTest` | `d*(m, r) ≥ ⌊c₀ m / log m⌋ + 1`; every test has degree `> c₀ m / log m` |
| Thm. 1.1 (iii) | `hyperplane_cubature`, `hyperplane_cubature_finite` | for `1 ≤ d ≤ c₀ m / log m`, a probability measure on `⋃ᵢ {xᵢ = 0}` whose Fourier coefficients with `0 < \|n\|₁ ≤ d` vanish; it can be taken finitely supported |
| Prop. 2.2, (a) ⇒ (c) | `integral_nonpos_of_positivity` | if `Λ_m ≥ 0` on nonnegative polynomials of degree `≤ d < m`, no test of degree `≤ d` exists |
| Prop. 2.2, (c) ⇒ (b) | `exists_cubature` | if `d*(m, 0) > d`, the cubature exists; for any `m` and `d` |
| Section 4.5 | `degree_mul_scales_le` | `d ≤ c₀ m / log m` implies `d < m` and `d L ≤ 5 c₀ m` |

The constant is what the proof gives. The bound says more than `d* ≥ 1` only when `m / log m ≥ 10¹⁸`,
that is for `m` above about `4.5 · 10¹⁹`.

`exists_cubature` separates `0` from the convex hull of the points `(e(n · x))_{0 < |n|₁ ≤ d}`, `x` on the
hyperplanes, by Hahn–Banach. The hull is compact by Carathéodory's theorem (`isCompact_convexHull`).
Theorem 1.1 (i) does not use it: the slices of a test and the identity `(m - s) γ_s + s γ_{s-1} = 0` give
(a) ⇒ (c) directly.

### Section 4: from the sign inequality to positivity

`J = 2ᵃ` is the least power of two with `J ≥ d`, `L = a + 1`, `κ = √(m d L)`. The scale `j ∈ {1, 2, …, J}` of the
manuscript is `2ʲ` with `j : Fin (a + 1)` in Lean.

| Manuscript | Lean | Statement |
|---|---|---|
| Lemma 4.1 | `sum_ec_mul_dyK`, `sum_mul_gker`, `sum_ec_mul_gker`, `sum_abs_gker_grid`, `sum_abs_gker_le` | `K_J` reproduces degree `≤ J`; `∑ⱼ j g_j = K_J - 1`; `g_j` has no frequency below `j/2`; `∫\|g_j\| ≤ 18/j`; `∑ⱼ \|g_j\| ≤ C₁ = 49` |
| Lemma 4.2 | `sign_tilt`, `randomization`, `GridTrig.weight_le`, `tilt_bound` | the conditional sign expansion, Theorem 1.2 applied to it, the weighted degree `≤ 2d`, and (4.7) with `C₂² = 44316000` |
| Lemma 4.3 | `GridTrig.reproduce`, `tilt_bound_bootstrap` | the bootstrap `∑ᵢ max fᵢ ≤ (4 + C₂²) m Z` and the bound `C₃ Z κ`, `C₃² = 44316000 · 44316004` |
| Lemma 4.4 | `natDegree_genPoly_le`, `gen_eq_psi`, `gen_bounds` | degree `≤ 2d` of `𝒢_f((z_j cos jθ)_j)` in `cos θ`; `𝒢_f((-jt)_j) = Ψ_f(t)`; `\|log 𝒢_f(z)/𝒢_f(0)\| ≤ C₃ t κ` for `\|z_j\| ≤ min(η, jt)`, as two inequalities |
| Lemma 4.5 | `growth` | `\|Q(cosh u)\| ≤ e^{Du} max_{[-1,1]} \|Q\|` for `deg Q ≤ D` |
| Lemma 4.6 | `abs_psi_le`, `le_psi`, `abs_eval_le_pow` | (4.12) to (4.14) with `C₄ = 44316202`; the first uses `z_j = -jt / cosh(ju)`, `u = 100 t` |
| Lemma 2.1 | `integral_beta`, `gam_eq_integral`, `sum_gam_eq_integral`, `gam_averaging` | the Beta moments, the integral formula for finite sums `∑ₙ c_n γ_{\|supp n\|}`, and (2.4) |
| Prop. 4.7 | `two_fifths_le`, `supportFunctional_ge` | the regions of integration; `Λ_m(f) ≥ (2/5) ∫ f` for `f ≥ 0` of degree `≤ d` if `d L ≤ δ m`, `δ = 5 · 10⁻¹⁸` |

The proof follows the manuscript with these changes.

- **Integrals over `𝕋^(m-1)` in Sections 4.1 to 4.3 are averages over the grid `{0, 1/N, …, (N-1)/N}^(m-1)`,
  `N = 8J`.** The characters that occur have entries smaller than `N`, so orthogonality is exact there.
  `GridTrig d T c f` says that `f` is the restriction to the grid of `∑_{n ∈ T} c_n e(n · x)` with
  `|n|₁ ≤ d`. Lemmas 4.1 to 4.4 are stated for the grid. Lemma 2.1, Proposition 4.7 and everything in
  `LowerBound.lean` are about the torus with Haar measure.
- In Lemma 4.2 the coefficients `α_{ij}` are absorbed into the increments instead of being reduced to `±1` by
  convexity.
- Lemma 4.5 is stated for polynomials in `cos θ`, which is all that Lemma 4.6 needs, and follows from the
  extremality of the Chebyshev polynomials in Mathlib instead of the maximum principle.
- `η = 1/100` instead of `1/(4 C₁)`, so the densities in Lemma 4.4 are at least `51/100`; Lemma 4.3 needs `1/2`.

### The weighted sign inequality for every `F ≥ 0` (`SignInequality.lean`)

| Manuscript | Lean | Statement |
|---|---|---|
| Thm. 1.2 | `weighted_sign_inequality` | scales `1, 2, 4, …, J = 2ᵃ`, any `F ≥ 0` on the cube with `wdeg F ≤ Δ`, `Δ` real: `E[F ∑ⱼ j Sⱼ²/nⱼ] ≤ 2^17 (Δ + J) E[F]` |
| Thm. 1.2 | `weighted_sign_inequality_explicit` | the same with `4102 Δ + 8208 J`, the constants that the proof gives |
| Thm. 1.2 | `weighted_sign_inequality_polynomial` | the same for a polynomial in the signs that is nonnegative on the cube |
| Step 2, (3.11) | `interp`, `weightedTotalDegree_interp_le` | the interpolating polynomial `G` has weighted degree at most that of `F` |
| Step 3 | `integral_density_interp`, `prod_mass_near_one`, `second_moment_ge` | the integrals of `Gb` and `xⱼ² Gb` over the box, and the bounds behind (3.12) |

`WeightedDegLE n w r F` says that every nonzero multilinear coefficient of `F` belongs to a monomial
`∏_{(j,i) ∈ I} σ_{j,i}` with `∑_{(j,i) ∈ I} wⱼ ≤ r`. Terms with `nⱼ = 0` are `0` in Lean, as in the sum over
`h_j > 0`. The proof follows the manuscript with these changes.

- The manuscript first removes the groups with `nⱼ < 1 + log₂(J/j)` by averaging. Here they stay in and
  are interpolated with `Nⱼ = 1024 Hⱼ`, `Hⱼ = max(nⱼ, 1 + log₂(J/j))`. Lemma 3.6 is therefore proved for
  `N = 1024 H` with any `H ≥ max(h, 1)`; `H = h` is the manuscript's statement.
- The degree of `G` is bounded by summing out the signs outside `I` one at a time
  (`fallPair_add`, `natDegree_sum_char_le`), not by comparing polynomials on a grid.
- `b_log_drop` has `N + 1` where (3.4) has `2N`, which gives the smaller constants.

### Two facts on the circle (`Circle.lean`)

| Manuscript | Lean | Statement |
|---|---|---|
| Lemma 3.1 | `log_drop` | `ρ(θ) = ∑_{\|l\| ≤ D} c_l e^{ilθ}` even and positive: `∫ (log ρ(0) - log ρ(θ))/(1 - cos θ) dν ≤ D`, with absolute convergence |
| | `log_drop_polynomial` | the same for `ρ(θ) = P(cos θ)`, `P > 0` on `[-1, 1]`, with `deg P` on the right |
| Lemma 3.1, proof | `tendsto_divided_poisson` | `∫ f(θ) (1 + y)/(1 - 2y cos θ + y²) dθ → ∫ f(θ)/(1 - cos θ) dθ` as `y ↑ 1` if the limit integral converges absolutely |
| Lemma 3.2 | `integral_sin_sq_div` | `∫ sin²(jθ)/(1 - cos θ) dν = j` |
| Lemma 3.2 | `integral_log_cos_div`, `intervalIntegrable_log_cos` | `∫ -log\|cos jθ\|/(1 - cos θ) dν = j` for `j ≥ 1`, with absolute convergence |

`dν = dθ/2π` on `[-π, π]`. `log_drop` is proved by factoring `P` over `ℂ` and bounding the contribution
of each root by a power series. `tendsto_divided_poisson` is a separate theorem and `log_drop` does not
use it.

### Simultaneous dilation (`Dilation.lean`)

| Manuscript | Lean | Statement |
|---|---|---|
| Prop. 3.3 | `dilation_proposition` | as in the manuscript, for any finite index set and integer weights `wⱼ ≥ 1`; `Nⱼ ≥ 1` and `G ≢ 0` are not assumed |
| | `dilation` | boxes `[-Rⱼ, Rⱼ]` and constants `cⱼ` in the drop hypothesis, not tied to each other |

### Pattern polynomials (`Decay.lean`, `Pattern.lean`)

| Manuscript | Lean | Statement |
|---|---|---|
| (3.8) | `abs_b_le_moment` | `\|b_N(x)\| ≤ E X_N^s/\|x\|^s ≤ (√(Ns)/\|x\|)^s` for even `2 ≤ s ≤ 2N`, `x ≠ 0` |
| (3.9) | `patternPoly`, `eval_patternPoly` | `Θ_{h,a}` as a polynomial and as the quotient of falling factorials |
| Lemma 3.6 (i) | `pattern_conditional` | the conditional probability of a pattern given the half-sum, as an identity between numbers of sign vectors |
| Lemma 3.6 (ii) | `patternPoly_pos` | `Θ_{h,a} > 0` on `[-N/2, N/2]` |
| Lemma 3.6 (iii) | `patternPoly_tail` | `∫_{\|x\| > N/2} \|b_N Θ_{h,a}\| (1 + x²) dx ≤ 2^{-25H}` |
| Lemma 3.6 (iv) | `patternPoly_truncated` | `\|∫_{-N/2}^{N/2} b_N Θ_{h,a} - 1\| ≤ 2^{-25H}` and `∫_{-N/2}^{N/2} x² b_N Θ_{h,a} ≥ S²/4` |
| Step 2 | `natDegree_charPattern_le` | `∑_σ χ_I(σ) Θ_{h,a(σ)}` has degree at most `\|I\|` |

### Squares in the weighted sign inequality (`Cube.lean`, `SquareCase.lean`)

| Manuscript | Lean | Statement |
|---|---|---|
| Thm. 1.2, `F = f²` | `weighted_sign_inequality_sq` | scales `1, 2, 4, …, J = 2ᵃ`, `wdeg f ≤ D/2`: `E[f² ∑ⱼ j Sⱼ²/nⱼ] ≤ (2D + 4J - 2) E[f²]` |
| Thm. 1.2, `F = ∑ₖ fₖ²` | `weighted_sign_inequality_sos` | the same for finite sums of squares |
| | `weighted_sq_le_polynomial`, `weighted_sq_le` | any finite set of groups, any weights `wⱼ ≥ 0`: the constant is `2D + 2 ∑ⱼ wⱼ` |
| | `sq_le_influences` | no degree hypothesis: `E[f² ∑ⱼ wⱼ Sⱼ²/nⱼ] ≤ 2 ∑ⱼ wⱼ E[f²] + 4 ∑ⱼ wⱼ (1 - 1/nⱼ) ∑ᵢ E[(L_{j,i} f)²]` |
| | `weighted_sq_le_consecutive` | scales `1, 2, 3, …, J`: the constant is `2D + J(J+1)` |
| | `consecutive_scales_counterexample` | scales `1, 2, 3, …, J`: the constant `2D + 4J - 2` is false for every `J ≥ 7` |

**The constant depends on the scales.** `2D + 4J - 2` uses `∑ⱼ j = 2J - 1`, which holds for the
manuscript's scales `1, 2, 4, …, J`. If `∑_{j=1}^J` is read as a sum over all integers up to `J`, the
inequality fails: with `f = 1`, `D = 0` and one sign in each group the left side is `J(J+1)/2`, which
exceeds `4J - 2` from `J = 7` on (`28 > 26`).

For squares the constant is much smaller than in the general theorem, and the proof is not the
manuscript's. A nonnegative function of weighted degree `D` need not be a sum of squares of functions of
weighted degree `D/2`, so this case does not give the general one: `S² - 1` for three signs of weight 1 is
nonnegative and vanishes at the six points with `S = ±1`, where no nonzero affine function vanishes.

For a set `G` of signs with sum `S`, and `Lᵢ f` the part of `f` that
depends on `σᵢ`, flipping signs gives `E[S² f²] ≤ 2|G| E[f²] + 4(|G| - 1) ∑_{i ∈ G} E[(Lᵢ f)²]`
(`sum_sq_mul_le`), and Parseval bounds `∑ⱼ wⱼ ∑ᵢ E[(L_{j,i} f)²]` by the weighted degree.

### The binomial weight (`Kernel.lean`, `Moments.lean`)

| Manuscript | Lean | Statement |
|---|---|---|
| (3.7) | `b`, `b_eq_fourier` | `b_N(x) = ∫_{-1/2}^{1/2} cos^{2N}(πu) e(-ux) du` |
| Lemma 3.4 | `b_recursion` | `(l² - x²) b_l(x) = ½ l (2l - 1) b_{l-1}(x)` for real `x` and `l ≥ 1` |
| Lemma 3.4 | `b_zero`, `b_at_zero` | `b_0(x) = sinc(πx)`, `b_N(0) = C(2N, N)/4^N` |
| Lemma 3.4 | `hasProd_bbar`, `b_pos` | `b_N(x) = b_N(0) ∏_{l > N} (1 - x²/l²)`; `b_N > 0` for `\|x\| < N + 1` |
| (3.4) | `b_log_drop'` | `(1 - y²) x²/(2N) ≤ log b_N(yx) - log b_N(x)` for `\|x\| ≤ N/2`, `\|y\| ≤ 1` |
| | `b_log_drop` | the same with `N + 1` in place of `2N` |
| Lemma 3.5 | `b_int` | `b_N(k) = P(X_N = k)` at integers `k` |
| Lemma 3.5 | `moment_matching_signs` | `∫ b_N q = E q(X_N)` with absolute convergence, `deg q ≤ 2N - 2` |
| | `moment_matching` | the same for `deg q ≤ 2N - 1`, one degree more than the manuscript states |

`X_N` is half the sum of `2N` independent fair signs. `moment_matching_signs` averages over the sign
vectors, `moment_matching` uses the weights `C(2N, k)/4^N`; `binomialExpect_eq_signs` identifies them.

### The cubature on `𝕋⁶` (`Torus.lean`, `Quarter.lean`)

| Manuscript | Lean | Statement |
|---|---|---|
| Prop. 5.4 (ii), `EX_W64A_QUARTER` | `quarterLaw`, `quarterLaw_support` | an explicit probability measure on `{0, ¼, ½, ¾}⁶ ∩ ⋃ᵢ {xᵢ = 0}` |
| Prop. 5.4 (ii) | `free_moment` | its five free entries have moments `γ_{\|supp n\|}`, `γ_s = (-1)ˢ/C(5, s)`, for `\|n\|₁ ≤ 3` |
| Prop. 5.4 (ii) | `quarterLaw_moment`, `quarterLaw_integral` | it has every Haar moment with `\|n\|₁ ≤ 3`, and integrates every trigonometric polynomial of degree `≤ 3` like Haar measure |
| Prop. 2.2, (b) ⇒ (c) | `lt_dStar_of_measure` | any Borel probability measure on the hyperplanes, not only a finitely supported one, that matches Haar measure through degree `d` gives `d*(m, r) ≥ d + 1` |
| Prop. 5.4 (ii) | `four_le_dStar_six`, `four_le_dStar_six_zero` | `d*(6, r) ≥ 4` for all `r ≥ 0`, in particular `d*(6, 0) ≥ 4` |

**This is a second proof from the same cubature, not from a different one.** The sibling's
`Paper1.four_le_dStar_six` already rests on `EX_W64A_QUARTER`; there the kernel checks the moments of
all six coordinates at once (`moment_check`). Here the measure is a term of type `Measure`, the
kernel checks only the five free entries (`draw_table`), and the pinned coordinate is handled by the
recurrence `(6 - s) γ_s + s γ_{s-1} = 0` as in the manuscript.

## What is not proved here

In the sibling package [`paper1_fourier_certificates`](../paper1_fourier_certificates), not here:

- Theorem 1.1 (ii), the upper bound `(1 + ε) m / log m`. Together with Theorem 1.1 (i) it gives
  `d*(m, r) = Θ(m / log m)`; no single Lean theorem combines the two.
- Theorem 1.3 and Sections 5.1 to 5.4, including the other parts of Proposition 5.4.

In neither package:

- Corollary 1.4 on shifted lonely runners.
- Theorem 5.5 (adding speeds without structure) and its Lemmas 5.6 to 5.11.
- The remarks: sharpness of Theorem 1.2, one scale at a time, and the cubature that dominates `2/5` of the
  Haar measures of the hyperplanes.

## Check

```bash
cd native/formalizations/paper1_weighted_signs/lean
lake exe cache get          # skip if .lake/packages already holds a built Mathlib v4.37.0
lake build
lake env lean CheckStatements.lean   # main results with the definitions unfolded
lake env lean CheckAxioms.lean       # fails on any axiom beyond the three standard ones
LEAN_NUM_THREADS=2 lake env leanchecker -v Paper1WeightedSigns   # replays the package in the kernel
```

There is no `sorry`, `axiom` or `native_decide` in any file. The one finite check, `draw_table`, uses
`decide +kernel`, which adds no axiom.
