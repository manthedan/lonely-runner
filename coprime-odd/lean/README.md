# Symmetric coprime-sum-free sets and odd alternating covers

This second wave formalizes parts of [the cyclic paper](https://github.com/manthedan/lonely-runner/blob/9226ca4d36f98fcb9b8cd975664f58b18c07a818/coprime-odd/README.md)
and [the alternating-group application](https://github.com/manthedan/lonely-runner/blob/9226ca4d36f98fcb9b8cd975664f58b18c07a818/coprime-odd/alternating.md).
The upper bound in every row of the alternating table holds for odd
degrees at least five. The general cyclic maximum, unrestricted stability
and matching lower bound for covers remain open in Lean.
The lower limit has an unconditional upper bound of 4/15. The reverse bound
here assumes the eventual formula.

## Scope of the nineteen targets

All names are in `CoprimeOdd`. The first sixteen entries below are unconditional.

| Declaration | What is proved |
| --- | --- |
| `coprime_sum_free_lower` | The tabulated size is attained for every positive order. |
| `coprime_sum_free_max_special` | It is optimal at 1, all primes, all even orders, multiples of 3 with at most one other distinct prime divisor, and powers of primes congruent to 2 modulo 3. |
| `ordinary_sum_free_max` | At every order prime to 6 the same formula is exact under ordinary sum exclusion. |
| `symmetric_removal` | Uniform deletion of few elements from a symmetric set with few primitive triples, retaining symmetry. |
| `imprimitive_partition` | Grouping of cycle lengths into block orbits, the necessary direction of Eberhard–Mellon Lemma 3.1. |
| `imprimitive_three_parts` | For three coprime parts, a distinguished part and two divisibility constraints. |
| `odd_alternating_upper` | For two distinct primes dividing odd n, a cover using two common-divisor subgroups and subset stabilizers. |
| `odd_alternating_ordinary_upper` | For odd composite n and a symmetric ordinary sum-free set A, twice the covering number is at most n + 1 minus the size of A. |
| `odd_alternating_liminf_upper` | Arbitrarily large odd degrees have ratio at most 4/15 + ε for each ε > 0. |
| `coprime_sum_free_max_thirds` | Exact maximum at multiples of three in `ThirdsCases`, including all orders with at most two other prime divisors. |
| `coprime_sum_free_max_comparison` | Exact maximum at orders coprime to six in `ComparisonCases`, including every such multiple of five with at most two distinct prime factors. |
| `coprime_sum_free_triangle` | If a free set contains a triple avoiding divisibility by p, then three times its size is at most n plus twice the sum of n/q over prime divisors q other than p. |
| `coprime_sum_free_five_rigidity` | In `ThinFive`, symmetric free sets of density at least 0.3999 lie in a pullback of {2,3} modulo five. |
| `coprime_sum_free_five_stability` | Sparse primitive triples and near-optimal size imply stability in `ThinFive`. |
| `odd_alternating_blocks` | For each proper divisor p greater than one, one proper subgroup suffices for cycle lengths all divisible by p, all divisible by n/p, or including n−p. Even degrees are allowed. |
| `odd_alternating_table_upper` | The six upper bounds in Theorem D for every odd degree at least five, with no classification assumption. |
| `stability_of_free` | Stability for sets with no primitive triples implies stability for sparse primitive triples. |
| `transitive_three_parts` | The three-part restriction for transitive subgroups assumes `PrimitiveTypes`, [Lemma 3.2, cases 1–5](https://arxiv.org/pdf/2410.06999#page=7). |
| `odd_alternating_liminf_of_formula` | The eventual odd-degree formula implies the two-sided lower limit. |

Residues include zero. Ordered pairs count repeated inputs. The primitive
test is gcd(x,y,n) = 1. At order 1 only the empty set works. At order 3 the
singleton containing zero attains the bound. The stability predicate uses
the integer target, within one of the real density target times n, and a
cutoff K for the quotient order. If the least comparison prime is at most K
the quotient has that order. Otherwise the quotient has order greater than K.
The covering number uses the natural infimum, which defaults to zero if no
cover exists.

## Proofs and outstanding inputs

The even proof chooses an occupied odd residue minimizing the sum of the
reciprocals of the odd prime factors it shares with the order. Conditioning
on the largest summand bounds the number of nonprimitive partners. Translating
the occupied odd residues by that label gives the exact bound. For multiples
of three, a represented difference in the zero class restricts every
representation. In the disjoint case Kneser's theorem controls the period.
For prime powers the exceptional sums and the period occupy disjoint portions
of the multiples of the prime when the set contains a unit.

### Second-wave proofs

For n = 3m, let R be the distinct prime divisors other than three.
`ThirdsCases` permits any of four conditions.

* R has at most two members.
* Three divides n exactly once and R has at most three members.
* Some p in R satisfies (p+2) times the sum of 1/r over the other members
  of R at most one.
* The sum of m, m/minFac(m) and three times the sum of m/(pr) over
  unordered pairs in R is at most `bound n`.

The last two tests come from separating one prime from the rest and
from removing the labels hit by at least two primes, respectively.

`ComparisonCases` allows prime support {5,7}, or a prime divisor p
congruent to two modulo three such that the sum of 1/q over the other
prime divisors is at most 1/(2p). In the latter case an occupied triple
avoiding zero modulo p gives a bound by translation. Otherwise Kneser
bounds the sizes of occupied rows, and translation by a heaviest row
gives the required average.

`ThinFive` requires five to divide n and the sum of 1/q over the other
prime divisors to be at most 1/11. At density 0.3999 the zero row is
small enough that many members are units. The sum of the set with its
units misses the set. Kneser and the divisibility of the enlarged set's
size force the sumset period to have index five. Symmetry then gives
the two opposite classes. Symmetric removal proves the sparse version.

For covers, the new constructions use affine permutations at prime
degrees, four omitted classes at multiples of nine, and a common block
system stabilizer for the remaining composite rows. They combine with
the earlier constructions in `CoprimeOdd/CoverTable.lean`.

### Remaining inputs

`CoprimeOdd/PaperIndex.lean` states the remaining obligations explicitly.

* `UpperInputs` still requires the three-class bound outside the proved
  cases, and the small-prime, away-from-seven and seven cases outside
  `ComparisonCases` for nonordinary sets at orders coprime to six.
* `StabilityInputs` needs free-set stability outside `ThinFive` for the
  small primes and throughout the other two families. The spectrum,
  growing-character, rank and rigidity arguments remain outstanding.
* Only `CoverInputs.lower` remains for the alternating formula. Counting
  omitted sizes and excluding local exceptions are still required in
  addition to stability and the stated primitive classification input.

The finite Kneser, graph removal, block-orbit and subgroup arguments adapt
[the odd-cubes development](https://github.com/manthedan/lonely-runner/tree/c9c0eaca5b2b14e857eef15d6d7604a8394fd518/odd-cubes/lean).
All required Lean sources are included here. The package has no local path
dependencies.

## Verification

Run from this directory with Lean and Mathlib v4.37.0. The manifest pins
Mathlib to `b19a33db3379b26e9dd8e640ee93c4f0548fca0a`.

```sh
lake exe cache get
lake build
lake env lean CheckAxioms.lean
lake env lean --run CheckSignatures.lean
python3 verify.py
```

`Challenge.lean` imports only Mathlib and contains the deliberate statement
placeholders. `Solution.lean` imports the proof library independently.
The signature check loads both environments separately and compares the
elaborated types and definition bodies. The Comparator list contains only
the nineteen theorems. Local checks do not imply registry acceptance.

The last command uses Python 3, PyYAML and jsonschema. It validates the
metadata against the v0.4 schema and runs Lean's bundled exporter and
Nanoda. To use an existing schema file offline, pass its path as the
first argument. Generated files stay in the ignored Lake directory.
