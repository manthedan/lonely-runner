# Symmetric coprime-sum-free sets and odd alternating covers

This first wave formalizes parts of [the cyclic paper](https://github.com/manthedan/lonely-runner/blob/9226ca4d36f98fcb9b8cd975664f58b18c07a818/coprime-odd/README.md)
and [the alternating-group application](https://github.com/manthedan/lonely-runner/blob/9226ca4d36f98fcb9b8cd975664f58b18c07a818/coprime-odd/alternating.md).
The general maximum, stability and exact covering formula remain open in Lean.
The lower limit has an unconditional upper bound of 4/15. The reverse bound
here assumes the eventual formula.

## Scope of the twelve targets

All names are in `CoprimeOdd`. The first nine entries below are unconditional.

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

`CoprimeOdd/PaperIndex.lean` defines three propositions with no supplied
proofs. The reductions there spell out how to finish the remaining cases.

* `UpperInputs` covers the outstanding three-class bounds and nonordinary
  competitors at orders prime to six. The latter split into the four small
  comparison primes, orders away from seven and the remaining orders at seven.
* `StabilityInputs` needs free-set stability in those last three families.
  The spectrum, growing-character, rank and rigidity arguments are outstanding.
* `CoverInputs` needs the eventual lower bounds and the upper constructions
  outside `Constructed`. The proved upper rows include odd multiples of 15,
  degrees 3m with m composite and coprime to 15, and composite degrees prime
  to 6 with a comparison prime. The group reduction still needs the counting
  and local exclusion arguments. The converse construction in Lemma 3.1
  is outside the proved block-orbit restriction.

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
the twelve theorems. Local checks do not imply registry acceptance.

The last command uses Python 3, PyYAML and jsonschema. It validates the
metadata against the v0.4 schema and runs Lean's bundled exporter and
Nanoda. To use an existing schema file offline, pass its path as the
first argument. Generated files stay in the ignored Lake directory.
