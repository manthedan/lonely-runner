"""Exact triple intercepts for small and medium primes."""

from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, lcm
from pathlib import Path
from runpy import run_path

assert __debug__
U = 10**6
TRIPLE = run_path(str(Path(__file__).resolve().with_name("data.py")))["TRIPLE"]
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
def _joint(p, left, right, eta, b, clean, tau):
    mu = 1 + eta
    end = eta + b + F(1, p)
    widening = WIDEN.get(p, F(0)) if clean else F(0)
    best = end
    assert (
        0 <= tau <= 1
        and 0 <= left <= right <= eta
        and F(60, 1000) <= eta <= F(68, 1000)
    )
    assert 2 <= p <= 47 and sum(WIDEN.values()) <= F(21, 100) * b
    assert b <= F(82, 1000) and b - 2 * b * b > eta + F(1, U)
    for pp, box, W, B, H, W1, B1, H1, W2, B2, H2, K, cu, du, mm, ll in TRIPLE:
        if pp != p:
            continue
        w0, w1, b0, b1, e0, e1 = (F(f[-1], U) for f in [W, W1, B, B1, H, H1])
        w2, b2, e2 = (F(f[-1], U) for f in [W2, B2, H2])
        beta, eps = b0 + b1 + b2, e0 + e1 + e2
        k, c, d, m, l = (F(i, U) for i in (K, cu, du, mm, ll))
        assert w0 + w1 + w2 == 1 and 0 < k <= 15
        excess = b * b * (max(0, c - d) + k / (p - 1))
        h0 = max(0, p * b0 - w0, F(p, p - 1) * e0 - w0)
        h1 = max(0, p * b1 - w1, F(p, p - 1) * e1 - w1)
        h2 = max(0, p * b2 - w2, F(p, p - 1) * e2 - w2)
        assert max(h0, h1, h2) <= 12
        # Polynomial minus the charge, shift correction and exceptions.
        a = k + d + l - m
        bq = beta + eps - 1 - k + (2 * k + 2 * d - m) * mu
        constant = mu + k * (mu - eta) - (k + d) * mu**2 - E
        assert a > 0
        cases = []
        for J in {left, right}:
            v = eta - J
            for C in {F(0), v, eta, eta + v}:
                charge = eta + w0 * v + h0 * C + (h1 + h2) * min(eta, C)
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


def triple(p, left, right, eta, b, tau=F(95, 100)):
    return min(_joint(p, left, right, eta, b, clean, tau) for clean in [True, False])


if __name__ == "__main__":
    for eta in [F(68, 1000)]:
        b = bmin(eta)
        print("eta", eta, "b", b)
        for t in [0, 5, 10, 20, 30, 35, 40, 45, 50, 55, 60, 65]:
            j = F(t, 1000)
            print(
                t, *[int(U * triple(p, j, j, eta, b)) for p in [2, 3, 5, 7, 11, 13, 17]]
            )
