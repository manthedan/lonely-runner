"""Finite tests for nested rank estimates and the two sieve products."""

from fractions import Fraction as F
from itertools import combinations_with_replacement as comb
from itertools import product
from math import gcd, prod
from random import Random


def rank_profiles():
    tested = late = 0
    for k in range(1, 6):
        for raw in product(range(5), repeat=k):
            total = 0
            counts = []
            for a in raw:
                increment = min(a, 2 * k - total)
                counts.append(increment)
                total += increment
            prefix = [sum(raw[:j]) for j in range(k + 1)]
            max_prefix = max(3 * j - 2 * n for j, n in enumerate(prefix))
            eligible = all(10 * n >= 17 * j - 20 for j, n in enumerate(prefix))
            for rank in comb(range(5), k):
                d = tuple(4 - v for v in rank)
                assert sum(h * (3 - 2 * n) for h, n in zip(d, counts)) <= 4 * max_prefix
                tested += 1
                if eligible:
                    weights = [max(2 * h, 3) for h in d]
                    assert (
                        10 * sum(w * n for w, n in zip(weights, counts))
                        >= 17 * sum(weights) - 20 * weights[0]
                    )
                    late += 1
    return tested, late


def sieve_products():
    tested = 0
    primes = (2, 3, 5, 7, 11)
    for exponents in product(range(4), repeat=len(primes)):
        r = prod(p for p, j in zip(primes, exponents) if j & 1)
        C = prod(p for p, j in zip(primes, exponents) if j & 2)
        price = prod(F(p - 1, p) for p in primes if C * r % p == 0)
        extras = sum(F(1, e) for e in range(1, C + 1) if C % e == 0 and gcd(e, r) == 1)
        inverse = prod(F(p, p - 1) for p in primes if r % p == 0)
        assert price * extras * inverse <= 1
        tested += 1
    return tested


def square_lifts():
    rng = Random(1702)
    checked = changed = 0
    for _ in range(70):
        coeffs = [rng.randint(-70, 70) for _ in range(3)]
        for p in (2, 3, 5):
            if all(a % p == 0 for a in coeffs):
                continue
            i = next(i for i, a in enumerate(coeffs) if a % p)
            accepted = 0
            for x in product(range(p), repeat=3):
                base = sum(a * b for a, b in zip(coeffs, x))
                if base % p:
                    continue
                accepted += 1
                for later in product(range(p), repeat=2 - i):
                    value = base // p + sum(
                        a * b for a, b in zip(coeffs[i + 1 :], later)
                    )
                    good = [u for u in range(p) if (value + coeffs[i] * u) % p == 0]
                    assert len(good) == 1
                    check = (
                        x[:i]
                        + (x[i] + p * good[0],)
                        + tuple(x[i + 1 + j] + p * u for j, u in enumerate(later))
                    )
                    assert sum(a * b for a, b in zip(coeffs, check)) % (p * p) == 0
                    checked += 1
                    changed += i > 0 and any(coeffs[j] % (p * p) for j in range(i))
            assert accepted == p * p
    return checked, changed


if __name__ == "__main__":
    tested, late = rank_profiles()
    sieve = sieve_products()
    checked, changed = square_lifts()
    print(
        f"entropy {tested:,} rank profiles {late:,} late profiles {sieve:,} harmonic products {checked:,} square lifts {changed:,} with an earlier nonunit"
    )
