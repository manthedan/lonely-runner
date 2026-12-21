# Exact finite checks

[Main results and proof index](README.md)

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_information.py
python3 -IB check_levels.py
python3 -IB check_marks.py
```

These tests check finite identities, estimates and conventions. They do not establish the limit theorems.

## Information

[The information check](check_information.py) uses finite experiments with independent binary red and green words and several observation words related by cyclic permutation. Raising the exponential of each entropy to the sample size gives a rational number, so all comparisons use integer arithmetic. Both word lengths give 64 cases of the three inequalities used for (5), with respectively 64, 56 and 64 strict inequalities.

The same script forms the four prime divisibility bits under the uniform law modulo 210, conditions on a separate choice of cell, and verifies the product reference law, density bound and the relative entropy lower estimate for 1,056 test choices. In the variational estimate the parameter is the logarithm of an integer.

## Finite periods

[The period check](check_levels.py) uses $`d=1,\ldots,6`$ to compare reduced numerator marks with direct computation at 14,651 numerators and 65,065 label comparisons. It checks 71,001 changes of representative in (18). It also sums the periodized intersections for nonzero displacements in 4,056 tests of the distinct-time bound, using 1,478,022 displacements with multiplicity.

## Dividing marks

[The mark check](check_marks.py) forms finite root multisets including repetitions and checks the flag inequality, residue permutation and charge for capped vectors in (7). Among 6,861 nonempty divided marks, 3,558 give different actual and predicted vectors. The total cost in the proof is 6,662.
