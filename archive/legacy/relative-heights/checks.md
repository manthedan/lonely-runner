# Finite checks

[Main results and proof index](README.md)

Run the [checker](check.py) from this directory using Python 3.

```sh
python3 -IB check.py
```

* The center test checks equal fibers of the difference map, divisibility at exact hits and the overlap bound for unequal fractions. It uses integer units at one eighth of the common denominator spacing for 6,364 choices of moduli and radii.
* The deletion test checks both sums over discarded grids and the implication after deleting their multiples. It covers 2,448 choices and 181,764 resulting comparisons of fractions in [Centers §1](centers.md#1-deleting-highly-populated-progressions).
* The interpolation test checks Cauchy on 4,096 pairs of nonnegative vectors and the scale identity for 3,927 choices.
* The exponent test takes a rational mesh in the one-list range, including 590 choices with coefficient exponent at least one quarter and 1,192 choices with label exponent at least two. It checks the margins for deletion and distinct-center overlap when using a maximal label exponent, and checks occupancy and all three ratios for 149,123 instances of the path length rule in [the input estimates](inputs.md#2-available-range).

These finite tests complement the limiting proof. They do not establish the analytic estimates.
