# Finite checks

[Main results and proof index](README.md)

Use Python 3.10 or later with assertions enabled. From this directory run

```sh
python3 -IB check_rows.py
python3 -IB check_keys.py
```

The tests include cases with nontrivial gcds. No search or numerical approximation enters the exponents of the theorems.

* [Rows](check_rows.py) enumerates primitive relations of height at most ten on labels built from primes in $`[31,140]`$ with factors one, two or three. It keeps a single relation per triple so that the reversal condition from [Rows §3](rows.md#3-a-projection) holds. It checks integrality after multiplying by $`J`$, reversal via a first completion, the multiplicity bound, the auxiliary prime tests and their Cauchy–Schwarz estimates. In the finite sample the auxiliary tests omit primes dividing $`x`$ to guarantee $`p\nmid J`$.
* [Keys](check_keys.py) uses the same sample and every choice of $`T,F,E`$ for each relation. It verifies the [key collisions](divisor.md#1-cost-of-recovering-a-residue), and runs the [pair projection](divisor.md#3-projecting-the-pairs) on each setting with $`F,E`$ fixed. It tests the common gcd of the two projected coefficients, the congruence for the key, the lifting and inversion multiplicities and the integer divisibility giving slope spacing.

These tests concern the finite identities. The passages to extremal families, the cited arithmetic inputs and the limiting Fourier calculations are separate arguments.
