"""Exact thresholds for the four-omission comparison."""

from fractions import Fraction as F
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Assertions required.")


def W(k):
    density = sum(
        (-1) ** i * comb(k, i) * (F(k, 2) - i) ** (k - 1) for i in range(k // 2 + 1)
    ) / factorial(k - 1)
    return F(k, 2) - 1 / (2 * density)


def main():
    f6 = F(1843278661, 619634649)
    f7 = F(2481544970831731, 879752233213599)
    f8 = F(27183, 10000)
    assert 8 / W(8) < f8
    for k, M in [(9, F("0.6013")), (10, F("0.9261"))]:
        assert W(k) > M
        U = (k - (2 + F(1, k - 6)) * M) / (W(k) - M)
        assert U < f8
        print("Threshold for", k, "positions", U)
    C = f6 + f7 + f8
    b = (5 + C) / 5
    floor = b - F(1, 2**14)
    assert F("2.702762943771984") < b < F("2.702762943771986")
    assert F("2.7027") < floor < b < f8 < f7 < f6 < 3
    assert 0 < 5 / (C - 8) < F("9.732")
    print("Endpoint", b)
    print("Slope", 5 / (C - 8))
    c6 = F(611844975235, 205569990094)
    c7 = F(56309911777265, 19901404710906)
    c8 = F(296633, 108417)
    assert f8 < c8 < c7 < c6 < 3
    assert 7 - f6 - f7 > 0
    bounds = [
        6 + f6 + f7 - 4 * floor + (7 - f6 - f7) * (1 - floor / c8),
        6 + c6 + c7 - 4 * floor,
        6 + c6 - 3 * floor + (4 - c6) * (1 - floor / c6),
        9 - 3 * floor,
    ]
    assert max(bounds) < 1
    print("Minimum remaining margin", 1 - max(bounds))


if __name__ == "__main__":
    main()
