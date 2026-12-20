# BandLaws

The [proof report](../README.md) gives the mathematical argument. This directory
contains the Lean 4.37.0 package, pinned to Mathlib
`b19a33db3379b26e9dd8e640ee93c4f0548fca0a`. All declarations below live in
`BandLaws`. The result concerns finite speed sets. The size of the set need
not equal the threshold parameter.

## Reading the definitions

| Name | Meaning |
| --- | --- |
| `Bounded V H` | Every speed is positive and at most H. |
| `Clear N V t` | Every scaled time vt is farther than 1/N from every integer. |
| `miss N V` | Lebesgue measure of clear times in the open unit interval. |
| `units M` | Representatives from 0 through M−1 coprime to M. |
| `nums N V M` | Unit numerators b for which b/M is clear. |
| `K N V M` | Number of these numerators at a single denominator. |
| `total N V D` | Sum of K over positive denominators through D. |
| `weight N H D M` | Guaranteed interval radius at M, capped to prevent overlap. |
| `Avoid N V M s` | No speed equals js modulo M for any signed index of magnitude at most floor(M/N). |
| `Free V M` | No speed is a multiple of M. |
| `eligible V M` | Speeds coprime to M. |
| `fold M v` | Smaller of a residue and its reflection modulo M. |
| `halves M` | Canonical unit representatives strictly below M/2. |
| `occupied V M` | Unit folds containing at least one speed. |
| `mult V M a` | Number of speeds in fold a. |
| `coll V M` | Eligible speeds left after keeping one per occupied fold. |
| `repeated V M` | All eligible speeds sharing their fold with another speed. |
| `Shift V H A B C z` | Selected speed z whose positive translate k = z+C−A is absent, with k+C above H and the three unit tests satisfied. |
| `top N V` | Speeds strictly above N. |
| `slots N W` | Positive integers j with jN below W and 2jN above W. |
| `capacity N L` | Maximum slot count over positive W through L, zero for an empty range. |
| `unc N V S u` | Number of moduli in S where u passes the avoidance test. This counts inverse witnesses when u is a unit at each modulus. |
| `factor U` | Product of 1 + 1/(p(p−1)) over primes through U. |
| `multiples C u` | The first C positive-index multiples of u. |
| `edges V S op` | Increasing coprime pairs of speeds whose value under op belongs to S. |

## Theorem guide

Natural subtraction truncates at zero. Thus a negative deficit contributes
zero in a residue wall. All divisions in the density and measure bounds are
real. The ranges `Icc`, `Ico`, `Ioc`, `Ioo` have endpoint conventions
[a,b], [a,b), (a,b], (a,b) respectively.

### Measure and inversion

- `nearest_integer` reduces the all-integer test to checking a rounded integer.
- `integer_distance` clears denominators at a rational time and gives the strict integer test.
- `weak_survivors` gives the same measure with weak inequalities on (0,1].
- `witness_density` puts miss between s²/24 and 4√s for s = total through 2H divided by H². It also identifies exact zero on both sides.
- `robust_transfer` sums twice the guaranteed radii of all witnesses through any positive cutoff D.
- `band_law` identifies the strict test with avoidance for a modular inverse.
- `inverse_count` counts passing inverse residues instead of numerators.
- `blocked_or_zero_band` gives zero for blocked moduli and the full totient for free moduli below N.
- `gcd_safety` recovers the index gcd from a congruence up to sign.
- `band_count` bounds the loss per potentially obstructing speed by twice the band index.

### Small bands and folds

