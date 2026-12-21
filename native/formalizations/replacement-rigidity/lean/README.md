# ReplacementRigidity

[The proof report](../README.md) gives the arguments. [Challenge.lean](Challenge.lean)
states the results using only Mathlib. [Solution.lean](Solution.lean) proves them
using the modules collected by [ReplacementRigidity.lean](ReplacementRigidity.lean).
All public names below belong to the namespace `ReplacementRigidity`.

## Conventions and definitions

All speeds and labels are natural numbers. Positivity is explicit where needed.
Natural subtraction truncates at zero. The interval `Ico a b` includes a and
excludes b. Measures are real Lebesgue measures on the open unit interval.
An integer speed makes time periodic with period one.

| Definition | Meaning |
| --- | --- |
| `distance x` | Absolute difference between x and a nearest integer. |
| `template n g` | The speeds g, 2g, …, (n−1)g. |
| `Clear n V t` | At time t each speed in V is at distance at least 1/n from an integer after multiplication by t. |
| `Strict n V` | Some time gives distance strictly greater than 1/n for every speed. |
| `Exact n V` | There is a clear time and no strict time. For a nonempty race the best minimum distance is exactly 1/n. |
| `miss n V` | Measure of the strict times. |
| `Matched n g V` | Every absent template label q has a genuine insertion gkq with k ≥ 2 and 2k(n−q) < n. |
| `grid n D` | The labels from 1 through n−1 left after deleting D. |
| `race n g D W` | The retained labels multiplied by g, together with the actual inserted speeds W. |
| `pairs g D k` | The insertions g·k(q)·q for q in D. |
| `Paired n D k` | Every hole lies in the grid, has multiplier at least two and satisfies 2k(q)(n−q) ≤ n. This includes the boundary at eight. |
| `Gap n q k` | No integer in [n−q,k(n−q)) is coprime to q. |
| `SingleLaw n g q w` | Either w = gkq with k ≥ 2 and the gap condition, or (n,q,w) is (5,2,7g) or (6,2,9g). |
| `step d` | Add (2d)! to d. |
| `tower i` | Apply the step i times to 4. The first index is zero. |
| `towerHoles r` | For each index i below r, delete the label tower r − tower i. |
| `uncovered n D` | Measure of weakly clear times for the retained, undilated grid before inserting any speeds. |
| `units n q` | The representatives F in [n−q,n) coprime to q. |
| `cutoff n q` | Lower phase endpoint 1/2 when 2q < n and zero otherwise. |
| `Maximizes n r D` | D consists of r grid labels and attains the largest uncovered measure among all such sets. |

## Theorems

### Clearance and rigidity

* `distance_to_integer` proves that the weak and strict distance tests are equivalent to testing every integer separately.
* `strict_measure` says a strict time exists exactly when the strict times have positive measure.
* `elementary_replacement` gives a clear time for n ≥ 10⁸ and at most n/(101(1+log₂ n)) insertions, with no upper bound on g or the speeds. If strict clearance fails, every speed is divisible by g, matching holds and every a/(gn) with a coprime to n is clear.
* `matching_bijection` selects distinct partners for the missing labels and proves they exhaust the insertions.
* `paired_equality` proves equality for any paired family meeting all gap conditions.
* `one_hole` proves both directions of the gap test for a single pair, including the boundary.
* `cross_hole` gives the necessary congruence and the real blocking inequality at each phase of a failed gap. The other hole can depend on the phase. If the displayed integer equality holds without modular reduction, that other hole has smaller deficit and the index is strictly below its multiplier.

### One exchange and the tower

* `single_replacement` guarantees clearance and classifies equality and strict clearance for every genuine single exchange, for all n ≥ 4.
* `strict_top_replacement` gives strict clearance for every genuine replacement of g(n−1).
* `six_obstruction` gives equality when n ≥ 8 is 2 modulo 6 and g(n−2) is doubled.
* `factorial_obstruction` gives exactly r holes and r insertions outside the template. It verifies the gap conditions, the witness 1/(gn) and failure of strict clearance.
* `log_star_bounds` proves that all natural-log iterates through r+1 exceed one and the iterate at r+3 is at most one. Thus the first crossing is at r+2 or r+3.

### Deletion measure

* `uncovered_bound` bounds the measure by the smaller of one and twice the number of deletions divided by n.
* `singleton_formula` sums the two signed interval lengths for every single deleted label.
* `top_deletion` specializes the sum to the reciprocal sum over the units modulo n−1.
* `prime_deletion` gives the two reciprocal sums for a prime above n/2 and a logarithmic approximation with error at most 4/n².
* `singleton_bounds` bounds n times the measure by one for 2q < n and by 2 log 2 + 4/n in general.
* `sum_of_singles` lower bounds the measure of simultaneous deletions by the sum of their individual contributions.
* `singleton_maximum` proves that n times the maximum for one hole tends to 2 log 2.
* `sublinear_maximum` gives, for every positive error ε, constants C and N such that for n ≥ N and Cr ≤ n the maximum lies between (2 log 2 − ε)r/n and 2r/n. This includes every sequence with r/n tending to zero.

## Verification

The toolchain is Lean 4.37.0. The Lake manifest pins Mathlib to
`b19a33db3379b26e9dd8e640ee93c4f0548fca0a`. With the pinned toolchain, Git,
Python 3, PyYAML and jsonschema, run the following from this directory.

```sh
lake exe cache get
lake build
python3 verify.py
lake comparator
```

The only expected build warnings are the intentional proof holes in the
challenge. [verify.py](verify.py) validates [formalization.yaml](formalization.yaml)
against the official Palomar v0.4 schema and checks pins, source restrictions,
paths and target coverage. Its optional argument is a local copy of the
schema. It also runs the following checks.

* [CheckStatements.lean](CheckStatements.lean) imports only the challenge. The script compiles both files in a fresh directory with only dependency libraries on the search path.
* [CheckSignatures.lean](CheckSignatures.lean) loads the challenge and solution separately and checks expression equality for every exported type and shared definition body.
* [CheckAxioms.lean](CheckAxioms.lean) lists transitive axioms for each export. The script requires exactly `propext`, `Classical.choice` and `Quot.sound`.
* LeanExport and Nanoda replay the theorem targets and then the extended list of visible project theorems.

[comparator.json](comparator.json) enables Nanoda and lists the theorem
targets. Its `definition_names` array is empty. The separate signature
audit compares definitions. On the verification host, Bubblewrap reported
`bwrap: setting up uid map: Permission denied`. The local run used
`lake comparator --inadvisably-no-sandbox`. This disables process isolation.
Use the standard sandboxed command where available.

## Provenance and license

The Lake layout and audit scripts adapt BandLaws at
`2c5fbd61a1f44ad5317cf00a4e262ab6a14a46f1`. Parts of the matching, lift,
sieve and interval arguments adapt Replacement at
`08a5181413af5e94fc589026ea4f6b4f63249bd3`. This package is self-contained.
The [MIT license](LICENSE) covers both README files, Lean code, scripts and
configuration.
