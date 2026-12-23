# Paper 1: exact certificates for the Fourier degree of slab-avoiding tests

Lean 4 package for the finite, exact part of
[`manuscript.tex`](../../../paper/fourier-degree-theta-m-over-log-m/manuscript.tex).
Sources are in [`lean/`](lean). Toolchain `leanprover/lean4:v4.37.0`, Mathlib `v4.37.0`
(`b19a33db`), as in the sibling packages.

The torus is Mathlib's `UnitAddTorus (Fin m)`, with its characters `mFourier n` and coefficients
`mFourierCoeff`. `dStar m r` is the paper's `d*(m, r)`: the least `d` for which some real function in
the span of `{e(n·x) : |n|₁ ≤ d}` has positive Haar mean and is `≤ 0` wherever some `‖xᵢ‖ ≤ rᵢ`.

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

`dStar_le_of_certificate` does not follow the manuscript's convex separation argument. The test is
explicit: with `f_S` the sum of the coordinate permutations of `f` evaluated with the coordinates in
`S` set to zero, `P = ∑_{S ≠ ∅} (-1)^|S| f_S` equals `-f_{i} ≤ 0` on `xᵢ = 0` and has no larger
degree than `f`, and `averaging` computes its mean.

## What is not proved here

- Proposition 5.3 (the harmonic taper). The package checks its numerical hypotheses at `m = 226`; the
  conclusion that a test of cost 111 exists still rests on the manuscript's proof.
- The asymptotic results: Theorems 1.1, 1.2 and 1.3 (i), (ii), and Corollary 1.4.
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
```

There is no `sorry`, `axiom` or `native_decide` in any file, so unlike the sibling packages there is no
`Challenge.lean` with placeholder proofs; `CheckStatements.lean` serves that purpose. The finite
checks `moment_check`, `weight_*` use `decide +kernel`, which adds no axiom.