- `first_band` tests freedom and absence of one fold for N ≤ M < 2N.
- `second_band` adds the doubled fold for 2N ≤ M < 3N.
- `four_set` lists the four forbidden speeds when M = 2x+z exceeds the height.
- `extended_mediant` tests the three speeds x, y, x+y without individual cutoffs at N.
- `schur_count` charges two distinct witnesses per admissible missing coprime pair.
- `collisions` gives the occupied-fold and collision identities, bounds the folds with multiplicity other than one, and bounds the number of repeated speeds.
- `parity_law` gives the blocking alternative or a lower bound from the odd speeds.
- `blocking_lifts` lists all possible blocking multiples below 3M and below 2M.
- `divisor_walls` gives the divisor bound and sums the separate paired-residue deficits for divisors at least three.
- `summed_wall` adds those single-divisor bounds over the free first-band multiples of d.
- `translation` gives the four possible lifts, the collision or witness alternatives, and the count for three moduli in arithmetic progression. Only the last modulus needs the first-band and freedom assumptions.

### Omissions and edges

- `charging` bounds the number of moduli tested for a missing low speed using the upper speeds and the uncovered tests.
- `capacity_bounds` proves the general ceiling bound and the bound of one when the cutoff is at most 3N.
- `charging_sum` bounds the combined uncovered tests by half the witness count on the union.
- `one_third_law` forces at least (N−2)/3 upper speeds for an exact cover below 3N omitting 1.
- `fixed_height` gives the multiplier 3⌈(2C+1)/4⌉ when the height is at most CN.
- `totient_average` bounds the sum of n/φ(n) up to U by U times the finite Euler product and proves the product is less than two.
- `automatic_witness` uses a missing block of multiples to certify an inverse witness above CN.
- `automatic_count` gives both the coprime incidence count and a quadratic lower bound with a harmonic error. Choose L = floor(θN) and U = floor(θN/C) for the fractional window. At U = 0 the set is empty and Lean's total division and logarithm give zero.
- `disjoint_multiples` separates the multiplier blocks of distinct seeds coprime to every prime through C.
- `small_speed_count` lower bounds the number of untouched blocks by subtracting the low speeds and a sieve error.
- `exact_pair_budget` bounds twice the number of coprime sum and difference edges over any first-band family of free moduli.
- `window_budget` retains the factor one half after filtering the upper window by coprimality to Q. The remainder is linear in N for fixed parameters.
- `zero_bands` specifies the vanishing ranges for the odds, the middle interval, its double and the upper interval. It makes no claim that these families cover all times.

## Verification

[Challenge.lean](Challenge.lean) imports Mathlib only. It contains the shared
definitions and intentional proof holes. [Solution.lean](Solution.lean)
imports [BandLaws.lean](BandLaws.lean), which collects the proof modules.
The [metadata](formalization.yaml) records the proved side.

With the pinned toolchain, Git, Python 3, PyYAML and jsonschema available,
run these commands from this directory.

```sh
lake exe cache get
lake build
python3 verify.py
lake comparator
```

[verify.py](verify.py) checks the source and pins and validates the official
Palomar v0.4 schema. A local schema path may be given as its sole argument.
It rebuilds the challenge in a temporary directory containing only the
statement test and the challenge, with dependency libraries on the search
path. [CheckStatements.lean](CheckStatements.lean) imports only the challenge.
[CheckSignatures.lean](CheckSignatures.lean) loads the two environments
separately and compares elaborated types and shared definition bodies by
expression equality. [CheckAxioms.lean](CheckAxioms.lean) reports each
target's transitive axioms. The script runs Nanoda on the target list and
again on the extended list of visible project theorems.

[comparator.json](comparator.json) names the theorem targets, sets
`definition_names` to an empty array and enables Nanoda. The separate
signature audit checks the shared definitions. The verification host
reported `bwrap: setting up uid map: Permission denied`. The local run used
`lake comparator --inadvisably-no-sandbox` after a clean project build
with cached dependencies. That flag disables process isolation. Use the
standard sandboxed command in a fresh checkout where available.

The Lake setup and audit scripts adapt the CoprimeClearance package at
`5409b1cee9470647fdf2ad7882b79cdb2ff543ee`. The two determinant
coprimality arguments adapt MediantHybrid at
`7232667efb4d488113a2188ce778dafbc63861b3`. The [MIT license](LICENSE)
covers both README files, the proofs, scripts and configuration.
