# Symmetric coprime-sum-free sets and odd alternating covers

This third wave formalizes parts of [the cyclic paper](https://github.com/manthedan/lonely-runner/blob/9226ca4d36f98fcb9b8cd975664f58b18c07a818/coprime-odd/README.md)
and [the alternating-group application](https://github.com/manthedan/lonely-runner/blob/9226ca4d36f98fcb9b8cd975664f58b18c07a818/coprime-odd/alternating.md).
The upper bound in every row of the alternating table holds for odd
degrees at least five. The general cyclic maximum, unrestricted stability
and matching lower bound for covers remain open in Lean.
The lower limit has an unconditional upper bound of 4/15. The reverse bound
here assumes the eventual formula.

## Scope of the twenty-four targets

All names are in `CoprimeOdd`. The first twenty-one entries below are unconditional.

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
| `coprime_sum_free_max_two_primes` | Exact maximum for every positive order with at most two distinct prime divisors, with arbitrary exponents. |
| `coprime_sum_free_max_thirds_extra` | Exact maximum at multiples of three in `ThirdsExtra`, including all orders with up to four further prime divisors. |
| `coprime_sum_free_max_comparison_extra` | Exact maximum at orders coprime to six satisfying either test in `ComparisonExtra`. |
| `coprime_sum_free_two_tests` | At orders coprime to six, the upper bound holds for symmetric free sets if two fixed prime divisors account for all ordinary triples. |
| `coprime_sum_free_thin_support` | At orders coprime to six, the upper bound holds for any free set if each member is divisible by at most one prime dividing the order. Symmetry is unnecessary. |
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

### Third-wave proofs

For n divisible by three, write m = n/3 and R for the other prime
divisors. Let D count the residues modulo n divisible by at least two
members of R, counting each residue once. Write B for the sum of m/p
over R. [ThirdsCombined](CoprimeOdd/ThirdsCombined.lean) and
[PaperIndex](CoprimeOdd/PaperIndex.lean) prove the maximum when any
of the following `ThirdsExtra` conditions holds.

* R has at most four members.
* Fifteen divides n, D ≤ 0.08n and B ≤ 0.6m.
* The sum of m, D and an allowance is at most `bound n`. For nine
  dividing n the allowance is the larger of ⌊n/15⌋ and ⌊B/3⌋.
  Otherwise it is ⌊m/minFac(m)⌋.
* At multiples of nine one can also check the preceding test with
  three times the sum of m/(pq) over unordered pairs in R in place
  of D. This stronger hypothesis avoids enumerating the residues.

Deleting the labels counted by D leaves either an occupied difference
with just one possible prime obstruction or a disjoint difference set.
In the second case Kneser's theorem bounds the loss from a period.
At multiples of fifteen, indices three and five need separate treatment.
An occupied label outside the original cosets produces extra differences
in one or two other cosets. Counting these gives the second condition.
Inclusion-exclusion at four primes gives uniform bounds even at
5, 7, 11 and 13, where the simpler pair estimate loses too much.

[TwoTests](CoprimeOdd/TwoTests.lean) permits arbitrary further prime
divisors. There must be two fixed primes p and q dividing n such that
every triple has both summands divisible by p or both divisible by q.
The choice between p and q can vary by triple. If both primes are one
modulo three, take the larger as p. A triple in the zero row modulo p
whose three labels avoid q gives three disjoint translates of each
nonzero row. The uncovered points control the cost of deleting elements
in the zero column modulo q. If just one label is divisible by q, pair
adjacent columns on the odd cycle, using Kneser's theorem to control
the three columns outside the paired path. In both cases the at least
twelve nonzero rows suffice to offset the excess in the zero row.

[ComparisonExtra](CoprimeOdd/WaveSmallTail.lean) permits a prime l
dividing n congruent to two modulo three. The sum of reciprocals
of the remaining distinct prime divisors must be at most 1/(l+3),
or those primes must split into two families each with reciprocal
sum at most 1/(2l+1). For example, the split test applies to orders
supported on 5, 11 and 13 with all three present. The proof chooses
a minimal set of primes accounting for all triples, then uses a
witness for the necessity of one of its members.

### Remaining inputs

`CoprimeOdd/PaperIndex.lean` states the remaining obligations explicitly.

* `UpperInputs.thirds` still needs the odd multiples of three outside
  `ThirdsCases` and `ThirdsExtra` where the original budget fails.
  These have at least five further prime divisors.
* `UpperInputs.small`, `away` and `seven` still need orders coprime to
  six outside both comparison families. These orders have at least
  three prime divisors. The remaining competitors contain a label
  divisible by two of those primes, and no two fixed primes account
  for all ordinary triples. The small family has a factor in
  {5, 11, 17, 23}. For the other two families, seven is absent or
  present respectively.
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
the twenty-four theorems. Local checks do not imply registry acceptance.

The last command uses Python 3, PyYAML and jsonschema. It validates the
metadata against the v0.4 schema and runs Lean's bundled exporter and
Nanoda. To use an existing schema file offline, pass its path as the
first argument. Generated files stay in the ignored Lake directory.
