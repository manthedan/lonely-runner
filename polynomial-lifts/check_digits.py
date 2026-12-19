"""Finite checks for modular ratios parametrized by a box. Python >= 3.9."""

from itertools import combinations, product
from math import gcd

if not __debug__:
    raise RuntimeError("enable assertions")


def determinant(rows):
    a = [list(row) for row in rows]
    n = len(a)
    assert all(len(row) == n for row in a)
    last, sign = 1, 1
    for i in range(n - 1):
        if not a[i][i]:
            pivot = next((j for j in range(i + 1, n) if a[j][i]), None)
            if pivot is None:
                return 0
            a[i], a[pivot] = a[pivot], a[i]
            sign *= -1
        for j in range(i + 1, n):
            for k in range(i + 1, n):
                val = a[j][k] * a[i][i] - a[j][i] * a[i][k]
                assert val % last == 0
                a[j][k] = val // last
        last = a[i][i]
    return sign * a[-1][-1]


def digits():
    trials = nonsingular = sharp = 0
    for modulus in (11, 25, 27, 35, 45, 49, 72, 81):
        for h, degree in ((3, 1), (4, 2), (5, 2)):
            for u, v in product(range(1, 5), repeat=2):
                row = 2 * u + 1
                if gcd(row, modulus) != 1:
                    continue
                rows = []
                for t in range(101):
                    f = 1 + u * t**degree
                    g = v + (u + 1) * t**degree
                    if gcd(f * g, modulus) != 1:
                        continue
                    c = 1 + modulus * ((t * t + v) % 7)
                    b = f * pow(row * g, -1, modulus) % modulus
                    b -= ((t + u) % 4) * modulus
                    d = gcd(b, c)
                    b, c = b // d, c // d
                    assert (b * g * row - f * c) % modulus == 0
                    rows.append([t**a * s for a in range(h) for s in (b, c)])
                    if len(rows) == 2 * h + 1:
                        break
                for matrix in combinations(rows, 2 * h):
                    det = determinant(matrix)
                    assert det % modulus ** (h - degree) == 0
                    trials += 1
                    nonsingular += det != 0
                    sharp += det % modulus ** (h - degree + 1) != 0
    assert sharp > 0
    print("digit minors, nonsingular, exact modulus order", trials, nonsingular, sharp)


def translated():
    def row(x, y):
        return 1, x, y, x * x, x * y, y * y

    trials = nonzero = 0
    for points in combinations(product(range(4), range(3)), 6):
        det = determinant([row(x, y) for x, y in points])
        assert det == determinant([row(x + 103, y - 217) for x, y in points])
        trials += 1
        nonzero += det != 0
    print("translated minors, nonsingular", trials, nonzero)


def inverses():
    tested = successes = exact = 0
    for p, e in (
        (2, 1),
        (2, 2),
        (2, 3),
        (2, 4),
        (2, 5),
        (3, 2),
        (3, 3),
        (5, 2),
        (7, 2),
    ):
        m = p**e
        for d, k in ((1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (3, 1)):
            for coeffs in product(range(m), repeat=d):
                # Normalize both constant terms to one. Recover a truncated
                # formal inverse, then verify the remaining coefficients.
                a = (1,) + coeffs
                b = [1]
                for j in range(1, k + 1):
                    b.append(-sum(a[i] * b[j - i] for i in range(1, min(d, j) + 1)) % m)
                tail = [
                    sum(a[i] * b[j - i] for i in range(max(0, j - k), min(d, j) + 1))
                    for j in range(k + 1, d + k + 1)
                ]
                tested += 1
                if any(t % m for t in tail):
                    continue
                common = gcd(m, *a[1:], *b[1:])
                bound = p ** ((e + d + k - 1) // (d + k))
                assert common % bound == 0
                exact += common == bound < m
                successes += 1
    assert exact > 0
    print(
        "polynomial candidates, inverses, nontrivial equality", tested, successes, exact
    )


if __name__ == "__main__":
    digits()
    translated()
    inverses()
