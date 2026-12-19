"""Rational checks for the two sharp recurrence thresholds."""

from fractions import Fraction as F


def coefficients(beta):
    """Coefficients of C(c)=a-bc+dc^2 on the indicated active branches."""
    a = b = d = F(0)
    j_max = 4 if beta == F(1, 2) else 3
    for j in range(1, j_max + 1):
        s = sum((2 * beta) ** i for i in range(j))
        r = sum((4 * beta) ** i for i in range(j))
        u = F(1, 2 ** (j - 1))
        if j == 1:
            a += r * 3 / 8
            b += s / 2
        else:
            a += r * u * u / 2
            b += s * u
            d += s * s / (2 * r)
    return tuple((1 - beta) * t for t in (a, b, d))


def test(beta, lo, hi, lower_m, upper_m):
    a, b, d = coefficients(beta)
    print("beta", beta, "coefficients", a, b, d)

    def eq(c):
        return a - d * c * c - (b - 2 * d * c) ** 2

    assert eq(lo) < 0 < eq(hi)
    assert 2 * (b - 2 * d * hi) > hi
    for _ in range(80):
        mid = (lo + hi) / 2
        if eq(mid) < 0:
            lo = mid
        else:
            hi = mid
    assert lower_m < 1 / (b - 2 * d * lo) < 1 / (b - 2 * d * hi) < upper_m
    print("m strictly between", lower_m, "and", upper_m)
    f = F(2, 5)
    cst = a - b * f + d * f * f
    print("C(2/5)", cst)
    barrier = F(8, 5) if beta == F(1, 2) else F(77, 50)
    assert f * barrier + cst * barrier**2 < 1
    print("deficit at", barrier, 1 - f * barrier - cst * barrier**2)


if __name__ == "__main__":
    test(F(1, 2), F(2, 5), F(41, 100), F("1.6008284187"), F("1.6008284188"))
    test(F(1, 4), F(38, 100), F(39, 100), F("1.5415257773"), F("1.5415257774"))
