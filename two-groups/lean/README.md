# Ordered Schur triples in finite 2-groups

For every group of order $`N=2^n`$, the fewest ordered Schur triples in
an $`a`$-element set depend only on $`N`$ and $`a`$. This includes nonabelian
groups. In the cyclic case, every centered set attains the minimum,
as proposed in [Long and Wagner, Conjecture 1.7](https://arxiv.org/abs/1810.01225).
All 13 theorems in [Solution.lean](Solution.lean) are unconditional.

## Counts and exact formula

For a finite subset $`A`$ of a group, `schur A` counts ordered pairs
$`(x,y)\in A^2`$ such that $`xy\in A`$. The third entry is determined.
Repeated entries are allowed. In a cyclic group `additiveSchur` uses
$`x+y`$ instead of $`xy`$. Both counts are integers.

Put $`b=N-a`$ for $`0\le a\le N`$. Write $`h=H(b)`$ for `ceilingPower b`,
the least power of two at least $`b`$, with $`H(0)=1`$. The maximum
`maximum b` for a set of size $`b`$ is zero at $`b=0`$ and otherwise
$`F(b)=(b^3+(h-b)^3)/h`$. The minimum `minimum N a` is

```math
\begin{cases}
  N^2 & b=0,\\
  (a^3+b^3)/N - (b^3+(h-b)^3)/h & b>0.
\end{cases}
```

Lean uses `cubic x y`, the integer $`x^2-xy+y^2`$. Multiplying by $`x+y`$
gives $`x^3+y^3`$. This cancels both denominators exactly. The theorem
`minimum_formula` checks the identity after clearing the positive
denominators and proves the minimality of $`h`$.

In $`\mathbb Z/2^n\mathbb Z`$, `Centered A` means that whenever $`x\in A`$,
all residues of larger additive order also belong to $`A`$. Equivalently,
fill the layers by increasing $`\gcd(2^n,x)`$, taking odds first, then
residues congruent to 2 modulo 4, then 4 modulo 8, and continuing
until zero comes last. The partially filled layer allows arbitrary
choices. The order `layerOrder n` breaks ties by increasing least
nonnegative residue. The set `centered n a` takes its first $`a`$ entries.

## Proof guide

The proof specializes [§§1 and 3 of the two-groups manuscript](https://github.com/manthedan/lonely-runner/tree/3bbd6438a41d386184638116d8936dec4ee0ba0f/two-groups)
to $`xy=z`$. The Lean proofs start from Mathlib.

* [Counting](TwoGroups/Counting.lean) proves by inclusion–exclusion that
  the counts of a set and its complement add to $`a^2-ab+b^2`$.
* [Fibers](TwoGroups/Fibers.lean) and [Split](TwoGroups/Split.lean)
  replace a central involution by a direct binary factor. On each
  quotient pair, translation by a solution turns the affine singleton
  constraints into homogeneous ones. [Bounds](TwoGroups/Bounds.lean)
  retains the earlier bits when splitting the next quotient.
* [Binary](TwoGroups/Binary.lean) and [Sorting](TwoGroups/Sorting.lean)
  put singleton fibers at their smaller endpoint using the highest
  differing bit. An inversion would strictly decrease the index sum
  without decreasing the count. Thus an initial segment realizes the
  upper bound.
* [Layers](TwoGroups/Layers.lean) descends through index-two subgroups
  to order $`H(b)`$. At that scale the missing elements all lie in the
  nonidentity coset, which contains no Schur triple. Taking complements
  gives attainment in every group. [Cyclic](TwoGroups/Cyclic.lean)
  identifies the layers in cyclic groups.

| Theorem in `TwoGroups` | Conclusion |
| --- | --- |
| `minimum_formula` | Exact cubic identity and least dyadic ceiling |
| `schur_upper` | Universal upper bound $`F(\lvert A\rvert)`$ |
| `schur_lower` | Universal lower bound for every finite 2-group |
| `schur_attained` | A minimizer at each admissible size in each group |
| `centered_layers` | Additive order and the gcd layer rule agree |
| `cyclic_centered` | Every centered set minimizes among sets of its size |
| `long_wagner` | An explicit nested family with the stated sizes and counts |
| `edge_values` | Empty and full sets give $`0`$ and $`N^2`$ |
| `half_plus_one` | The least count at $`N/2+1`$ is $`3N/2`$ for $`N\ge4`$ |
| `enumeration_spec` | Tuples appear once and sums use exactly the nonempty sublists |
| `centered_thirteen` | Exactly two size-13 centered sets in $`C_{16}`$ |
| `c16_counts` | The three cardinalities and six counts below |
| `c16_strict` | The example beats every centered set of that size under both counts |

## A finite companion for Conjecture 1.9

The $`d=4`$ example was previously reported in
[ProbXiv comment 1, 17 August 2026](https://probxiv.com/problems/the-largest-projective-cube-free-subsets-of-mathbb-z-2-n-2)
and attributed there to GPT-5.5, as recorded in
[the three-omissions manuscript](https://github.com/manthedan/lonely-runner/blob/3bbd6438a41d386184638116d8936dec4ee0ba0f/zero-sums/holes.md).
The result here concerns only $`C_{16}`$ and four generators.

For a list of residues, `sums` collects the distinct sums of all nonempty
subsets of its **positions**. Repetitions are allowed and a nonempty
subset summing to zero contributes zero. The list `tuples k` enumerates
all ordered length-$`k`$ tuples in $`C_{16}`$. The list `cubes A k` records
their sum sets when every such sum is in $`A`$, retaining multiplicities.
At $`k=4`$, `orderedCount` counts the qualifying tuples and `distinctCount`
counts the different resulting sets, discarding multiplicities.

| Size-13 set | Omitted residues | Ordered tuples | Distinct sum sets |
| --- | --- | ---: | ---: |
| `exampleSet` | 0, 2, 14 | 500 | 46 |
| `centeredFour` | 0, 8, 4 | 960 | 83 |
| `centeredTwelve` | 0, 8, 12 | 960 | 83 |

[Masks](TwoGroups/Masks.lean) and [Enumeration](TwoGroups/Enumeration.lean)
prove that 16-bit sets, early rejection of invalid tails and deduplication
give exactly the public counts. [Compute](TwoGroups/Compute.lean) checks
the three closed computations by kernel reduction.

## Verification

Use Lean and Mathlib v4.37.0. The [manifest](lake-manifest.json) pins
[Mathlib at b19a33db3379b26e9dd8e640ee93c4f0548fca0a](https://github.com/leanprover-community/mathlib4/commit/b19a33db3379b26e9dd8e640ee93c4f0548fca0a).
From this directory, with Python 3.10+, PyYAML, jsonschema, LeanExport
and Nanoda available, run

```sh
lake exe cache get
lake build
python3 verify.py
```

The only expected build warnings are the 13 deliberate theorem placeholders
in [Challenge.lean](Challenge.lean). [comparator.json](comparator.json)
configures Comparator to compare the 13 exported theorems, with
`definition_names: []` and `enable_nanoda: true`. On a host supporting
Bubblewrap, use `lake comparator` in a fresh checkout for sandboxed judging.

[verify.py](verify.py) runs the following checks separately.

* Validate [formalization.yaml](formalization.yaml) against the
  [official v0.4 schema](https://raw.githubusercontent.com/mathlib-initiative/formalization.yaml/main/schema/v0.4.schema.json).
  A local schema path may be passed as the first argument.
* Compile the challenge in a fresh directory with only dependency libraries
  available. [CheckStatements.lean](CheckStatements.lean) imports only
  the challenge and checks all theorem types and small examples.
* [CheckSignatures.lean](CheckSignatures.lean) loads separate environments
  and compares universe parameters, elaborated theorem signatures and
  17 definition bodies plus two generated matchers, ignoring bound names.
  It also rejects a solution importing the challenge.
* [CheckAxioms.lean](CheckAxioms.lean) prints the transitive axioms.
  Each export must use exactly `propext`, `Classical.choice` and `Quot.sound`.
* Run Nanoda on the theorem exports and again with public supporting
  theorems, including generated equation lemmas, added as roots.

## License

The [MIT license](LICENSE) covers both the Lean code and the checked-in
documentation in this directory, including this README, as well as the
scripts and configuration. Separately hosted manuscripts carry their own terms.
