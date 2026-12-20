# MediantHybrid

This [Lean package](lakefile.toml) proves 27 results about uncovered time
for integer speeds and the associated triple Fourier kernel. See the
[self-contained mathematical proofs](../README.md) for the hypotheses,
constants and arguments. The [problem](Challenge.lean) imports Mathlib
alone. The [solution](Solution.lean) imports the [proof library](MediantHybrid.lean).
All public names below belong to `MediantHybrid`.

## Reading the interface

Times are real. Take one turn to be the interval `(0,1]`. A hit occurs
strictly inside the radius `1/N`, so both boundary points are free.

* `distToInt` measures the distance to a rounded integer.
  `distToInt_eq_infDist` identifies it with metric distance to the set of
  integers. `distToInt_eq_min` gives the smaller of the fractional part
  and its complement.
* `free N V` is the set of times when every speed in V clears the radius.
  `mass` measures a set during one turn. `miss N V` is the mass of the
  free set. These are real Lebesgue measures.

### Farey gaps

* `top N V q r` requires positive coprime denominators below N whose sum
  is at least N. Both denominators and their sum are absent. Every speed
  is positive and strictly less than both 3q and 3r. These inequalities
  imply the requested height bound even without a maximum operation.
* `gap` measures free time strictly between a/q and b/r. The determinant
  equation is bq = ar + 1. `cost` is the positive quantity
  (2N − q − r)/(2Nqr).
* `gap_localization` writes any hitting centre in primitive nonnegative
  coordinates relative to the two endpoints, with a positive common
  multiplier. A zero coordinate gives an endpoint.
* `mediant_gap_formula` subtracts the lengths lost to the two doubled
  endpoints from the full gap. `mediant_gap_lower` proves positivity and
  the lower bound. `mediant_gap_eq_iff` says it is sharp exactly when
  both doubled speeds occur.
* `sum_closure_lower` adds the costs of any finite family of eligible
  ordered pairs. `sum_forced` requires the sum speed when total miss is
  below the pair's cost. `exact_cover_sum` specializes this to zero miss.

### Triple kernel

* `coeff` is the sine coefficient at a harmonic, extended by zero at
  frequency zero. `cubic` is the third Bernoulli polynomial, `B` its
  periodic extension, `numerator` the signed combination of four values,
  and `K₃` that combination divided by 3abc. `kernel_hasSum` proves the
  sum of the products of the three coefficients over all integer harmonics
  converges to this value.
* `first_lobe_formula` evaluates the kernel for positive a ≤ b ≤ c with
  a + b + c ≤ N. `first_lobe_bounds` bounds its uncentred weight and
  gives a relative lower bound after centring. `first_lobe_triangle`
  proves the quantitative positive bound for c < a + b.
  `first_lobe_sign` identifies the sign with that of N − 2c.
* `orientation` assigns zero at integral and half-integral phases,
  +1 on the lower open half and −1 on the upper open half.
  `folded_residue_sign` multiplies the three orientations to obtain
  the sign for arbitrary positive inputs, without any sorting restriction.

### Hybrid sets

* `hit` is the zero-or-one function for a single speed. `fibre` averages
  it over g equally spaced shifts. `window` lists the integers strictly
  between y − L/N and y + L/N. `window_mem` verifies both strict endpoints.
  `fibre_average` computes the average by this count and bounds its
  deviation from 2/N by gcd(g,r)/g.
* `fibre_integral` shows that averaging the hit function preserves its
  integral against any integrable weight of period 1/g.
* `hybrid_invariant_lower` bounds the loss to additional speeds R on
  any measurable subset of the free set of G invariant under a step
  of 1/g. It gives both the integral bound and the explicit sum.
  `hybrid_lower` uses the entire free set when g divides every speed in G.
* `hybrid_arc_lower` uses disjoint half-open intervals of positive total
  length p in the free set for W. G may be any subset of gW. Each extra
  speed pays the better of the fibre and interval estimates.
* `totient_lower` bounds the sum of φ(q)/q for q from 1 to Q.
  `grid_arc` constructs a closed free interval after a reduced fraction.
  `grid_arcs_disjoint` separates intervals at distinct reduced centres
  with denominators at most m.
* `grid g m` consists of g, 2g, …, mg. `base` is the explicit guaranteed
  free mass of this grid, and `eta` is the smaller of the two excess
  charges per additional speed. `hybrid_grid_lower` bounds the miss of a
  partial grid with any finite set of positive extra speeds.
  `hybrid_grid_positive` gives positive miss when the sum of charges
  1 + η is strictly below N/2. `grid_majority_lower` proves positivity
  and a quantitative bound when the extras satisfy the count and
  non-resonance inequalities, including equality at either threshold.

## Reproduction

The [toolchain](lean-toolchain) pins Lean v4.37.0. The
[manifest](lake-manifest.json) pins Mathlib at
`b19a33db3379b26e9dd8e640ee93c4f0548fca0a`. Use Python 3.10 or later
with PyYAML and jsonschema, plus LeanExport and Nanoda from the toolchain.
In this directory, starting with a fresh checkout, run

```sh
lake exe cache get
lake build
python3 verify.py
```

The only build warnings are the 27 intentional problem placeholders.
The [verification script](verify.py) checks the pins, source limits,
target lists and [metadata](formalization.yaml) against the
[official Palomar v0.4 schema](https://raw.githubusercontent.com/mathlib-initiative/formalization.yaml/main/schema/v0.4.schema.json).
For offline use, supply a local schema file as its single argument.

* [CheckStatements](CheckStatements.lean) runs in a temporary directory
  with just the problem, dependencies and tests. It checks all targets
  and exercises boundary cases.
* [CheckSignatures](CheckSignatures.lean) loads two separate environments.
  It compares all 27 theorem types and 19 shared definition bodies as
  exact Lean expressions, including universe parameters, and rejects
  a solution importing the problem.
* [CheckAxioms](CheckAxioms.lean) checks transitive dependencies for each
  export. The required list is exactly `propext`, `Classical.choice`,
  `Quot.sound`. The script replays the exports in Nanoda, then replays
  an extended list including supporting theorems and equation lemmas.

Run `lake comparator` separately in a fresh checkout on a system with
working Bubblewrap. The [configuration](comparator.json) selects all
27 theorems, sets `"definition_names": []` and enables Nanoda.
The separate signature check covers the shared definitions.

On the verification host Bubblewrap returned
`setting up uid map: Permission denied`. The local run used
`lake comparator --inadvisably-no-sandbox` after a clean project build
with cached dependencies. Process isolation was disabled. The default
Lean kernel and Nanoda remained enabled.

## Attribution and license

The project layout and audit scripts adapt MissingReplacements at
`6731bc26d5aef36ef94b5ca64dbba9a247f25fff`. The [MIT license](LICENSE)
covers the Lean files, scripts, configuration and both README files.
