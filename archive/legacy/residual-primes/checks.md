# Finite checks

[Statements](README.md) · [Script](check.py)

Run with Python 3.11 or later and assertions enabled.

```sh
python3 -IB residual-primes/check.py
```

The [coefficient test](weights.md#2-the-remaining-primes) uses integer thresholds from 2 to 10 on integers up to 4,000 at least as large as the cube of the threshold. The script finds 23,024 cases with a split and 9,961 cases with a prime leaving a smaller cofactor.

The [displacement test](returns.md#2-small-common-divisor) evaluates 48 prime blocks with their sampling ranges. It checks the first and second factorial moment estimates exactly and verifies that two selected primes survive the division in 7,501 cases.

The [normalization](README.md#1-actual-returns) uses three different speeds up to 18 with numerators from $`-2`$ to 2. The script checks the cross product, the content formula, the reduced relation and the gcd bound in 89,952 cases of distinct centers.

These checks do not certify the asymptotic arguments.
