# Finite checks

[Main results and proof index](README.md)

Run [check.py](check.py) with Python 3 from this directory.

```sh
python3 -IB check.py
```

The integer tests use a smaller model of the selected primes and their replacements. They cover 69,568 input tests of the lift condition, including negative displacements and nontrivial $`u`$, with 32,846 admissible cases. Among 166,801 sampled pairs of admissible extensions with different slopes, the script checks (12), equal or unequal choices of selected primes, and divisibility by all inherited and new primes. There are 4,836 cases with both kinds of primes.

The script also checks 9,604 weighted Cauchy inequalities with unavailable primes omitted, computes the exponential moments over four complete periods by enumeration and by products, and tests the rational lower bound for the exponent in the last Markov estimate.

These tests cover the finite identities and inequalities. The asymptotic bounds and selections are proved in the text.
