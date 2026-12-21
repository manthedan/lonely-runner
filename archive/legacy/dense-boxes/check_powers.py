"""Strict rational margins for representative dimensions and scales."""

from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def higher(d):
    sigma = F(1, 4 * d)
    eta = sigma / (10**4 * d)
    theta = eta / (100 * d)
    tau = theta / (100 * d)
    zeta = tau / (100 * d)
    rho = zeta / (10**5 * d)
    a = 10 * (d + 1) * eta
    # Most checks are homogeneous in sigma. Use its upper endpoint for
    # restrictions with an absolute constant.
    assert sigma / 20 - (8 + 2 * d) * tau - 2 * d * rho > sigma / 100
    assert 20 * d * zeta + 2 * rho < tau
    assert 122 * rho < zeta
    assert theta - 6 * tau - 10 * d * tau > theta / 2
    assert (eta - theta) / 2 - d * theta - 2 * d * rho - 3 * theta > eta / 4
    assert 2 * eta + rho < sigma / 6
    assert (2 * d + 1) * eta < sigma / 12
    assert 3 * a + (d + 4) * eta + rho < F(1, 2)
    assert 3 * a < 4
    assert eta - 3 * rho > zeta
    assert 2 * tau - 3 * rho > zeta


def planar(eps):
    eta = eps / 10000
    zeta = eta / 10000
    rho = zeta / 100000
    xi = eps / 100
    c = zeta / 2
    assert c > 200 * rho
    assert xi - 3 * zeta > c
    assert eps - 2 * xi - 6 * zeta - 4 * rho > c
    assert eta / 20 - 2 * rho - 7 * zeta > c
    assert 1 - 37 * eta > c
    assert zeta - 3 * rho > c
    assert 9 * eta / 10 - 3 * rho > c


def short():
    rho, zeta, eta, c = (F(1, 10**power) for power in (12, 3, 5, 9))
    theta = eta / 100
    assert c > 200 * rho
    assert F(9, 10) - 2 * zeta - 2 * rho > c
    assert theta / 6 - 2 * rho > c
    assert eta / 2 - 3 * theta - 2 * rho > c
    assert zeta - 3 * eta > c
    assert 9 * eta / 10 - 2 * rho > c


if __name__ == "__main__":
    for d in range(3, 1003):
        higher(d)
    for j in range(1, 1001):
        planar(F(1, j))
    short()
    print(
        "Strict margins for 1000 dimensions, 1000 planar exponents and the short side"
    )
