"""Finite checks of residue, strip, and time-change calculations."""

from collections import Counter
from fractions import Fraction
from math import gcd, isqrt


def prime_laws():
    cells = 0
    for p, e in [(2, 5), (3, 3), (5, 2), (7, 2), (11, 1)]:
        q = p**e
        primitive = [(a, b) for a in range(q) for b in range(q) if gcd(a, b, p) == 1]
        for i in range(e):
            g = p**i
            for j in range(e + 1):
                d = p**j
                hist = Counter(
                    (a * g) % q
                    for a, b in primitive
                    if b * g % d == 0 and gcd(a * g, d) == 1
                )
                for k in range(q):
                    rhs = 0
                    if k % g == 0 and gcd(k, d) == 1:
                        rhs = q * g * (p - int(k % (p * g) == 0))
                    assert p * d * hist[k] == rhs
                    cells += 1
    print("Prime-power cells", cells)


def sign(a, b):
    """Strict sign of a + b sqrt(2)."""
    if b < 0:
        return -sign(-a, -b)
    if b == 0:
        return (a > 0) - (a < 0)
    if a >= 0:
        return 1
    return 1 if a * a < 2 * b * b else -1


def second(m, n):
    for r in range(-20, 21):
        for s in range(-20, 21):
            if m * s - n * r == 1:
                return r, s
    raise AssertionError


def strips():
    tests = 0
    for m in range(-8, 9):
        for n in range(-8, 9):
            if gcd(m, n) != 1 or sign(m, n) < 0:
                continue
            r, s = second(m, n)
            for j in range(1, 41):
                v0 = isqrt(2 * j * j)
                for v in range(v0 - 3, v0 + 7):
                    k, h = m * j + n * v, r * j + s * v
                    assert gcd(j, v) == gcd(k, h)
                    for low, high in [(-1, 0), (-2, -1), (1, 2), (-1, 5)]:
                        a, b = m * h - r * k, n * h - s * k
                        ok = sign(a - low, b) > 0 and sign(a - high, b) <= 0
                        assert ok == (low < v - v0 <= high)
                        tests += 1
    print("Strip and shifted-selector tests", tests)


def clocks():
    tests = lifts = 0
    N = 29
    for j in range(2, 24):
        for v in range(1, 29):
            if gcd(j, v) != 1:
                continue
            a = pow(v, -1, j)
            b = (v * a - 1) // j
            for d in range(1, 13):
                seen = {((a + t * j) % d, (b + t * v) % d) for t in range(d)}
                want = {
                    (r, s)
                    for r in range(d)
                    for s in range(d)
                    if (r * v - s * j - 1) % d == 0
                }
                assert seen == want and len(seen) == d
                lifts += 1

            for t in [Fraction(-1, 3), Fraction(0), Fraction(4, 5)]:
                theta = Fraction(a, j) + t / (j * j)
                for m in range(-3, 4):
                    for n in range(-3, 4):
                        k = m * j + n * v
                        h = m * a + n * b
                        ell = m + Fraction(v, j) * n
                        assert N * (k * theta - h) == (ell * t + n) / Fraction(j, N)
                        tests += 1
    print("Inverse-lift sets", lifts)
    print("Real-time identities", tests)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    prime_laws()
    strips()
    clocks()
