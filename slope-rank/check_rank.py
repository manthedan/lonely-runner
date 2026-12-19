"""Finite identities for the quotient, the scalarization and shrinking cells."""

from collections import Counter
from itertools import combinations, product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Enable assertions for these checks.")


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def project(j):
    return j[0] + j[2], j[1] + j[2]


def quotient():
    base = 10007
    short = (6, 6 * base)
    full = (*short, sum(short))
    digits = {}
    kernels = 0
    for j in product(range(-4, 5), repeat=3):
        f = dot(full, j)
        h = project(j)
        assert f == dot(short, h)
        assert bool(f) == any(h)
        kernels += not f
        assert digits.setdefault(f, h) == h

    # With x=(a,b,0)/6, the projected vector has denominator 6.
    ids = {a + base * b: (a, b) for a, b in product(range(1, 7), repeat=2)}
    L = 6 * lcm(*ids)
    rows = {v: tuple((L // (6 * v)) * k for k in y) for v, y in ids.items()}
    aligned = matches = nonconstant = 0
    for v, w in combinations(ids, 2):
        i, j = ids[v], ids[w]
        parallel = not det(i, j)
        assert (rows[v] == rows[w]) == parallel
        aligned += parallel
        for a, b in product(range(-6, 7), repeat=2):
            value = a * v + b * w
            if value % 2 or value // 2 not in digits:
                continue
            h = digits[value // 2]
            assert tuple(a * c + b * d for c, d in zip(i, j)) == (12 * h[0], 12 * h[1])
            matches += 1
            if value:
                u = (-h[1], h[0])
                assert det(short, u) != 0
                assert a * v * dot(rows[v], u) + b * w * dot(rows[w], u) == 0
                nonconstant += bool(dot(rows[v], u) or dot(rows[w], u))
    assert kernels and aligned and nonconstant
    print(
        "columns, kernel columns, parallel pairs, matches, moving matches",
        9**3,
        kernels,
        aligned,
        matches,
        nonconstant,
    )


def scalarization():
    rows = [x for x in product(range(-4, 5), repeat=2) if any(x)]
    trials = common = 0
    for i, j in combinations(rows, 2):
        if not det(i, j):
            continue
        for T in range(10, 41):
            v, w = i[0] + i[1] * T, j[0] + j[1] * T
            g = gcd(v, w)
            assert det(i, j) % g == 0
            assert max(abs(v), abs(w)) >= T - 4
            trials += 1
            common += g > 1
    print("independent scalarizations, nontrivial gcd", trials, common)


def cells():
    tests = directions = 0
    for n in range(2, 17):
        counts = Counter()
        for j in product(range(-n, n + 1), repeat=3):
            a, b = project(j)
            if not (a or b):
                continue
            g = gcd(a, b)
            if a < 0 or (not a and b < 0):
                g = -g
            counts[a // g, b // g] += 1
            tests += 1
        assert max(counts.values()) <= (2 * n + 1) ** 2
        directions += len(counts)
    print("projected nonzero columns, direction counts", tests, directions)


if __name__ == "__main__":
    quotient()
    scalarization()
    cells()
