"""Exact margins for the two weighted comparisons and sparse divisor bound."""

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


def tails():
    kappa = F(1, 13)
    assert (1 - 6 * kappa, 5 * kappa) == (F(7, 13), F(5, 13))
    assert 4 * F(7, 13) > 1
    assert F(5, 13) * F(13, 14) > F(1, 4)
    assert F(7, 13) * F(13, 14) == F(1, 2)
    assert F(13, 14) + F(".001") < F(".94") < 1
    assert F("2.1") + F(".001") * 6 == F("2.106") < 2 * F("1.1")
    assert F("2.1") / 2 == F("1.05")
    assert 1 + 2 * F("2.1") - F("5.5") == F("-.3")
    assert F("5.5") - 6 == F("-.5")
    assert F(".0005") * 8001 > 4
    assert max(i * (7 - i) for i in range(1, 7)) == 12
    for r in (F(0), F(1)):
        h = r + F(".01")
        loss = (1 - r) / kappa
        assert 10 + loss + r + 13 * h <= F("24.2")
        b = F("2.26") * loss + F("13.26") * r + F("6.6") * h
        assert b + 10 + 13 * h <= F("43.3")
        assert b + F("2.26") * 10 + 3 * h <= F("52.1")
    print("Sparse rectangle and divisor margins verified")


def main():
    f6, f7, f8 = F("2.973012"), F("2.820075"), F("2.71739")
    for p, f in enumerate((f6, f7, f8), start=6):
        assert p / W(p) < f
        assert 2 + F(1, 3) < f
    c6 = F(611844975235, 205569990094)
    c7 = F(56309911777265, 19901404710906)
    c8 = F(296633, 108417)
    floor = F("2.70")
    assert F("2.672") < floor < f8 < c8 < f7 < c7 < f6 < c6 < 3
    A = f6 + f7
    C = A + f8
    assert 6 > A and 5 < c6 + c7 and 4 > c6
    scores = [
        6 + A - 4 * floor + (6 - A) * (1 - floor / c8),
        6 + c6 + c7 - 4 * floor + (5 - c6 - c7) * (1 - floor / c8),
        6 + c6 - 3 * floor + (4 - c6) * (1 - floor / c6),
        9 - 3 * floor,
    ]
    assert (c6 + c7 - 5) / c8 < 4
    assert max(scores) < 1
    print("Short schedule margin", 1 - max(scores))
    b = F("2.702")
    top = F("2.7021")
    assert C > 7 and (5 + C) / 5 < top
    tmax = (5 + C - 5 * b) / (C - 7)
    assert 0 < tmax < F(".000316")
    tau = F(".000317")
    print("Maximum 1-alpha", tmax)
    assert F("24.2") * tau < F(".01")
    assert 6 * F("1.1") * F("1.01") * tau < F(".003")
    assert 1 - F(".01") - tau > F(".989")
    assert 1 - 4 * F(".01") > 1 - (b - 2) + F(".25") + tau
    gap = f7 * (1 - tau) - top
    assert gap > F(".11")
    assert f7 + F(".11") * F(".011") < f6 * (1 - tau)
    assert f6 + F(".15") * F(".011") < 2 * (1 - tau) + F(".989")
    assert f6 + F(".15") * F(".011") < 3 - 4 * tau
    assert 5 * F("1.01") * tau * F("2.1") < gap
    a0 = 1 - 2 * tau
    for A0, den in [(density(8) / (8 * density(9)), 8), (F(4062817, 12000000), 2)]:
        assert threshold(9, a0 / den, A0) < F("2.673") < b
    assert 9 / W(9) < b
    assert threshold(10, a0 / 4, F(".859")) < F("2.708")
    assert top < F("2.708") < f7 * (1 - tau)
    assert top - 2 * (1 - tau) < a0
    print("Ten-slot nonlinear threshold", threshold(10, a0 / 4, F(".859")))
    assert 9 + 10 + 8 == 27
    cost1 = F("52.1") + F("4.26")
    cost2 = 27 + 4 + 4 + 2 * F(".26")
    assert cost1 == F("56.36") and cost2 == F("35.52")
    slope = A + F("8.26")
    assert slope < min(cost1, cost2)
    T = tmax + F(".000001")
    for label, score in [
        ("Six rows", 6 + A - 4 * b + cost1 * T - slope * tmax),
        ("Forced incidences", 6 + F("2.708") + A - 5 * b + cost2 * T - slope * tmax),
    ]:
        assert score < 1
        print(label, "margin", 1 - score)
    print("Weighted cutoff", b)


if __name__ == "__main__":
    tails()
    main()
