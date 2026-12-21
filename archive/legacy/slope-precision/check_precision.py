"""Finite checks for the weighted determinant and the path substitutions."""

from fractions import Fraction
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def density():
    # Enumerate all subfamilies on this small weighted vector configuration.
    vectors = [
        (1, 0, 0),
        (0, 1, 0),
        (0, 0, 1),
        (1, 1, 1),
        (1, 2, 0),
        (0, 2, 1),
        (2, 0, 0),
    ]
    n = len(vectors)
    subsets = [[i for i in range(n) if s >> i & 1] for s in range(1 << n)]
    ranks = []
    for subset in subsets:
        rows = [list(vectors[i]) for i in subset]
        rank = 0
        for j in range(3):
            row = next((k for k in range(rank, len(rows)) if rows[k][j]), None)
            if row is None:
                continue
            rows[rank], rows[row] = rows[row], rows[rank]
            v = rows[rank]
            for k in range(rank + 1, len(rows)):
                rows[k] = [v[j] * a - rows[k][j] * b for a, b in zip(rows[k], v)]
            rank += 1
        ranks.append(rank)
    by_rank = [0, 0, 0, 0]
    tested = 0
    for weights in product(range(1, 4), repeat=n):
        mass = [sum(weights[i] for i in subset) for subset in subsets]
        best = 1
        for s in range(2, 1 << n):
            diff = mass[s] * ranks[best] - mass[best] * ranks[s]
            if diff > 0 or (diff == 0 and ranks[s] < ranks[best]):
                best = s
        m, total = ranks[best], mass[best]
        by_rank[m] += 1
        assert total * ranks[-1] >= m * mass[-1]
        s = best
        while s:
            if ranks[s] < m:
                assert 0 < total * ranks[s] - mass[s] * m
                tested += 1
            s = (s - 1) & best
    print("maximizers by rank and strict inequalities", *by_rank[1:], tested)


def determinant(matrix):
    rows = [list(map(Fraction, row)) for row in matrix]
    n = len(rows)
    value = Fraction(1)
    for i in range(n):
        k = next((k for k in range(i, n) if rows[k][i]), None)
        if k is None:
            return 0
        if k != i:
            rows[i], rows[k] = rows[k], rows[i]
            value = -value
        value *= rows[i][i]
        for k in range(i + 1, n):
            factor = rows[k][i] / rows[i][i]
            for j in range(i, n):
                rows[k][j] -= factor * rows[i][j]
    assert value.denominator == 1
    return int(value)


def simultaneous():
    cases = exact = repeated = row_den = 0
    for d, K, G, W, p in product(
        range(1, 4), range(1, 5), (2, 4, 6), (4, 5, 8), (7, 11)
    ):
        y = W + 1
        n = d * (K + 1) + K
        J = sum(i // (d + 1) for i in range(n))
        rows = []
        for i in range(n):
            k, offset = divmod(i, d + 1)
            c = (1 + k * p) * 2
            j = [int(a == offset) for a in range(d)]
            U = (-1) ** i * (i + 1) * (G // gcd(c, G))
            num = sum((a + 1) * entry for a, entry in enumerate(j))
            assert c * U * num % G == 0
            rhs = c * U * num // G
            A = (-rhs * pow(y, -1, W)) % W + W * (i + 1)
            assert (y * A + rhs) % W == 0
            row_den += U * num % G != 0
            rows.append((c, j, U, rhs, A))

        def matrix(adjust, rows=rows, y=y, K=K):
            return [
                [U * z * c**k for k in range(K + 1) for z in j]
                + [c**k * (y * A + rhs if adjust else A) for k in range(K)]
                for c, j, U, rhs, A in rows
            ]

        D = determinant(matrix(False))
        assert D and y**K * D == determinant(matrix(True))
        assert D % (W**K * p**J) == 0
        cases += 1
        exact += D % p ** (J + 1) != 0
        repeated += len({c for c, *_ in rows}) < n
    print(
        "determinants, exact orders, repeated indices, rational rows",
        cases,
        exact,
        repeated,
        row_den,
    )


def paths():
    count = nonunit = middle = signs = 0
    for x in range(6, 19):
        edges = []
        for y, z in product(range(4, 19), repeat=2):
            if len({x, y, z}) < 3:
                continue
            for b, c in product((-6, 4, -3, -2, -1, 1, 2, 3, -4, 6), repeat=2):
                rem = -b * y - c * z
                if rem and rem % x == 0 and gcd(rem // x, b, c) == 1:
                    edges.append((y, z, b, c))
                    break
        for y2, z, b2, c2 in edges:
            u = gcd(x, z) // gcd(x, z, y2)
            assert b2 % u == 0
            r = abs(b2) // u
            left = [e for e in edges if e[1] == z]
            right = [e for e in edges if e[0] == y2]
            for (y, _, b1, c1), (_, z3, b3, c3) in product(left, right):
                G = gcd(x, y)
                U = c1 * u * c3 * (1 if b2 > 0 else -1)
                A = b1 * c2 * b3
                assert (r * U * z3) % G == 0
                assert ((y // G) * A + r * U * z3 // G) % (x // G) == 0
                D = r // gcd(r, A)
                assert (D * b1 * x * b3) % r == 0
                count += 1
                nonunit += G > 1
                middle += u > 1 and r > 1
                signs += U < 0
    print(
        "paths, common divisors, split middle, negative multipliers",
        count,
        nonunit,
        middle,
        signs,
    )


if __name__ == "__main__":
    density()
    simultaneous()
    paths()
