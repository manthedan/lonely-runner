"""Prime caps and the final interval computation."""

import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")
Q = 10**6
eta = 71000
b = 86000
mu = Q + eta
beta = 6510711


def roots(p, J):
    # smaller roots with unit one millionth, upper endpoint
    y = p - 1

    def solve(a, d, f):
        v = isqrt(d * d - 4 * a * f)
        q = (d - v) // (2 * a) + 1
        assert a * q * q - d * q + f < 0
        return q

    # direct (10): a(1-pa/(p-1))<=eta.
    end = eta + b + Q // p + 1
    A = p
    d = 2 * p * mu - y * Q
    f = p * mu**2 - y * Q * (mu - eta)
    assert A * end**2 - d * end + f < 0
    c = solve(A, d, f)
    a = 4 * p
    d = (4 * y - p) * Q + 8 * y * eta + 8 * mu
    f = 4 * (y * Q * (eta + J) + y * eta**2 + mu**2)
    if a * c * c - d * c + f < 0:
        c = min(c, solve(a, d, f))
    return c


def primes():
    x = bytearray(b"\1") * (Q + 1)
    for i in range(2, 1001):
        if x[i]:
            x[i * i :: i] = bytes(1 + (Q - i * i) // i)
    return [i for i in range(11, Q + 1) if x[i]]


P = primes()


def one(J):
    left = J - 1000
    A = max(151000, min(190000, 130000 + 18 * J // 10))
    assert 151000 <= A <= 190000
    L = 10**13
    u = F(26, 100) ** 2 / 3 + F(225, 1000) ** 2 / 5 + F(206, 1000) ** 2 / 7
    s = 0
    for p in P:
        q = roots(p, J)
        if p >= 101:
            assert 100 * q < 99 * A
        s += (q * q * L + Q * Q * p - 1) // (Q * Q * p)
    q = roots(Q, J)
    assert 5 * q < 4 * A
    u += F(s, L) + F(108, 100) * F(q, Q) ** 2 + F(1, 10000)
    # For d=0,1, expand affine branch before maximizing in z
    B = F(beta, 10**7)
    M = F(mu, Q)
    best = F()
    for d in [0, 1]:

        def height(z, d=d):
            r = M - z
            E = u + d * r * (
                F(1165, 1000) * F(10001, 10000) * F(A, Q) - F(165, 1000) * r
            )
            return (
                F(810, 1000) * r * r
                + F(903, 10000) * F(299, 1000) ** 2
                + F(1908, 10000) * E
                + F(13962, 10000) * r * z
                + F(3493, 10000) * z * z
                + z * (F(12484, 100000) + B)
                + B * (F(eta - left, Q) - F(828, 1000) * z)
            )

        x, y, z = height(F()), height(F(1)), height(F(-1))
        a = (y + z) / 2 - x
        c = (y - z) / 2
        assert a < 0
        val = height(min(F(172, 1000), max(0, -c / (2 * a))))
        best = max(best, val)
    return best


def small_primes():
    root = (
        Path(__file__).resolve().parents[1] if len(sys.argv) == 1 else Path(sys.argv[1])
    )
    joint = run_path(str(root / "gain70" / "shifts" / "lifts.py"))["_joint"]
    e = F(eta, Q)
    intercepts = [joint(p, F(), e, e, F(b, Q), False, F()) for p in (2, 3, 5, 7)]
    assert all(v < F(k, 1000) for v, k in zip(intercepts, (299, 260, 225, 206)))
    assert all(v * Q == int(v * Q) for v in intercepts)
    print("small-prime intercepts, millionths", *[int(v * Q) for v in intercepts])


if __name__ == "__main__":
    small_primes()
    worst = max(one(i * 1000) for i in range(1, 72))
    assert worst < F(998936, 10**6)
    print("71 strips, maximum", worst)
    print("upper bound below 998936/1000000")
