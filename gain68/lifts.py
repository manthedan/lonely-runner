"""Stronger JOINT and LARGE prime bounds, valid for .06 <= eta <= .068.

caps(p,left,right,eta,b) gives a standard upper bound.
caps_clean(p,left,right,eta,b) gives the intercept after the deletion
in caps.md. Pass Fraction arguments in real units.
"""

from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, lcm

from data import JOINT, LARGE, U
from extra import EXTRA

assert __debug__
assert U == 10**6
E = F(5, U)
WIDEN = {2: F(6600, U), 3: F(4000, U), 5: F(2350, U), 7: F(1650, U)}


def bmin(eta):
    eta = F(eta)
    lo, hi = 0, 82000
    while hi - lo > 1:
        x = (hi + lo) // 2
        if F(x * (U - 2 * x), U * U) > eta + F(1, U):
            hi = x
        else:
            lo = x
    return F(hi, U)


def root(a, b, c):
    """Strict upper approximation for the smaller root of -a x²+b x+c."""
    assert a > 0
    d = lcm(a.denominator, b.denominator, c.denominator)
    A, B, C = map(int, (a * d, b * d * U, c * d * U * U))
    disc = B * B + 4 * A * C
    assert disc > 0
    return F((B - isqrt(disc)) // (2 * A) + 1, U)


@lru_cache(None)
def _profiles(p):
    return tuple(
        [(t, *v) for (r, t), v in JOINT.items() if r == p]
        + [(1, *v) for r, box, *v in EXTRA if r == p]
    )


@lru_cache(None)
def _joint(p, left, right, eta, b, clean, tau=F(1)):
    mu = 1 + eta
    end = eta + b + F(1, p)
    widening = WIDEN[p] if clean else F(0)
    best = end
    for t, W, B, H, K, cu, du, mm, ll in _profiles(p):
        beta, eps, k, c, d, m, l = (F(i, U) for i in (B[-1], H[-1], K, cu, du, mm, ll))
        assert W[-1] == U and 0 < k <= 4 and t in (0, 1)
        excess = b * b * (max(0, c - d) + k / (p - 1))
        hike = max(0, p * beta - 1, F(p, p - 1) * eps - 1)
        assert hike <= 4
        # Polynomial minus the charge, shift correction and exceptions.
        a = k + d + l - m
        bq = beta + eps - 1 - k + (2 * k + 2 * d - m) * mu
        constant = mu + k * (mu - eta) - (k + d) * mu**2 - E
        assert a > 0
        cases = []
        for J in {left, right}:
            v = eta - J
            for C in {F(0), v, eta, eta + v}:
                charge = eta + hike * min(eta, C) if t else eta + v + hike * C
                x = constant - charge + k * max(C - v, 2 * (v - C))
                cases.append((tau * C + widening, x - excess))
                if clean:
                    cases.append((tau * C, x))
        if any(end * (bq - a * end) + c0 <= 0 for _, c0 in cases):
            continue
        cap = max(root(a, bq, c0) - offset for offset, c0 in cases)
        if cap > 0 and all(
            (cap + z) * (bq - a * (cap + z)) + c0 > 0 for z, c0 in cases
        ):
            best = min(best, cap)
    return best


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
    if end > F(19, 100):
        for q in [F(19, 100), end]:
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

    lo, hi = 14999, 190000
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


@lru_cache(None)
def _args(eta, b):
    assert F(6, 100) <= eta <= F(68, 1000)
    assert 0 < b <= F(82, 1000) and b - 2 * b * b > eta + F(1, U)
    assert sum(WIDEN.values()) <= F(21, 100) * b


def caps(p, left, right, eta, b):
    left, right, eta, b = map(F, (left, right, eta, b))
    _args(eta, b)
    assert 0 <= left <= right <= eta
    if p <= 7:
        return _joint(p, left, right, eta, b, False)
    return _large(p, right, eta, b)


def caps_clean(p, left, right, eta, b):
    left, right, eta, b = map(F, (left, right, eta, b))
    _args(eta, b)
    assert 0 <= left <= right <= eta
    if p <= 7:
        return min(
            _joint(p, left, right, eta, b, True), _joint(p, left, right, eta, b, False)
        )
    return _large(p, right, eta, b)


def constants():
    a = F(15, 1000)
    t = F(68001, U)
    assert 3**3 * a**2 > (2 * (F(68, 1000) + F(1, 53))) ** 3
    assert 2 - F(28, 100) - (22 * t / (t + a) - 1) / 10 > 0
    assert 2 - F(42, 100) - F(11, 10) > 0
    assert 1 - F(16, 100) - F(11, 10) * (t / (t + a)) ** 2 > 0
    assert t * 100 < 53 * F(13, 100)
    assert 1 - F(42, 100) - F(11, 10) * F(53, 100) ** 2 > 0
    for y, h in [
        (F(13, 100), F(16, 100)),
        (F(19, 100), F(28, 100)),
        (F(258001, U), F(42, 100)),
    ]:
        assert 2 * (y - F(6, 100)) + 2 * F(1068, 1000) * F(6, 1000) < h


constants()
