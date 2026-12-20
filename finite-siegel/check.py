"""Finite tests for mean values and shared prime factors."""

from collections import Counter
from itertools import combinations, product
from math import gcd, prod


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def quotient_characters():
    """Use a unimodular splitting into physical and hidden coordinates."""
    total = characters = twists = 0
    for n in (4, 6, 8, 9, 10, 12):
        rows = list(product(range(n), repeat=2))
        for a, b in ((1, 0), (0, 1), (1, 2), (2, -1), (-3, 4)):
            u = (1, b)
            f = (-a, 1 - a * b)
            lam = (1 - a * b, a)
            assert dot(u, lam) == 1 and dot(f, lam) == 0
            for ell, m in product(divisors(n), repeat=2):
                # v = s u + t f with s a multiple of ell, t of m.
                vectors = [
                    ((s - a * t) % n, (b * s + (1 - a * b) * t) % n)
                    for s in range(0, n, ell)
                    for t in range(0, n, m)
                ]
                assert len(set(vectors)) == n * n // (ell * m)
                dual = []
                for row in rows:
                    ok = dot(row, u) % (n // ell) == dot(row, f) % (n // m) == 0
                    assert ok == all(dot(row, v) % n == 0 for v in vectors)
                    characters += 1
                    if ok:
                        dual.append(row)
                assert len(dual) == ell * m
                total += 1
                for z in range(ell):
                    shift = tuple(z * x for x in u)
                    for row in dual:
                        w = dot(row, u) * z % n
                        for v in vectors:
                            assert (dot(row, v) + dot(row, shift)) % n == w
                            twists += 1
                    phases = Counter(dot(row, shift) % n for row in dual)
                    step = n // ell * gcd(z, ell)
                    assert phases == Counter(
                        {j: len(dual) * step // n for j in range(0, n, step)}
                    )
                    assert (len(phases) == 1) == (z == 0)
    print("subgroups, character memberships, twists", total, characters, twists)


def vector_kernel():
    """A finite version of (5), summing the detected characters by residue."""
    tests = strict = positive = 0
    for n in (6, 8, 9, 10, 12, 16):
        for m, seed in product(divisors(n), range(1, 10)):
            weights = [int((i * i + seed * i + 1) % n <= n // 2) for i in range(n)]
            cols = [[y for y in range(c, n, m) if weights[y]] for c in range(m)]
            overlap = sum(len(col) ** 2 for col in cols)
            for v in range(1, n):
                g = [int(i == 0) - int(i == v) for i in range(n)]
                assert sum(g) == 0
                # For the translate by x, the site with hidden coordinate y
                # has physical coordinate x+y. Use the m residue vectors.
                t = [
                    [sum(g[(x + y) % n] for y in col) for col in cols] for x in range(n)
                ]
                detected = sum(
                    sum(t[x][c] for x in range(z, n, m)) ** 2
                    for z, c in product(range(m), repeat=2)
                )
                measured = sum(sum(g[z::m]) ** 2 for z in range(m))
                assert detected == overlap * measured
                bound = (n // m) * sum(dot(row, row) for row in t)
                assert detected <= bound
                tests += 1
                strict += detected < bound
                positive += detected > 0
    print("residue tests, strict bounds, positive detections", tests, strict, positive)


def determinant(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    return sum(
        (-1) ** i * x * determinant([row[:i] + row[i + 1 :] for row in matrix[1:]])
        for i, x in enumerate(matrix[0])
    )


def minor(a, rows, cols):
    return determinant([[a[i][j] for j in cols] for i in rows]) if rows else 1


def dual_sections():
    """Check (10)'s exact volume identity on primitive sections."""
    lattices = sections = summable = 0
    for r in range(2, 6):
        cols = range(r)
        omit = [[i for i in cols if i != j] for j in cols]
        for p, seed in product((2, 3, 5, 7, 11), range(1, 7)):
            B = [[int(i == j) for j in cols] for i in cols]
            B[0][0] = p
            for i in range(1, r):
                B[i][0] = seed**i % p
            for j in range(3 * r):
                a = (j + seed) % r
                b = (a + 1 + j % (r - 1)) % r
                B[a] = [
                    x + ((j + seed) % 5 - 2) * y
                    for x, y in zip(B[a], B[b], strict=True)
                ]
            assert determinant(B) == p
            C = [
                [(-1) ** (i + j) * minor(B, omit[i], omit[j]) for j in cols]
                for i in cols
            ]
            assert all(
                dot(B[i], C[j]) == p * int(i == j) for i, j in product(cols, repeat=2)
            )
            lattices += 1
            for k in range(1, r):
                for selected in combinations(cols, k):
                    others = [i for i in cols if i not in selected]
                    lhs = determinant(
                        [[dot(C[i], C[j]) for j in others] for i in others]
                    )
                    rhs = determinant(
                        [[dot(B[i], B[j]) for j in selected] for i in selected]
                    )
                    assert lhs == rhs * p ** (2 * (r - k - 1))
                    assert 0 < rhs <= prod(dot(B[i], B[i]) for i in selected)
                    sections += 1
                    summable += 2 * k > r
    print(
        "prime index lattices, sections, above half rank", lattices, sections, summable
    )


if __name__ == "__main__":
    quotient_characters()
    vector_kernel()
    dual_sections()
