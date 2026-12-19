"""Exact checks for the two determinant argument. Python 3.10 or later."""

from fractions import Fraction as F
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions.")


def schedules():
    mu = F(113, 50)
    rows = [
        (2, F(63, 100), F(82, 100), F(60, 1000)),
        (3, F(82, 100), F(89, 100), F(6, 1000)),
        (4, F(89, 100), F(1), F(7, 1000)),
    ]
    for D, left, right, lower in rows:
        a = (2 * D + 1 - mu) / (D + 1)
        b = (2 + F(1, D) - (2 * D + 1)) / (D + 1)

        def U(x, a=a, b=b):
            return a + b * x

        def margin(x, U=U):
            return 3 * (mu - 2 * x) ** 2 - 2 * mu * U(x) - U(x) ** 2

        def derivative(x, b=b, U=U):
            return -12 * (mu - 2 * x) - 2 * b * (mu + U(x))

        assert 12 - b * b > 0
        if D in (2, 3):
            assert derivative(right) < 0
            minimum = margin(right)
            assert U(left) >= 1 - left and U(right) >= 1 - right
        else:
            assert derivative(left) > 0
            minimum = margin(left)
            assert U(F(99, 100)) >= F(1, 100)
            assert 3 * (mu - 2) ** 2 > 2 * mu / 100 + F(1, 10000)
        assert minimum > lower
        assert U(left) < F(1, 2)
        if D > 2:
            assert U(left) < F(23, 100)
        assert 2 + (D - 2) * (1 - left) + F(D, 200) < mu
        print("degree, minimum quadratic margin", D, minimum)
    for sigma, target in ((F(1, 2), mu), (F(1, 3), F(7, 3))):
        assert max(mu, (25 - 12 * sigma) / 9, 3 - 2 * sigma) == target


def determinant(matrix):
    """Fraction-free elimination."""
    a = [list(row) for row in matrix]
    n = len(a)
    assert all(len(row) == n for row in a)
    sign, old = 1, 1
    for i in range(n - 1):
        if not a[i][i]:
            row = next((r for r in range(i + 1, n) if a[r][i]), None)
            if row is None:
                return 0
            a[i], a[row] = a[row], a[i]
            sign *= -1
        for r in range(i + 1, n):
            for j in range(i + 1, n):
                a[r][j], rem = divmod(a[i][i] * a[r][j] - a[r][i] * a[i][j], old)
                assert rem == 0
        old = a[i][i]
    return sign * a[-1][-1]


def powers(H, K):
    indices = [(i, j) for j in range(K + 1) for i in range(H - j + 1)]
    assert len(indices) * 2 == (K + 1) * (2 * H + 2 - K)
    assert 6 * sum(i for i, j in indices) == (
        H * (H + 1) * (H + 2) - (H - K - 1) * (H - K) * (H - K + 1)
    )
    assert 6 * sum(j for i, j in indices) == K * (K + 1) * (3 * H + 2 - 2 * K)
    return indices


def mixed():
    total = nonzero = exact = 0
    for K, H in ((1, 2), (2, 3), (2, 4), (3, 4), (3, 5)):
        indices = powers(H, K)
        J = sum(j for i, j in indices)
        for W, g, seed in product((7, 11, 16, 25, 35, 49), (1, 3), range(6)):
            v, w = 3 * g, W * g
            matrix = []
            changed = []
            for x in range(len(indices)):
                z = (1 + x * (2 + seed)) * g
                c = 1 + (x * x + 3 * seed * x + seed) % 13
                a = ((z // g) * c * pow(3, -1, W)) % W
                a += W * ((x * x * x + seed * c + x) % 17 - 8)
                b, rem = divmod(c * z - a * v, w)
                assert rem == 0
                matrix.append([x**i * a**j * c ** (K - j) for i, j in indices])
                changed.append([x**i * (-b) ** j * c ** (K - j) for i, j in indices])
            value = determinant(matrix)
            assert v**J * value == w**J * determinant(changed)
            assert value % W**J == 0
            nonzero += value != 0
            exact += value % W ** (J + 1) != 0
            total += 1
    assert nonzero and exact
    print("mixed determinants, nonsingular, exact order", total, nonzero, exact)


def curves():
    # x = u^2. Use y = u or y = (u+2)/(u+3) on the smooth residue u = 1.
    total = exact = 0
    for D, p, W, g, shape in product(
        range(2, 5), (11, 13, 17, 19), (5, 7, 25, 35, 49), (1, 3), (0, 1)
    ):
        indices = powers(D, 1)
        m = len(indices)
        matrix = []
        for row in range(m):
            u = 1 + row * p * W
            x, z = u * u, (u * u + 2) * g
            a, c, v = (u + 2, u + 3, 4 * g) if shape else (u, 1, 3 * g)
            w = W * g
            assert gcd(c, p) == 1
            if shape:
                assert x * (c - a) ** 2 == (3 * a - 2 * c) ** 2
                assert (-2 * x * (c - a) - 6 * (3 * a - 2 * c)) % p != 0
            else:
                assert x * c**2 == a**2 and 2 * a % p != 0
            assert (a * v - c * z) % w == 0
            matrix.append([x**i * a**j * c ** (1 - j) for i, j in indices])
        value = determinant(matrix)
        n = m * (m - 1) // 2
        assert value != 0 and value % (W**D * p**n) == 0
        exact += value % p ** (n + 1) != 0
        total += 1
    assert exact == total
    print("regular-curve determinants, exact prime order", total, exact)


if __name__ == "__main__":
    schedules()
    mixed()
    curves()
