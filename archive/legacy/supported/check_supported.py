"""Finite diagnostics for the supported three-color theorem. No packages needed."""

from collections import Counter
from itertools import product
from math import gcd

UNIT = 36


def split(n, a, b):
    """Find a proper decomposition using multiples of (a,b) mod n."""
    for k in range(2, n // gcd(a, b, n)):
        x, y = k * a % n, k * b % n
        if x <= a and y <= b:
            assert (x, y) != (0, 0) and (x, y) != (a, b)
            return x, y
    raise AssertionError((n, a, b))


def rectangles():
    checks = Counter()
    for n in range(2, 66):
        for a, b in product(range(1, n), repeat=2):
            if a + b > n:
                split(n, a, b)
                checks["splits"] += 1
        for k in range(n):
            if gcd(n, k * (k - 1)) != 1:
                continue
            # Lattice i = k j mod n, with primitive axes and diagonal.
            points = [(j * k % n, j) for j in range(1, n)]
            for s0, t in points:
                s = s0 if s0 > t else s0 + n
                assert 0 < s - t < n
                if s > n:
                    x, y = split(n, s - t, t)
                    assert 0 < x < s - t and 0 < y < t
                    assert (x + y - k * y) % n == 0
                    assert min(x + y, s - x - y) < n
                    checks["diagonal splits"] += 1
                # c=floor(nC). Test every nontrivial rectangle parameter,
                # with no rounding of the strip endpoints in our favor.
                for c in range(max(s - n, 0), min(t - 1, s + t - n)):
                    a, b = s - c - 1, t - c - 1
                    assert a >= 1 and b >= 1
                    assert any(
                        i <= s and j <= t and -b <= i - j <= a and i + j <= n + c
                        for i, j in points
                    )
                    checks["rectangles"] += 1
    return checks


def feasible(s, t, a, b, c):
    """Half-open image with axis lengths a,b and diagonal length c."""
    return 0 <= s < a + c and 0 <= t < b + c and -b < s - t < a


def cheap(s, t, a, b, c, d, e):
    if not feasible(s, t, a, b, c):
        return False
    z = min(s, t, c)
    scaled = e * (s - z) + d * (t - z) + d * e * z
    bound = UNIT * d * e
    # Each length unit along the diagonal strictly reduces the cost
    # because min(d,e)=1. Its upper endpoint is excluded.
    return scaled < bound or (scaled == bound and z < c)


def faces():
    checks = Counter()
    u = UNIT
    for d, e in product(range(1, 7), repeat=2):
        if min(d, e) != 1:
            continue
        for alpha, beta, c in product(range(3, u, 3), repeat=3):
            a, b = d * alpha, e * beta
            if max(a, b) > 2 * u:
                continue
            heavy = alpha + beta + c > 2 * u
            if e == 1:
                for t in range(u // 3, 2 * u, u // 3):
                    if t % u == 0:
                        continue
                    for delta in range(-u, 3 * u, u):
                        s = t + delta
                        if not feasible(s, t, a, b, c // 3):
                            continue
                        assert s >= t and 0 < t < u
                        assert cheap(u // 3, u // 3, a, b, c, d, e)
                        if heavy:
                            assert feasible(u, u, a, b, c)
                        checks["diagonal thirds"] += 1
            if d % 3 == 0 or 3 * a > 2 * u:
                continue
            for k, level in product((1, 2, 4, 5), (1, 2, 3)):
                s, t = k * u // 3, level * u
                if not feasible(s, t, a // 3, b, c):
                    continue
                checks["ray thirds"] += 1
                assert 1 <= k <= 2 and 1 <= level <= 2
                if level == 2:
                    assert d == 1 and e >= 2 and b > t - s
                    assert cheap(s, u, a, b, c, d, e)
                    if heavy:
                        if k == 1:
                            assert cheap(2 * s, u, a, b, c, d, e)
                            assert 2 * t - u == 3 * u
                        else:
                            assert a + c - s <= u
                    continue
                if cheap(s, u, a, b, c, d, e):
                    continue
                if heavy:
                    assert k == 2
                    assert cheap(u // 3, u, a, b, c, d, e)
                    assert a + c - u // 3 <= u
                    checks["heavy ray exclusions"] += 1
                    continue
                eta = 3 * (s - c)
                assert 0 <= eta < a and b + c > u
                assert 3 * a - eta + k * (b - u + c) > alpha + beta + c - u
                checks["reserved widths"] += 1
    return checks


def removals():
    checks = Counter()
    u = UNIT
    for d, alpha, b, c in product(range(1, 7), *[range(3, u, 3)] * 3):
        a = d * alpha
        if a > 2 * u:
            continue
        if a > u and 3 * (b + c) > u:
            assert cheap(2 * u // 3, u // 3, a, b, c, d, 1)
            checks["first third"] += 1
        if a > u and 3 * (b + c) <= u:
            for s, t in product(range(1, a + c), range(1, b + c)):
                if s % u == 0 or not feasible(s, t, a, b, c):
                    continue
                s0 = s % u
                r = s0 if s0 > t - b else u + s0
                assert cheap(r, t, a, b, c, d, 1)
                checks["small heights"] += 1
        if alpha + b + c <= 2 * u or a + c > 2 * u:
            continue
        for s, t in product(range(1, a + c), range(1, b + c)):
            if not cheap(s, t, a, b, c, d, 1):
                continue
            if t >= b + c - u:
                assert b + c - t <= u
            elif s <= t:
                assert s <= t < c and b + c - u < u
            else:
                removed = max(s - t, a + c - u - t)
                assert 0 < removed < a and d * t + removed <= d * u
                assert a + c - removed - t <= u
            checks["heavy removals"] += 1
    return checks


if __name__ == "__main__":
    for group in (rectangles, faces, removals):
        print(group.__name__, dict(group()))
