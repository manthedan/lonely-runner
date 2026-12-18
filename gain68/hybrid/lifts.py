"""Exact hybrid intercepts for p in {2,3,5,7}."""

from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, lcm
from pathlib import Path
from runpy import run_path

assert __debug__
U = 10**6
HYBRID = run_path(str(Path(__file__).resolve().with_name("data.py")))["HYBRID"]
E = F(7, U)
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
def _joint(p, left, right, eta, b, clean, tau=F(1)):
    mu = 1 + eta
    end = eta + b + F(1, p)
    widening = WIDEN[p] if clean else F(0)
    best = end
    assert 0 <= left <= right <= eta and F(60, 1000) <= eta <= F(68, 1000)
    assert p in WIDEN and sum(WIDEN.values()) <= F(21, 100) * b
    assert b <= F(82, 1000) and b - 2 * b * b > eta + F(1, U)
    for pp, box, W, B, H, W1, B1, H1, K, cu, du, mm, ll in HYBRID:
        if pp != p:
            continue
        w0, w1, b0, b1, e0, e1 = (F(f[-1], U) for f in [W, W1, B, B1, H, H1])
        beta, eps = b0 + b1, e0 + e1
        k, c, d, m, l = (F(i, U) for i in (K, cu, du, mm, ll))
        assert w0 + w1 == 1 and 0 < k <= 4
        excess = b * b * (max(0, c - d) + k / (p - 1))
        h0 = max(0, p * b0 - w0, F(p, p - 1) * e0 - w0)
        h1 = max(0, p * b1 - w1, F(p, p - 1) * e1 - w1)
        assert max(h0, h1) <= 5
        # Polynomial minus the charge, shift correction and exceptions.
        a = k + d + l - m
        bq = beta + eps - 1 - k + (2 * k + 2 * d - m) * mu
        constant = mu + k * (mu - eta) - (k + d) * mu**2 - E
        assert a > 0
        cases = []
        for J in {left, right}:
            v = eta - J
            for C in {F(0), v, eta, eta + v}:
                charge = eta + w0 * v + h0 * C + h1 * min(eta, C)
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


def hybrid(p, left, right, eta, b):
    return min(_joint(p, left, right, eta, b, clean) for clean in [True, False])


if __name__ == "__main__":
    for eta in [F(65, 1000), F(1, 15), F(68, 1000)]:
        b = bmin(eta)
        print("eta", eta, "b", b)
        for t in [0, 5, 10, 20, 30, 35, 40, 45, 50, 55, 60, 65]:
            j = F(t, 1000)
            print(t, *[int(U * hybrid(p, j, j, eta, b)) for p in [2, 3, 5, 7]])
