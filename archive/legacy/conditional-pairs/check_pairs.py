"""Exact finite tests for the conditional pair identities."""

from collections import Counter
from functools import cache
from itertools import product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Run without -O")


def weight(r, s):
    # An integer multiple of a joint mask, not necessarily a product.
    return (3 * r + 5 * s + r * s + 1) % 11


@cache
def mask_table(a, b, k, ell):
    d = gcd(a * k, b * ell)
    totals = Counter()
    sizes = Counter()
    for i, j in product(range(k), range(ell)):
        residue = (a * i - b * j) % d
        totals[residue] += weight(gcd(i, k), gcd(j, ell))
        sizes[residue] += 1
    for r in range(d):
        assert sizes[r] * d == k * ell
        assert totals[r] == totals[gcd(r, d) % d]
    return tuple(totals[r] for r in range(d))


def count_direct(x, v, y, w, u, den, left, right, bottom, top):
    scale = lcm(v, w)
    bound = scale * den

    def windows(c, h, lo, hi):
        start = (c * u - hi) // den
        for m in range(start, start + h + 3):
            shift = m * den - c * u
            a = max(0, (lo + shift) * (scale // h))
            b = min(bound, (hi + shift) * (scale // h))
            if a < b:
                yield a, b, gcd(c, h, m)

    return sum(
        weight(k, ell) * max(0, min(b, d) - max(a, c))
        for a, b, k in windows(x, v, left, right)
        for c, d, ell in windows(y, w, bottom, top)
    )


def verify():
    total = nonzero = 0
    den = 60
    cases = [
        (0, -4, 4, -2, 3),
        (21, 1, 7, -8, -1),
        (38, -9, -4, 3, 8),
        (59, -5, 4, 2, 9),
    ]
    rows = list(product(range(-5, 6), range(1, 11)))
    for (x, v), (y, w) in product(rows, repeat=2):
        if x * w == v * y:
            continue
        g = gcd(v, w)
        a, b = w // g, v // g
        k, ell = gcd(x, v), gcd(y, w)
        table = mask_table(a, b, k, ell)
        size = k * ell // len(table)
        slope = a * x - b * y
        assert slope % len(table) == 0
        for u, left, right, bottom, top in cases:
            raw = count_direct(x, v, y, w, u, den, left, right, bottom, top)
            projected = 0
            start = (slope * u - (a * right - b * bottom)) // den
            stop = (slope * u - (a * left - b * top)) // den
            for m in range(start, stop + 1):
                z = slope * u - m * den
                low = max(a * left, b * bottom + z)
                high = min(a * right, b * top + z)
                projected += max(0, high - low) * table[m % len(table)]
            assert raw * size == g * projected
            total += 1
            nonzero += int(raw > 0)
    print("gcd tables", mask_table.cache_info().currsize)
    print("interval projections", total, "positive", nonzero)


if __name__ == "__main__":
    verify()
