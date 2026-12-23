# Paper 1: the weighted sign inequality and the six-coordinate cubature

Lean 4 package for Theorem 1.2, all lemmas of Section 3, and Proposition 5.4 (ii) of
[`manuscript.tex`](../../../paper/fourier-degree-theta-m-over-log-m/manuscript.tex).
Sources are in [`lean/`](lean). Toolchain `leanprover/lean4:v4.37.0`, Mathlib `v4.37.0`
(`b19a33db`), as in the sibling package
[`paper1_fourier_certificates`](../paper1_fourier_certificates). Neither package depends on the other.

## What is proved

All names are in the namespace `Paper1Signs`. The cube is `(Σ j, Fin (n j)) → ℤˣ`: group `j` has `n j`
signs, `S n j` is their sum, and `𝔼 σ` is the uniform average.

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

- The two remarks after the proof of Theorem 1.2 (sharpness, one scale at a time).
- Theorems 1.1 and 1.3, and Corollary 1.4.

## Check

```bash
cd native/formalizations/paper1_weighted_signs/lean
lake exe cache get          # skip if .lake/packages already holds a built Mathlib v4.37.0
lake build
lake env lean CheckStatements.lean   # main results with the definitions unfolded
lake env lean CheckAxioms.lean       # fails on any axiom beyond the three standard ones
lake env leanchecker Paper1WeightedSigns   # replays the package in the kernel
```

There is no `sorry`, `axiom` or `native_decide` in any file. The one finite check, `draw_table`, uses
`decide +kernel`, which adds no axiom.
