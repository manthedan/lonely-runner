"""Exact local checks for the intermediate pair argument."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, pairwise, product
from math import gcd, lcm


def height(x, y):
    return max(x, y) // gcd(x, y)


def grids():
    count = 0
    for b, n, v in product(range(1, 31), range(1, 19), range(1, 67)):
        ell = Q(max(v, 12 * b), gcd(v, b))
        assert ell / max(n, 12) <= height(v, b * n) <= ell * max(Q(1), Q(n, 12))
        count += 1
    for b, n, p, q in product(range(1, 19), repeat=4):
        if gcd(p, q) > 1 or b * n * p % q:
            continue
        step = b * p // gcd(b, q)
        z = b * n * p // q
        assert z % step == 0 and z // step <= n
        count += 1
    for x, y, z in product(range(1, 34), repeat=3):
        assert height(x, z) <= height(x, y) * height(y, z)
        count += 1
    for b, c, n, v in product(range(1, 20), repeat=4):
        q = gcd(b, c)
        assert Q(q, gcd(q, v)) * (b // q) >= Q(b, gcd(b, v))
        assert (
            Q(b, gcd(b, c * n, v)) >= Q(b, gcd(b, c * n)) >= Q(b, gcd(b, c) * gcd(b, n))
        )
        count += 1
    for i, j, k in product(range(1, 29), repeat=3):
        # The two numerator shifts under translation by gcd(Q,M_0)/Q.
        q = gcd(i, j)
        period = q // gcd(q, k)
        for a in (i, j):
            assert a % period == 0 and (a // period) % gcd(a, k) == 0
        count += 1
    print("height and period checks", count)


def score_checks():
    count = 0
    for x, z in product(range(39), repeat=2):
        m = x + z
        d = max(1, m - 2)
        if x:
            score = 3 * (x - 1) * (x - 2 + 2 * z) * min(1, Q(2, d))
            assert score >= 6 * (x - 2 + min(z, 1))
            assert max(0, x - 1) * min(1, Q(2, d)) <= 4
        if z and x >= 2:
            score = 3 * x * (x - 1) * min(1, Q(2, x))
            assert score == 6 * (x - 1)
            for b in (1, 2, 5, 11):
                if z <= b * x:
                    assert min(1, Q(2, x)) <= (1 + b) * min(1, Q(2, d))
                else:
                    assert score <= Q(6 * z, b)
        for k in (8, 9, 13, 71):
            assert max(0, m - 2) * min(1, Q(k, d)) <= k
        count += 1
    print("score rules", count)


def excess(t, h):
    return (t + h) ** 3 - t**3 - 6 * max(0, t - 1) * h


def algebra():
    # Homogenize to avoid any rounding.
    d = 25
    count = 0

    def f(t, h):
        return (t + h) ** 3 - t**3 - 6 * d * max(t - d, 0) * h

    for x in range(2 * d + 1):
        for a in range(2 * d - x + 1):
            m = x + a
            for r in range(2 * d - m + 1):
                w = x + r
                for s in range(2 * d - m - r + 1):
                    u = a + s
                    raw = (
                        w**3
                        + 3 * w * w * u
                        - 6 * d * r * max(0, m - d)
                        + 3 * r * a * a
                        - 6 * d * s * max(0, x - d)
                    )
                    extra = f(m, r) + s * (3 * w * w - 6 * d * max(0, x - d))
                    assert raw == x**3 + 3 * x * x * a + extra
                    assert extra + f(a, s) <= f(m, r + s)
                    assert f(m, r + 1) >= f(m, r)
                    count += 1
    assert excess(Q(5, 4), Q(1, 4)) * 4**3 == f_check(5, 1, 4)
    print("restoration identities", count)


def f_check(t, h, d):
    return 3 * h * (t * t - 2 * d * max(t - d, 0)) + 3 * t * h * h + h**3


def exact_records():
    # Enumerate intervals between consecutive hit boundaries on a circle.
    count = 0
    for speeds in ((2, 4, 6, 9, 10, 12, 15, 18), (3, 5, 6, 10, 12, 15, 20, 30)):
        for N in (8, 9, 11):
            scale = N * lcm(*speeds)
            ends = {0, scale}
            for v in speeds:
                radius = scale // (N * v)
                ends.update(
                    (n * (scale // v) + sgn * radius) % scale
                    for n in range(v)
                    for sgn in (-1, 1)
                )
            ends = sorted(ends)
            for left, right in pairwise(ends):
                t = left + right  # units of 1/(2*scale)
                hits = defaultdict(list)
                for v in speeds:
                    n = (t * v + scale) // (2 * scale)
                    if abs(t * v - 2 * scale * n) * N <= 2 * scale:
                        center = (n * (scale // v)) % scale
                        hits[center].append(v)
                assert all(
                    vals[0] == min(v for v in speeds if (v * center) % scale == 0)
                    for center, vals in hits.items()
                )
                if not hits:
                    continue
                # Group by prime divisibility, allowing several groups per side.
                for d in (2, 3, 4, 5, 6):
                    group = {v: (0 if v % d else 1 + v % 3) for v in speeds}
                    z = sum(group[vs[0]] != 0 for vs in hits.values())
                    x = len(hits) - z
                    first = {group[vs[0]] for vs in hits.values() if group[vs[0]]}
                    for vals in hits.values():
                        for v in vals[1:]:
                            h = height(v, vals[0])
                            assert h == v // gcd(v, vals[0])
                            assert ((t * v + scale) // (2 * scale)) % h == 0
                            if group[v] or group[vals[0]]:
                                continue
                            assert x >= 1
                            good = {i for i in first if (v + i) % 3}
                            assert int(z > 0) >= len(good) - len(
                                list(combinations(good, 2))
                            )
                            rest = [w[0] for w in hits.values() if w[0] != vals[0]]
                            assert sum(
                                not group[i] or not group[j]
                                for i in rest
                                for j in rest
                                if i != j
                            ) == (x - 1) * (x - 2 + 2 * z)
                    count += 1
    print("hit records", count)


if __name__ == "__main__":
    assert __debug__
    grids()
    score_checks()
    algebra()
    exact_records()
