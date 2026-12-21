"""Integer checks for the marked pairing and its contracted forms."""

from itertools import combinations, product
from math import gcd
from random import Random


def determinant(matrix):
    """Fraction-free elimination, with row pivoting."""
    a = [list(row) for row in matrix]
    n = len(a)
    previous = sign = 1
    for i in range(n - 1):
        if not a[i][i]:
            row = next((j for j in range(i + 1, n) if a[j][i]), None)
            if row is None:
                return 0
            a[i], a[row] = a[row], a[i]
            sign = -sign
        for j in range(i + 1, n):
            for k in range(i + 1, n):
                numerator = a[j][k] * a[i][i] - a[j][i] * a[i][k]
                a[j][k], rem = divmod(numerator, previous)
                assert rem == 0
        previous = a[i][i]
    return sign * a[-1][-1]


def evaluate(x, y, r, z):
    return [
        [
            sum(a * b for a, b in zip(xi[:r], yj[:r], strict=True))
            - z * sum(a * b for a, b in zip(xi[r:], yj[r:], strict=True))
            for yj in y
        ]
        for xi in x
    ]


def lifts(n, r, m, u, rng):
    """Construct x,y with the two pairings congruent up to u."""
    d = min(r, n - r)
    for _ in range(n + 2):
        base = [rng.randrange(-m, m) for _ in range(d)]
        row = [u * t for t in base] + [0] * (r - d) + base + [0] * (n - r - d)
        yield [t + m * rng.randrange(-4, 5) for t in row]


def test_determinants(m, u, rng):
    tested = nonzero = 0
    for r, s in product(range(1, 4), repeat=2):
        n = r + s
        rows = list(lifts(n, r, m, 1, rng))
        columns = list(lifts(n, r, m, u, rng))
        for x, y in product(combinations(rows, n), combinations(columns, n)):
            delta = determinant(x) * determinant(y)
            assert determinant(evaluate(x, y, r, -1)) == delta
            assert delta % m**n == 0
            mat = evaluate(x, y, r, u)
            assert all(value % m == 0 for row in mat for value in row)
            assert determinant(mat) == (-u) ** s * delta
            assert determinant(evaluate(x, y, r, -2)) == 2**s * delta
            tested += 1
            nonzero += delta != 0
    return tested, nonzero


def test_contractions(m, u, rng, r):
    """Contract each two-by-two marker matrix against integral c."""
    tested = polarized = 0
    size = r * r
    f, h = (1, 2), (1 + m, 2 - m)
    g, k = (3, -2), (3 - m, -2 + m)
    a = [rng.randrange(-m, m) for _ in range(size)]
    b = [pow(u, -1, m) * v + m * rng.randrange(-3, 4) for v in a]
    coeff = -determinant((f, h)) * determinant((g, k))

    def contract(indices, z):
        ac = sum(a[i] for i in indices)
        bc = sum(b[i] for i in indices)
        mat = [
            [fi * gj * ac - z * hi * kj * bc for gj, kj in zip(g, k, strict=True)]
            for fi, hi in zip(f, h, strict=True)
        ]
        if z == u:
            assert all(value % m == 0 for row in mat for value in row)
        value = determinant(mat)
        assert value == z * coeff * ac * bc
        assert value % (m * m) == 0
        return value

    singles = [contract([i], 1) for i in range(size)]
    for i, j in combinations(range(size), 2):
        value = contract([i, j], 1) - singles[i] - singles[j]
        assert value == coeff * (a[i] * b[j] + a[j] * b[i])
        polarized += 1
    for count in (1, 2, 3):
        for indices in combinations(range(size), count):
            assert contract(indices, u) == u * contract(indices, 1)
            tested += 1
    return tested, polarized


def main():
    rng = Random(20261218)
    dets = nonzero = cont = polar = 0
    for m in (6, 8, 15, 16, 21, 25, 27, 31, 35, 36, 49, 77, 125):
        u = rng.choice([u for u in range(2, m) if gcd(m, u) == 1])
        t, c = test_determinants(m, u, rng)
        dets += t
        nonzero += c
        for r in range(1, 5):
            t, c = test_contractions(m, u, rng, r)
            cont += t
            polar += c
    print(f"{dets} determinant tests including {nonzero} nonzero determinants")
    print(f"{cont} contractions and {polar} mixed coefficients")


if __name__ == "__main__":
    main()
