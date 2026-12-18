"""Test the shortest vectors and a curve with paired divisors on the line."""

from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod


def shortest(m, ratio):
    # The vector (1,ratio) can always be reduced in the second coordinate.
    vectors = []
    for x in range(isqrt(2 * m) + 2):
        y = (x * ratio + m // 2) % m - m // 2
        if x or y:
            vectors.append((x * x + y * y, x, y))
    length2, x, y = min(vectors)
    assert length2 <= 2 * m and x and y
    d = gcd(x, y)
    assert m % d == 0
    reduced = m // d
    assert gcd((x // d) * (y // d), reduced) == 1
    assert (x // d * ratio - y // d) % reduced == 0
    return d


def rank_indices(rows):
    basis = {}
    for pos, row in enumerate(rows):
        v = list(row)
        for pivot, (_, r) in basis.items():
            v = [x * r[pivot] - y * v[pivot] for x, y in zip(v, r, strict=True)]
            d = gcd(*v)
            if d:
                v = [x // d for x in v]
        if any(v):
            basis[next(i for i, x in enumerate(v) if x)] = (pos, v)
    return [pos for pos, _ in basis.values()]


def determinant(a):
    b = [list(map(Fraction, row)) for row in a]
    n = len(b)
    d = Fraction(1)
    for i in range(n):
        j = next(j for j in range(i, n) if b[j][i])
        if j != i:
            d *= -1
            b[j], b[i] = b[i], b[j]
        d *= b[i][i]
        for j in range(i + 1, n):
            ratio = b[j][i] / b[i][i]
            for k in range(i + 1, n):
                b[j][k] -= ratio * b[i][k]
    assert d.denominator == 1 and d
    return d.numerator


def evaluate(t, weights):
    # Pair j,k at x=t-11*a consists of R_j=(x-1)/(x-2),
    # R_k=(x-3)/(x-4). Weight 9 gives the double root x=5/2.
    special = []
    differences = []
    for a, w in enumerate(weights, 1):
        x = t - 11 * a
        upper = (x - 1) * (x - 4)
        lower = (x - 3) * (x - 2)
        special.append(upper)
        diff = upper - w * lower
        if w == 9:
            assert diff == -2 * (2 * x - 5) ** 2
        differences.append(diff)
    refs = [prod(t - 2 * i - (i != j) for i in range(3)) for j in range(3)]
    return [
        base * special[a] * prod(d for i, d in enumerate(differences) if i != a)
        for a in range(len(weights))
        for base in refs
    ]


def curves():
    count = repeated = 0
    for pairs in range(1, 6):
        h = 2 * pairs
        for weights in product((2, 9), repeat=pairs):
            for p in (3, 5, 11):
                rows = [evaluate(100 + p * i, weights) for i in range(h + 4)]
                cols = rank_indices(zip(*rows, strict=True))
                assert len(cols) >= h
                square = [[row[j] for j in cols[:h]] for row in rows]
                indices = rank_indices(square)
                assert len(indices) == h
                d = determinant([square[i] for i in indices])
                assert d % p ** (h * (h - 1) // 2) == 0
                count += 1
                repeated += 9 in weights
    return count, repeated


def main():
    n = repeated = 0
    for m in range(4, 121):
        for ratio in range(1, m):
            if gcd(m, ratio) == 1:
                d = shortest(m, ratio)
                n += 1
                repeated += d > 1
    print(f"{n} shortest vectors including {repeated} with nontrivial content")
    tests, double = curves()
    print(f"{tests} curve determinants including {double} with double roots")


if __name__ == "__main__":
    main()
