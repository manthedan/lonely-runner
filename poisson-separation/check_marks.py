"""Finite mark permutation, truncation and excess tests for (6)-(8)."""

from collections import Counter
from itertools import product

PRIMES = (2, 3, 5, 7, 11, 13, 17)
PATTERNS = ((1,), (1, 2, 3), (1, 1, 2, 6), (1, 5, 10, 30, 30), (7, 11, 13))


def capped(values, modulus, limit):
    counts = Counter(values)
    return tuple(min(limit, counts[r]) for r in range(modulus))


def check():
    total = boundary = disagreements = charged = strict = 0
    for q, modulus, limit, pattern in product(
        PRIMES, (4, 9, 10, 15), (1, 2, 5), PATTERNS
    ):
        if modulus % q == 0:
            continue
        inverse = pow(q, -1, modulus)
        for n in range(q * modulus):
            raw = tuple(n * j for j in pattern)
            old = capped((a % modulus for a in raw), modulus, limit)
            predicted = tuple(old[(q * r) % modulus] for r in range(modulus))
            assert predicted == capped(
                (a * inverse % modulus for a in raw), modulus, limit
            )
            retained = [a for a in raw if a % q == 0]
            flag = raw[0] % q == 0
            assert not flag or retained
            boundary += bool(retained) and not flag
            if not retained:
                continue
            actual = capped((a // q % modulus for a in retained), modulus, limit)
            assert all(x <= y for x, y in zip(actual, predicted))
            cost = sum(old) - sum(actual)
            assert (actual != predicted) <= cost
            if n % q == 0:
                assert actual == predicted
            total += 1
            charged += cost
            disagreements += actual != predicted
            strict += (actual != predicted) < cost
    print("divided marks, excess flags, disagreements, cost, strict")
    print(total, boundary, disagreements, charged, strict)


check()
