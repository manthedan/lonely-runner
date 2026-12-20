# Finite checks

[Main results and proof index](README.md)

From this directory run

```sh
python3 -IB check.py
```

The [script](check.py) uses standard Python with exact arithmetic. There are four groups of tests.

* For the minor in Chart §§1–2 the script constructs congruences at several moduli with common divisors. It compares a direct integer determinant against the expansion grouped by distinct subsets via Cauchy–Binet. It checks the divisor in every grouped term and both divisibilities implicit in (6), including rows sharing a factor with some modulus.
* For a margin of $`1/4`$ the script computes binomial sums by recurrence and checks both strict comparisons (5) on sample parameters, including a successful case for $`C=5`$.
* For small sections it checks the spacing of repeated multipliers and the congruence from a common divisor of the two first-position speeds.
* For pairs of independent speed vectors it forms primitive normals by a cross product. It tests the exact elimination, denominator change under common scaling and the two denominator divisibilities of Rigidity §3.

These tests concern individual identities and inequalities. The density arguments, rational chart construction and geometric inputs are proved or cited in the text.
