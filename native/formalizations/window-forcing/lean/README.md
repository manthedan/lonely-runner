# WindowForcing

Lean 4.37.0 and Mathlib at `b19a33db3379b26e9dd8e640ee93c4f0548fca0a`.
The [proof report](../README.md) gives the mathematics and scope.
This package and report use the [MIT license](LICENSE).

[Challenge.lean](Challenge.lean) imports only Mathlib. Its 35 proof holes
are the statement template. [Solution.lean](Solution.lean) imports the
[proof library](WindowForcing.lean) independently. Both use the namespace
`WindowForcing`. All hypotheses are displayed in the statements.

## Definitions

| Names | Meaning |
|---|---|
| `Bounded` | Each speed is a positive integer at most H. |
| `Clear`, `miss` | Every multiple vt stays strictly more than 1/N from every integer. The measure of such times in (0,1) is the miss. |
| `units`, `nums`, `K` | Reduced numerators below M, those passing the strict test at b/M, and the number passing. |
| `invRep`, `Avoid` | The least inverse residue and the condition that no speed belongs to a forbidden signed multiple of the inverse. |
| `Free` | No speed is a multiple of the modulus. |
| `eligible`, `fold`, `halves` | Coprime speeds, distance of a residue from zero, and unit representatives strictly below half the modulus. |
| `occupied`, `coll` | Folds hit by coprime speeds and the count of hits beyond the first in each fold. |
| `strip`, `bandSet`, `pool` | Moduli above H in band two, the subfamily cut off at (3−η)N, and those also coprime to a and greater than H+2a. |
| `gap`, `holes` | Neither a nor 2a is present. The holes collect such positive a through a given cutoff. |
| `oddVal`, `T`, `Covers`, `low` | Vertices through n with odd exponent of 2, their number, the property of meeting every doubling edge, and the number of speeds through n. |
| `tests`, `deficit` | Eligible a for a missing difference b and the positive part of the test count less both endpoint counts. |
| `u`, `windows` | Half-unit representatives below X and the sum of speeds in four disjoint windows about 0, m and 2m. |
| `pairs` | Increasing speed pairs with coprime first speed and difference m or sum m, 2m or 3m. |
| `J` | Indices whose doubles belong to the middle window [m−n,m). |

## Theorems

| Names | Conclusion |
|---|---|
| `nearest_integer`, `weak_measure` | Rounding suffices for the strict test. The weak test on (0,1] gives the same measure. |
| `exact_zero`, `weak_iff_strict` | Zero miss precludes all strict rational witnesses. Weak and strict tests agree when N does not divide M. |
| `band_law` | A reduced rational is clear exactly when its inverse avoids all forbidden multiples. |
| `strip_count`, `strip_reductions` | Twice the number of unblocked four-element tests gives K. Three separate implications give the pair, triple and Schur reductions. |
| `ladder` | Under the height cutoff only positive multiples through the band index need testing, including an empty list in band zero. |
| `top_fullness`, `missing_difference` | A missing pair forces the eligible positive upper speed when K vanishes. Two missing high speeds and their missing difference give a witness. |
| `doubling_minimum`, `doubling_error` | Odd valuation attains the minimum cover. The recurrence and two-sided logarithmic estimates give sharp leading density 1/3. |
| `cover_with_holes` | Every uncovered edge costs at most one extra vertex to repair. |
| `pair_witnesses`, `pair_forcing` | Each eligible hole yields two witnesses. Without witnesses all small pairs and the longer prime range are hit. |
| `pair_cost`, `doubling_forcing` | The miss pays for each eligible hole and modulus. Summing gives the square-root loss with coefficient 36/(5κ) under the radical. |
| `half_witness`, `half_law` | The Schur test for missing b reduces to two endpoints. Zero strip witnesses force every eligible edge and at least half the test count in the indicated window. |
| `half_budget` | The sum of positive deficits costs at least 4η/(9N²) per unit of deficit in the miss. |
| `doubles_edge`, `doubles_sharp` | Doubles hit exactly one endpoint for odd b below N. Equality in the occupancy estimate holds for b=1 and N=4q+2. |
| `four_windows`, `additive_pairs` | The window sum has lower and upper budgets. The pair count lies between the collision count and twice that count. |
| `three_windows` | When 3m>2H, the fourth window disappears and both bounds remain. |
| `middle_cover`, `middle_free` | The middle count pays for indices in J after subtracting present indices and gaps. If 6m>5H each gap there is a free band-zero modulus. |
| `top_budget`, `conservation` | Subtracting the low and middle guarantees bounds the top. The total differs from H−m by explicit size, totient and witness errors. |
| `parity_threshold`, `two_thirds`, `density_bound` | The exact floor criterion has a parity correction. The top count has a 2/3 leading term with finite errors, giving a density at most 2/3+ε under explicit size and prime-gap conditions. |
| `three_primes`, `rigidity_cost` | No witnesses at the tested denominators forces all speeds below N. Otherwise missing one of those speeds costs at least 1/(2N³) in measure. |
| `one_prime` | With fewer than N speeds and the strict prime cutoff there is a weak rational witness of denominator at most N or equal to that prime. |

## Reproduction

From this directory with the pinned toolchain, Mathlib cache, Python 3,
PyYAML and jsonschema available, run

```sh
lake build
python3 verify.py
lake comparator
```

[verify.py](verify.py) retrieves the official v0.4 schema or accepts a
local copy as its first argument. It validates [formalization.yaml](formalization.yaml),
checks source constraints, and rebuilds Challenge in a temporary directory
with only dependency libraries on its search path. [CheckStatements.lean](CheckStatements.lean)
checks every statement there. [CheckSignatures.lean](CheckSignatures.lean)
compares elaborated types and the bodies of all 29 shared definitions.
[CheckAxioms.lean](CheckAxioms.lean) checks the transitive axiom lists.
The script replays the target list and the extended library theorem list
through LeanExport and Nanoda.

[comparator.json](comparator.json) requests the 35 theorem comparisons
with Nanoda enabled and `definition_names` empty. The separate Lean
signature check covers the definitions. On the verification host,
Bubblewrap reported `setting up uid map: Permission denied`. The local
Comparator run used `lake comparator --inadvisably-no-sandbox`, which
disables process isolation. Prefer the sandboxed command where supported.
