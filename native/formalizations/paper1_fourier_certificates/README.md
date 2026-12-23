# Paper 1: exact certificates for the Fourier degree of slab-avoiding tests

Lean 4 package for the certificate criteria, the exact examples and the upper-bound section of
[`manuscript.tex`](../../../paper/fourier-degree-theta-m-over-log-m/manuscript.tex), including
Theorem 1.1 (ii), all of Theorem 1.3, Theorem 5.5 and both parts of Corollary 1.4.
Sources are in [`lean/`](lean). Toolchain `leanprover/lean4:v4.37.0`, Mathlib `v4.37.0`
(`b19a33db`), as in the sibling packages.

The torus is Mathlib's `UnitAddTorus (Fin m)`, with its characters `mFourier n` and coefficients
`mFourierCoeff`. `dStar m r` is the paper's `d*(m, r)`: the least `d` for which some real function in
the span of `{e(n·x) : |n|₁ ≤ d}` has positive Haar mean and is `≤ 0` wherever some `‖xᵢ‖ ≤ rᵢ`.
`sqm m r` is the least cost of a square-minus-majorant test (1.5). `lambda1 v` is `λ₁(v)` of (1.2): the
least `|w|₁` over nonzero integer `w` with `w · v = 0`.

## What is proved

| Manuscript | Lean (`Paper1.`) | Statement |
|---|---|---|
| (2.4) | `gamma_recurrence` | `(m - s) γ_s + s γ_{s-1} = 0` in `ℚ`, for every `m` and `1 ≤ s ≤ m - 1` |
| (2.4) | `gamma_unique` | that recurrence with `γ₀ = 1` has no other solution |
| Prop. 2.2 | `averaging` | `m ∫ P = ∑ᵢ Λ_m(P restricted to xᵢ = 0)` when `deg P < m` |
| Prop. 2.2 | `dStar_le_of_certificate` | `f ≥ 0`, `deg f ≤ d < m`, `Λ_m(f) < 0` imply `d*(m,0) ≤ d` |
| Prop. 2.2 | `dStar_gt_of_cubature` | a finite positive cubature on the hyperplanes through degree `d` gives `d*(m,r) ≥ d + 1` |
| §2.1 | `dStar_mono` | `d*(m,0) ≤ d*(m+1,0)` |
| Prop. 5.4 | `f7_supportSum`, `f7_integral`, `f7_Lam` | `(a₀,…,a₄) = (13,13,-58,128,-96)`, `∫f = 13`, `Λ₇(f) = -35/6` |
| Prop. 5.4 | `f5_supportSum`, `f5_integral`, `f5_Lam` | `(a₀,…,a₃) = (5/2,4,-9/2,6)`, `∫f = 5/2`, `Λ₅(f) = -3/4` |
| Prop. 5.4 (i) | `P3_trig`, `P3_integral`, `P3_face`, `P3_isTest` | the degree-2 separator `EX_W64A_THREE`, mean `3/2` |
| Prop. 5.4 (i) | `dStar_two`, `dStar_three` | `d*(2,0) = d*(3,0) = 2` |
| Prop. 5.4 (ii) | `four_le_dStar_six` | `d*(6,r) ≥ 4` for all `r ≥ 0` |
| Prop. 5.4 (iii) | `dStar_six`, `dStar_seven` | `d*(6,0) = d*(7,0) = 4` |
| Prop. 5.4 (iv) | `dStar_four_five` | `2 ≤ d*(4,0) ≤ d*(5,0) ≤ 3` |
| §5.2 | `Taper.admissible_226`, `Taper.lhs_bounds`, `Taper.rhs_bounds`, `Taper.cost_226` | condition (5.6) at `m = 226`, `r = 1/227`, `(D,B,M) = (9,50,14)`: `199.6515… < 201.6050…`, with `Γ, ϖ > 0` and `2B + M - 3 = 111` |
| (1.5) | `IsSqm.isTest`, `dStar_le_sqm` | `‖A‖² - ∑ᵢ Qᵢ` is a test, so `d*(m,r) ≤ sqm m r` |
| Lemma 5.1 | `Taper.integral_T_sq`, `Taper.integral_U_sq`, `Taper.integral_V_sq` | `∫T² ≥ Ωᵐ Γ²`, `∫U_j² ≤ B² Ωᵐ⁻¹`, `∫V_j² ≤ j² Ωᵐ⁻¹` |
| Lemma 5.2 | `Taper.T_sq_le_R`, `Taper.integral_R` | `T² ≤ Rᵢ` where `‖xᵢ‖ ≤ rᵢ`, and `∫Rᵢ ≤ 𝔠ᵢ² Ωᵐ⁻¹` |
| Prop. 5.3 | `Taper.test_isTest`, `Taper.isSqm` | for `D, B, M ≥ 1` and all real radii `rᵢ` with `Γ, ϖᵢ > 0`, condition (5.6) makes `P = T² - ∑ᵢ W_M(xᵢ) Rᵢ / ϖᵢ` a test of degree at most `2B + M - 3`, and `P / ∫T²` a square-minus-majorant test of that cost |
| Thm. 1.1 (ii) | `dStar_upper_asymptotic` | for all `c` and `ε > 0` there is `m₀ > 2c` with `d*(m, r) ≤ (1 + ε) m / log m` for `m ≥ m₀` and `0 ≤ rᵢ ≤ c/m` |
| Thm. 1.3 (i) | `sqm_upper_asymptotic`, `sqm_upper_nat` | under the same hypotheses `d*(m, r) ≤ sqm m r ≤ (1 + ε) m / log m` |
| §5.2 | `Taper.Large.criterion`, `Taper.Large.cost_bound`, `Taper.eventually_large` | condition (5.6) and the cost bound for `D = M = ⌊m / log² m⌋`, `B = ⌈(1 + ε/2) m / (2 log m)⌉`, under explicit lower bounds on `log m` that hold for all large `m` |
| (5.7) | `IsSqm.sqrt_le` | `√(m - e) ≤ √(2d + 1) + √(2 H_e e)` for a square-minus-majorant test of cost at most `d` with `deg A ≤ e` |
| (5.8) | `IsSqm.sum_pin_le` | `∑ᵢ ∫ ‖A(x with xᵢ = 0)‖² ≤ 2d + 1` for a square-minus-majorant test of cost at most `d` |
| Thm. 1.3 (ii) | `sqm_lower_asymptotic`, `isSqm_cost_ge`, `sqm_zero_lower_asymptotic` | for `ε > 0` there is `m₁` with `sqm m r ≥ (1 - ε) m / log m` for `m ≥ m₁` and all `rᵢ ≥ 0`, in particular for `r = 0` |
| Thm. 1.3 (iii) | `Taper.sqm_226_le_111` | `sqm 226 (1/227) ≤ 111` |
| §5.2 | `dStar_226_le_111` | `d*(226, 1/227) ≤ 111` |
| §1.1 | `IsTest.exists_clear`, `IsTest.exists_clear_sub` | transfer lemma: if a test of degree at most `d` exists for the radii `r`, and the real speeds `v` satisfy no `n · v = 0` with `0 < \|n\|₁ ≤ d`, then for all shifts some real `t` has `‖vᵢt + φᵢ‖ > rᵢ` (or `‖vᵢt - αᵢ‖ > rᵢ`) for every `i` |
| §1.1 | `exists_clear_of_dStar_lt` | the same for integer speeds with `λ₁(v) > d*(m, r)` |
| §1.1 with Thm. 1.1 (ii) | `exists_clear_asymptotic` | for `m ≥ m₀(c, ε)`, `0 ≤ rᵢ ≤ c/m` and real speeds without a relation of length at most `(1 + ε) m / log m`, every shift has a clear time |
| Lemma 5.8 | `exists_pivots` | fewer than `s₁` coordinates meet every short completion `w · v = qu`, under explicit numerical conditions |
| Lemma 5.9 | `separated_le` | of two `ℓ¹`-separated sets of frequencies one has small probability |
| Lemma 5.10 | `Taper.norm_orb_coef_le`, `Taper.pair_sum_le` | bound for the coefficients of `\|Ξ\|²` along the orbit at the frequencies `qu` |
| (5.12), Lemma 5.11 | `Taper.symb_le`, `Taper.Core.integral_trigSum_le`, `Taper.Core.integral_T_sq_le` | `ω̃ ≤ 1 + 2/H_D`, and the mass of `\|Ξ\|²` and `T²` near an additional slab |
| Thm. 5.5 | `exists_clear_extension` | for `m ≥ m₃(c, ε, ς)`: if `λ₁(v) > (1 + ε) m / log m` and `0 ≤ rᵢ ≤ c/m`, then `m' ≤ cm` further positive speeds with radii of sum at most `1/2 - ς` can be added, and for all shifts some `t` is clear for all `m + m'` runners |
| (5.13) | `relation_length_le` | `(1 + ξ/2) m / log m ≤ (1/2 + ξ) k / log k` for `m = ⌈(1/2 + ξ/2) k⌉` and large `k` |
| Cor. 1.4 (i) | `lonely_of_lambda1` | for `0 < ξ < 1/2`, `k ≥ k₀(ξ)` and `v ∈ ℤ_{>0}^k` with `λ₁(v) > (1/2 + ξ) k / log k`, every `φ` has a real `t` with `‖vᵢt + φᵢ‖ > 1/(k+1)` for all `i` |
| Cor. 1.4 (ii) | `short_relations_of_not_lonely` | if some `φ` has no such `t`, then `v` has at least `(1/2 - ξ) k` linearly independent integer relations of length at most `(1/2 + ξ) k / log k` |
| Cor. 1.4 | `shifted_lonely_runners` | both parts with one `k₀(ξ)` |
| §1.1 | `shifted_five_counterexample` | for speeds `(1,2,3,4,5)` and shifts `(0,46,38,47,72)/94`, every real `t` has some `‖vᵢt + φᵢ‖ ≤ 15/94`, and `15/94 < 1/6` |
| §1.1 | `shifted_five_attained`, `shifted_five_max` | equality at `t = 45/94`, so `max_t minᵢ ‖vᵢt + φᵢ‖ = 15/94` |
| §1.1 | `shifted_five_not_lonely` | no real `t` has `‖vᵢt + φᵢ‖ ≥ 1/6` for all five `i` |

