# Uniform lonely runner clearance for sparse reduced pairs

For every fixed $`c<3/4`$, all sufficiently large sets of pairwise-coprime
positive speeds have a uniformly positive measure of times at which every
runner is strictly farther than $`c/n`$ from the start. Here $`n`$ counts the
speeds, and time runs through one unit period. At $`c=749/1000`$ the
measure is at least $`1/4{,}000{,}000{,}000`$. The theorem leaves the
endpoint $`c=3/4`$ open.

The [proof](../README.md) gives the finite condition on ordered pairs and
derives the constants. [Challenge.lean](Challenge.lean) states the public
interface in namespace `CoprimeClearance`. [Solution.lean](Solution.lean)
proves it using [the proof library](CoprimeClearance.lean).

## Shared definitions

| Name | Meaning |
| --- | --- |
| `distToInt x` | Metric distance from the real number $`x`$ to the integers. |
| `uncovered V c` | Times $`t`$ in $`[0,1]`$ such that every $`v`$ in $`V`$ satisfies $`\lVert vt\rVert>c/n`$. |
| `smallRatioDensity V c T` | With $`D=2c/n`$, multiply $`D^2`$ by the number of ordered distinct pairs with $`D\max(u,v)\le T\gcd(u,v)`$. |
| `slice p a b d` | Distances back from a primary right endpoint for which a partner covers the outside point and starts at or after the inside point. The lengths are $`a,b`$, the center displacement is $`d\ne0`$, and the outside point moves forward at slope $`p`$. |
| `gridSum p a b y` | Sum of slice lengths over the potentially active positive grid displacements $`m/y`$. |
| `gridKernel w s y` | Sum for both orientations of lengths $`1,s`$, normalized by $`2sy`$, with slope $`w/2`$. |
| `kernel w s` | Continuum average obtained by integrating the allowable displacement widths in both orientations. |

## Theorem targets

| Name | Guarantee |
| --- | --- |
| `low_ratio_clearance` | For each $`c<3/4`$ there are positive $`T,\varepsilon,\delta`$ such that density at most $`\varepsilon`$ gives uncovered measure at least $`\delta`$ and a strict witness for $`n\ge2`$. |
| `low_ratio_nonempty` | The same guarantee for nonempty sets, allowing a singleton exactly when $`c<1/2`$. |
| `singleton_obstruction` | A single speed has zero off-diagonal density at every cutoff and no strict witness for $`c\ge1/2`$. |
| `pairwise_coprime_clearance` | For each $`c<3/4`$ there is a size threshold and a uniform positive measure bound, with a witness, for pairwise-coprime positive speeds. |
| `prime_speeds_clearance` | The preceding conclusion holds when every speed is prime. |
| `concrete_070_clearance` | For all sufficiently large pairwise-coprime sets the measure is at least $`1/20{,}000{,}000`$ and a witness exists for $`0.70/n`$. |
| `concrete_070_density` | The same measure bound holds for $`n\ge2`$ with $`T=25000`$ and density at most $`10^{-5}`$. |
| `concrete_074_clearance` | For all sufficiently large pairwise-coprime sets the measure is at least $`1/4{,}000{,}000`$ and a witness exists for $`0.74/n`$. |
| `concrete_074_density` | The same measure bound holds for $`n\ge2`$ with $`T=100000`$ and density at most $`10^{-5}`$. |
| `concrete_0749_clearance` | For all sufficiently large pairwise-coprime sets the measure is at least $`1/4{,}000{,}000{,}000`$ and a witness exists for $`0.749/n`$. |
| `concrete_0749_density` | The same measure bound holds for $`n\ge2`$ with $`T=10000000`$ and density at most $`10^{-7}`$. |
| `distToInt_eq_round` | Distance to the integer lattice is the absolute difference from the rounded integer. |
| `kernel_uniform_error` | For positive $`w,s,y`$ the absolute grid error is at most $`(1+2/w)/(2y)`$. |
| `kernel_global_bound` | The grid kernel is at most $`3+2/w`$ for $`0<w\le2`$, $`0<s\le1`$ and every $`y>0`$. |
| `master_fubini_limit` | For fixed positive width and ratio the discrete kernel tends to the continuum kernel as $`y`$ increases without bound. |
| `kernel_maximum` | For each positive width the maximum on $`0<s\le1`$ is $`(1+w)/(2+w)`$. |
| `kernel_maximum_limit` | The displayed maximum tends to $`1/2`$ as the width tends to zero from above. |

