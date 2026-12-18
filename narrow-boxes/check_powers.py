"""Exact tests of the exponent margins used in the three side ranges."""

from fractions import Fraction as F
from math import ceil

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def higher(d):
    sigma = F(1, 5 * d)
    eta = sigma / (10**4 * d)
    tau = eta / (100 * d) ** 2
    zeta = tau / (100 * d)
    rho = zeta / (100000 * d)
    lam = sigma / 200
    assert lam - 6 * tau > sigma / 400 > 2 * rho
    assert 8 * lam - (6 + 2 * d) * tau - 2 * d * rho > sigma / 400


def larger_planar(delta):
    lam = delta / 1000
    for zeta, rho, c in (
        (delta / 10**5, delta / 10**14, delta / 10**11),
        (delta / 10**8, delta / 10**13, delta / (2 * 10**8)),
    ):
        assert zeta < lam / 10 and 200 * rho < c < zeta / 2 + rho
        assert -5 * lam + F(7, 2) * zeta + rho < -c


def planar(delta, j):
    # j denotes the exponent of J relative to H, with no subpower losses.
    xi = delta / 100
    beta = xi / 100
    theta = delta / 10
    eta = xi / 10**4
    rho = eta / 10**9
    c = eta / 10**5
    assert 200 * rho < c
    assert 1 + delta <= j <= 2 + xi
    L = (3 - j) / 2
    D = 1 - L
    Q0 = j / 2 - F(1, 8)
    Q = 1 + xi
    a = (j - L) / 2
    assert D >= delta / 2 and ceil(4 / delta) * D > 1
    assert 0 < L < 1 and 2 * eta < Q0
    assert F(3, 8) <= Q0 <= F(9, 10)
    assert 2 * Q < j + 1 and 2 * Q0 < j

    # Central arcs, the three tail estimates and the progression argument.
    assert 2 * rho - eta / 2000 < -2 * c
    assert 4 * rho - beta / 12 < -2 * c
    assert -1 + 3 * xi < -2 * c
    assert 3 * beta / 2 + 4 * rho + max(1 - j, -xi) < -2 * c
    assert 3 * rho + (1 - j) / 8 < -2 * c
    assert 3 * rho + xi + (1 - j) / 4 < -2 * c
    assert 5 * rho - D / 2 < -2 * c

    # Intermediate rational arcs at the lower and upper cutoffs.
    for U in (Q0, Q):
        assert 2 * rho + xi + max(-theta, U - (j + L) / 2) < -2 * c
        rt = max(-U / 20, (U - j) / 2, theta / 2 + a / 2 + U - j)
        assert 2 * rho + xi / 2 + rt < -2 * c
        assert 2 * rho + xi / 2 - 13 * U / 20 < -2 * c


if __name__ == "__main__":
    for i in range(1000):
        higher(i + 3)
        larger_planar(F(1, i + 1))
        d = F(1, i + 8)
        for exponent in (1 + d, F(3, 2), 2, 2 + d / 100):
            planar(d, exponent)
    print("1000 higher-dimensional and 1000 larger planar exponent choices")
    print("4000 planar side ranges with 8000 intermediate cutoff tests")
