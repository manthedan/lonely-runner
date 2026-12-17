# Partial Lean supplement

[Gain55.lean](Gain55.lean) proves the measure bound through eight speeds. For larger sets the package proves intermediate results, including the interval pairing inequalities (4), the selection estimate (30), the quadrature estimate (37) and coverage of the parameter domain. The general 5.5% theorem remains open in Lean.

## Small cases and necessary conditions

* `LonelyRunner.Gain55.up_to_eight` proves the stated strict measure bound for two through eight speeds.
* `LonelyRunner.Gain55.necessary` assumes the small-measure hypothesis for an arbitrary set and proves necessary conditions, including the common divisor and bounds (10), (11) and (13). See the [alternative proof of (13)](../docs/overlap.md). In these modules `n` denotes the real scale $`N`$ and `V.card` the integer $`n`$ of the paper.

## Interval pairing and profile estimates

* [Interval pairing](Gain55/PairingGeometry.lean) proves all three inequalities in (4), including the inverse-profile length and lifted displacement counts. The unpaid error is defined by its exact measure. Its summed estimate (4a) remains open.
* [Charge identity](Gain55/PairingCharge.lean) identifies the ordinary payment measure with the row used by the existing translation proofs and applies (4) under the small-hole hypothesis.
* [Quadrature](Gain55/Quadrature.lean) proves the signed trapezoid error and the two-sided version of (37) on all three sampling grids for ordinary and reverse plus rows. The profile and mesh hypotheses are explicit.
* [Pairing with quadrature](Gain55/PairingQuadrature.lean) applies the full-grid error bounds to the row functions of (4). For the ordinary charge this gives an integral estimate directly under the small-hole hypothesis.

## Divisibility, selection and the Euler product

* [Weighted divisibility](Gain55/WeightedDivisibility.lean) proves (14), transfers a prime-power cap to the second part of (26), and constructs the high weights from (11). It gives the coarse cap. The sharper numerical caps in Section 5 remain open.
* `graph_selection` derives the first part of (26) and (29) given the unweighted estimate and (28). `selected_bounds` combines this with (30) and the finite logarithm step of (33) for the same positive-mass subset.
* `LonelyRunner.Gain55.exists_selection` supplies a maximizing subset. `LonelyRunner.Gain55.selection_cost_profile` proves (30) for a maximizing subset with the Section 6 penalty and cutoff. The weights, edge function and small-prime data are parameters. This does not prove the later Euler product bound.
* `pair_cost` proves the prime-factor summation in (31) assuming the local price bounds and the single-prime estimate. `small_prime` proves the small-prime inequality used in (32). `log_comparison` proves the final step of (33) given the finite exponential sum estimate.
* [Small-prime sum](Gain55/Discount.lean) bounds the Section 6 discount and sums the small-prime estimate of (32) using the transferred caps.
* [Local expansion](Gain55/LocalExpansion.lean) bounds a small-prime factor by a telescoping sum. Its coefficients decrease with position under the stated price hypotheses. [Divisor comparison](Gain55/DivisorComparison.lean) proves the sum–integral step and derives the finite form of (33) given a pointwise divisor expansion and an integral bound. The specific Euler product still requires those inputs.

## Numerical certificates

* [Rectangle coverage](Gain55/Rectangles.lean) proves that every successful subdivision covers its parent rectangle. [BoxData](Gain55/BoxData.lean) checks the subdivision of the closed domain in Section 8 with 472 leaves using kernel reduction. From the package root, run `python3 scripts/generate_rectangles.py --check` to match the row labels and four endpoints to [boxes.txt](../gain55/boxes.txt). This check does not establish the numerical bounds inside the rectangles.

## Scope and replay

There is no Lean proof here of the contradiction for all sizes. The summed error estimate (4a), numerical profile bounds, sharper prime caps, lattice estimates and full Euler product argument remain open in Lean.

From the package root with Lean 4.34.0 available through elan, run

```bash
bash lean/verify.sh --replay
bash lean/verify.sh --skip-cache --fresh
```

[Verify.lean](Verify.lean) checks the axiom lists against `propext`, `Classical.choice` and `Quot.sound`. The first run fetches the needed Mathlib cache. The second replays the dependency closure from scratch. See [provenance](../docs/provenance.md) and [Uyar's license](LonelyRunner/LICENSE).
