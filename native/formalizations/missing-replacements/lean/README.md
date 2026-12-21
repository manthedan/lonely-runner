# Strict lonely runner bounds with a missing speed

The [challenge](Challenge.lean) and [solution](Solution.lean) use the namespace
`MissingReplacements`. The [proof](../README.md) explains the finite count.
For a finite set $`V`$ of positive integers, write $`m`$ for the number of speeds
above $`N`$. Each row guarantees a time $`0<t<1`$ when every $`vt`$ is strictly
farther than $`1/(N+1)`$ from the integers.

| Missing speed | Budget |
| --- | --- |
| $`1`$ | $`4m\le N`$ |
| $`1\le d\le 2N/5`$ | $`20dm\le N\varphi(d)`$ |

There is no upper bound on the speeds and no additional size threshold.
The scale $`N`$ is a parameter. Taking $`N`$ equal to the number of speeds
gives the usual lonely runner threshold.

## Definitions and results

* `distToInt x` takes the absolute difference between $`x`$ and Mathlib's
  rounded integer.
* `extras N V` selects the members of $`V`$ larger than $`N`$.
* `Clear N V t` says that every speed in $`V`$ meets the strict bound at $`t`$.
* `meshTime N d D p i` is the rational number $`(p+i/(D(N+1)))/d`$.

In the following table, $`S`$ is the sum of the speeds above $`N`$ and $`n=N+1`$.
Measure means Lebesgue measure on the open unit interval.

| Theorem | Meaning |
| --- | --- |
| `missing_one_strict` | Under the first budget with 1 absent, a strictly clear time exists. |
| `missing_d_strict` | Under the second budget with the specified $`d`$ absent, a strictly clear time exists. |
| `missing_one_rational` | For every integer $`k>S+n`$, some $`k<i<2k`$ works with $`d=1`$, $`p=0`$, $`D=2k`$. |
| `missing_d_rational` | For every integer $`k>S+n\varphi(d)`$, some $`0\le p<d`$ coprime to $`d`$ and $`5k<i<6k`$ work with $`D=10k`$. |
| `missing_one_measure` | Under the first set of hypotheses, the strictly clear times have positive measure. |
| `missing_d_measure` | The second set of hypotheses also gives positive measure. |
| `clear_exact` | Strict clearance implies the weak inequality at the same time. |
| `clear_dilate` | For a positive integer $`g`$, clearance for $`V`$ at $`t`$ is equivalent to clearance for $`gV`$ at $`t/g`$. |
| `clear_measure` | Any strictly clear time inside the unit interval implies positive uncovered measure. |
| `mesh_measure` | A clear mesh time with $`p<d`$ and $`0<i<D`$ gives measure at least $`2/(dDnH)`$ for every positive integer $`H`$ bounding all speeds. |
| `distToInt_eq_infDist` | The rounded distance equals the metric distance to the set of integer points on the real line. |
| `distToInt_eq_min` | The same distance is the smaller of the fractional part and its complement to one. |

## Proof modules

[Basic](MissingReplacements/Basic.lean) gives the four definitions.
[Hits](MissingReplacements/Hits.lean) converts failure of strict clearance
to integer inequalities. [Counting](MissingReplacements/Counting.lean)
bounds the loss for one speed. [Search](MissingReplacements/Search.lean)
sums those losses. [Rational](MissingReplacements/Rational.lean) specializes
the mesh, [Distance](MissingReplacements/Distance.lean) treats continuity
and scaling, and [Margin](MissingReplacements/Margin.lean) proves the
explicit measure estimate. [MissingReplacements.lean](MissingReplacements.lean)
imports the proof library.

## Verification

The [toolchain](lean-toolchain) pins Lean v4.37.0 and the
[manifest](lake-manifest.json) pins Mathlib
`b19a33db3379b26e9dd8e640ee93c4f0548fca0a`. Use Python 3.10 or later
with PyYAML and jsonschema, and the toolchain's LeanExport and Nanoda.
From a fresh checkout in this directory run

```sh
lake exe cache get
lake build
python3 verify.py
```

The 12 intentional placeholders in the Mathlib-only challenge account
for all build warnings. The [verification script](verify.py) checks the
source restrictions, pins, target lists and [metadata](formalization.yaml)
against the [official Palomar v0.4 schema](https://raw.githubusercontent.com/mathlib-initiative/formalization.yaml/main/schema/v0.4.schema.json).
For offline use, pass a downloaded copy of the schema as the sole argument.

* [CheckStatements](CheckStatements.lean) runs in a temporary directory
  with just the challenge, its dependencies and the tests. It checks all
  targets, expands the strict inequalities and exercises the empty case,
  arbitrary height, a composite missing speed and equality at the cutoff.
* [CheckSignatures](CheckSignatures.lean) loads separate environments,
  compares all 12 theorem types and all four shared definition bodies as
  exact Lean expressions, checks universe parameters and rejects any
  solution importing the challenge.
* [CheckAxioms](CheckAxioms.lean) reports transitive dependencies. Each
  export must use exactly `propext`, `Classical.choice` and `Quot.sound`.
  Nanoda replays the exports and then an extended list including supporting
  results and generated equation lemmas.

Run `lake comparator` separately from a fresh checkout with Bubblewrap
support. The [configuration](comparator.json) selects the 12 theorem
targets with `"definition_names": []` and `"enable_nanoda": true`.
The separate signature audit checks the shared definition bodies.

On the verification host Bubblewrap reported `setting up uid map: Permission denied`.
The local run used `lake comparator --inadvisably-no-sandbox` after a clean
project build with cached dependencies. This disabled process isolation.
Lean's default kernel and Nanoda remained enabled.

## Attribution and license

The Lake setup and verification scripts adapt TwoGrids at commit
`2bf20272fe5d19198bb051953de3c951e5ee4e72`. The [MIT license](LICENSE)
covers the Lean files, scripts, configuration and both README files.
