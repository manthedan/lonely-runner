# Finite checks

[Main results and proof index](README.md)

Run [the script](check.py) in this directory with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

The checks use exact integers and fractions, with fixed random seeds for choosing paths and matrices.

* [Amplification](amplification.md) is tested at 50,148 edges and 35,760 paths of length two, including 17,958 with unequal endpoint or middle moduli. These check normalized congruences, telescoping with local factors, the divisor at the final coefficient and the zero case of the anchor coefficient.
* [Propagation](sets.md) is tested on 3,784 two-slope solves and 130 choices of the last extra label with the total load capped at each pair.
* [Correcting the centers](arcs.md) uses 3,856 independent systems and 15,424 rows, then 83,150 eliminations for divisibility and 81,432 denominators for equal ratios.
* [Fourier majorants](multipliers.md) are checked on 140 convolutions and 560 coefficient triples by comparing constant terms. There are also 2,736 Fejér coefficient tests at roots of unity and 1,344 reduced ratio counts.

The tests check finite identities and inequalities. The asymptotic arguments, including the entropy estimate, large restrictions and the Fourier inverse theorem, require the proofs and cited inputs.
