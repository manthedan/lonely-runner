"""Exact checks for the rectangular determinant lemma. Standard Python only."""

from itertools import product
from math import comb, gcd, prod
from random import Random


def det(matrix):
    """Bareiss elimination over integers with row interchanges."""
    a = [list(row) for row in matrix]
    n = len(a)
    sign, previous = 1, 1
    for k in range(n - 1):
        if not a[k][k]:
            pivot = next((i for i in range(k + 1, n) if a[i][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                q, r = divmod(a[k][k] * a[i][j] - a[i][k] * a[k][j], previous)
                assert r == 0
                a[i][j] = q
        previous = a[k][k]
    return sign * a[-1][-1]


def degree_tests(k, d):
    m, rem = divmod(k * d, 2)
    assert rem == 0
    layers = [[] for _ in range(2 * m + 1)]
    for b in product(range(d + 1), repeat=k):
        layers[sum(b)].append(b)
    exponents = layers[m]
    n = len(exponents)
    w = m * n - ((d + 1) ** k - n) // 2
    assert w == sum(n - len(layer) for layer in layers[:m])
    assert n == sum(
        (-1) ** j * comb(k, j) * comb(m - j * (d + 1) + k - 1, k - 1)
        for j in range(m // (d + 1) + 1)
    )
    # Measure the successive ranks directly in a large finite field.
    p = 1000003
    rows = {}
    total_cost = 0
    for t, layer in enumerate(layers[: m + 1]):
        for b in layer:
            v = [prod(map(comb, e, b)) for e in exponents]
            for i in range(n):
                if v[i] % p == 0:
                    continue
                if i not in rows:
                    u = pow(v[i], -1, p)
                    rows[i] = [u * x % p for x in v]
                    total_cost += t
                    break
                v = [(x - v[i] * y) % p for x, y in zip(v, rows[i])]
        assert len(rows) == len(layer)
    assert total_cost == w
    return exponents, w


def crt_test(k, d, exponents, w, x, modulus, nonunit, rng):
    n, m = len(exponents), k * d // 2
    assert gcd(modulus, x) == 1

    def draw_unit(q):
        while True:
            a = rng.randrange(1, 91)
            if gcd(a, q) == 1:
                return a

    ys = [draw_unit(x * modulus) for _ in range(k)]
    zs = [draw_unit(x * modulus) for _ in range(n)]
    if nonunit:
        ys[0] *= x
        zs[-1] *= x
    r = [draw_unit(modulus) for _ in ys]
    s = [draw_unit(modulus) for _ in zs]
    matrix = []
    for j, z in enumerate(zs):
        pairs = []
        for i, y in enumerate(ys):
            h = gcd(x, y)
            c = h * draw_unit(modulus)
            b0 = c // h * z * pow(y // h, -1, x // h) % (x // h)
            t = (r[i] * s[j] * c - b0) * pow(x // h, -1, modulus) % modulus
            b = b0 + (x // h) * (t + modulus * rng.randrange(2, 50))
            if rng.randrange(2):
                b -= 100 * x * modulus
            assert (b * y - c * z) % x == 0
            assert (b - r[i] * s[j] * c) % modulus == 0
            assert gcd(b * c, modulus) == 1
            pairs.append((b, c))
        matrix.append(
            [
                prod(b**ei * c ** (d - ei) for ei, (b, c) in zip(e, pairs))
                for e in exponents
            ]
        )
    value = abs(det(matrix))
    assert value > 0
    removed = prod(zs) ** m * prod(
        y ** sum(e[i] for e in exponents) for i, y in enumerate(ys)
    )
    required = x**w // gcd(x**w, removed)
    assert required > 1 or nonunit
    assert value % (required * modulus**w) == 0


def main():
    assert det([[0, 2], [1, -3]]) == -2
    assert det([[1, 2], [3, 6]]) == 0
    rng = Random(48047)
    ranks = values = nonunits = 0
    for k, d in [(2, 4), (3, 2), (3, 4), (4, 1), (4, 2), (5, 2), (6, 1), (8, 1)]:
        exponents, w = degree_tests(k, d)
        ranks += k * d // 2 + 1
        for x, modulus in [(12, 1), (25, 77), (28, 27), (20, 231)]:
            for nonunit in (False, True):
                if k in {5, 8} and (modulus != 77 or (k == 8 and nonunit)):
                    continue
                crt_test(k, d, exponents, w, x, modulus, nonunit, rng)
                values += 1
                nonunits += nonunit
    print(
        f"Layer ranks {ranks}, exact determinants {values}, nonunit examples {nonunits}"
    )


if __name__ == "__main__":
    main()
