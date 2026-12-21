# Finite checks

[Results](README.md) · [Script](check.py)

Use Python 3.10 or later with assertions enabled, running from this directory.

```sh
python3 -IB check.py
```

* The script checks the weighted collision inequality (6) in 80 examples, including zero diameter, negative frequencies, nonconstant weights, $`M>H`$ and common divisors at the pair. It tests $`f\mid r-s`$ in 8,719 off-diagonal equalities within bins, counting unordered pairs.
* It convolves the triangular coefficients for the squared Fejér kernel. For $`2\le n\le64`$ it checks the bounds on the constant and all the other coefficients used in the minorant in [§4](circle.md#4-testing-every-arc), including zeros beyond its degree. This gives 8,379 rational checks.
* It selects 100 fixed lists in the [signed basis construction](basis.md). The largest has six records. For each target it works backwards through the successive lcm grids to recover the residues. It tests the final rounding conclusion by enumerating the two choices per coordinate, then checks the exact representation and both coefficient bounds. There are 9,454 targets, including negative ones.

The checks use exact arithmetic. The estimates for arbitrary inputs and all limiting deductions use the proofs.
