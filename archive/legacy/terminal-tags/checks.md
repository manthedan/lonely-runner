# Finite checks

[Main results and proof index](README.md)

Use Python 3.10 or later with assertions enabled to run `python3 -IB check.py`. The [script](check.py) uses integer and rational arithmetic. The [preprint verifier](../../../scripts/verify_preprints.py) includes the expected output.

* On 22,290 paths through a rational input the script checks the sign of $`C`$, the lifted formula for $`y^\circ`$, and both denominator comparisons. It includes cases in which both primes cancel.
* On 23,155 integer strips the script records the planar rank and tests the index and width estimates behind [the two-output calculation](forward.md#2-a-plane-at-a-pair-of-outputs) when the projected points span a plane.
* On 7,930 choices of grid point and denominator bound it checks the pointwise occupancy bound and the effect of deleting one most populated center.
* The last family tests the exponent comparisons in the occupancy argument, the rank and denominator costs, and both estimates for [the mean term](transfer.md#1-the-level-bound). It includes 41,226 cases with $`D=P`$.

These are finite tests of the calculations. The asymptotic estimates and implications use the written arguments.