## Proof modules

* [Basic](CoprimeClearance/Basic.lean) contains the shared definitions.
  [Area](CoprimeClearance/Area.lean) evaluates the integrals.
  [Counting](CoprimeClearance/Counting.lean) controls displacement multiplicities.
* [Slices](CoprimeClearance/Slices.lean), [Layers](CoprimeClearance/Layers.lean)
  and [LayerArea](CoprimeClearance/LayerArea.lean) translate the slices and
  integrate their widths. [Discrepancy](CoprimeClearance/Discrepancy.lean)
  applies the integer count. [Kernel](CoprimeClearance/Kernel.lean) and
  [Tail](CoprimeClearance/Tail.lean) give the kernel and speed-pair bounds.
* [Moment](CoprimeClearance/Moment.lean) and [Wings](CoprimeClearance/Wings.lean)
  control missed mass. [Selection](CoprimeClearance/Selection.lean),
  [Transport](CoprimeClearance/Transport.lean) and [Cover](CoprimeClearance/Cover.lean)
  assign covered times and fold intervals across the period boundary.
* [Truncation](CoprimeClearance/Truncation.lean) cuts every primary interval
  at the same distance from its right endpoint. For $`1/2\le c<3/4`$ this
  retains one unit of total length, counted with multiplicity. Translating
  the displacement preserves the counting error. The two directed areas
  at slope one together fill a rectangle.
* [Aggregate](CoprimeClearance/Aggregate.lean) sums the costs.
  [Parameters](CoprimeClearance/Parameters.lean) chooses constants and handles
  positive constants below one half by the union bound.
  [Sparsity](CoprimeClearance/Sparsity.lean) uses Mathlib's Chebyshev bound.
  [Consequences](CoprimeClearance/Consequences.lean) gives the special cases.
  [Boundary](CoprimeClearance/Boundary.lean) handles singletons.

## Reproduction

[Lean v4.37.0](lean-toolchain) and [Mathlib](lake-manifest.json) at
`b19a33db3379b26e9dd8e640ee93c4f0548fca0a` are pinned. Use Python 3.10 or
later with PyYAML and jsonschema. The toolchain supplies LeanExport and
Nanoda. Run these commands in this directory.

```sh
lake exe cache get
lake build
python3 verify.py
```

Only the 17 intentional placeholders in the challenge produce Lean build
warnings. [verify.py](verify.py) checks source restrictions, links, pins,
targets and [metadata](formalization.yaml) against the
[official Palomar v0.4 schema](https://raw.githubusercontent.com/mathlib-initiative/formalization.yaml/main/schema/v0.4.schema.json).
An optional argument supplies a local copy of that schema.

* [CheckStatements](CheckStatements.lean) runs in a temporary directory
  containing only the challenge and tests, with dependency libraries on
  the search path. It checks each type and expands the measure and pair count.
* [CheckSignatures](CheckSignatures.lean) imports the two modules in separate
  Lean environments, checks the exact expressions for the 17 theorem types
  and seven shared definition bodies, and rejects a solution importing the
  challenge.
* [CheckAxioms](CheckAxioms.lean) checks transitive dependencies through
  the verification script. Every export must use exactly `propext`,
  `Classical.choice` and `Quot.sound`. Nanoda replays the 17 targets and
  then an extended list of library and solution theorems.

Run `lake comparator` separately in a fresh checkout with Bubblewrap.
[comparator.json](comparator.json) selects the 17 theorem targets with
`"definition_names": []` and `"enable_nanoda": true`. The signature audit
performs the shared definition checks independently.

On the verification host, Bubblewrap reported
`setting up uid map: Permission denied`. The local verification used
`lake comparator --inadvisably-no-sandbox` after a clean project build with
cached dependencies. This disables process isolation. The default Lean
kernel and Nanoda remain enabled.

## Attribution and license

The Lake setup and verification scripts adapt MissingReplacements at
`6731bc26d5aef36ef94b5ca64dbba9a247f25fff`. The [MIT license](LICENSE)
covers both README files, the Lean sources, scripts and configuration.
