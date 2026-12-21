"""Exact finite identities in the angular third-moment argument.

Run python3 -IB check_angular.py with assertions enabled.
All cotangents are multiplied by a common square root for rational arithmetic.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import prod
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions.")


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def wedge(x, y):
    return x[0] * y[1] - x[1] * y[0]


def volume(mat):
    """Small square determinant by first-row expansion."""
    if not mat:
        return 1
    return sum(
        (-1) ** i * m * volume([r[:i] + r[i + 1 :] for r in mat[1:]])
        for i, m in enumerate(mat[0])
    )


def jacobians(rng, counts):
    for _ in range(512):
        a, b, c, d, ell, z, r = [rng.randrange(-20, 21) for _ in range(7)]
        # Two matrix rows applied to (a,b) and (c,d).
        J = [[a, b, 0, 0], [0, 0, a, b], [c, d, 0, 0], [0, 0, c, d]]
        assert abs(volume(J)) == (a * d - b * c) ** 2
        # (a,b,z,r) -> r(a,b,ell,z).
        J = [[r, 0, 0, a], [0, r, 0, b], [0, 0, 0, ell], [0, 0, r, z]]
        assert abs(volume(J)) == abs(ell * r**3)
        counts["pairs of Jacobians"] += 1


def moment_matrix(xs, w):
    return [
        [sum(c * x[i] * x[j] for x, c in zip(xs, w)) for j in range(2)]
        for i in range(2)
    ]


def adj_bilinear(mat, x, y):
    return (
        mat[1][1] * x[0] * y[0]
        - mat[0][1] * x[0] * y[1]
        - mat[1][0] * x[1] * y[0]
        + mat[0][0] * x[1] * y[1]
    )


def group(mat, xs, a, counts):
    d = volume(mat)
    assert d > 0 and mat[0][0] > 0
    n = len(xs)
    c = {
        (i, j): Q(adj_bilinear(mat, xs[i], xs[j]), wedge(xs[i], xs[j]))
        for i, j in permutations(range(n), 2)
    }
    assert all(c[i, j] == -c[j, i] for i, j in c)
    cross = 0
    for i, j, k in combinations(range(n), 3):
        assert c[i, j] * c[i, k] + c[j, i] * c[j, k] + c[k, i] * c[k, j] == -d
        cross += 2 * d * a[i] * a[j] * a[k]
        counts["cotangent triples"] += 1
    diagonal = sum(a[i] * a[j] ** 2 * c[i, j] ** 2 for i, j in c)
    square = sum(
        a[i] * sum(a[j] * c[i, j] for j in range(n) if j != i) ** 2 for i in range(n)
    )
    assert square == diagonal - cross >= 0
    counts["weighted group squares"] += 1
    return c


def geometry(rng, counts):
    for _ in range(300):
        n = rng.randrange(3, 10)
        xs = []
        while len(xs) < n:
            x = rng.randrange(-30, 31), rng.randrange(-30, 31)
            if x != (0, 0) and all(wedge(x, y) for y in xs):
                xs.append(x)
        a = [Q(rng.randrange(0, 9), rng.randrange(1, 7)) for _ in xs]
        w = [rng.randrange(1, 5) for _ in xs]
        mat = moment_matrix(xs, w)
        d = volume(mat)
        for y in xs + [(0, 0), (0, 1), (1, 0), (2, -5)]:
            lhs = sum(c * adj_bilinear(mat, x, y) ** 2 for x, c in zip(xs, w))
            rhs = d * sum(c * wedge(x, y) ** 2 for x, c in zip(xs, w))
            assert lhs == rhs
            counts["adjugate balances"] += 1
        c = group(mat, xs, a, counts)
        # An integral basis map on the plane, with either orientation.
        s = rng.choice((-1, 1))
        t = rng.randrange(-8, 9)
        ys = [(s * u + t * v, v) for u, v in xs]
        c1 = group(moment_matrix(ys, w), ys, a, counts)
        assert all(s * c[ij] == c1[ij] for ij in c)
        # Independent nonzero scales with the angular matrix fixed.
        ys = [
            tuple(k * b for b in x)
            for x, k in zip(xs, (rng.choice((-4, -1, 2, 3)) for _ in xs))
        ]
        c2 = group(mat, ys, a, counts)
        assert c == c2


def count_law(level, counts):
    """Finite probability profile with pair factorization and cubic excess."""
    p = Q(level, 7)
    law = Counter()
    # E n = E(n)_2 = 1 and E(n)_3 = 4.
    for n, mu in ((0, Q(1, 6)), (1, Q(4, 5)), (6, Q(1, 30))):
        bits = Counter()
        for a, b, c in product(range(7), repeat=3):
            key = tuple(int((a * i * i + b * i + c) % 7 < level) for i in range(n))
            bits[key] += 1
            law[n, sum(key)] += mu / 343
        for k in range(4):
            for idx in combinations(range(n), k):
                assert (
                    sum(v * prod(x[i] for i in idx) for x, v in bits.items())
                    == 343 * p**k
                )
                counts["conditional products"] += 1
    assert sum(law.values()) == 1
    return law


def profiles(counts):
    ps = (Q(2, 7), Q(4, 7), Q(1))
    laws = [count_law(level, counts) for level in (2, 4, 7)]
    joint = []
    for idx in product(*(p.items() for p in laws)):
        n, k = zip(*(x for x, v in idx))
        joint.append((n, k, prod(v for x, v in idx)))
    colors = [(0, 1, 0), (0, 0, 1), (1, 1, 1), (Q(1, 2), 1, Q(2, 3))]
    for f, g, h in product(colors, repeat=3):
        # Only the excess inside one color class survives subtraction.
        fg = tuple(a * b for a, b in zip(f, g))
        fh = tuple(a * b for a, b in zip(f, h))
        gh = tuple(a * b for a, b in zip(g, h))
        fgh = tuple(a * b for a, b in zip(fg, h))
        expectation = 0
        for n, k, w in joint:
            x, y, z = dot(k, f), dot(k, g), dot(k, h)
            expectation += w * (
                x * y * z
                - dot(k, fg) * z
                - dot(k, fh) * y
                - dot(k, gh) * x
                + 2 * dot(k, fgh)
            )
        D = expectation - dot(ps, f) * dot(ps, g) * dot(ps, h)
        assert D == 3 * sum(p**3 * a for p, a in zip(ps, fgh)) >= 0
        counts["mixed excess identities"] += 1
    for u in product(range(3), repeat=len(colors)):
        f = tuple(dot(u, c) for c in zip(*colors))
        t = dot(ps, f)
        d = 3 * sum((p * a) ** 3 for p, a in zip(ps, f))
        assert d <= 3 * t * sum(p * a**2 for p, a in zip(ps, f))
        realized = sum(w * (dot(k, f) - t) ** 3 for n, k, w in joint)
        conditional = sum(
            w * (sum(x * y * z for x, y, z in zip(n, ps, f)) - t) ** 3
            for n, k, w in joint
        )
        assert realized == d + sum(p * a**3 for p, a in zip(ps, f))
        assert conditional == d + sum((p * a) ** 3 for p, a in zip(ps, f))
        counts["conditional and realized cubic comparisons"] += 1


if __name__ == "__main__":
    counts = Counter()
    rng = Random(240719)
    jacobians(rng, counts)
    geometry(rng, counts)
    profiles(counts)
    for key, n in sorted(counts.items()):
        print(f"{n}  {key}")
