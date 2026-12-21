"""Exact numerical margins and local checks for proper cubes."""

from collections import Counter
from fractions import Fraction as Q
from math import gcd

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")


def margins():
    k = 10**12
    l = 10**5
    # For K >= k the estimates below substitute upper bounds for 1/K
    # and lower bounds for H >= h. The windows contain integer points.
    h = k // 10 - 1
    inv = Q(1, k)
    kh = Q(1001, 100)
    assert 10 / (1 - 10 * inv) <= kh
    all_totals = Q(2, 3) - kh / 1000
    assert all_totals > Q(65, 100)
    assert all_totals - Q(1, 2) - Q(1, 2 * h) > Q(15, 100)
    removed = inv + Q(2, 1000) / (1 - 4 * inv)
    assert removed < Q(3, 1000)
    assert Q(29, 15) - inv - removed > 1
    # The small order contradiction.
    assert Q(1, 6) - Q(5, 3 * 30) >= Q(1, 12)
    assert 2 * inv / 3 + Q(1, 600) + Q(1, 1000) < Q(1, 12)
    assert Q(3, 5) + kh / 300 + Q(4, 3 * h) < Q(65, 100)
    # In the other case K^2 < 100 T / 3.
    assert Q(100, 3) + Q(100, 30) + Q(100, 3) * inv < 38
    assert Q(1, 3) - (34 + 8 * 38) * inv > Q(33, 100)
    # g=3 cos θ−3 cos 2θ+cos 3θ. Check the factorization in cos θ.
    g = (3, 0, -6, 4)
    product = [0] * 4
    for i, z in enumerate((-2, -4)):
        for j, y in enumerate((1, -2, 1)):
            product[i + j] += z * y
    assert (1 - g[0], -g[1], -g[2], -g[3]) == tuple(product)
    # Use pi < 22/7.
    assert (3 + 12 * Q(22, 7)) * Q(25, 6) < 1800 * Q(33, 100) ** 2
    assert Q(15, 100) / 1800 == Q(1, 12000)
    assert h >= l * l and k // 100 >= l * l
    assert Q(l, 24000) > 4 and 1 + Q(1, 3) < 2
    assert Q(29, 30) ** 2 > Q(1, 2)
    # Complete periods and the small displacement across the arc.
    assert Q(3 * k, 16 * l) * Q(29, 30) > 2
    assert Q(1, 6) - Q(1, 3 * k) - Q(1, 3 * k) > Q(1, 12)
    assert 3 * k > 384 * l
    assert Q(29, 30) - Q(1, 2) > Q(1, 3)
    assert Q(2, 3) + Q(3, 3000) < 1
    print("Numerical margins and the trigonometric identity passed.")


def check_links():
    count = pairs = proper = 0
    for m in range(2, 26):
        r = (m - 1) // 2
        for mask in range(1 << r):
            v = {
                s * i % m
                for i in range(1, r + 1)
                if (mask >> (i - 1)) & 1
                for s in (1, -1)
            }
            assert 0 not in v and (m % 2 or m // 2 not in v)
            count += 1
            preimages = Counter()
            for x in v:
                bad = 0
                for y in v:
                    z = (-x - y) % m
                    if z not in v:
                        continue
                    pairs += 1
                    abc = (x, y, z) if x + y + z == m else (m - x, m - y, m - z)
                    a, b, c = abc
                    assert a + b + c == m
                    sums = {a, b, c, a + b, b + c, c + a, m}
                    assert sums - {m} <= v
                    improper = x == y or (2 * x + y) % m == 0 or (x + 2 * y) % m == 0
                    assert (len(sums) < 7) == improper
                    if improper:
                        bad += 1
                    else:
                        preimages[abc] += 1
                assert bad <= 4
            assert all(k == 2 for k in preimages.values())
            proper += len(preimages)
    assert (count, pairs, proper) == (12285, 765948, 287592)
    print(count, "links,", pairs, "pairs and", proper, "ordered proper triples passed.")


def check_quotients():
    num = 0
    for d in range(2, 100, 3):
        c = (d + 1) // 3
        for u in range(1, d):
            if gcd(u, d) != 1:
                continue
            s = {i for i in range(d) if d < 3 * ((u * i) % d) < 2 * d}
            assert len(s) == c
            assert {x - y if x >= y else x - y + d for x in s for y in s} == set(
                range(d)
            ) - s
            for b in range(1, d):
                if d % b:
                    continue
                hits = Counter(x % b for x in s)
                assert 2 * max(hits.values()) <= d // b
                num += 1
    print(num, "quotient projections passed.")


if __name__ == "__main__":
    margins()
    check_links()
    check_quotients()
