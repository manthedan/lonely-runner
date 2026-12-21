"""Exact arithmetic checks for the proof on overlapping tables of colors."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def dot(a, b):
    return sum(u * v for u, v in zip(a, b, strict=True))


def determinant(a):
    if not a:
        return 1
    return sum(
        (-1) ** i * a[0][i] * determinant([r[:i] + r[i + 1 :] for r in a[1:]])
        for i in range(len(a))
    )


def row_index(rows):
    m, n = len(rows), len(rows[0])
    return gcd(
        *(
            determinant([[r[i] for i in cols] for r in rows])
            for cols in combinations(range(n), m)
        )
    )


def prime_factors():
    # By a change of basis the retained rows can be taken to be (I,0,0).
    count = 0
    for p, d in product((2, 3, 5), range(2, 6)):
        D = d + 1
        for z in (
            [1] + [0] * (d - 1),
            [0] * (d - 1) + [1],
            [(i + 1) % p for i in range(d)],
        ):
            n = 0
            for j in product(range(p), repeat=D):
                if not any(j[-2:]):
                    continue
                for u, v in product(range(p), repeat=2):
                    count += 1
                    n += (dot(j, z[:-1] + [u, v]) - z[-1]) % p == 0
            assert n == p ** (D + 1) - p ** (D - 1)
            for r in range(4):
                assert Fraction(n * p**r, p ** (d + r + 2)) == 1 - Fraction(1, p * p)
    return count


def normalization():
    count = 0
    for d, r, L, m, M in product(
        range(2, 10), range(5), (3, 5), (2, 6, 9), (1, 13, 70)
    ):
        D = d + 1
        N = L**d
        source = Fraction(1, m ** (d + r - 1) * N ** (D + r - 1) * M)
        last = Fraction(L ** (d + r), m ** (d + r) * M)
        column = Fraction(M**2, m**2 * L ** (d - 1))
        ordinary = Fraction(L ** (D + r), m ** (d + r + D + r) * N ** (D + r))
        assert source * last * column == ordinary
        for k in range(1, d):
            dyadic = prod(2 ** (i + 1) for i in range(k))
            matrix = Fraction(M, L**k * dyadic) ** D
            parameter = Fraction(1, dyadic)
            witness = Fraction(1, (M * L) ** k * dyadic)
            proportion = matrix * parameter / witness / M**D
            assert proportion == Fraction(M, N) ** k / dyadic ** (d + 1)
            for q in range(2, d):
                K = 3**k
                for e in range(1, q + 1):
                    planes = L ** (e * q) * K ** (D - q)
                    points = Fraction(M ** (D - e), K)
                    mass = planes * points / (M ** (D - q) * L ** (d * q))
                    assert mass == Fraction(M, N) ** (q - e) * Fraction(K, L**e) ** (
                        D - q - 1
                    )
                    count += 1
    return count


def compatibility():
    rng = Random(441)
    cases = 0
    good = bad = 0
    for q, l in product((2, 3), (2, 3, 4, 6)):
        D = q + 2
        for t in range(28):
            rows = [[rng.randint(-4, 4) for _ in range(D)] for _ in range(q)]
            rows[0] = [x * (1 + t % 4) for x in rows[0]]
            g = row_index(rows)
            if g == 0:
                continue
            counts = Counter(
                tuple(dot(r, w) % l for r in rows) for w in product(range(l), repeat=D)
            )
            for c in product(range(l), repeat=q):
                mu = Fraction(counts[c], l ** (D - q))
                assert 0 <= mu <= g
                if l % g == 0:
                    # Adjoining c leaves the image lattice unchanged iff A W=c has an integral solution.
                    aug = [r + [x] for r, x in zip(rows, c, strict=True)]
                    ok = row_index(aug) == g
                    assert mu == g * int(ok)
                    good += ok
                    bad += not ok
                cases += 1
    assert min(good, bad) > 0
    return cases


def four_points():
    rng = Random(215)
    cases = 0
    for n, u, v in product((1, 2, 3), range(1, 5), range(1, 5)):
        for _ in range(6):
            A = [[rng.choice((-1, 1)) for i in range(u)] for t in range(n)]
            B = [[rng.choice((-1, 1)) for i in range(v)] for t in range(n)]
            Z = [
                [[rng.randint(-3, 3) for j in range(v)] for i in range(u)]
                for t in range(n)
            ]
            corr = sum(
                Z[t][i][j] * A[t][i] * B[t][j]
                for t, i, j in product(range(n), range(u), range(v))
            )
            box = sum(
                Z[t][i][j] * Z[t][k][j] * Z[t][i][h] * Z[t][k][h]
                for t, i, j, k, h in product(
                    range(n), range(u), range(v), range(u), range(v)
                )
            )
            gram = sum(
                dot(Z[t][i], Z[t][k]) ** 2
                for t, i, k in product(range(n), range(u), range(u))
            )
            assert box == gram
            assert Fraction(corr, n * u * v) ** 4 <= Fraction(box, n * u * u * v * v)
            cases += n * u * u * v * v
    return cases


def mesh():
    rng = Random(190)
    cases = 0
    for n, k, d in product((11, 32, 49), range(1, 10), range(1, 4)):
        for _ in range(24):
            intervals = [sorted((rng.randrange(n), rng.randrange(n))) for _ in range(d)]
            mask = [rng.randrange(2) for _ in range(n)]
            truth = [any(l <= x <= h for l, h in intervals) for x in range(n)]
            approx = []
            changes = 0
            for i in range(k):
                part = truth[i * n // k : (i + 1) * n // k]
                approx.extend([2 * sum(part) >= len(part)] * len(part))
                changes += len(set(part)) > 1
            assert changes <= 2 * d
            errors = sum(
                x != y and m for x, y, m in zip(truth, approx, mask, strict=True)
            )
            assert errors <= d * ((n + k - 1) // k)
            cases += 1
    return cases


if __name__ == "__main__":
    for check in (prime_factors, normalization, compatibility, four_points, mesh):
        print(check.__name__, check())
