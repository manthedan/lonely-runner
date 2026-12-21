# Finite checks

[Main results and proof index](README.md)

Use Python 3.10 or later with assertions enabled. Run `python3 -IB check.py` for the [exact checks](check.py). The [preprint verifier](../../../scripts/verify_preprints.py) includes the expected output.

* For 34 sizes of the first column set, the script compares direct enumeration with the sums and leading terms in [the determinant argument](determinants.md). It also computes every minor of the binomial change of basis for the six conic columns. Every nonzero coefficient has order at least four in each modulus.
* In 10,339 determinants with $`x\mid U_1,U_2`$ it tests divisibility by the least common multiple of $`\prod_x x^2`$ and $`(y_1 y_2)^4`$. This includes 3,465 nonzero cases with a common factor between the two moduli.
* There are 2,350 primitive polynomial and prime-power tests for the root classes in [§1 of Rational functions](functions.md#1-the-role-of-the-moduli). Another 7,744 examples check the denominator after substituting both affine coordinates.
* On 26,250 sets of six parameters of cubic graphs it checks the determinant identity after taking successive divided differences. The arithmetic uses exact integral values.
* The final checks compare the strict threshold in (1) with feasibility of (6) on 16,200 rational inputs, including threshold equalities. They also test both inequalities at the midpoint of every nonempty feasible interval in this sample.

These finite calculations illustrate the identities. The proofs of the limiting estimates are in the preceding chapters.
