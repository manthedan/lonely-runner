# Partial Lean supplement

[Gain55.lean](Gain55.lean) exports the following results.

* `LonelyRunner.Gain55.exists_selection` supplies a maximizing subset. `LonelyRunner.Gain55.selection_cost_profile` proves (30) for a maximizing subset with the Section 6 penalty and cutoff. The weights, edge function and small-prime data are parameters. This does not prove the later Euler product bound.
* `graph_selection` derives the first part of (26) and (29) given the unweighted estimate and (28). `selected_bounds` combines this with (30) and the finite logarithm step of (33) for the same positive-mass subset.
* `pair_cost` proves the prime-factor summation in (31) assuming the local price bounds and the single-prime estimate. `small_prime` proves the small-prime inequality used in (32). `log_comparison` proves the final step of (33) given the finite exponential sum estimate.
* `LonelyRunner.Gain55.up_to_eight` proves the stated strict measure bound for two through eight speeds.
* `LonelyRunner.Gain55.necessary` assumes the small-measure hypothesis for an arbitrary set and proves necessary conditions, including the common divisor and bounds (10), (11) and (13). See the [alternative proof of (13)](../docs/overlap.md). In these modules `n` denotes the real scale $`N`$ and `V.card` the integer $`n`$ of the paper.

There is no Lean proof here of the contradiction for all sizes. The interval tests, finite computations, weighted prime caps and Euler product argument still require review.

From the package root with Lean 4.34.0 available through elan, run

```bash
bash lean/verify.sh --replay
bash lean/verify.sh --skip-cache --fresh
```

[Verify.lean](Verify.lean) checks the axiom lists against `propext`, `Classical.choice` and `Quot.sound`. The first run fetches the needed Mathlib cache. The second replays the dependency closure from scratch. See [provenance](../docs/provenance.md) and [Uyar's license](LonelyRunner/LICENSE).
