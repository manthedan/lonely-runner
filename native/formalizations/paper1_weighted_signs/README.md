# Paper 1: weighted sign inequality for squares, binomial weights, and the six-coordinate cubature

Lean 4 package for the exact building blocks of Section 3 and Proposition 5.4 (ii) of
[`manuscript.tex`](../../../paper/fourier-degree-theta-m-over-log-m/manuscript.tex).
Sources are in [`lean/`](lean). Toolchain `leanprover/lean4:v4.37.0`, Mathlib `v4.37.0`
(`b19a33db`), as in the sibling package
[`paper1_fourier_certificates`](../paper1_fourier_certificates). Neither package depends on the other.

## What is proved

All names are in the namespace `Paper1Signs`. The cube is `(Σ j, Fin (n j)) → ℤˣ`: group `j` has `n j`
signs, `S n j` is their sum, and `𝔼 σ` is the uniform average.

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

The proof is not the manuscript's. For a set `G` of signs with sum `S`, and `Lᵢ f` the part of `f` that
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

- Theorem 1.2 for general `F ≥ 0`. A nonnegative function of weighted degree `D` need not be a sum of
  squares of functions of weighted degree `D/2`, so the square case does not give it. For example
  `S² - 1` for three signs of weight 1 is nonnegative and vanishes at the six points with `S = ±1`,
  where no nonzero affine function vanishes.
- Lemmas 3.1 and 3.2 (the logarithmic drop and its integrals), Proposition 3.3 (dilation) and
  Lemma 3.6 (pattern polynomials). `b_log_drop'` verifies the hypothesis (3.4) for `b_N` only.
- The decay bound (3.8) with its explicit constant. `b_decay` gives `b_N(x) = O_N(|x|^{-2N-1})` with an
  unspecified constant.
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
