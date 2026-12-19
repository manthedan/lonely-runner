"""Exact kernel parametrizations, planar determinants and bounded hit fibers."""

from collections import Counter
from itertools import combinations, product
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions for the finite checks.")


def kernel(a, b, c):
    g = gcd(a, b)
    x = 0 if abs(b) == g else pow(a // g, -1, abs(b) // g)
    y = (g - a * x) // b
    assert a * x + b * y == g
    return ((b // g, -c * x), (-a // g, -c * y), (0, g))


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def cross(u, v, w):
    return det(v, w), det(w, u), det(u, v)


def test_kernel():
    cases = points = marginals = 0
    for a in product((-4, -3, -2, -1, 1, 2, 3, 4), repeat=3):
        if gcd(*a) > 1:
            continue
        U = kernel(*a)
        assert cross(*U) == tuple(-x for x in a)
        for m in (4, 6, 8, 9, 12):
            direct = {
                x
                for x in product(range(m), repeat=3)
                if sum(i * j for i, j in zip(a, x)) % m == 0
            }
            model = {
                tuple((s * c + t * d) % m for c, d in U)
                for s, t in product(range(m), repeat=2)
            }
            assert direct == model and len(model) == m * m
            for i in range(3):
                g = gcd(m, a[(i + 1) % 3], a[(i + 2) % 3])
                assert Counter(x[i] for x in model) == {
                    n: g * m for n in range(0, m, g)
                }
                marginals += 1
            cases += 1
            points += len(model)
    print("kernels", cases, "points", points, "marginals", marginals)


def det3(points):
    return sum(d * q[2] for d, q in zip(cross(*points), points))


def hit_vectors(L, M, D, u, v):
    for x in range(-L, L + 1):
        for y in range(-M, M + 1):
            if x < 0 or (x == 0 and y <= 0):
                continue
            m, e = divmod(x * u + y * v + D // 2, D)
            e -= D // 2
            assert x * u + y * v == D * m + e
            if abs(e) * L * M <= D:
                yield x, y, e, m


def test_hits():
    fibers = triples = bases = images = 0
    D = 23
    for L, M in ((4, 2), (5, 3), (8, 1), (4, 4)):
        N = L * M
        for u, v in product(range(D), repeat=2):
            hits = list(hit_vectors(L, M, D, u, v))
            fibers += 1
            basis = None
            for P in combinations(hits, 3):
                A = cross(*P)
                if not all(A):
                    continue
                triples += 1
                level = sum(a * q[3] for a, q in zip(A, P))
                assert det3(P) == -D * level
                g = gcd(*A)
                if abs(level) != g:
                    continue
                assert 3 * max(map(abs, A)) >= N * g
                if basis is None:
                    basis = P
            if basis is None:
                continue
            bases += 1
            p, q, r = basis
            seen = set()
            for h in hits:
                minors = det3((h, q, r)), det3((p, h, r)), det3((p, q, h))
                assert all(x % D == 0 and abs(x) <= 6 * D for x in minors)
                assert minors not in seen
                seen.add(minors)
                images += 1
    assert images > bases > 0
    print(
        "fibers",
        fibers,
        "transverse triples",
        triples,
        "bases",
        bases,
        "minor records",
        images,
    )


if __name__ == "__main__":
    test_kernel()
    test_hits()
