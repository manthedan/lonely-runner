# Exact loneliness for two complete integer grids

For any four positive integers $`g_1,g_2,m_1,m_2`$, form the set

```math
V=\{g_1,2g_1,\ldots,m_1g_1\}\cup\{g_2,2g_2,\ldots,m_2g_2\}.
```

There is a real time $`t`$ when every $`vt`$ with $`v\in V`$ has distance at
least $`1/(|V|+1)`$ from the integers. The bound includes equality. Speeds
appearing in both grids count once. For example, steps 4 and 6 with
lengths 3 and 2 give four speeds $`4,6,8,12`$ and the bound $`1/5`$.

[Challenge.lean](Challenge.lean) states the results using only Mathlib.
[Solution.lean](Solution.lean) supplies the proofs through
[TwoGrids.lean](TwoGrids.lean). The [mathematical proof](../README.md)
includes the small cases, the sieve constants and the uniform measure argument.

## Public statements

The namespace is `TwoGrids`. The two shared definitions are
`grid g m`, the finite set of products $`gj`$ for $`1\le j\le m`$, and
`distToInt x`, the absolute difference between $`x`$ and its nearest integer
as computed by Mathlib's `round`.

| Theorem | Meaning |
| --- | --- |
| `two_grids_lonely_runner` | The exact bound above holds for all positive steps and lengths, including equal steps and containment. |
| `distToInt_eq_min` | The distance is the smaller of the fractional part of a number and one minus that fractional part. |
| `coprime_grid_intersection` | For coprime steps $`a,b`$ and lengths $`m,n`$, the shared speeds are the first $`s=\min(\lfloor m/b\rfloor,\lfloor n/a\rfloor)`$ multiples of $`ab`$. |
| `coprime_grid_card` | The number of distinct speeds plus $`s`$ equals $`m+n`$. |
| `reduce_steps` | Dividing the steps by their greatest common divisor gives positive coprime steps and preserves the union size. |
| `two_grids_rational` | For $`D=\lvert V\rvert+1`$, one of the finitely many times $`(kD+1)/(vD)`$ works, with $`v\in V`$ and $`0\le k<v`$. |
| `two_grids_measure` | With the slack and size conditions below, the set of successful times has a uniform positive Lebesgue measure even at a radius above $`1/N`$. |

For the measure theorem take $`0<e\le1/2`$, $`B=2^{124}/e^{10}`$ and a natural
scale $`N\ge(384B^2/e)^2`$. If both lengths are at most $`(1-e)N`$, then

```math
\operatorname{vol}\{t\in[0,1] : \forall v\in V,\ \|vt\|\ge (1+e/4)/N\}
\ \ge\ \frac{e^4}{2^{19}B^3}.
```

Here $`\|x\|`$ denotes distance to the nearest integer. The real lower bound
is embedded into the extended nonnegative reals by `ENNReal.ofReal`.
The scale $`N`$ can be chosen independently of the union size. Only this
measure result needs slack and a size threshold.

## Reading the proof

* [Grids](TwoGrids/Grids.lean) handles gcd reduction and overlaps.
  [Ordered](TwoGrids/Ordered.lean) splits the exact proof into the
  [phase constructions](TwoGrids/Phase.lean), the
  [interval endpoint argument](TwoGrids/Interval.lean) and the
  [sieve](TwoGrids/Sieve.lean). [Rational](TwoGrids/Rational.lean)
  extracts the finite witness family from any feasible time.
* [Ranks](TwoGrids/Ranks.lean), [Short](TwoGrids/Short.lean) and
  [Long](TwoGrids/Long.lean) give the prime bounds and both sieve
  estimates. [Exceptions](TwoGrids/Exceptions.lean) verifies the remaining
  denominators with exact natural-number arithmetic.
* [Measure](TwoGrids/Measure.lean) combines two disjoint interval
  constructions from [Packing](TwoGrids/Packing.lean). The large-step
  proof uses [denominator pairs](TwoGrids/Pairs.lean),
  [modular offsets](TwoGrids/Mesh.lean) and
  [primitive numerators](TwoGrids/Primitive.lean).
  [Spacing](TwoGrids/Spacing.lean) proves safety and uniqueness.

## Reproduction and verification

The [toolchain](lean-toolchain) and [manifest](lake-manifest.json) pin Lean
v4.37.0 and Mathlib commit `b19a33db3379b26e9dd8e640ee93c4f0548fca0a`.
Use Python 3.10 or later with PyYAML and jsonschema. The replay steps also
require LeanExport and Nanoda on the Lake environment's search path.
Run from this directory.

```sh
lake exe cache get
lake build
python3 verify.py
```

The seven intentional placeholders in the challenge are the only expected
build warnings. [verify.py](verify.py) checks the pins, source restrictions,
target coverage and [formalization.yaml](formalization.yaml) against the
[official Palomar v0.4 schema](https://raw.githubusercontent.com/mathlib-initiative/formalization.yaml/main/schema/v0.4.schema.json).
For offline validation, pass a local copy of the schema as the script's
sole argument.

* [CheckStatements.lean](CheckStatements.lean) runs in a fresh directory
  containing only the challenge and its tests, with dependency libraries
  on the search path. It checks the expanded union and round formula,
  overlaps, nesting, singleton grids and both signs of a half-integer.
* [CheckSignatures.lean](CheckSignatures.lean) compares exact Lean expressions
  in separate environments for all seven theorem types, universe parameters
  and both definition bodies. It rejects a solution importing the challenge.
* [CheckAxioms.lean](CheckAxioms.lean) reports the transitive dependencies
  of every export. The script requires exactly `propext`, `Classical.choice`
  and `Quot.sound` for each.
* Nanoda replays the seven exported proofs and then an extended set
  including supporting theorems and generated equation lemmas.

Run `lake comparator` separately on a clean checkout with Bubblewrap
support. [comparator.json](comparator.json) selects the seven theorem
targets with `"definition_names": []` and `"enable_nanoda": true`. The
separate signature audit checks the shared definition bodies.

On the verification host, Bubblewrap reported
`setting up uid map: Permission denied`. The local Comparator run used
`lake comparator --inadvisably-no-sandbox` after a fresh project build with
cached dependencies. This disabled process isolation. Both the Lean and
Nanoda kernel checks remained enabled.

## Sources and license

The proof follows sections 1 and 2 of *Lonely times for unions of integer
grids* and the audit in section 1.1 of *Lonely times for several grids,
translates and boxes*. The long sieve uses a recursive error estimate.
The measure argument counts positive offsets directly. The Lake setup
and audit scripts adapt the PoissonGaps package at repository commit
`2784738fccfcf3e1474b98ec0e73f6a0100e003f`.

The [MIT license](LICENSE) covers this package, including its Lean files,
scripts, configuration and documentation.
