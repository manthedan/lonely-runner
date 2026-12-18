"""Exact finite checks of powers.md and ranks.md."""

from fractions import Fraction
from functools import cache
from itertools import product
from math import comb, factorial, prod
from random import Random


def size(n, k):
    return comb(n + k - 1, k - 1) if k else int(not n)


def vectors(n, k):
    if k == 1:
        yield (n,)
    else:
        for j in range(n + 1):
            for tail in vectors(n - j, k - 1):
                yield (j,) + tail


def score(r, s, a, b):
    count = size(a, r) * size(b, s)
    matches = sum(
        size(a - u, r - s) * (size(u, s) * size(b, s) - size(h, s) * size(u + b - h, s))
        for u in range(a + 1)
        for h in range(min(b, u))
    )
    assert (a * count) % r == 0
    exponent = a * count // r * (r - s) + 2 * matches
    return count, matches, exponent


@cache
def independent(E, F):
    best = 0
    for j in range(1, len(E)):
        if E[j]:
            for i in range(j):
                if F[i]:
                    left, right = list(E), list(F)
                    left[j] -= 1
                    right[i] -= 1
                    best = max(best, 1 + independent(tuple(left), tuple(right)))
    return best


def counting():
    total = 0
    for r in range(1, 6):
        for s in range(1, r + 1):
            for a, b in product(range(6), repeat=2):
                count, matches, _ = score(r, s, a, b)
                actual = [
                    independent(E[:s], F) for E in vectors(a, r) for F in vectors(b, s)
                ]
                assert len(actual) == count and sum(actual) == matches
                total += count
    print("monomials", total)
    for k, r, s, a in (
        (5, 3, 3, 2),
        (5, 4, 2, 2),
        (5, 5, 1, 2),
        (6, 4, 3, 7),
        (6, 5, 2, 7),
        (6, 6, 1, 7),
    ):
        count, _, exponent = score(r, s, a, a)
        assert r + s == k + 1
        choices = [(2, 0)]
        if s >= 2:
            choices.append((1, 1))
        if s >= 3:
            choices.append((0, 2))

        def bound(x, y, r=r, s=s, a=a):
            return sum(
                size(a - j * x, r) * size(a - j * y, s)
                for j in range(1, a + 1)
                if a >= j * x and a >= j * y
            )

        loss = max(bound(x, y) for x, y in choices) if k == 6 else 0
        ratio = Fraction(a * count, exponent - loss)
        assert ratio <= Fraction(4, 3)
        print(k, r, s, a, count, exponent, loss, ratio)


def determinant(matrix):
    m = [list(row) for row in matrix]
    last = sign = 1
    n = len(m)
    for j in range(n - 1):
        if not m[j][j]:
            i = next((i for i in range(j + 1, n) if m[i][j]), None)
            if i is None:
                return 0
            m[j], m[i] = m[i], m[j]
            sign *= -1
        for i in range(j + 1, n):
            for k in range(j + 1, n):
                v = m[i][k] * m[j][j] - m[i][j] * m[j][k]
                assert v % last == 0
                m[i][k] = v // last
        last = m[j][j]
    return sign * m[-1][-1]


def samples():
    rng = Random(314159)
    tested = 0
    total = 0
    for r, s, a in (
        (3, 3, 2),
        (4, 2, 2),
        (5, 1, 2),
        (4, 3, 1),
        (2, 2, 3),
    ):
        n, _, exponent = score(r, s, a, a)
        for _ in range(5):
            modulus = 72
            factors = [
                rng.choice([1, 2, 3, 4, 6, 8, 9, 12, 24, 36, 72]) for _ in range(s)
            ]
            factors.extend([modulus] * (r - s))

            def data(r=r, s=s, modulus=modulus, factors=factors):
                x = [rng.randrange(-12, 13) for _ in range(r)]
                unit = rng.choice([1, 5, 7, 11])
                y = [
                    unit * value + modulus // d * rng.randrange(-4, 5)
                    for value, d in zip(x[:s], factors)
                ]
                if not any(y):
                    y[0] = modulus
                return x, y, unit

            rows = [data() for _ in range(n + 1)]
            cols = [data() for _ in range(n)]
            m = []
            for x, y, u in rows:
                line = []
                for v, w, z in cols:
                    nums = []
                    for first, second in ((x, v), (y, w)):
                        nums.append(
                            sum(prod(term) for term in zip(first, second, factors))
                        )
                    p, q = nums
                    assert (u * p - pow(z, -1, modulus) * q) % modulus == 0
                    line.append((p, q))
                m.append(line)
            mat = [[(p * q) ** a for p, q in line] for line in m[:-1]]
            d = determinant(mat)
            assert d and d % (modulus**exponent) == 0
            tested += 1
            for j in range(1, a + 1):
                # Derivative at row zero repeated along the last U direction.
                mat[0] = [
                    modulus**j
                    * (factorial(a) // factorial(a - j))
                    * p ** (a - j)
                    * c**j
                    * q**a
                    for (p, q), (c, _) in zip(m[0], m[-1])
                ]
                d = determinant(mat)
                assert d and d % (modulus**exponent) == 0
                total += 1
    print("nonzero ordinary determinants", tested)
    print("nonzero derivative determinants", total)


if __name__ == "__main__":
    counting()
    samples()
