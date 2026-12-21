# Finite diagnostics

[Main results and proof index](README.md)

From this directory use Python 3.10 or later with assertions enabled. Only the standard library is needed.

```sh
python3 -IB check_keys.py
python3 -IB check_profiles.py
```



* [Residue classes](check_keys.py) tests 28,542 pairs at a common key in model data with two choices of the small factors per label pair and largest prime. It checks the content of the resulting equation, chooses one small prime per key, deletes this prime and compares the second moments before and after deletion. The model has some genuinely two-to-one reductions.
* [Products of primes](check_profiles.py) tests (6) on 95,794 pairs of distinct completions. In 11,489 cases integrality of the displayed quotient requires the gcd correction. It then tests the grouping modulo products of two primes, including 6,392 matches, and the guaranteed divisors after passing to primitives. Finally it checks the exponent inequalities for the interval construction on a grid of hundredths.

These are finite tests of parts of the calculations. The existence arguments on subsequences and all estimates for limiting exponents require proof review.
