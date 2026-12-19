# Replaying the arithmetic checks

[Main results and proof index](README.md)

Use Python 3.10 or later with assertions enabled and the standard library.

```sh
python3 -IB check_projection.py
python3 -IB check_arithmetic.py
```

[Projection](check_projection.py) partitions the time circle at all interval endpoints and integrates exactly on two lists at two widths, using primes 2, 3 and 5. It compares histograms of the full selected data up to translation. For a positive cut it compares every digit individually, and for cut zero it combines all inverse branches. It also checks that a second selection at a different prime commutes with changing coordinates by the first projection.

[Arithmetic](check_arithmetic.py) takes 18,000 deterministic samples of arbitrary rational centers with several possible representatives. It checks the displacement gcd formula, lifting at common primes, survival on every choice of distinguished pair outside the divisible-pair exception, and the reconstruction inequality at the earlier primes. These tests are algebraic and do not require the test configuration to arise in a common return window.

These finite checks do not establish the uniform analytic estimates.
