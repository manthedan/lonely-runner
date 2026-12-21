"""Integer normalization, retained minors and the cyclic pair quotient."""

from itertools import combinations, product
from math import gcd, lcm


def minors(x, y):
    return tuple(x[i] * y[j] - x[j] * y[i] for i, j in [(1, 2), (2, 0), (0, 1)])


def egcd(a, b):
    if b == 0:
        return a, 1, 0
    h, s, t = egcd(b, a % b)
    return h, t, s - (a // b) * t


def normalized_coordinates(u, v, idx):
    h, s, t = egcd(u[0], u[1])
    g, p, r = egcd(h, u[2])
    assert p * (s * u[0] + t * u[1]) + r * u[2] == g
    assert idx % g == 0
    d = idx // g
    b = (p * (s * v[0] + t * v[1]) + r * v[2]) % d
    U = tuple(j // g for j in u)
    V = tuple((k - b * j) // d for j, k in zip(U, v))
    assert tuple(g * j for j in U) == u
    assert tuple(b * j + d * k for j, k in zip(U, V)) == v
    assert gcd(*minors(U, V)) == 1
    return U, V


def check_triangles():
    checked = common = changed = paired = both = 0
    denominators = [(1, 1, 1), (6, 10, 21), (4, 12, 9), (6, 5, 7), (16, 8, 14)]
    numerators = [(1, 1, 1), (1, -1, 3), (-5, 7, 9), (6, -1, 0)]
    for raw in combinations(range(1, 33), 3):
        G = gcd(*raw)
        x0 = tuple(x // G for x in raw)
        ds = tuple(gcd(x0[i], x0[j]) for i, j in [(1, 2), (2, 0), (0, 1)])
        f = ds[0] * ds[1] * ds[2]
        x = tuple(a * d // f for a, d in zip(x0, ds))
        assert all(a * f == b * d for a, b, d in zip(x, x0, ds))
        assert all(gcd(a, b) == 1 for a, b in combinations(x, 2))
        for n, m in product(numerators, denominators):
            M = lcm(*m)
            v0 = tuple(a * (M // b) for a, b in zip(n, m))
            abc = minors(x, v0)
            if not all(abc):
                continue
            A = tuple(a // gcd(*abc) for a in abc)
            initial = tuple(a * d for a, d in zip(A, ds))
            if gcd(*initial) > 1:
                continue
            assert sum(a * b for a, b in zip(initial, raw)) == 0
            assert sum(a * b for a, b in zip(A, v0)) == 0
            den = tuple(b // gcd(a, b) for a, b in zip(n, m))
            L = lcm(*(gcd(a, b) for a, b in combinations(den, 2)))
            e = tuple(b // gcd(L, b) for b in den)
            assert all(gcd(i, j) == 1 for i, j in combinations(e, 2))
            assert all(a % b == 0 for a, b in zip(A, e))
            u = tuple(i * j for i, j in zip(e, x))
            v = tuple(L * i * j // k for i, j, k in zip(n, e, m))
            assert all(gcd(i, j) == 1 for i, j in zip(e, v))
            assert all(
                gcd(u[i], v[i], u[j], v[j]) == 1 for i, j in combinations(range(3), 2)
            )
            idx = gcd(*minors(u, v))
            U, V = normalized_coordinates(u, v, idx)
            B = minors(U, V)
            assert tuple(i * j for i, j in zip(B, e)) == A
            assert tuple(i * j * d for i, j, d in zip(B, e, ds)) == initial
            checked += 1
            common += G > 1
            changed += L > 1
            paired += f > 1
            both += min(f, L, idx, max(e)) > 1
    assert min(common, changed, paired, both) > 0
    print(
        "primitive, common, denominators, pair factors, combined",
        checked,
        common,
        changed,
        paired,
        both,
    )


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def check_quotients():
    checked = adaptive = comparisons = 0
    square = list(product(range(-4, 5), repeat=2))
    for x, y in combinations(square, 2):
        m = abs(det(x, y))
        if not m or gcd(*x, *y) != 1:
            continue
        r = next(i for i in range(m) if gcd(m, x[0] + i * y[0], x[1] + i * y[1]) == 1)
        checked += 1
        adaptive += r > 1
        seen = {}
        for z in square:
            j = det(x, z) + r * det(y, z)
            index = gcd(m, det(x, z), det(y, z))
            assert gcd(m, j) == index
            if index in seen:
                previous = seen[index]
                assert abs(det(previous, z)) % index == 0
            seen[index] = z
            comparisons += 1
    assert adaptive > 0
    print(
        "cyclic pairs, shifts above one, third points", checked, adaptive, comparisons
    )


if __name__ == "__main__":
    check_triangles()
    check_quotients()
