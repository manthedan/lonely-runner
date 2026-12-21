"""Integer and rational identities in the triple score reduction."""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd


def grids():
    count = 0
    for d, B, C in product([3, 14, 2**110 * 15], range(1, 10), range(1, 10)):
        if C > B or gcd(B, C) > 1:
            continue
        for m, n, t in product(range(1, 9), range(1, 8), range(1, 24)):
            x = t * d // gcd(d, 12)
            y, z = d * B * m, d * C * n
            g = gcd(x, d)
            r = d // g
            G = gcd(x, y, z)
            w, b, c = x // g, r * B, r * C
            assert (gcd(y, z) // G) % r == 0 and G % g == 0
            assert gcd(y, z) // d <= gcd(B, n) * gcd(C, m) * gcd(m, n)
            assert gcd(b, c) == r
            assert gcd(w, b * c) <= gcd(x, y) // g * (gcd(x, z) // g)
            assert (w * g, g * b * m, g * c * n) == (x, y, z)
            assert (d * B // gcd(d * B, G)) * (G // g) >= b
            assert max(x, y, z) // G * G == g * max(w, b * m, c * n)
            count += 1
    return count


def relations():
    count = lines = 0
    for X, Y, Z in product(range(1, 14), repeat=3):
        if gcd(X, Y, Z) != 1:
            continue
        for G in [1, 8, 3**55 * 10]:
            x, y, z = G * X, G * Y, G * Z
            for q in range(1, 4 * Z + 1):
                if z % q:
                    continue
                c = q // gcd(q, G)
                assert gcd(q, x, y) == gcd(q, G) and Z % c == 0
                assert gcd(c, X, Y) == 1
                count += 1
        for a, d in product(range(1, 7), range(-6, 7)):
            if not d or not (a * X + d * Y) or (a * X + d * Y) % Z:
                continue
            f = -(a * X + d * Y) // Z
            if gcd(a, d, f) != 1:
                continue
            r = gcd(a, d)
            assert Z % r == 0
            for u, v in product(range(4), repeat=2):
                if (a * u + d * v) % f:
                    continue
                k = -(a * u + d * v) // f
                assert k % r == 0
                normal = (Y * k - Z * v, Z * u - X * k, X * v - Y * u)
                ell = normal[0] // a
                assert normal == (ell * a, ell * d, ell * f)
                lines += 1
    return count, lines


def congruences():
    ranks = [0, 0]
    for X, Y, c in product(range(1, 14), range(1, 14), range(2, 34)):
        if gcd(X, Y, c) != 1:
            continue
        for T in [1, 2, 3]:
            pts = [
                (i, j)
                for i, j in product(range(-T, T + 1), repeat=2)
                if (i * X + j * Y) % c == 0
            ]
            if any(i * l - j * k for (i, j), (k, l) in combinations(pts, 2)):
                assert (len(pts) - 2) * c <= 8 * T * T
                ranks[1] += 1
            else:
                directions = {
                    (i // gcd(i, j), j // gcd(i, j)) for i, j in pts if i or j
                }
                assert len(directions) <= 2
                ranks[0] += 1
    return ranks


def planes():
    tested = 0
    for A, B, u, z in [(5, 7, 3, 2), (7, 13, 1, 5), (11, 3, 17, 1), (31, 11, 3**41, 5)]:
        rows = []
        for i, j, d in product(range(-3, 5), range(1, 6), range(1, 5)):
            row = (F(i, d), F(j, d))
            value = (A * row[0] + B * row[1]) * F(u, z)
            if value > 0 and value.denominator == 1:
                rows.append((row, int(value), d))
        for triple in combinations(rows[:25], 3):
            D = triple[0][2] * triple[1][2] * triple[2][2]
            v = [x[1] for x in triple]
            p = [(int(x[0][0] * D), int(x[0][1] * D)) for x in triple]
            w = [A * i + B * j for i, j in p]
            assert all(vi * z * D == u * wi for vi, wi in zip(v, w))
            i, j, k = 0, 1, 2

            def det(a, b, p=p):
                return p[a][0] * p[b][1] - p[a][1] * p[b][0]

            normal = [det(j, k), det(k, i), det(i, j)]
            if not all(normal):
                continue
            assert sum(n * y for n, y in zip(normal, w)) == 0
            assert sum(n * y for n, y in zip(normal, v)) == 0
            for r, s in combinations(range(3), 2):
                assert max(v[r], v[s]) // gcd(v[r], v[s]) == max(w[r], w[s]) // gcd(
                    w[r], w[s]
                )
            tested += 1
    return tested


if __name__ == "__main__":
    print("grid triples", grids())
    print("divisor choices and integral levels", *relations())
    print("two lattice cases", *congruences())
    print("plane transfers", planes())
