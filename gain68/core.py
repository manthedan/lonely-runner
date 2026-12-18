"""Scalar and logarithmic estimates for the 6.8 percent gain. No floating point
enters the proof. Run with ordinary Python 3 (assertions must be enabled)."""

import itertools
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from pathlib import Path

from data import JOINT, LARGE, U
from hybrid.lifts import _joint as hybrid
from lifts import _args, _large
from lifts import _joint as single
from triple.lifts import _joint as triple

BASE_DIR = Path(__file__).resolve().parent

assert __debug__
assert U == 10**6
D = F(68000, U)
MU = 1 + D
B = F(81183, U)
C = 1 - 2 * B
Q = 10**14


@lru_cache(None)
def pcap(p, left, right, tau):
    _args(D, B)
    assert 0 <= left < right <= D and F(4, 5) <= tau <= 1
    if p <= 7:
        return min(
            fn(p, left, right, D, B, clean, tau)
            for clean in [True, False]
            for fn in [single, hybrid, triple]
        )
    a = _large(p, right, D, B) + (1 - tau) * (D - left + F(1, U))
    if p <= 47:
        a = min(
            a, *(triple(p, left, right, D, B, clean, tau) for clean in [True, False])
        )
    return a


MAIN = F(1000400, U)
KAPPA = F(430400, U)
RATE = MAIN * MU - 1
AUXRATE = F(1001, 1000) * MU - 1
CBASE = 2 * D + F(1, U)
E = F(5, U)
ZMAX = F(162400, U)
MIX = [(550000, 8435), (600000, 3726), (650000, 1265), (700000, 218)]


def weighted_slopes():
    from data import AUX as AF
    from data import MAIN as MF

    delta = F(1, 10**14)
    eps = F(1, 10**7)

    def slope(f):
        return F((len(f) - 1) * max(y - x for x, y in itertools.pairwise(f)), 2 * U)

    assert F(18, 5) ** 2 >= 2 * MU + 9 * MU**2
    assert max(slope(MF), slope(AF)) < 1
    for (p, t), (w, b, e, k, *_) in JOINT.items():
        assert t in (0, 1) and k <= 4 * U
        assert max(p * b[-1], F(p * e[-1], p - 1)) <= 5 * U
        assert (1 + t) * max(slope(w), p * slope(b), F(p, p - 1) * slope(e)) < 9
    from extra import EXTRA

    for p, _, w, b, e, k, *_ in EXTRA:
        assert k <= 4 * U and max(p * b[-1], F(p * e[-1], p - 1)) <= 5 * U
        assert 2 * max(slope(w), p * slope(b), F(p, p - 1) * slope(e)) < 9
    for f, *_ in LARGE.values():
        assert slope(f) < 9
    assert 9 * F(18, 5) * eps + 42 * delta < E
    assert 2 * MU * delta < (F(1, U) - 2 * delta) ** 2
    assert KAPPA == MAIN - F(57, 100)
    assert MU * F(3, 4) * KAPPA < 1 - KAPPA
    assert F(59, 100) / (2 - F(4, 42)) < F(312, 1000)
    assert F(1) / (4 - F(4, 42)) < F(257, 1000)


def prelim():
    weighted_slopes()
    x = F(68001, 83001)
    for t in [F(4, 5), F(1)]:
        assert 1 + t * F(72, 100) - (22 * x - 1) / 10 + (1 - t) * F(11, 10) * x * x > 0
        assert x > F(1, 2) and 2 * x - (1 - t) * x * x > 1
    zeta_lower = sum(F(1, j * j) for j in range(1, 101)) + F(1, 101)
    assert F(1) / zeta_lower < F(608, 1000)
    assert F(7, 8) * F(608, 1000) == F(532, 1000)
    old = (9247, 4085, 1387, 239, 7435)
    new = [e for _, e in MIX] + [6800]
    assert all(912 * a < 1000 * b for a, b in zip(old, new))
    assert F(64203, U) < B < F(1, 4)
    assert B - 2 * B**2 > D + F(1, U) and CBASE / C < ZMAX
    assert F(9, 1) / MU > 8
    assert MAIN * MU - 1 == F(684272, 10**7)
    assert C + RATE - F(4746, 10000) * MU > F(39, 100)
    assert F(39, 100) / KAPPA > 2 * MU * (1 - C + F(21, 100))


