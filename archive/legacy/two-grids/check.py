"""Exact checks for the two-grid reduction."""

from fractions import Fraction
from itertools import product
from math import gcd


def divisors(n):
    return [j for j in range(1, n + 1) if n % j == 0]


def check_steps():
    pairs = outside = 0
    for b, c, x in product(range(1, 39), range(1, 31), range(1, 39)):
        h = gcd(b, c, x)
        a, d, z = b // h, c // h, x // h
        q = gcd(b, c)
        assert q // gcd(q, x) == gcd(a, d)
        qr = gcd(x, b)
        assert qr // gcd(qr, c) == gcd(z, a)
        assert gcd(z, a * d) <= gcd(z, a) * gcd(z, d)
        assert b // gcd(b, x) == a // gcd(a, z)
        pairs += 1
        for v in range(1, 14):
            defect = qr // gcd(qr, c * v)
            assert defect == gcd(z, a) // gcd(gcd(z, a), v)
            assert defect * gcd(b, v) >= gcd(z, a)
            assert b // gcd(b, x, c * v) >= a // gcd(a, z)
            outside += 1
    print("step tuples", pairs, "outside defects", outside)


def check_periods():
    count = 0
    for w in range(1, 55):
        for q in divisors(w):
            for m in range(1, 40):
                q0 = q // gcd(q, m)
                d = gcd(w, m)
                assert (w // d) % q0 == 0
                for n in range(w):
                    assert gcd(n, d) == gcd(n + w // q0, d)
                    count += 1
    print("shifted numerators", count)


def check_pairs():
    N = 13
    count = 0
    for v, w in product(range(1, 23), repeat=2):
        h = max(v, w) // gcd(v, w)
        length = N * v * w
        for d, f in product(divisors(v), divisors(w)):
            u, z = v // d, w // f
            assert max(u, z) * max(d, f) >= h * gcd(u, z)
            # The intervals are [-2,1) for v and [-1,2) for w.
            total = 0
            for n in range(0, v, d):
                left = (n * N - 2) * w
                right = (n * N + 1) * w
                for m in range(-w, 2 * w, f):
                    start = (m * N - 1) * v
                    end = (m * N + 2) * v
                    total += max(0, min(right, end) - max(left, start))
            discrepancy = Fraction(total, length) - Fraction(9, N * N * d * f)
            assert abs(discrepancy) <= Fraction(3, N * h)
            count += 1
    print("pair integrals", count)


def check_clipping():
    count = removed = 0
    labels = range(1, 25)
    N = 29
    for cutoff in range(1, 5):
        for k in range(9001):
            t = Fraction(k, 9001)
            marks = {}
            seen = {}
            for w in labels:
                n = round(w * t)
                if abs(w * t - n) * N > 3:
                    continue
                center = Fraction(n, w)
                mark = Fraction(1, gcd(n, w))
                previous = sum(
                    (
                        Fraction(1, v // center.denominator)
                        for v in labels
                        if v < w and v % center.denominator == 0
                    ),
                    Fraction(0),
                )
                assert previous == seen.get(center, 0)
                seen[center] = previous + mark
                if previous <= cutoff:
                    marks[center] = previous + mark
                    assert marks[center] <= cutoff + 1
                else:
                    removed += 1
                count += 1
            if sum(seen.values()) <= cutoff:
                assert marks == seen
    assert removed > 0
    print("active records", count, "removed", removed)


if __name__ == "__main__":
    check_steps()
    check_periods()
    check_pairs()
    check_clipping()