In Lean `1/227` is the constant vector of radii, as an element of `Fin 226 → ℝ`. `dStar` and `sqm`
take values in `ℕ∞`, and the asymptotic theorems compare them with real numbers in `EReal`.
`sqm_upper_nat` and `isSqm_cost_ge` are the same bounds for natural numbers `d`.

`dStar_le_of_certificate` does not follow the manuscript's convex separation argument. The test is
explicit: with `f_S` the sum of the coordinate permutations of `f` evaluated with the coordinates in
`S` set to zero, `P = ∑_{S ≠ ∅} (-1)^|S| f_S` equals `-f_{i} ≤ 0` on `xᵢ = 0` and has no larger
degree than `f`, and `averaging` computes its mean.

The proof of Proposition 5.3 follows Section 5.1, with two changes of form. The functions `U_j`,
`V_j`, `Rᵢ` live on `𝕋ᵐ` and use only frequencies with `nᵢ = 0`, instead of living on `𝕋^{m-1}`. And
`∫T² ≥ Ωᵐ Γ²` uses the tangent line `(y)₊² ≥ 2Γy - Γ²` in place of Jensen's inequality.

The proof of Theorem 1.3 (ii) follows Section 5.3. The restriction of `A` to `xᵢ = 0` is again a
function on `𝕋ᵐ`, namely `x ↦ A (update x i 0)`, and Parseval's identity is applied to it there.