def geometry(j0, j1, lo, hi, lam, tau):
    assert 0 <= j0 < j1 <= 68000 and 0 <= lo < hi <= 470000
    assert 0 <= lam <= F(7, 10)
    j, k, L, R = [F(i, U) for i in (j0, j1, lo, hi)]
    z = F(0)
    if L:

        def force(l):
            return (
                MU
                - l
                - (AUXRATE * (MU - l) + D + F(127, 10000) + F(45, 1000) * l + E)
                / (F(626, 1000) * l)
            )

        z = max(z, min(force(L), force(R)))
    if z > ZMAX:
        return None
    assert F(4, 5) <= tau <= 1
    sigma = 1 - tau * C + F(21, 100)
    assert MU - R - tau * (CBASE - j) - sigma * ZMAX > lam / 2
    mmax = min(F(1), MU - L - tau * (CBASE - k))
    rise = (C + RATE - F(4746, 10000) * MU) / KAPPA - sigma * (2 * mmax - lam)
    assert rise >= 0
    height = MU - R - (z if rise >= F(1, 10) * mmax / KAPPA else (CBASE - j) / C)

    def target(l, price, error, one):
        h = MU - z - l
        c0 = CBASE - j - C * z
        m = h - tau * c0 - F(21, 100) * z
        slack = (
            h * (RATE + F(4746, 10000) * z) + c0 + E - (MAIN - price) * h * l + error
        )
        return ((1 - lam) if one else m * (m - lam)) - slack / KAPPA

    def column(r, e, one):
        price, error = F(r, U), F(e, U)

        def fun(l):
            return target(l, price, error, one)

        out = min(fun(L), fun(R))
        a = int(not one) - (MAIN - price) / KAPPA
        if a > 0:
            b = fun(1) - fun(0) - a
            opt = -b / (2 * a)
            if L < opt < R:
                out = min(out, fun(opt))
        return out

    return max(min(column(*q, one) for one in [True, False]) for q in MIX), mmax, height


def up(a, b):
    assert b > 0
    return -(-a // b)


def round_up(x):
    return up(Q * x.numerator, x.denominator)


def round_lo(x):
    return Q * x.numerator // x.denominator


def _atanh_log(m, n):
    # log((1 + m/n)/(1 - m/n)) for 0 <= m/n <= 1/3.
    assert 0 <= 3 * m <= n and n > 0
    l = lo = m * Q // n
    h = hi = up(m * Q, n)
    a = b = 0
    for j in range(18):
        a += lo // (2 * j + 1)
        b += up(hi, 2 * j + 1)
        lo = lo * l * l // (Q * Q)
        hi = up(hi * h * h, Q * Q)
    assert 2 * Q * 9 < 37 * 8 * 3**37
    return 2 * a, 2 * b + 1


LOG2 = _atanh_log(1, 3)


@lru_cache(36000)
def lg(m, n=1):
    assert n > 0 and m > 0
    if m < n:
        l, h = lg(n, m)
        return -h, -l
    k = m.bit_length() - n.bit_length()
    if n << k > m:
        k -= 1
    l, h = _atanh_log(m - (n << k), m + (n << k))
    return k * LOG2[0] + l, k * LOG2[1] + h


@lru_cache(90000)
def exp_bounds(x):
    if x < 0:
        a, b = exp_bounds(-x)
        return Q * Q // b, up(Q * Q, a)
    s = 0
    while x > Q << s:
        s += 1
    lo = hi = l = h = Q
    for i in range(1, 21):
        l = l * x // (i * Q << s)
        h = up(h * x, i * Q << s)
        lo += l
        hi += h
    assert 2 * Q < 51090942171709440000  # 21!
    hi += 1
    for _ in range(s):
        lo = lo * lo // Q
        hi = up(hi * hi, Q)
    return lo, hi


P0 = 2048
PBASE = 2010
PRIMES = [p for p in range(2, P0 + 1) if all(p % i for i in range(2, isqrt(p) + 1))]
STEP = 8
EXPS = [exp_bounds(j * Q // STEP)[1] for j in range(7 * STEP + 1)]
TAIL = F(89, 10000)


def tail(T, gamma, Y, a):
    """For all primes above 2048."""
    cu = T - gamma * F(lg(Y)[0], Q)
    assert T * Q >= gamma * lg(Y)[1] and 1 < Y < P0
    gu = T + gamma * F(lg(P0, Y)[1], Q)
    assert gamma + cu / F(lg(P0)[0], Q) <= F(9)
    assert 0 < gamma * a <= F(42, 100)
    assert PBASE**58 > 82**100 and F(82, 81) < F(1016, 1000)
    assert 1 + F(1016, 82000) < F(1016, 1000)
    assert 4 * gu / P0 + 1 < F(lg(4000, 1016)[0], Q)
    assert P0 * a >= 4
    assert gu * a + 1 < F(lg(1000 * P0 * a.numerator, 1016 * a.denominator)[0], Q)
    assert 8 * gu / P0 < F(27, 100)
    assert exp_bounds(27 * Q // 100)[1] < Q * (1 + F(115, 100) * F(27, 100))
