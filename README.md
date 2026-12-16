# A two-percent gain in the Lonely Runner problem

[Read the paper (PDF)](paper/two-percent.pdf) · [View the source](paper/two-percent.md) · [Check the theorem statements](Verify.lean) · [Reproduce the proof](docs/verification.md)

Take $`n+1`$ runners with distinct integer velocities on a circle of circumference one. They start together. Pick any runner. For every $`n\ge 2`$, that runner is farther than $`0.51/n`$ from every other runner for **more than one millionth of a unit period** in total.

The elementary bound is $`0.5/n`$, so this is a relative gain of two percent. The conjecture asks for $`1/(n+1)`$. This is a partial result.

## The theorem

Write $`V`$ for a set of $`n\ge 2`$ distinct positive integer speeds relative to a stationary observer. Let $`\|x\|`$ denote distance to the nearest integer. With Lebesgue measure on $`[0,1]`$, the Lean proof gives

```math
\left|\left\{t\in[0,1]: \min_{v\in V}\|vt\|>\frac{51}{100n}\right\}\right|>\frac{1}{10^6}.
```

In particular $`\max_t\min_{v\in V}\|vt\|>51/(100n)`$. There is no restriction on the largest speed. The count $`n`$ excludes the observer.

| Statement | Lean declaration |
| --- | --- |
| Measure of good times | [`LonelyRunner.uncovered_gap_double`](DoubleGap.lean#L96) |
| Existence of a good time | [`LonelyRunner.universal_gap_double`](DoubleGap.lean#L116) |
| Any chosen runner with signed integer velocities | [`IntegerRace.goodTimes`](IntegerRace.lean#L36) |
| At one time, more than $`(n+1)/10^6`$ runners have this clearance | [`IntegerRace.simultaneous`](IntegerRace.lean#L74) |

## Check it locally

Install [Elan](https://github.com/leanprover/elan) and run the following from the repository root with Bash.

```sh
bash scripts/verify.sh --replay
```

The script fetches the needed Mathlib cache, builds the project, checks the four statements and their transitive axioms, and replays the 68 local modules through Lean's kernel. Lean and Mathlib are pinned to v4.34.0. The [verification guide](docs/verification.md) explains the individual commands, resource use, and which modules prove each part of the paper.

## Guide for reviewers

* [Proof outline and formalization map](docs/verification.md#proof-map)
* [Rebuild the PDF from its source](docs/verification.md#rebuilding-the-paper)
* [Prior results, attribution and suggested citation](docs/provenance.md)

## Companion results

[Normal coverings of alternating groups of odd degree](odd-normal-coverings/) is a separate computational preprint with an exact Python checker for 1,265 finite inequalities.

## Credit and license

AI systems generated the argument, formalization and exposition under human direction. The proof builds on [Hu and Jing](https://arxiv.org/abs/2610.23790) and uses [Ali Uyar's Lean modules](LonelyRunner/) under their [original MIT license](LonelyRunner/LICENSE). We welcome independent review of the paper and its correspondence with the formal statements.

The [MIT license](LICENSE) covers the project’s code only. The manuscript, PDF, README and prose documentation are outside that grant.
