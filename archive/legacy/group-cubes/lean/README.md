# A gap below five eighths for projective three-cubes

This Lean package proves the rigidity, gap and extremal results in
[the finite abelian group preprint](https://github.com/manthedan/lonely-runner/tree/e4b151d79e15347245a821ada9ef32e9377e03df/group-cubes).
All 14 exported theorems are unconditional. The separate small-excess counting
formulas in `counts.md` are outside the scope of this package.

## The problem

Let $`G`$ be a finite abelian group written additively. Put $`N=|G|`$ and
$`a=|A|`$ for a subset $`A`$ of $`G`$. A **projective three-cube** consists of
three generators $`x,y,z`$ for which all seven nonempty subset sums

```math
x,\ y,\ z,\ x+y,\ x+z,\ y+z,\ x+y+z
```

belong to $`A`$. The additions take place in the group, so wraparound is
allowed. Generators may repeat, sums may coincide, and there is no
primitivity or gcd condition. For example, taking all three generators to
be 3 in the group of integers modulo 8 gives a cube in $`\{1,3,6\}`$.
`CubeFree A` excludes every such triple.

The **Sylow 2-subgroup** consists of the elements of 2-power order. It is
cyclic if a single element generates it, including the trivial case in
odd order. `CyclicSylowTwo G` requires every subgroup of 2-power order
and odd index to be cyclic. [CheckStatements.lean](CheckStatements.lean)
proves that this is equivalent to cyclicity of every Mathlib Sylow
2-subgroup in the multiplicative notation for $`G`$.

`multiples G n` is the image $`nG=\{nx:x\in G\}`$ of repeated addition.
In particular, $`2G`$, $`4G`$ and $`8G`$ are the subgroups of doubles, quadruples
and octuples. The candidate `extremal G` is

```math
E=(G\setminus 2G)\cup(4G\setminus 8G).
```

For a surjective additive homomorphism $`f:G\to Q`$, every element of $`Q`$
has a preimage. The kernel consists of the elements mapped to zero.
`nonzero f` denotes $`G\setminus\ker f`$, the full preimage of the nonzero
elements. Write $`C_3`$ for the integers modulo 3 and $`V`$ for the pairs of
integers modulo 2 with coordinatewise addition.

## Results

The public statements are in [Challenge.lean](Challenge.lean). The proofs
are in [Solution.lean](Solution.lean), in the namespace `GroupCubes`.
Each bound or containment assumes that $`A`$ is cube-free. All inequalities
use integers, with no rounding of the density thresholds.

### Five eighths

Assume the Sylow 2-subgroup is cyclic and $`3\nmid N`$. If the density is
at least $`5/8-1/1000`$, every member of $`A`$ belongs to $`E`$. Thus even one
point outside $`E`$ forces the density strictly below $`624/1000`$.

| Theorem | Conclusion |
| --- | --- |
| `five_eighths_containment` | $`1000a\ge624N`$ implies $`8\mid N`$ and $`A\subseteq E`$. |
| `density_gap` | If $`8\nmid N`$, then $`1000a<624N`$. |
| `five_eighths_sharp` | If $`8\mid N`$, then $`E`$ is cube-free and $`8\lvert E\rvert=5N`$. This construction also works when $`3\mid N`$. |
| `five_eighths_bound` | $`8a\le5N`$. |
| `five_eighths_maximum` | If $`8\mid N`$, the greatest attainable cardinality is $`5N/8`$. |
| `five_eighths_unique` | If $`8\mid N`$, being cube-free with $`8a=5N`$ is equivalent to $`A=E`$. |

### The other two maxima

For cyclic Sylow 2-subgroup and $`3\mid N`$ the maximum is $`2/3`$.
For noncyclic Sylow 2-subgroup it is $`3/4`$, regardless of divisibility by
three. Each containment holds within $`1/1000`$ of the indicated maximum.
Every map in the table is surjective.

| Theorem | Hypotheses and conclusion |
| --- | --- |
| `two_thirds_bound` | Cyclic Sylow 2-subgroup implies $`3a\le2N`$. |
| `two_thirds_sharp` | If $`3\mid N`$, some map to $`C_3`$ gives a cube-free kernel complement with $`3a=2N`$. |
| `two_thirds_containment` | With cyclic Sylow 2-subgroup and $`3000a\ge1997N`$, $`A`$ lies in a kernel complement for a map to $`C_3`$. |
| `two_thirds_equality` | With cyclic Sylow 2-subgroup, the cube-free sets with $`3a=2N`$ are exactly these kernel complements. |
| `three_quarters_bound` | In every finite abelian group, $`4a\le3N`$. |
| `three_quarters_sharp` | With noncyclic Sylow 2-subgroup, some map to $`V`$ gives a cube-free kernel complement with $`4a=3N`$. |
| `three_quarters_containment` | If $`1000a\ge749N`$, $`A`$ lies in a kernel complement for a map to $`V`$. |
| `three_quarters_equality` | The cube-free sets with $`4a=3N`$ are exactly these kernel complements. |

## Proof guide

* [Structure](GroupCubes/Structure.lean) derives bounds on the indices
  of the dilation subgroups. [Average](GroupCubes/Average.lean) and
  [Fibers](GroupCubes/Fibers.lean) implement rational averages and uniform
  images. [Links](GroupCubes/Links.lean) proves that the link at a member
  of a cube-free set is sum-free.
* [Differences](GroupCubes/Differences.lean) applies Kneser's theorem
  with the full stabilizer of the difference set. [Support](GroupCubes/Support.lean)
  reduces large links meeting the even subgroup to quotients of orders
  5 and 8. [Residues](GroupCubes/Residues.lean) checks the finite patterns
  by kernel reduction. [LargeLinks](GroupCubes/LargeLinks.lean) bounds
  the missing points across the entire support in each quotient.
* [Approximate](GroupCubes/Approximate.lean) adjoins zero to the set
  of elements whose doubles also belong to $`A`$. Tripled differences
  avoid $`A`$, forcing the density inside $`2G`$ below $`581/1000`$.
  [Parity](GroupCubes/Parity.lean) and [Correlation](GroupCubes/Correlation.lean)
  exclude the narrow range up to three quarters on the odd coset.
  [HighOdd](GroupCubes/HighOdd.lean) excludes octuples and proves $`8\mid N`$.
  [Containment](GroupCubes/Containment.lean) extends a forbidden residue
  to a cube by choosing points outside the missing set.
* [OtherModels](GroupCubes/OtherModels.lean) constructs both companion
  quotients. [Patterns](GroupCubes/Patterns.lean) and [Thirds](GroupCubes/Thirds.lean)
  obtain a period-three pattern on a dense domain.
  [Repair](GroupCubes/Repair.lean) extends the partial homomorphism
  by intersecting four translates. [Quarters](GroupCubes/Quarters.lean)
  finds an index-four subgroup and rules out a cyclic quotient.

The four modules [Periods](GroupCubes/Periods.lean),
[Convergent](GroupCubes/Convergent.lean), [Pieces](GroupCubes/Pieces.lean)
and [Kneser](GroupCubes/Kneser.lean) adapt the
[odd-cubes proof](https://github.com/manthedan/lonely-runner/tree/c9c0eaca5b2b14e857eef15d6d7604a8394fd518/odd-cubes/lean/OddCubes)
of [DeVos's argument](https://arxiv.org/abs/1303.3539).
The verification utilities adapt the
[two-groups package](https://github.com/manthedan/lonely-runner/tree/3dd6930914d905f034d01e70746031659ac1d16f/two-groups/lean).
[formalization.yaml](formalization.yaml) records the mathematical references
and the prior dyadic formal work cited in the manuscript.

## Verification

Use Lean v4.37.0 and Mathlib v4.37.0, pinned in the
[manifest](lake-manifest.json) at
[`b19a33db3379b26e9dd8e640ee93c4f0548fca0a`](https://github.com/leanprover-community/mathlib4/commit/b19a33db3379b26e9dd8e640ee93c4f0548fca0a).
With Python 3.10 or newer, PyYAML and jsonschema available, run from this directory

```sh
lake exe cache get
lake build
python3 verify.py
```

The only expected warnings are the 14 deliberate theorem placeholders in
[Challenge.lean](Challenge.lean). [verify.py](verify.py) validates the
metadata against the [official v0.4 schema](https://raw.githubusercontent.com/mathlib-initiative/formalization.yaml/main/schema/v0.4.schema.json).
A local copy of that schema may be supplied as the first argument.
It also performs the following checks.

1. Compile the challenge in a fresh directory with only dependency libraries
   on the search path. [CheckStatements.lean](CheckStatements.lean) imports
   only the challenge, checks every theorem type, and tests definitions
   independently of the challenge theorems.
2. Load the challenge and solution in separate environments.
   [CheckSignatures.lean](CheckSignatures.lean) compares universe parameters,
   exact elaborated types and all five definition bodies, including binder names.
   It rejects any solution importing the challenge.
3. Run [CheckAxioms.lean](CheckAxioms.lean) and require exactly
   `propext`, `Classical.choice` and `Quot.sound` for each exported theorem.
4. Run LeanExport and Nanoda on all exported theorems, then repeat with
   public supporting theorems and generated equation lemmas as additional roots.

For independent sandboxed comparison, run `lake comparator` in a fresh
checkout on a Linux host supporting Bubblewrap. [comparator.json](comparator.json)
selects all 14 exported **theorems** with `definition_names: []` and
`enable_nanoda: true`. The separate signature check compares definition bodies.

## License

The [MIT license](LICENSE) covers both the checked-in Lean code and the
checked-in documentation in this directory, including this README, as well
as the scripts and configuration. Separately hosted manuscripts carry their
own terms.
