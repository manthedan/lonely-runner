# Partial Lean supplement

[Gain55.lean](Gain55.lean) exports the following results.

* `LonelyRunner.Gain55.exists_selection` supplies a maximizing subset. `LonelyRunner.Gain55.selection_cost_profile` proves (30) for a maximizing subset with the Section 6 penalty and cutoff. The weights, edge function and small-prime data are parameters. This does not prove the later Euler product bound.
* `graph_selection` derives the first part of (26) and (29) given the unweighted estimate and (28). `selected_bounds` combines this with (30) and the finite logarithm step of (33) for the same positive-mass subset.
* `pair_cost` proves the prime-factor summation in (31) assuming the local price bounds and the single-prime estimate. `small_prime` proves the small-prime inequality used in (32). `log_comparison` proves the final step of (33) given the finite exponential sum estimate.
* `LonelyRunner.Gain55.up_to_eight` proves the stated strict measure bound for two through eight speeds.
* `LonelyRunner.Gain55.necessary` assumes the small-measure hypothesis for an arbitrary set and proves necessary conditions, including the common divisor and bounds (10), (11) and (13). See the [alternative proof of (13)](../docs/overlap.md). In these modules `n` denotes the real scale $`N`$ and `V.card` the integer $`n`$ of the paper.

## Further steps checked in Lean

* [Weighted divisibility](Gain55/WeightedDivisibility.lean) proves (14), transfers a prime-power cap to the second part of (26), and constructs the high weights from (11). It gives the coarse cap. The sharper numerical caps in Section 5 remain open.
* [Local expansion](Gain55/LocalExpansion.lean) bounds a small-prime factor by a telescoping sum. Its coefficients decrease with position under the stated price hypotheses. [Divisor comparison](Gain55/DivisorComparison.lean) proves the sum–integral step and derives the finite form of (33) given a pointwise divisor expansion and an integral bound. The specific Euler product still requires those inputs.
* [Rectangle coverage](Gain55/Rectangles.lean) proves that every successful subdivision covers its parent rectangle. [BoxData](Gain55/BoxData.lean) checks the subdivision of the closed domain in Section 8 with 472 leaves using kernel reduction. From the package root, run `python3 scripts/generate_rectangles.py --check` to match the row labels and four endpoints to [boxes.txt](../gain55/boxes.txt). This check does not establish the numerical bounds inside the rectangles.
* [Small-prime sum](Gain55/Discount.lean) bounds the Section 6 discount and sums the small-prime estimate of (32) using the transferred caps.
* [Interval pairing](Gain55/PairingGeometry.lean) proves all three inequalities in (4), including the inverse-profile length and lifted displacement counts. The unpaid error is defined by its exact measure. Its summed estimate (4a) remains open.
* [Charge identity](Gain55/PairingCharge.lean) identifies the ordinary payment measure with the row used by the existing translation proofs and applies (4) under the small-hole hypothesis.

## Scope and replay

There is no Lean proof here of the contradiction for all sizes. The summed error estimate (4a), numerical profile bounds, sharper prime caps, lattice estimates and full Euler product argument remain open in Lean.

From the package root with Lean 4.34.0 available through elan, run

```bash
bash lean/verify.sh --replay
bash lean/verify.sh --skip-cache --fresh
```

[Verify.lean](Verify.lean) checks the axiom lists against `propext`, `Classical.choice` and `Quot.sound`. The first run fetches the needed Mathlib cache. The second replays the dependency closure from scratch. See [provenance](../docs/provenance.md) and [Uyar's license](LonelyRunner/LICENSE).
