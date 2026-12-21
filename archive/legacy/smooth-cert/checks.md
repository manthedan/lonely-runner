# Checking the inequality

[Main results and proof index](README.md)

The [checker](check_pencil.py) is part of the proof of [the inequality](pencil.md). From this directory with Python 3.10 or later and assertions enabled run

```sh
python3 -IB check_pencil.py
```

The computation uses the Python standard library and exact integer and rational arithmetic.

It verifies positive definiteness of the four coefficient matrices, the three increment lower bounds and their matrices, and all $`15576`$ admissible and $`49`$ exceptional matrices with every count below $`25`$ after the indicated correction on exceptional states. In each positive definiteness test the first pivot must be positive, then the pivot times the Schur complement is tested recursively. It also recomputes $`C,D`$ in the expectation and checks the rational comparison with $`s`$.

The matrices were found by a numerical search using a linear program with successive constraints from negative eigenvectors. The resulting entries were rounded and the diagonal terms in the quadratic part increased by a small amount before the integer verification. Only the displayed certificate and its exact verification are used. In particular the finite search range for finding the matrices is immaterial to the induction on the largest count.
