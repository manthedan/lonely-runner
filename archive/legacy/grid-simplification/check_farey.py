"""Finite rational checks of the Farey formula and the fixed cutoff."""

from bisect import bisect_right
from fractions import Fraction
from itertools import pairwise
from math import gcd, lcm


def prime_at_least(n):
    while any(n % k == 0 for k in range(2, n)):
        n += 1
    return n


def bit(i):
    return 1 << (i - 1)


def root(i, t):
    for p in range(2, t + 1):
        while i % p == 0:
            i //= p
    return i


def missed(lengths, m):
    """Weight of all intervals avoiding each given selection mask."""
    full = (1 << m) - 1
    for i in range(1, m + 1):
        for mask in range(full + 1):
            if mask & bit(i):
                lengths[mask] += lengths[mask ^ bit(i)]
    return [lengths[full ^ mask] for mask in range(full + 1)]


def check(n, m):
    cutoff = 2 * m // n
    p = prime_at_least((2 * m + n - 1) // n)
    scale = n * lcm(*range(1, m + 1))
    farey = sorted({k * (scale // v) for v in range(1, m + 1) for k in range(v + 1)})
    endpoints = set(farey)
    for v in range(1, m + 1):
        for k in range(v + 1):
            for sign in (-1, 1):
                x = (k * n + sign) * (scale // (n * v))
                if 0 < x < scale:
                    endpoints.add(x)
    endpoints = sorted(endpoints)
    lengths = [0] * (1 << m)
    short = [0] * (1 << m)
    columns = slopes = 0
    seen = set()
    for a0, b0 in pairwise(endpoints):
        s = a0 + b0
        loc = bisect_right(farey, s // 2)
        left, right = (Fraction(r, scale) for r in farey[loc - 1 : loc + 1])
        a, j = left.as_integer_ratio()
        b, l = right.as_integer_ratio()
        assert b * j - a * l == 1 and j + l > m
        seen.add((j, l))

        z = (Fraction(s, 2 * scale) - left) * j * l
        allhits = limited = 0
        projective = {}
        for v in range(1, m + 1):
            k = (v * s + scale) // (2 * scale)
            diff = v * s - 2 * k * scale
            if n * abs(diff) > 2 * scale:
                continue
            allhits |= bit(v)
            r = gcd(v, k)
            alpha = (v * b - k * l) // r
            beta = (k * j - v * a) // r
            assert r * (alpha * j + beta * l) == v
            assert r * (alpha * a + beta * b) == k
            assert gcd(alpha, beta) == 1
            assert r * (alpha * z / l - beta * (1 - z) / j) == Fraction(diff, 2 * scale)
            cls = beta * pow(alpha, -1, p) % p if alpha % p else p
            assert projective.setdefault(cls, (alpha, beta)) == (alpha, beta)
            columns += 1
            if r <= cutoff:
                limited |= bit(v)
                assert root(v, cutoff) == root(v // r, cutoff)
            else:
                assert 2 * (v // r) < n
                for k1 in range(1, cutoff + 1):
                    assert k1 * (v // r) <= m
                    assert limited & bit(k1 * (v // r))
        slopes += len(projective)
        assert len(projective) <= (2 * m + n - 1) // n + 1
        lengths[allhits] += b0 - a0
        short[limited] += b0 - a0
    assert seen == {
        (j, l)
        for j in range(1, m + 1)
        for l in range(m - j + 1, m + 1)
        if gcd(j, l) == 1
    }
    true_miss = missed(lengths, m)
    short_miss = missed(short, m)
    factors = [
        (
            sum(bit(j * k) for k in range(1, cutoff + 1)),
            (scale // (j * n)) * sum(gcd(i, j) == 1 for i in range(j)),
        )
        for j in range(1, n // 2 + 1)
    ]

    for h in range(1 << m):
        bad = [weight for mask, weight in factors if not mask & h]
        assert (n * (cutoff + 1) - 2 * m) * sum(bad) <= true_miss[h] * (2 * m) * (
            cutoff + 1
        )
        assert (
            true_miss[h] <= short_miss[h] <= true_miss[h] + len(bad) * (2 * scale // n)
        )
    return len(seen), len(endpoints) - 1, columns, slopes, 1 << m


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    rows = [check(n, m) for m in range(3, 14) for n in range(3, m + 1)]
    counts = [sum(col) for col in zip(*rows, strict=True)]
    print(
        f"{len(rows):,} parameter pairs, {counts[0]:,} Farey intervals, {counts[1]:,} cells"
    )
    print(
        f"{counts[2]:,} hits, {counts[3]:,} candidate lines, {counts[4]:,} selections"
    )
