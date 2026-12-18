"""Exact one-prime inequalities for p >= 11."""

from fractions import Fraction as F
from functools import lru_cache
from math import lcm

from data import LARGE, U

assert __debug__
E = F(5, U)


@lru_cache(None)
def _large_base(p, eta, b):
    assert p >= 11
    mu = 1 + eta
    if p <= 47:
        _, k, c, d = LARGE[p]
        k, c, d = (F(i, U) for i in [k, c, d])
        assert k > 0
        A = (c * mu**2 - 1 + E + max(0, c - d) * b * b) / k + b * b / (p - 1)
        B = (d - c) / k
        assert -F(6, 1000) <= B <= 0
    else:
        assert p >= 53
        A = F(0)
        B = F(1, p - 1)
    end = eta + b + F(1, p)
    if end > F(193, 1000):
        for q in [F(193, 1000), end]:
            assert q - (q - eta) ** 2 - A - B * (mu - q) ** 2 > 2 * eta + F(1, U)
    return A, B


@lru_cache(None)
def _large(p, right, eta, b):
    A, B = _large_base(p, eta, b)
    mu = 1 + eta
    u = eta - right
    # Multiply the exact polynomial comparison by (r+u)>0.
    scale = lcm(U, u.denominator, eta.denominator, right.denominator)
    unit = scale // U
    j = right.numerator * (scale // right.denominator)
    t = u.numerator * (scale // u.denominator)
    v = scale + j
    assert t + j == eta * scale and v == mu * scale - t
    den = lcm(p - 1, A.denominator, B.denominator)
    d0, d1 = int(A * den) * scale**2, int(B * den)
    d2 = p * (den // (p - 1)) * t * scale

    def test(i):
        r = i * unit
        q = r + t
        return (
            den * ((r - 2 * j - unit) * scale - (r - j) ** 2) - d0 - d1 * (v - r) ** 2
        ) * q - r * d2 > 0

    lo, hi = 14999, 193000
    assert test(hi)
    while lo + 1 < hi:
        x = (lo + hi) // 2
        if test(x):
            hi = x
        else:
            lo = x
    r = F(hi, U)
    q = r + u
    assert r - F(p, p - 1) * r * u / q - (q - eta) ** 2 - A - B * (
        mu - q
    ) ** 2 > 2 * right + F(1, U)
    return r


def constants():
    a = F(15, 1000)
    t = F(70001, U)
    assert 3**3 * a**2 > (2 * (F(70, 1000) + F(1, 53))) ** 3
    assert 2 - F(28, 100) - (22 * t / (t + a) - 1) / 10 > 0
    assert 2 - F(42, 100) - F(11, 10) > 0
    assert 1 - F(16, 100) - F(11, 10) * (t / (t + a)) ** 2 > 0
    assert t * 100 < 54 * F(13, 100)
    assert 1 - F(42, 100) - F(11, 10) * F(54, 100) ** 2 > 0
    for y, h in [
        (F(13, 100), F(16, 100)),
        (F(193, 1000), F(28, 100)),
        (F(263001, U), F(42, 100)),
    ]:
        assert 2 * (y - F(6, 100)) + 2 * F(1070, 1000) * F(6, 1000) < h


constants()
