"""Independent checks for mixed energy and its completion by additive Fourier series."""

from cmath import exp
from fractions import Fraction as F
from math import isqrt, pi
from random import Random


def delta(m, h):
    def peak(j):
        return (m / j - (1 - m) / (j + 1)) / 2

    if h == 0:
        return F(0)
    j = max(1, int(1 / (2 * h)))
    return max(F(0), peak(j + 1), min(peak(j), h - (1 - m) / (j + 1)))


def exponents():
    tests = 0
    for a in range(65):
        m = F(a, 64)
        d0 = F(0)
        for b in range(65):
            h = F(b, 64)
            d = delta(m, h)
            assert d0 <= d <= d0 + F(1, 64)
            d0 = d
            if h <= F(1, 2):
                assert d >= h + m - 1
                assert d <= h
            else:
                dual = delta(m, 1 - h)
                assert dual <= d
                assert h + dual >= m
                for c in range(64 - b, 65):
                    t = F(c, 64)
                    assert 1 - t + delta(m, t) <= h + dual
                    tests += 1
    print("Fourier exponent tests", tests)


def energy(alpha, A, p):
    g = [0j for _ in range(p)]
    for u, w in alpha.items():
        for a in A:
            g[u * a % p] += w
    return g


def square(z):
    return int(z.real) ** 2 + int(z.imag) ** 2


def completion():
    rng = Random(60980)
    cases = {"interval": 0, "zero": 0, "band": 0}
    for p in [3, 5, 7, 11, 13, 17, 19, 29, 37, 47]:
        roots = [exp(-2j * pi * j / p) for j in range(p)]
        for _ in range(300):
            coeffs = {
                u: complex(rng.randint(-3, 3), rng.randint(-3, 3))
                for u in range(1, p)
                if rng.randrange(3)
            }
            H = rng.randint(isqrt(p) + 1, p - 1)
            shift = rng.randrange(p)
            A = [(shift + a) % p for a in range(H)]
            inverse = {pow(u, -1, p): abs(w) for u, w in coeffs.items()}
            f = energy(coeffs, A, p)
            C = sum(coeffs.values(), 0j)
            assert sum(f) == H * C
            assert f[0] == C * (0 in A)
            lhs = p * sum(square(z) for z in f) - H * H * square(C)
            H0 = H - (0 in A)
            restricted = (p - 1) * sum(square(z) for z in f[1:]) - H0 * H0 * square(C)
            assert 0 <= p * restricted <= (p - 1) * lhs
            hat = [sum(roots[r * a % p] for a in A) for r in range(p)]
            transformed = [
                sum(w * hat[r * u % p] for u, w in coeffs.items()) for r in range(1, p)
            ]
            assert abs(sum(abs(z) ** 2 for z in transformed) - lhs) < 1e-6
            cases["interval"] += 1
            cases["zero"] += 0 in A
            tri = 0.0
            base = (p + H - 1) // H
            lo, hi = 1, base
            while lo <= p // 2:
                for sign in (-1, 1):
                    arr = energy(inverse, range(1, hi + 1), p)
                    part = [
                        sum(
                            w * hat[r * u % p]
                            for u, w in coeffs.items()
                            if lo <= sign * r * u % p <= min(hi, p // 2)
                        )
                        for r in range(1, p)
                    ]
                    fac = 2 * p / hi
                    assert all(
                        abs(v) <= fac * arr[sign * r % p].real + 1e-8
                        for r, v in enumerate(part, 1)
                    )
                    tri += fac * sum(abs(v) ** 2 for v in arr) ** 0.5
                    cases["band"] += 1
                lo, hi = hi + 1, 2 * hi
            assert lhs <= tri**2 + 1e-6
    print("Parseval, zero and signed frequency checks", cases)


if __name__ == "__main__":
    exponents()
    completion()
