"""Exact finite tests of the step-separation arguments."""

from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import gcd, lcm, prod


def ratios(a):
    return (
        [Q(max(x, y), min(x, y)) for x, y in combinations_with_replacement(a, 2)]
        + [Q(gcd(x, y), gcd(*a)) for x, y in combinations_with_replacement(a, 2)]
        + [Q(x, gcd(x, y)) for x in a for y in a]
    )


def scales():
    count = 0
    for a in combinations_with_replacement(range(1, 19), 3):
        g = gcd(*a)
        before = ratios(a)
        for x in a:
            assert x // g == lcm(*(x // gcd(x, y) for y in a))
        for G in (1, 2, 3, 6, 8, 14, 18, 45):
            d = tuple(G // gcd(x, G) for x in a)
            b = tuple(x // gcd(x, G) for x in a)
            assert gcd(*(x * y for x, y in zip(a, d))) == G * gcd(*b)
            assert G * gcd(*b) % g == 0
            assert prod(d) % (G * gcd(*b) // g) == 0
            assert all(
                r <= s * prod(d) and s <= r * prod(d) for r, s in zip(before, ratios(b))
            )
            count += 1
    return count


def split(rows, D):
    x, y, _ = sorted(rows, reverse=True)
    if x >= D * y:
        return 1
    if any(
        gcd(v, w) >= D * gcd(*rows)
        for v, w in combinations_with_replacement(rows, 2)
        if v != w
    ):
        return 2
    if len(set(rows)) == 2:
        repeat = next(a for a in rows if rows.count(a) == 2)
        if repeat >= D * gcd(*rows):
            return 2
    return 3


def separation():
    counts = [0] * 4
    for rows in combinations_with_replacement(range(1, 91), 3):
        if len(set(rows)) < 2:
            continue
        H = min(max(x, y) // gcd(x, y) for x in rows for y in rows if x != y)
        for D in (2, 3, 4, 5):
            if H < D * D:
                continue
            k = split(rows, D)
            counts[k] += 1
            if k == 3:
                assert len(set(rows)) == 3
                x, y, z = sorted((a // gcd(*rows) for a in rows), reverse=True)
                assert x < D * y and x >= H
                assert max(gcd(x, y), gcd(x, z), gcd(y, z)) < D
    return counts[1:]


def extra(x, r):
    return (x + r) ** 3 - x**3 - 6 * max(x - 1, 0) * r


def cubic():
    count = 0
    for i, j, k, l in product(range(17), repeat=4):
        if i + j + k + l > 16:
            continue
        x, r, y, s = (Q(n, 8) for n in (i, j, k, l))
        assert extra(x, r) + extra(y, s) <= extra(x + y, r + s)
        count += 1
    for n in range(3, 65):
        for m in range(3, n + 1):
            for cap in (8, 11, 15):

                def score(u, cap=cap):
                    return min(Q(1), Q(cap, u - 2))

                assert score(n) <= score(m)
                assert m * (m - 1) * (m - 2) * score(m) <= n * (n - 1) * (
                    n - 2
                ) * score(n)
                count += 1
    return count


if __name__ == "__main__":
    print(scales(), "changes of scale")
    print(*separation(), "products in the two direct cases and the residual case")
    print(cubic(), "cubic comparisons")
