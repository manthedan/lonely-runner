# Finite checks

[Main results and proof index](README.md)

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_bridge.py
python3 -IB check_centers.py
python3 -IB check_interior.py
python3 -IB check_refinement.py
```

* [Bridge](check_bridge.py) counts signed linear forms with a zero value, forms repeated convolutions, and checks the sumset injection bound and the orthogonality lower estimate by exact histogram counts.
* [Centers](check_centers.py) checks the tent identity on difference weights, the step from a largest label to a denominator, the modulus and sign for the congruence determinant, and overlap lengths by exact integer cells, excluding equal fractions. It tests the two-list estimate for dilates, coverage of the third list by maximal disjoint translates, and the level inequalities through the preliminary bound $`7/4`$.
* [Interior](check_interior.py) tests the stability bound for additive defects, including powers of the projecting prime. It also expands Fourier products by exact shifts and checks the recovery of projection branches from pairs of hits.
* [Refinement](check_refinement.py) tests integration of the Fejér kernel against the squared product, the upper bound from a residue class and an interval, and translations preserving a largest coordinate and small gcds. Further tests check divisibility at a short perpendicular vector and the area bound via cross products.

These computations use finite samples. The power savings and limiting arguments are proved in the text.
