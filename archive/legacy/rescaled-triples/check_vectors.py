"""Independent finite checks of local arithmetic, rational coefficients, and numerical margins."""

from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from random import Random


def valuation(x, p):
    if not x:
        return 10**6
    n, d = x.numerator, x.denominator
    s = 0
    while n % p == 0:
        n //= p
        s += 1
    while d % p == 0:
        d //= p
        s -= 1
    return s


def margins():
    assert F(8, 100) - F(58, 100) * F(16, 100) * (1 - F(16, 200)) < -F(5, 1000)
    assert F(58, 100) * F(694, 1000) - F(45, 100) < -F(4, 100)
    assert F(58, 10**8 - 1) < F(1, 2)
    assert F(2003 * 2, 10**8) < F(1, 2)
    assert F(81, 4000) < F(1, 10)
    assert F(201, 10000) < F(1, 10)
    assert F(202, 1000) < F(3, 10)
    assert F(1, 10) + F(3, 100) < F(1, 2)
    assert F(11, 10) * 6 < 8 and F(11, 10) + 9 < 12
    assert F(13 + 10) < 24 and 14 + 10 + 100 < 1000
    assert 39 + 40 < 81 and F(40) + F(1, 10) > 36 and F(39) < 50
    print("strict exponent and constant margins passed")


def vector_checks():
    rng = Random(23094751)
    M = 0
    for _ in range(20000):
        a, b, c = (rng.choice([-1, 1]) * rng.randrange(1, 50) for _ in range(3))
        if gcd(a, b, c) != 1:
            continue

        def point():
            return tuple(
                F(rng.randrange(-30, 31), rng.randrange(1, 50)) for _ in range(2)
            )

        u, v = point(), point()
        det = u[0] * v[1] - u[1] * v[0]
        if not det:
            continue
        w = tuple(-(a * r + b * s) / c for r, s in zip(u, v))
        n = rng.randrange(-200, 201)
        m = rng.randrange(-200, 201)
        i = n * c
        j = m * c
        k = -a * n - b * m
        eq = a * i + b * j + c * k
        assert eq == 0
        for X, Y, Z, A, B, C, I, J, K in [
            (u, v, w, a, b, c, i, j, k),
            (v, w, u, b, c, a, j, k, i),
            (w, u, v, c, a, b, k, i, j),
        ]:
            den = lambda P: lcm(*(x.denominator for x in P))
            minor = (Y[0] * Z[1] - Y[1] * Z[0]) * den(Y) * den(Z)
            assert minor.denominator == 1
            assert minor.numerator % (abs(A) // gcd(A, den(X))) == 0
            for p in [2, 3, 5, 7, 11, 13, 17]:
                sx, sy, sz = (min(valuation(t, p) for t in P) for P in (X, Y, Z))
                kap = max(0, min(sy, sz) - sx)
                assert valuation(A, p) >= kap
                val = min(valuation(y * K - z * J, p) for y, z in zip(Y, Z)) - min(
                    sy, sz
                )
                assert val >= valuation(A, p) - kap
                M += 1
    print("vector divisibility combinations", M)


def grid():
    c = 0
    for q in range(2, 16):
        for A, B in product(range(-q, q + 1), repeat=2):
            if gcd(A, B, q) != 1:
                continue
            assert (
                sum((A * x + B * y) % q == 0 for x, y in product(range(q), repeat=2))
                == q
            )
            c += 1
    print("primitive form counts", c)


if __name__ == "__main__":
    margins()
    grid()
    vector_checks()
