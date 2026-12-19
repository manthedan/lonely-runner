"""Independent finite checks of the displacement and weight formulas."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


@cache
def units(q):
    return tuple(a for a in range(q) if gcd(a, q) == 1)


@cache
def primes(q):
    return tuple(p for p in range(2, q + 1) if q % p == 0 and len(units(p)) == p - 1)


def displacements(q, r):
    m = lcm(q, r)
    counts = Counter((m // r * b - m // q * a) % m for a in units(q) for b in units(r))
    unequal = primes(q * r // gcd(q, r) ** 2)
    eta = {1: Q(1)}
    for p in primes(m):
        if p in unequal:
            continue
        u, v = 1 - Q(1, (p - 1) ** 2), Q(p, p - 1)
        eta = {d * f: t * w for d, t in eta.items() for f, w in ((1, u), (p, v - u))}
    assert all(t >= 0 for t in eta.values())
    assert sum(t / d for d, t in eta.items()) == 1
    factor = prod(Q(p, p - 1) for p in unequal)
    phi = len(units(q)) * len(units(r))
    for c in range(m):
        weight = sum(t for d, t in eta.items() if c % d == 0)
        if any(c % p == 0 for p in unequal):
            weight = 0
        assert m * counts[c] == phi * factor * weight
    return counts


def values(q, scale, interval):
    """Counts on the open mesh cells by adding the circular arcs directly."""
    lo, hi = interval
    length, extra = divmod(hi - lo, scale)
    values = [length * len(units(q))] * scale
    for a in units(q):
        start = a * (scale // q) + lo
        for j in range(start, start + extra):
            values[j % scale] += 1
    assert sum(values) == (hi - lo) * len(units(q))
    return values


def overlap(left, right, shift):
    return max(0, min(left[1], right[1] + shift) - max(left[0], right[0] + shift))


def grid_test(q, r):
    counts = displacements(q, r)
    m = lcm(q, r)
    scale = 5 * m
    cases = [
        (0, 1),
        (-2, 2),
        (3, 8),
        (-7, -3),
        (-m, m),
        (0, scale + 3),
        (-2 * scale + 1, scale + 4),
    ]
    left = [values(q, scale, interval) for interval in cases]
    right = [values(r, scale, interval) for interval in cases]
    tests = 0
    for (i, x), (j, y) in product(enumerate(cases), repeat=2):
        direct = sum(u * v for u, v in zip(left[i], right[j], strict=True))
        lo = (x[0] - y[1]) // 5
        hi = (x[1] - y[0]) // 5
        terms = [(c, overlap(x, y, 5 * c)) for c in range(lo, hi + 1) if c]
        same = int(q == r) * len(units(q)) * overlap(x, y, 0)
        assert direct == same + sum(counts[c % m] * t for c, t in terms)
        a, b = max(map(abs, x)), max(map(abs, y))
        if max(a, b) * 2 <= 5:
            assert direct == same
        for d in {1, 2, 3, 5, q, r, m}:
            total = sum(t for c, t in terms if c % d == 0)
            area = (x[1] - x[0]) * (y[1] - y[0])
            assert abs(5 * d * total - area) <= 6 * 5 * d * min(a, b)
            assert 5 * d * total <= 8 * a * b
            tests += 1
    return len(cases) ** 2, tests


def quantiles(grid, w):
    mass = sum(a * s for a, s in grid)
    assert mass > 0 and sum(a for a, _ in grid) <= w
    used = Q(0)
    out = []
    for a, s in sorted(grid, key=lambda item: item[1]):
        portion = Q(a * s, mass)
        used += portion
        assert used * mass <= s * w
        out.append((portion, used, s))
    assert used == 1
    return Q(mass, w), out


def pair_test(q, r):
    w = 16
    grids = [
        [(1, Q(1, d)), (2, Q(d + 1, 13)), (d % 6 + 1, Q(2, d + 1))] for d in (q, r)
    ]
    (m1, first), (m2, second) = (quantiles(g, w) for g in grids)
    tests = 0
    for y in (1, 2, 4, 8, 16, 32, 128):
        m = lcm(q, r)
        direct = sum(
            a * s * b * t for (a, s), (b, t) in product(*grids) if m * max(s, t) <= y
        )
        count = Q(0)
        for (p1, u, s), (p2, v, t) in product(first, second):
            if m * max(s, t) <= y:
                count += p1 * p2
                assert min(u, v) * m * max(m1, m2) <= y
        assert direct == w**2 * m1 * m2 * count
        tests += 1
    return tests


if __name__ == "__main__":
    total = compared = sums = quantile_tests = 0
    for q, r in product(range(1, 19), repeat=2):
        n, t = grid_test(q, r)
        total += lcm(q, r)
        compared += n
        sums += t
        quantile_tests += pair_test(q, r)
    print("CRT residue counts", total)
    print("Integral comparisons", compared)
    print("Nonzero displacement bounds", sums)
    print("Weighted quantile comparisons", quantile_tests)
