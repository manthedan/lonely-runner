"""Checks for adjacent rational assignments in prime.md.

The finite examples use two pairs in the common segment, with numerator
and denominator products coprime. The exact inverse branches use integers
computed at the unperturbed vertices.
"""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import ceil, gcd, prod

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")


def assignments():
    tested = distinct = 0
    primes = (11, 13, 17, 19, 23, 29)
    q = 31
    for a, b, c, d in permutations(primes, 4):
        for x in range(1, q):
            y = a * x * pow(b, -1, q) % q
            z = c * y * pow(d, -1, q) % q
            i, j = (a * x - b * y) // q, (c * y - d * z) // q
            assert (a * x - b * y, c * y - d * z) == (i * q, j * q)
            assert a * c * x - b * d * z == (i * c + j * b) * q
            # Alternate exact solution with the same two integers.
            for e in (-1, 0, 1):
                first = Fraction(x, q) + Fraction(e * b * d, 2 * q)
                mid = (a * first - i) / b
                last = (c * mid - j) / d
                assert (2 * q) % last.denominator == 0
                # Denominators at intermediate times divide any
                # common denominator at the two endpoints.
                h = (
                    first.denominator
                    * last.denominator
                    // gcd(first.denominator, last.denominator)
                )
                assert h % mid.denominator == 0
                delta = h * (q * first - x)
                assert delta.denominator == 1 and delta % (b * d) == 0
                if abs(delta) < b * d:
                    assert (q * first, q * mid, q * last) == (x, y, z)
                else:
                    distinct += 1
                tested += 1
    return tested, distinct


def translations():
    primes = (5, 7, 11, 13)
    seen = Counter()
    for labels in permutations(primes, 3):
        for steps in product(*(range(1, p) for p in labels)):
            value = sum(Fraction(a, p) for a, p in zip(steps, labels)) % 1
            q = value.denominator
            assert q == prod(labels)
            for a, p in zip(steps, labels):
                assert a == value.numerator * pow(q // p, -1, p) % p
            seen[value] += 1
    assert set(seen.values()) == {6}
    return len(seen)


def margins():
    counts = 0
    for g in range(1, 51):
        gamma = Fraction(g, 1000)
        j = ceil(Fraction(7, 4) / gamma)
        for alpha in (0, gamma / 100):
            p = 1 - alpha
            for z in (0, alpha):
                for y in (0, p - z):
                    for rho in (0, 1, 2):
                        v = Fraction(298, 100) * max(1, rho) + 2 - z - rho
                        cap = 3 * p - y - z - rho + j * (alpha - z)
                        x = j * gamma
                        assert 2 * x > cap and 2 * x < v
                        assert x + cap < v and 2 * cap - v < x - gamma
                        counts += 1
    return counts


if __name__ == "__main__":
    a, b = assignments()
    print(f"Overlaps {a}, distinct assignments {b}")
    print(f"Translations {translations()}, exponent tests {margins()}")
