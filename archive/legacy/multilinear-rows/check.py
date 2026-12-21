"""Exact tests of free coordinates, balanced multilinear forms and lifts."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import ceil, comb, gcd, prod
from random import Random


def size_check():
    cases = []
    for h in (2, 3, 4):
        for omega in (Fraction(1, 4), Fraction(1, 2)):
            gamma = (1 + omega) / (2 * h)
            r = 32 * h
            while True:
                m = ceil(r * gamma)
                if 1 + r * omega / h < m:
                    H = prod(comb(j * r // h, r // h) for j in range(1, h + 1))
                    term = (h - 1) ** r
                    tail = 0
                    for j in range(m):
                        tail += term
                        term = term * (r - j) // ((j + 1) * (h - 1))
                    if H > (3 * h * r + 2) * (r + 1) ** (h * h) * tail:
                        cases.append((h, r, m))
                        break
                r *= 2
                assert r <= 65536
    return cases


def linear_kernel(columns):
    pivots = {}
    for index, column in enumerate(columns):
        v = column + [int(i == index) for i in range(len(columns))]
        for k in range(len(column)):
            if not v[k]:
                continue
            if k not in pivots:
                pivots[k] = v
                break
            w = pivots[k]
            a, b = w[k], v[k]
            v = [a * x - b * y for x, y in zip(v, w, strict=True)]
            g = gcd(*v)
            v = [x // g for x in v]
        else:
            return v[len(column) :], len(pivots)
    raise ArithmeticError("independent columns")


def plane_test(offset):
    # M_i sends (u,v,w) to (u,v,a_i*u+p_i*w). Substitute a point
    # (U,V,X*U+Y*V) in adj(M_i) to test vanishing on a common plane.
    matrices = [(i + offset + 1, p) for i, p in enumerate((5, 7, 11, 13, 17, 19))]
    words = []
    columns = []
    for waist in combinations(range(6), 2):
        for top in combinations(sorted(set(range(6)) - set(waist)), 2):
            word = tuple(2 if i in waist else (0 if i in top else 1) for i in range(6))
            words.append(word)
            data = Counter()
            scale = prod(p for i, (a, p) in enumerate(matrices) if i not in waist)
            for i, j in product(range(3), repeat=2):
                # Use -a*U, X*U or Y*V in each of the last entries.
                bits = sum(2**k for k, w in enumerate(word) if w == 1)
                value = scale
                for c, k in zip((i, j), waist, strict=True):
                    if c == 0:
                        value *= -matrices[k][0]
                    if c == 2:
                        bits += 2**k
                data[bits, (i == 1) + (j == 1), (i == 2) + (j == 2)] += value
            columns.append(
                [
                    data[k, u, v]
                    for k in range(64)
                    for u in range(3)
                    for v in range(3 - u)
                ]
            )
    coeffs, pivots = linear_kernel(columns)
    assert any(coeffs)
    for row in zip(*columns, strict=True):
        assert sum(a * b for a, b in zip(row, coeffs, strict=True)) == 0
    return matrices, [(x, w) for x, w in zip(coeffs, words, strict=True) if x], pivots


def bezout(row):
    coeff = [0] * len(row)
    g = 0
    for i, a in enumerate(row):
        if not a:
            continue
        h = gcd(g, a)
        if not g:
            b = 1 if a > 0 else -1
        else:
            b = pow(a // h, -1, g // h)
            coeff = [x * ((h - b * a) // g) for x in coeff]
        coeff[i] = b
        g = h
    assert sum(x * y for x, y in zip(row, coeff, strict=True)) == g
    return g, coeff


def jets():
    left = plane_test(0)
    right = plane_test(1)
    rng = Random(38198)

    def form(terms, U):
        return sum(
            c * prod(x[w] for x, w in zip(U, word, strict=True)) for c, word in terms
        )

    tests = tight = same = nonzero = corrections = 0
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23):
        for _ in range(150):
            a, b, c = [rng.randrange(-p, p + 1) for _ in range(3)]
            rows = [
                (a + k * c, b, c * q) for mats, _, _ in (left, right) for k, q in mats
            ]
            if any(all(u % p == 0 for u in row) for row in rows):
                continue
            U = []
            V = []
            for row in rows:
                sol = [rng.randrange(-10, 11) for _ in row]
                j = next(i for i, x in enumerate(row) if x % p)
                t = sum(x * y for x, y in zip(row, sol, strict=True))
                sol[j] -= t * pow(row[j], -1, p) % p

                t = sum(x * y for x, y in zip(row, sol, strict=True))
                g, z = bezout(row)
                assert t % (p * g) == 0
                v = [x - p * (t // (p * g)) * y for x, y in zip(sol, z, strict=True)]
                assert sum(x * y for x, y in zip(row, v, strict=True)) == 0
                U.append(sol)
                V.append(v)
                corrections += int(sol != v)
            assert form(left[1], V[:6]) == form(right[1], V[6:]) == 0
            val = form(left[1], U[:6]) * form(right[1], U[6:])
            assert val % (p * p) == 0
            same += int(any(p == q for _, q in left[0]))
            tight += int(val % (p**3) != 0)
            nonzero += int(bool(val))
            tests += 1
    assert nonzero and tight and same
    return (
        left[2],
        right[2],
        len(left[1]) * len(right[1]),
        tests,
        same,
        nonzero,
        tight,
        corrections,
    )


def projection():
    # A two-sheet choice in each of y and z. Most samples use ++.
    pts = [(x, x, x + 1) for x in range(-30, 31)]
    pts.extend([(3, -3, 4), (4, 4, -5), (7, -7, -8)])
    tests = []
    pivots = {}
    drop = set()
    split = 0
    for a, b, c, d in product(range(-2, 3), repeat=4):
        if not (a + b + c or c + d):
            continue
        F = [a * x + b * y + c * z + d for x, y, z in pts]
        branches = [
            (a + i * b + j * c, d + j * c) for i, j in product((-1, 1), repeat=2)
        ]
        keep = [v for v in branches if v != (0, 0)]
        split += int(len(keep) < 4)
        Q = [
            prod(f - u * x - v for u, v in keep)
            for f, (x, _, _) in zip(F, pts, strict=True)
        ]
        assert all(
            q == 0 or (f == 0 and len(keep) < 4) for q, f in zip(Q, F, strict=True)
        )
        tests.append((F, keep, Q))
        # It suffices here to take a basis of restrictions to the sample.
        col = Q.copy()
        for j in range(len(col)):
            if not col[j]:
                continue
            if j not in pivots:
                pivots[j] = col
                drop.update(i for i, v in enumerate(F) if not v)
                break
            w = pivots[j]
            col = [w[j] * x - col[j] * y for x, y in zip(col, w, strict=True)]
    zeros = 0
    for F, keep, Q in tests:
        for i, (x, _, _) in enumerate(pts):
            if i in drop:
                continue
            assert not Q[i]
            if F[i] == 0:
                assert prod(-u * x - v for u, v in keep) == 0
                zeros += 1
    return len(tests), split, len(pivots), len(drop), zeros


def groups():
    p = 5
    C = 3
    R = 4
    V = list(product(range(p), repeat=2))

    def labels(L, T):
        dx, dy = T[0] - L[0], T[1] - L[1]
        slope = p if dx == 0 else dy * pow(dx, -1, p) % p
        return range(C * slope, C * (slope + 1))

    def cell(i):
        return R * i // (C * (p + 1))

    A, B = V[:2]
    groups = Counter()
    copies = Counter()
    cells = Counter()
    for T in V[2:]:
        for u, v in product(labels(A, T), labels(B, T)):
            block = cell(u), cell(v)
            cells[block] += 1
            for L in V[2:]:
                if L == T:
                    continue
                for t in labels(L, T):
                    # Determinant of three points (1,k,k^2).
                    if (t - u) * (t - v) * (u - v) == 0:
                        groups[L, t, block] += 1
                        copies[L, t, block, T] += 1
    equal = sum(m * m for m in copies.values())
    diff = sum(m * m for m in groups.values()) - equal
    assert equal <= len(V) ** 2 * C**5
    assert diff <= sum(x * x for x in cells.values()) * C * p
    assert max(Counter((L, t) for L, t, _ in groups).values()) <= 3 * R
    return sum(cells.values()), sum(groups.values()), len(groups), equal, diff


def main():
    sizes = size_check()
    assert sizes == [
        (2, 512, 160),
        (2, 2048, 768),
        (3, 3072, 640),
        (3, 6144, 1536),
        (4, 8192, 1280),
        (4, 16384, 3072),
    ]
    print("Size tests", *[r for h, r, m in sizes])
    stats = (projection(), groups(), jets())
    assert stats == (
        (606, 38, 3, 5, 138),
        (207, 1746, 585, 5166, 1962),
        (21, 21, 144, 1277, 861, 995, 578, 14989),
    )
    for row in stats:
        print(*row)


if __name__ == "__main__":
    main()
