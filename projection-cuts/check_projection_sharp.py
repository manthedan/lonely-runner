"""Exact finite checks for the square-root projection bound."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, lcm


@cache
def units(q):
    return tuple(i for i in range(q) if gcd(i, q) == 1)


@cache
def prime_divisors(q):
    result = []
    p = 2
    while p * p <= q:
        if q % p == 0:
            result.append(p)
            while q % p == 0:
                q //= p
        p += 1
    if q > 1:
        result.append(q)
    return tuple(result)


def displacement_counts(q, r):
    g = gcd(q, r)
    a, b, period = q // g, r // g, lcm(q, r)
    counts = Counter((a * j - b * i) % period for i in units(q) for j in units(r))
    coeffs = {1: Fraction(1)}
    for p in prime_divisors(g):
        if a * b % p == 0:
            continue
        factor = Fraction(1, (p - 1) ** 2)
        coeffs = {
            d * e: c * f
            for d, c in coeffs.items()
            for e, f in ((1, 1 - factor), (p, p * factor))
        }
    assert all(c >= 0 for c in coeffs.values())
    assert sum(c / d for d, c in coeffs.items()) == 1
    mass = Fraction(len(units(q)) * len(units(r)) * a * b, period * len(units(a * b)))
    for k in range(period):
        if gcd(k, a * b) > 1:
            assert counts[k] == 0
        else:
            assert counts[k] == mass * sum(c for d, c in coeffs.items() if k % d == 0)
    return counts


def events(q, span, ticks):
    """The interval has physical endpoints span[0]/(8q) and span[1]/(8q)."""
    unit = ticks // (8 * q)
    low, high = span
    full, length = divmod((high - low) * unit, ticks)
    changes = Counter()
    changes[0] = full * len(units(q))
    for i in units(q):
        start = (unit * (8 * i + low)) % ticks
        end = (start + length) % ticks
        if end < start:
            changes[0] += 1
        changes[start] += 1
        changes[end] -= 1
    return changes


def joint_moment(q, r, left, right, counts):
    period = lcm(q, r)
    ticks = 8 * period
    x, y = events(q, left, ticks), events(r, right, ticks)
    sx = sy = last = total = 0
    for z in sorted(x.keys() | y.keys() | {ticks}):
        total += sx * sy * (z - last)
        sx += x[z]
        sy += y[z]
        last = z
    a, b = (i * (period // q) for i in left)
    c, d = (i * (period // r) for i in right)
    predicted = 0
    for k in range((a - d) // 8, (b - c) // 8 + 1):
        overlap = max(0, min(b, d + 8 * k) - max(a, c + 8 * k))
        predicted += counts[k % period] * overlap
    assert total == predicted
    if q == r and left == right:
        mean = len(units(q)) * (b - a)
        assert total * ticks <= mean * (ticks + mean)


def smoothed(x, width, h):
    """Unnormalized convolution on [0,width], scaled by 8h^2."""

    def cdf(t):
        return max(t + 2 * h, 0) ** 2 - 2 * max(t, 0) ** 2 + max(t - 2 * h, 0) ** 2

    return cdf(x) - cdf(x - width)


def test_smoothing():
    tests = 0
    for h in (1, 2, 4, 8):
        for width in range(1, 40):
            for x in range(-8 * h, width + 8 * h + 1):
                value = smoothed(x, width, h)
                assert smoothed(x, width, 2 * h) == (
                    smoothed(x - 2 * h, width, h)
                    + 2 * value
                    + smoothed(x + 2 * h, width, h)
                )
                error = abs(8 * h * h * (0 <= x <= width) - value)
                ends = smoothed(x + 4 * h, 8 * h, h) + smoothed(
                    x - width + 4 * h, 8 * h, h
                )
                assert error <= min(8 * h * h, ends)
                tests += 1
    return tests


def main():
    moduli = (*range(1, 21), 24, 27, 30, 32, 36, 45, 48, 64)
    spans = ((-1, 1), (0, 3), (-18, -5), (-9, 16), (7, 42))
    residues = moments = 0
    for q, r in product(moduli, repeat=2):
        counts = displacement_counts(q, r)
        residues += lcm(q, r)
        for left, right in product(spans, repeat=2):
            joint_moment(q, r, left, right, counts)
            moments += 1
    print("smoothing tests", test_smoothing())
    print("displacement residues", residues)
    print("periodized joint moments", moments)
    print("single row variance bounds", len(moduli) * len(spans))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    main()
