# Finite checks

[Theorems](README.md) · [Prime lifts](lifts.md) · [Records](records.md) · [All roles](common.md)

Run the [script](check.py) with assertions enabled and Python 3.10 or later.

~~~sh
python3 -IB check.py
~~~

* At 1,040 original hits the denominator and multiplicity estimates hold. There are 2,938 unit assignments to narrower windows. The deletion comparison holds over 4,182 branches and 984 row and prime choices, including 394 with a positive remaining count summed over the branches.
* The centered pair bound from the two prime projections holds in 6,024 comparisons using every nonempty proper subset of each partition tested. Of these, 4,842 have nonzero covariance and 1,048 attain equality in the bound.
* The pair bound holds for 6,827 displacement classes. The three-coordinate multiplicity is checked in 87,147 classes, with 73,320 input records having all coefficients nonzero. Of these records 9,642 have nontrivial label gcd.
* There are 1,052 choices with nonzero determinant modulo the prime, giving 5,028 lines and 36,780 checks after restoring signed multiples. There are 3,148 lines carrying at least two different centers.
* The scale identities for $`m,H`$ and the relation count hold in 4,704 settings using rational arithmetic.
* In the [branch count](anchor.md#2-branches-on-a-ray), 26,125 congruence bounds, 103,950 multiplier counts, 4,071 divisor sums and 42,666 changes of axis coordinates hold.

These are tests of finite identities and bounds. The asymptotic conclusions use the proofs above.
