"""Exact small tests of numerator classes, kernel phases and lattice indices."""

from collections import Counter, defaultdict
from itertools import product
from math import gcd


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    x, y, z = a
    u, v, w = b
    return (y * w - z * v, z * u - x * w, x * v - y * u)


def scale(b, m, d):
    return tuple((x * b) % d for x in m)


def kernel_check(m, vals, g, d, modulus, period):
    """G=g, q=modulus and M=period, grouping phases before normalization."""
    # Each entry of poly has frequency D_m(x)+jG and phase -j*b_0/d.
    poly = defaultdict(Counter)
    for val in vals:
        for j in range(1, period + 1):
            poly[val + j * g][(-j) % d] += 1
    coeff = Counter()
    for row in poly.values():
        for (i, a), (j, b) in product(row.items(), repeat=2):
            coeff[(i - j) % d] += a * b
    target = Counter()
    for v, v2 in product(vals, repeat=2):
        lag, rem = divmod(v - v2, g)
        if rem == 0 and abs(lag) < period:
            target[lag % d] += period - abs(lag)
    assert coeff == target
    # H chosen from the signed triple, L=4*period, B>=1. Check both
    # at the short input width 2GM and the coarser admissible qHL.
    H = max(map(abs, m))
    L = 4 * period
    assert 2 * g * period <= modulus * H * L

    # Verify the J bound even with 2GM replacing qHL.
    qhl = modulus * H * L
    for width in {2 * g * period, qhl}:
        J = max(
            sum(v <= w <= v + width and (w - v) % g == 0 for w in vals) for v in vals
        )
        assert sum(coeff.values()) <= period * len(vals) * J
    return sum(c for i, c in coeff.items() if i != 0)


def check():
    classes = no_unit = integrals = shifted = indices = equal = 0
    tests = [(1, -1, 1), (2, -3, 2), (2, 3, -5), (-3, 1, 3), (2, 4, -3)]
    labels = list(product([1, 5, 11], [3, 8], [2, 7]))
    for g, d in product(range(1, 7), [1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 30]):
        q = g * d
        for m in tests:
            assert gcd(*m) == 1
            vecs = {scale(b, m, d) for b in range(d)}
            assert len(vecs) == d
            no_unit += int(all(gcd(x, d) > 1 for x in m))
            for b in range(q):
                b0 = b % d
                assert scale(b, m, d) == scale(b0, m, d)
                assert g * (b - b0) % q == 0
                classes += 1
            vals = [dot(m, x) for x in labels]
            for period in (1, 2, 5, 9):
                shifted += kernel_check(m, vals, g, d, q, period)
                integrals += 1

            # Count solutions by enumerating m mod d and all lifts mod q.
            for w in ((2, -4, 6), (1, 3, 2), (-1, 0, 4)):
                targets = Counter((-dot(v, w)) % g for v in vecs)
                good = sum(
                    targets[(d * dot(w, k)) % g] for k in product(range(g), repeat=3)
                )
                assert good > 0 and q**3 % good == 0
                index = q**3 // good
                assert index * gcd(g, *(d * x for x in w)) >= g * d * d
                if gcd(g, d) == gcd(g, *w) == 1:
                    assert index == g * d * d
                    equal += 1
                indices += 1
    areas = high = 0
    for d, m in product(range(1, 20), tests):
        for t in range(d):
            for delta in product(range(-1, 2), repeat=3):
                other = tuple(t * x + d * y for x, y in zip(m, delta))
                v = cross(m, other)
                content = gcd(*v)
                if not content:
                    continue
                assert content % d == 0
                primitive = tuple(x // content for x in v)
                assert gcd(*primitive) == 1
                assert dot(m, primitive) == dot(other, primitive) == 0
                high += int(content > d)
                areas += 1
    assert min(classes, no_unit, integrals, shifted, indices, equal, areas, high) > 0
    print("numerators no_unit kernels shifted", classes, no_unit, integrals, shifted)
    print("indices coprime cross extra_content", indices, equal, areas, high)


if __name__ == "__main__":
    check()