The transfer lemma holds for real speeds, by means over `[0, T]` as `T → ∞`. `exists_clear_asymptotic`
is the direct composition with Theorem 1.1 (ii). It has the constant `1 + ε` and is not Corollary 1.4,
whose constant `1/2 + ξ` needs Theorem 5.5.

The proof of Theorem 5.5 follows Section 5.5, with these changes.

- The functions on `𝕋^S` live on `𝕋ᵐ` and use only frequencies that vanish on the removed set `K`.
- `K` in Lemma 5.8 is chosen greedily: while some short completion vanishes on the coordinates chosen so
  far, a coordinate of its support is added. The completions obtained are linearly independent. The same
  lemma, `exists_independent`, gives the relations in Corollary 1.4 (ii). No matrix is used.
- Lemma 5.9 bounds the exponential moments of the distance to a set by induction on `m`, not by
  martingale differences.
- Some parameters differ: the kernel in Lemma 5.11 has order `m⁵` instead of `m³`, and
  `s₀ = ⌈8 log m⌉` instead of `⌈20 log m⌉`.
- In Lemma 5.11 (ii) the square sum of the coefficients of `T` that vanish on `K` is at most `∫T²`, so the
  variance of `|X|₁` is not computed.
- The estimates with `o(·)` are the explicit inequalities in `Taper.ExtLarge`, which
  `Taper.eventually_extLarge` proves for all large `m`.

The speeds `vᵢ` need not be positive in `exists_clear_extension`.

The shifted witness is proved for all real times, not on a grid: eleven intervals cover `[0, 1]`, and
on each of them one runner stays within `15/94` of one integer.

## What is not proved here

- Theorem 1.1 (i) and (iii) and Theorem 1.2. The lower bound proved here is for `sqm`,
  not for `d*`. The sibling package [`paper1_weighted_signs`](../paper1_weighted_signs) proves
  Theorem 1.1 (i) and (iii), Theorem 1.2, Lemma 2.1, the full Proposition 2.2, Proposition 2.3,
  and Proposition 4.7.
- The Beta integral formula for `γ_s` in Lemma 2.1.
- The existence of a cubature measure in Proposition 2.2 ((a) ⇒ (b) and (c) ⇒ (b)), and (b) ⇒ (c) for
  measures that are not finitely supported.

## Check

```bash
cd native/formalizations/paper1_fourier_certificates/lean
lake exe cache get          # skip if .lake/packages already holds a built Mathlib v4.37.0
lake build
lake env lean CheckStatements.lean   # main results with the definitions unfolded
lake env lean CheckAxioms.lean       # fails on any axiom beyond the three standard ones
LEAN_NUM_THREADS=2 lake env leanchecker -v Paper1FourierCertificates   # kernel replay
```

`leanchecker` replays the modules in parallel, each with its own copy of the imported environment. With
the default thread count it had used 39 GB without finishing when it was stopped; with two threads it
peaks at 9 GB and takes about three minutes.

There is no `sorry`, `axiom` or `native_decide` in any file, so unlike the sibling packages there is no
`Challenge.lean` with placeholder proofs; `CheckStatements.lean` serves that purpose. The finite
checks `moment_check`, `weight_*` use `decide +kernel`, which adds no axiom.
