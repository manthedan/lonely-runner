"""Finite checks of pairing identities, cap transfer and exponent windows."""

from collections import Counter, defaultdict
from itertools import product
from math import isqrt
from random import Random


def check_window(unit, mu, beta, small, lower, upper, ceiling):
    """tau is the midpoint of the supplied interval, scaled by two."""
    assert lower < upper
    tau = lower + upper
    assert tau < 2 * min(beta, ceiling)
    # The right side is convex in f, so its maximum is at an endpoint.
    for f in (0, small):
        rhs = unit + f + max(0, 4 * beta - tau - 2 * f - mu)
        assert 4 * beta - tau > 2 * rhs
    assert max(tau, 4 * small) < 2 * beta


def exponent_grids():
    counts = Counter()
    for n in (15, 20, 29, 36):
        for a in range(3 * n // 4 + 1, n + 1):
            for m in range(5 * n // 2 + 1, 2 * a + n + 1):
                cap = 2 * a + n - m
                for g, v in product(range(cap + 1), repeat=2):
                    if abs(g - v) > n - a:
                        continue
                    pi, nu = a - g, a - v
                    assert 2 * min(pi, nu) > n
                    for f in range(v + 1):
                        if not g:
                            continue
                        beta = a + g - f
                        assert beta < m - n
                        next_g = beta - nu
                        assert next_g == g + v - f
                        for h in range(g + 1):
                            increase = next_g - h
                            assert increase >= v - f
                            if increase:
                                steps = max(1, (n - beta) // increase + 1)
                                assert beta + steps * increase > n
                            counts["iteration"] += 1
                    for h in range(g + 1):
                        height = pi + h
                        lo = max(0, 2 * height + n - m)
                        hi = height + pi - n
                        check_window(n, m, height, h, lo, hi, min(height, pi))
                        counts["difference"] += 1
                    if g == 0:
                        continue
                    for u in range(cap + 1):
                        if max(g, v, u) - min(g, v, u) > n - a:
                            continue
                        for h in range(1, g + 1):
                            if u + 2 * v <= cap + h:
                                continue
                            if h < g and u + 2 * v > cap + g:
                                continue
                            height = a - v + h
                            assert height <= n
                            lo = max(u, 2 * height + n - m)
                            hi = min(u + h, 2 * height - n - h)
                            check_window(n, m, height, h, lo, hi, u + h)
                            counts["determinant" if h == g else "residual"] += 1

                        small, mid, big = sorted((g, v, u))
                        if small and 2 * big + mid - small > cap:
                            continue
                        if small:
                            assert 2 * (a - big) >= m - n
                        else:
                            assert big <= min(cap, n - a)
                        assert 3 * (a - big) >= 2 * m - 3 * n > 2 * n
                        assert 4 * big < n
                        counts["prime"] += 1
    return counts


def divisors(n):
    return {j for d in range(1, isqrt(n) + 1) if n % d == 0 for j in (d, n // d)}


def weighted_pairing():
    """Use integer weights and a common scaling constant for each old cap."""
    rng = Random(72131)
    total = 0
    for _ in range(70):
        groups = defaultdict(list)
        left = Counter()
        right = Counter()
        for _ in range(190):
            y, z = rng.randrange(11), rng.randrange(8)
            p, b, s, w = (
                rng.randrange(1, 7),
                rng.randrange(1, 22),
                rng.randrange(1, 9),
                rng.randrange(1, 18),
            )
            groups[y, p].append((z, b, s, w))
            for d in divisors(p * s):
                left[y, d] += w
            for d in divisors(b):
                right[z, d] += w
        cap_l = max(d * w for (_, d), w in left.items())
        cap_r = max(d * w for (_, d), w in right.items())
        new = Counter()
        for (_, p), edges in groups.items():
            for e1, e2 in product(edges, repeat=2):
                z1, b1, _, w1 = e1
                _, _, s2, w2 = e2
                for d in divisors(b1 * s2):
                    new[z1, d] += p * w1 * w2
        for (_, d), weight in new.items():
            assert d * weight <= cap_l * cap_r * len(divisors(d))
            total += 1
    return total


def congruence_examples():
    rng = Random(64892)
    counts = Counter()
    for _ in range(2500):
        x = rng.choice((101, 103, 107, 109))
        y = rng.randrange(11, 103)
        d, b = rng.randrange(2, 47), rng.randrange(1, 13)
        rows = []
        for _ in range(9):
            s, t = rng.randrange(1, 25), rng.randrange(1, 27)
            a = (-b * t * y * pow(x, -1, d * s)) % (d * s) - d * s * (
                1 + b * t * y // x
            )
            z = -(a * x + b * t * y) // (d * s)
            assert z > 0 and a * x + b * t * y + d * s * z == 0
            rows.append((a, t, s, z))
        p = rng.choice((3, 5, 7))
        if d % p == 0:
            continue
        bins = defaultdict(list)
        for a, t, s, z in rows:
            if t % p:
                bins[a * pow(t, -1, p) % p].append((a, t, s, z))
        n = sum(map(len, bins.values()))
        assert p * sum(len(group) ** 2 for group in bins.values()) >= n * n
        for group in bins.values():
            for first, second in product(group, repeat=2):
                a, t, s, z = first
                u, v, j, w = second
                assert (a * v - u * t) % (p * d) == 0
                k = (a * v - u * t) // d
                assert k * x + v * s * z - t * j * w == 0
                if k == 0:
                    assert s * z * v == t * j * w
                counts[k == 0] += 1
    return counts


if __name__ == "__main__":
    assert __debug__
    print("Exponent checks", dict(sorted(exponent_grids().items())))
    print("Projected caps", weighted_pairing())
    print("Pairs by zero determinant", dict(sorted(congruence_examples().items())))
