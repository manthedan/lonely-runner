# Exact checks

[Statements](README.md) · [Script](check.py)

Run Python 3.11 or later with assertions enabled.

```sh
python3 -IB reciprocal-factors/check.py
```

* The [sheared box](fractions.md#1-collision-estimates-on-every-divisor) tests use denominators up to 4, 6 or 9, four slopes including one above $`10^{30}`$, moduli from 2 to 47 and sums of one to three terms. The script checks the shear and congruence, then the denominator divisibilities for representatives of different vectors in the same rank-one class, or the vector count bound from triangulation in rank two. There are 7,450 rank-one and 3,086 rank-two classes.
* The [scalar coincidence count](spread.md#2-an-upper-bound-from-the-projections) is evaluated directly and by residue fibers on every nonempty set of at most five elements for moduli 2 through 15. The totals agree in 14,875 cases.
* There are 6,684 individual tests of the denominator divisibility in [the label set argument](records.md#2-two-facts-about-the-set-of-labels).
* The [reduction of the coefficient](records.md#3-counting-possible-denominators-at-a-pair) tests 27,079 factor splits. In 1,192 of them the removed gcd is a nonunit at the reduced modulus.

These tests check finite steps only. The power savings use the analytic arguments in the proof.
