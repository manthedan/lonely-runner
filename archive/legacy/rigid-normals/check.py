"""Integer checks for local certificates, slopes and divisors."""

from itertools import combinations, product
from math import gcd, prod
from random import Random


def minor(u, v):
    return u[0] * v[1] - u[1] * v[0]


def arithmetic():
    rng = Random(314321)
    rows = tests = changed = 0
    for _ in range(8000):
        x = [rng.randint(1, 160) for i in range(3)]
        d = [rng.randint(1, 12) for i in range(3)]
        vec = [(v * q, rng.randint(-100, 100)) for v, q in zip(x, d)]
        m = [minor(vec[(i + 1) % 3], vec[(i + 2) % 3]) for i in range(3)]
        if 0 in m:
            continue
        a = [s * q for s, q in zip(m, d)]
        fact = gcd(*a)
        a = [v // fact for v in a]
        assert sum(v * z for v, z in zip(a, x)) == 0
        for t in range(2):
            assert sum(a[i] * vec[i][t] * (prod(d) // d[i]) for i in range(3)) == 0
        g = gcd(*x)
        u = [gcd(x[(i + 1) % 3], x[(i + 2) % 3]) // g for i in range(3)]
        rows += 1
        for i in range(3):
            j, k = (i + 1) % 3, (i + 2) % 3
            f, r = divmod(abs(a[i]), u[i])
            assert not r
            t = gcd(a[j], a[k])
            y, z = x[j] // (g * u[i]), x[k] // (g * u[i])
            slope = a[j] // t * y + a[k] // t * z
            assert slope and slope % f == 0 and gcd(t, a[i]) == 1
            assert z % u[j] == 0 and y % u[k] == 0
            opposite = abs(m[i]) * d[j] * d[k]
            assert opposite * d[i] % abs(a[i]) == 0
            assert d[i] % (f // gcd(f, opposite)) == 0
            tests += 1
            changed += f != abs(a[i])
    return rows, tests, changed


def rank(matrix, p=0):
    # Fraction-free elimination, optionally over a prime field.
    a = [list(row) for row in matrix]
    if p:
        a = [[v % p for v in row] for row in a]
    r = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[pivot], a[r] = a[r], a[pivot]
        for i in range(r + 1, len(a)):
            if a[i][j]:
                row = [a[r][j] * u - a[i][j] * v for u, v in zip(a[i], a[r])]
                a[i] = [v % p for v in row] if p else row
        r += 1
    return r


def determinant(a):
    if len(a) == 1:
        return a[0][0]
    return sum(
        (-1) ** i * v * determinant([row[:i] + row[i + 1 :] for row in a[1:]])
        for i, v in enumerate(a[0])
        if v
    )


def record(v, choice, t):
    xyz = [i + 3 * c for i, c in enumerate(choice)]
    m = prod(v[i] for i in xyz)
    coeff = [0] * 6
    for i, a in zip(xyz, (1, t, -t - 1)):
        coeff[i] = a * m // v[i]
    d = gcd(*coeff)
    assert sum(a * x for a, x in zip(coeff, v)) == 0
    return [a // d for a in coeff]


def certificates():
    target = [5, 7, 11]
    sizes = modular = vanishing = bad = 0
    groups = 0
    for block in range(20):
        v = target + [17 + 3 * block + i for i in range(3)]
        equations = [
            record(v, q, 1 + sum(q) * (block + 1))
            for q in product((0, 1), repeat=3)
            if any(q)
        ]
        tests = [[7, -5, 0, 0, 0, 0], [11, 0, -5, 0, 0, 0]]
        found = False
        for rows in combinations(equations, 5):
            a = list(rows)
            minor0 = determinant([row[:-1] for row in a])
            if not minor0:
                continue
            found = True
            assert rank(a) == 5 == rank(a + tests)
            sizes += 1
            for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
                fail = rank(a, p) < rank(a + tests, p)
                assert not fail or minor0 % p == 0
                modular += 1
                bad += fail
                vanishing += minor0 % p == 0
        groups += found
    assert groups == 20 and bad
    return sizes, groups, modular, vanishing, bad


if __name__ == "__main__":
    print("Triples, positions and nontrivial gcd reductions", *arithmetic())
    print(
        "Certificates, groups, modular tests, singular minors, failures",
        *certificates(),
    )
