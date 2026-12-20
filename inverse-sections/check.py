"""Exact finite checks for dense sections of linear congruences."""

from fractions import Fraction
from itertools import combinations, product
from math import factorial, gcd, lcm, prod
from random import Random


def det(rows):
    matrix = [row.copy() for row in rows]
    n = len(matrix)
    sign, previous = 1, 1
    for j in range(n - 1):
        if matrix[j][j] == 0:
            i = next((i for i in range(j + 1, n) if matrix[i][j]), None)
            if i is None:
                return 0
            matrix[i], matrix[j] = matrix[j], matrix[i]
            sign = -sign
        pivot = matrix[j][j]
        for i in range(j + 1, n):
            for t in range(j + 1, n):
                value = matrix[i][t] * pivot - matrix[i][j] * matrix[j][t]
                assert value % previous == 0
                matrix[i][t] = value // previous
        previous = pivot
    return sign * matrix[-1][-1]


def minors():
    rng = Random(73143)
    tests = expanded = nonzero = shared = 0
    for k, h, repeats in [(2, 1, 250), (3, 1, 80), (4, 1, 6), (4, 2, 1)]:
        sets = [frozenset(i for i in range(k) if j >> i & 1) for j in range(2**k)]
        family = [s for s in sets if len(s) >= h]
        m = len(family)
        degree = sum(map(len, family))
        ell = m - 2 ** (k - 1)
        y = [6, 10, 15, 21][:k]
        q = prod(y) ** ell
        for j in range(repeats):
            r = [(3 if j % 2 else 1) * rng.choice([-2, -1, 1, 2]) for _ in y]
            x = rng.sample(
                [
                    x
                    for x in range(1, 180)
                    if gcd(x, prod(y)) in ((1, 3) if j % 2 else (1,))
                ],
                m,
            )
            p = prod(x) ** h
            b = []
            rows = []
            for label in x:
                values = []
                for modulus, residue in zip(y, r):
                    g = gcd(label, modulus)
                    step = modulus // g
                    a0 = residue // g * pow(label // g, -1, step) % step
                    a = a0 + step * rng.choice([-4, -2, -1, 1, 2, 3])
                    values.append(a * label)
                b.append([(v - s) // t for v, s, t in zip(values, r, y)])
                assert all(values[i] == r[i] + y[i] * b[-1][i] for i in range(k))
                rows.append([prod(values[i] for i in s) // label**h for s in family])
            delta = det(rows)
            assert p * delta % q == 0
            assert delta % (q // gcd(p, q)) == 0
            if delta:
                nonzero += 1
                shared += int(gcd(p, q) > 1)
                assert abs(p * delta // q) >= p // gcd(p, q)
            factors = [
                [
                    prod(y[i] for i in t) * prod(r[i] for i in s - t) if t <= s else 0
                    for s in family
                ]
                for t in sets
            ]
            monomials = [[prod(row[i] for i in t) for t in sets] for row in b]
            total = 0
            for sub in combinations(range(len(sets)), m):
                coeff = det([factors[t] for t in sub])
                assert coeff % q == 0
                for i in range(k):
                    assert sum(i in sets[t] for t in sub) >= ell
                if coeff:
                    d = sum(len(sets[t]) for t in sub)
                    assert k * ell <= d <= degree
                    upper = factorial(m) * max(*y, *map(abs, r)) ** (degree - k * ell)
                    assert abs(coeff // q) <= upper
                    total += coeff * det([[row[t] for t in sub] for row in monomials])
                expanded += 1
            assert total == p * delta
            tests += 1
    print("minors, expanded, nonzero, shared", tests, expanded, nonzero, shared)


def exponents():
    large = False
    count = 0
    for k in [128, 512, 2048, 8192, 16384]:
        total = 1 << k
        remaining = total
        degree = k * (total // 2)
        term = 1
        for h in range(k // 2):
            if h in {k * 3 // 8, k * 7 // 16, k * 15 // 32, k * 31 // 64}:
                ell = remaining - total // 2
                assert degree >= max(h * remaining, k * ell)
                for height in [1, 2, 3, 4, 5]:
                    den = 4
                    if (
                        den * (degree + height * (degree - h * remaining))
                        < (den + 1) * k * ell
                        and den * (degree + height * (degree - k * ell))
                        < (den + 1) * h * remaining
                    ):
                        count += 1
                        if height == 5:
                            large = True
            remaining -= term
            degree -= h * term
            term = term * (k - h) // (h + 1)
    assert large
    print("strict exponent pairs", count)


def residues():
    count = rows = pairs = 0
    n = 16
    for y, r in product(range(1, 14), range(-5, 6)):
        records = []
        for a in range(-n, n + 1):
            if a == 0:
                continue
            usable = []
            for x in range(1, 90):
                numerator = x * a - r
                if numerator % y == 0 and abs(numerator) <= n * y:
                    b = numerator // y
                    usable.append(x)
                    records.append((x, a, b))
                    count += 1
            assert (len(usable) - 1) * abs(a) <= 2 * n * gcd(a, y)
            rows += 1
        for (x, a, b), (u, d, e) in combinations(records, 2):
            assert a * x - d * u + (e - b) * y == 0
            g = gcd(x, u)
            assert (e - b) % (g // gcd(g, y)) == 0
            if a == d:
                assert (x - u) % (y // gcd(a, y)) == 0
            if x == u:
                assert (a - d) % (y // gcd(x, y)) == 0
            pairs += 1
    print("residues, rows, unordered pairs", count, rows, pairs)


def replacements():
    rng = Random(73144)
    tests = mixed = changed = 0
    for _ in range(12000):
        x, u, y = rng.sample(range(1, 81), 3)
        s, t, v = [
            Fraction(rng.randint(-90, 90), rng.randrange(1, 36)) for _ in range(3)
        ]
        if len({s / x, t / u, v / y}) < 3:
            continue
        l, m, n = s.denominator, t.denominator, v.denominator
        L = lcm(l, m, n)
        a, d, e = map(
            int, (L * (u * v - y * t), L * (x * v - y * s), L * (x * t - u * s))
        )
        g = gcd(a, d, e)
        a, d, e = a // g, d // g, e // g
        assert a * x - d * u + e * y == 0
        for j in range(2):
            assert a * s - d * t + e * v == 0
            assert a * (s * y - x * v) == d * (t * y - u * v)
            if j:
                assert gcd(l, m) == gcd(l, n) == 1
            for label, repl, A, B, other, rep in [
                (x, s, a, d, u, t),
                (u, t, d, a, x, s),
            ]:
                q = repl.denominator
                Q = rep.denominator
                r = B * Q * n * (rep * y - other * v)
                assert r.denominator == 1 and r
                assert r.numerator % (A // gcd(A, q)) == 0
                assert A * Q * n % q == 0
                assert q // gcd(A, q) <= gcd(q, Q) * gcd(q, n)
                assert A * Q * n * (repl * y - label * v) == r
            if j == 0:
                mixed += int(gcd(l, m) > 1 or gcd(l, n) > 1)
                s, t, v = s * l, t * l, v * l
                old = (l, m, n)
                l, m, n = s.denominator, t.denominator, v.denominator
                assert (
                    l == 1
                    and m == old[1] // gcd(old[0], old[1])
                    and n == old[2] // gcd(old[0], old[2])
                )
                changed += int((m, n) != old[1:])
        tests += 1
    print("replacement tests, mixed denominators, changed", tests, mixed, changed)


if __name__ == "__main__":
    minors()
    exponents()
    residues()
    replacements()
