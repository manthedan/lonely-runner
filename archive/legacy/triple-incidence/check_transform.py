"""Exact tests of mixed columns, contents, and the normalized displacement."""

from collections import Counter
from itertools import product
from math import gcd


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return tuple(a[i - 2] * b[i - 1] - b[i - 2] * a[i - 1] for i in range(3))


def primitive(v):
    g = gcd(*v)
    return tuple(x // g for x in v)


def transform(matrix, v):
    return tuple(dot(row, v) for row in matrix)


def displacements(v, n, a):
    G = gcd(*v)
    A = cross(primitive(v), n)
    k = gcd(*A)
    assert k > 0
    assert abs(dot(A, a)) == k * dot(a, a)
    passed = 0
    for i in range(3):
        u = gcd(v[i - 2], v[i - 1]) // G
        assert a[i] % u == 0
        d = abs(v[i - 2] * n[i - 1] - v[i - 1] * n[i - 2]) // (G * u)
        assert d == k * abs(a[i]) // u
        passed += 1
    return passed


def mixed():
    pairs = [
        ((35, 70, 112), (1, 3, 4)),
        ((3, 101, 5023), (-3, 34, 6)),
        ((-63, 123, 455), (4, -8, 61)),
        ((14, -22, 33), (100, 4, 27)),
    ]
    matrices = cases = disp = 0
    for flat in product(range(-1, 2), repeat=9):
        U = (flat[:3], flat[3:6], flat[6:])
        cofs = [cross(U[i - 2], U[i - 1]) for i in range(3)]
        determinant = dot(U[0], cofs[0])
        if not determinant:
            continue
        matrices += 1
        for v, n in pairs:
            a = primitive(cross(v, n))
            V = transform(U, v)
            b = transform(U, n)
            c = transform(cofs, a)
            assert transform(zip(*U), c) == tuple(determinant * x for x in a)
            assert determinant % gcd(*c) == 0
            assert dot(c, V) == dot(c, b) == 0
            assert gcd(*V) % gcd(*v) == 0
            assert determinant % (gcd(*V) // gcd(*v)) == 0
            if all(c) and all(V):
                disp += displacements(V, b, primitive(c))
            cases += 1
    print(
        "Invertible matrices", matrices, "mixed triples", cases, "displacements", disp
    )


def projections():
    # For primitive V, one row produces every output equally often modulo m.
    # Also verify the conditional estimate on a box with incomplete periods.
    checks = 0
    for v in [(6, 10, 15), (-2, 9, 18), (0, -1, 7), (0, 25, -16)]:
        for m in range(2, 23):
            row = Counter(dot(v, x) % m for x in product(range(m), repeat=3))
            assert all(row[b] == m**2 for b in range(m))
            checks += m
            if any(gcd(t, m) == 1 for t in v):
                for L in range(1, 8):
                    s = 2 * L + 1
                    row = Counter(
                        dot(v, x) % m for x in product(range(-L, L + 1), repeat=3)
                    )
                    assert all(m * row[b] <= s**3 + m * s**2 for b in range(m))
                    checks += m
    print("Complete and incomplete residue counts", checks)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    mixed()
    projections()
