"""Exact thresholds and margins for sparse weighted recovery."""

from fractions import Fraction as F
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Assertions required.")


def density(k):
    return sum(
        (-1) ** j * comb(k, j) * (F(k, 2) - j) ** (k - 1) for j in range(k // 2 + 1)
    ) / factorial(k - 1)


def W(k):
    return (k - 1 / density(k)) / 2


def threshold(k, delta, A):
    assert 0 < A < W(k)
    return (k - (2 + delta) * A) / (W(k) - A)


def main():
    f6 = F(1843278661, 619634649)
    f7 = F(2481544970831731, 879752233213599)
    f8 = F("2.7183")
    old = (5 + f6 + f7 + f8) / 5
    b = F("2.70274")
    assert old - F(1, 2**14) < b < old < F("2.702763")
    tmax = F("9.732") * (old - b)
    assert 0 < tmax < F(".000225")
    tau = F(".0002251")
    low = F("2.7007")
    top = F("2.702763")
    assert low < (5 + f6 + f7 + F("2.708")) / 5
    assert F("2.708") < f7 * (1 - tau) < f6 < 3
    for k, M, f, loss in [
        (7, F(92720237, 118681920), f6, F(".15")),
        (8, F(90810695595467, 129884160000000), f7, F(".11")),
    ]:
        assert threshold(k, F(1, 3), M) == f
        assert M / (3 * (W(k) - M)) < loss
        assert (k - 1) / W(k - 1) < f
    # Uniform ranges for both determinant tests.
    assert 35 * tau < F(".01")
    assert 3 * F("1.01") * tau < F(".01")
    assert 6 * 3 * F("1.01") * tau < F(".005")
    assert 1 - F(".01") - tau > F(".989")
    assert 1 - F(".01") - 2 * F(".01") - F(".01") > 1 - (low - 2) + F(".25") + tau
    gap = f7 * (1 - tau) - top
    assert gap > F(".11")
    assert f7 + F(".11") * F(".011") < f6 * (1 - tau)
    assert f6 + F(".15") * F(".011") < 2 * (1 - tau) + F(".989")
    assert f6 + F(".15") * F(".011") < 3 - 4 * tau
    assert 5 * F("1.01") * tau * 4 < gap
    a0 = 1 - 2 * tau
    for A, denom in [(density(8) / (8 * density(9)), 8), (F(4062817, 12000000), 2)]:
        assert threshold(9, a0 / denom, A) < F("2.673") < low
    assert 9 / W(9) < low
    assert threshold(10, a0 / 4, F(".859")) < F("2.708")
    assert top - 2 * (1 - tau) < a0
    print("Ten-position nonlinear threshold", threshold(10, a0 / 4, F(".859")))
    # Joint branch sizes and collision tests.
    assert max(3 * 5 + 7, 3 * 6 + 4, 12 + 3) == 22
    assert 22 + 6 + 9 + 9 == 46
    assert 7 > 2 * 3
    assert F(12 - 3, 2) > 3 and 12 - 3 - 3 >= 4
    kappa = F(12, 49 * 6)
    assert kappa == F(2, 49)
    pi = 1 - 6 * kappa
    sigma = F(151, 200)
    assert F(3, 4) < sigma < pi == F(37, 49)
    assert pi - sigma == F(1, 9800) and pi / sigma == F(7400, 7399)
    assert 2 * F(21, 10) + 1 < F(11, 2) < 2 * 3
    assert 1 + 2 * F(21, 10) - F(11, 2) == -F(3, 10)
    rank_bound = 14
    assert max(r * (7 - r) for r in range(1, 7)) == 12 < rank_bound
    # Restricting the maximizing rectangle to a column equation.
    assert 11 - 1 == 10
    assert 10 + 1 / kappa == F("34.5")
    for r in (0, 1):  # in units of T
        h = F(r) + F(1, 100)
        loss = 10 + (1 - r) / kappa
        assert loss + r + 14 * h <= 35
        assert F("2.26") * loss + F("14.26") * r + 35 * h <= F("78.4")
    C = f6 + f7
    A = F("78.4") + F("4.26")
    B = 46 + 4 + 4 + 2 * F(".26")
    assert A == F("82.66") and B == F("54.52")
    assert A - C - F("8.26") < 69 and B - C - F("8.26") < 41
    for label, score in [
        ("Growing degree", 6 + C - 4 * b + 69 * tmax),
        ("Final", 6 + F("2.708") + C - 5 * b + 41 * tmax),
    ]:
        assert score < 1
        print(label, "margin", 1 - score)
    print("Weighted cutoff", b)


if __name__ == "__main__":
    main()
