"""Bernstein controls and finite inequalities for the sole-winner test."""

from fractions import Fraction as Q
from itertools import product
from math import comb


def controls(degree, f):
    """Apply each one-dimensional interpolation matrix to the value table."""
    indices = list(product(*(range(n + 1) for n in degree)))
    tab = {i: f(*(Q(t, n) for t, n in zip(i, degree))) for i in indices}
    for j, n in enumerate(degree):
        # Solve at t/n by ordinary row elimination on whole slices.
        basis = [
            [Q(comb(n, k) * t**k * (n - t) ** (n - k), n**n) for k in range(n + 1)]
            for t in range(n + 1)
        ]
        for k in range(n + 1):
            pivot = basis[k][k]
            basis[k] = [v / pivot for v in basis[k]]
            for i in indices:
                if i[j] == k:
                    tab[i] /= pivot
            for i in indices:
                t = i[j]
                if t != k:
                    key = i[:j] + (k,) + i[j + 1 :]
                    tab[i] -= basis[t][k] * tab[key]
            for t in range(n + 1):
                if t != k:
                    basis[t] = [v - basis[t][k] * u for v, u in zip(basis[t], basis[k])]
    return tab


def large(x, y, z):
    ell = x / 2
    g = 1 - ell
    r = 2 * ell * y
    a = 1 - r / 2 + (ell - r / 2) * z
    q = -y + (1 - y) * z + 2 * ell * y**2
    return a**4 - q * ((1 + ell - r) ** 3 - 2 * g * a * (a - 1) + 2 * ell * a**2)


def small(t):
    g = t / 2
    ell = 1 - g
    d, b = 2 - g, Q(3, 8) - g / 2

    def test(a, r):
        return (
            ell * (20 - 20 * a + 7 * a**2 - 8 * r * (1 - a) - 2 * r**2)
            - (d - r) ** 2 * (d + r)
            - g * r**2
            + 2 * g * a * (a - 1)
        )

    A = 7 * ell + 2 * g
    B = -20 * ell + 8 * ell * b - 2 * g
    C = test(0, b)
    assert test(2, b) == 4 * A + 2 * B + C
    L = Q(1, 2)
    return (
        4 * A * C - B**2,
        test(L, d - L),
        2 * ell / 7 - (d - b) ** 3 / 20 - (1 + g) * b**2 / 2,
    )


for j in range(4):
    c = controls((4, 5, 4), lambda x, y, z, j=j: large(x, y, (j + z) / 4))
    assert all(v >= 0 and (i[0] < 4 or v > 0) for i, v in c.items())
    print("large", j, "controls", len(c), "minimum", min(c.values()))

for index, degree in enumerate([4, 3, 3]):
    c = controls((degree,), lambda t, index=index: small(t)[index])
    assert min(c.values()) > 0
    print("small", index, "controls", len(c), "minimum", min(c.values()))

count = 0
for x, y in product(range(100), repeat=2):
    if x == 0 and y < 2:
        continue
    p = Q((1 - x) * (4 - x) * (5 - x), 20)
    q = Q((x - 1) * (x - 4), 4)
    assert 10 * p <= 4 * y * q + y * (y - 1)
    assert 4 * (1 - x) <= y * (x - 1) * (x - 2)
    count += 1

print("integer pairs", count)
