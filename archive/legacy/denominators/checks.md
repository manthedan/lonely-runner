# Finite checks

[Main results and proof index](README.md)

Run the following from this directory using Python 3.

```sh
python3 -IB check_bounds.py
python3 -IB check_directions.py
python3 -IB check_packing.py
```

* [Bounds](check_bounds.py) checks a mesh of denominator 72 satisfying the necessary inequalities of [Levels](levels.md). It verifies the integer choice of iteration count using the lower endpoint $`n=2`$ in that choice, the strict contradiction for the first alternative of (15), and the restrictions on the remaining planar case. The 599,272 tuples include examples from both branches of each endpoint calculation in [Finish](finish.md).
* [Directions](check_directions.py) checks uniqueness of the numerator class for primitive triples, including triples with no single unit coordinate. It computes the shifted kernel integral by collecting exact coefficients of the phases, compares it with the count by differences of the linear form, and checks the interval bound. It also enumerates the combined modular conditions and checks the divisor in the planar cross product in [Directions](directions.md).
* [Packing](check_packing.py) checks the shifted-mask identity by collecting the integer coefficients for 2,059 choices of lists and nonempty subsets. It compares the coefficients after complete orthogonality with sums grouped by residue class, for both the polynomial and its derivative in [Packing §1](packing.md#1-a-fourier-estimate-on-arbitrary-subsets). It also checks successive selections of residue classes and the common-modulus spacing bound on 7,560 chains, including moduli with common factors.

These tests check finite identities and bounds. The limiting argument and the reductions to earlier results are in the proof.
