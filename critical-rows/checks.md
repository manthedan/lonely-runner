# Finite checks

[Main results and proof index](README.md)

Use Python 3.10 or later with assertions enabled. From this directory run

```sh
python3 -IB check_copy.py
python3 -IB check_count.py
```



* [Mark transfer](check_copy.py) enumerates pairs of records at a fixed row. One position has a prescribed divisor of its label. A second uses the full gcd of the opposite coefficients. The test checks (7) of [Copy](copy.md), the transferred divisibilities, the effect of reducing to primitive coefficients, and the equation on dividing all three labels by the remaining marks. Individual records can lose a mark. The asymptotic argument separately uses the count to bound those losses.
* [Direction spacing](check_count.py) checks the integral determinants giving [the angle bound](count.md#1-spacing-and-the-extremal-family) on prime triples and their common dilates. It then counts the collisions and surviving differences in [the lower-range example](count.md#3-examples-at-the-upper-scale).

The [earlier row checks](../raw-relations/checks.md) include the auxiliary prime argument. None of these computations verifies the limiting exponents or imported theorems.
