"""Rational margins and support counts for the twelve-label schedule."""

from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Assertions required.")


def density(k):
    return sum(
        (-1) ** j * comb(k, j) * (F(k, 2) - j) ** (k - 1) for j in range(k // 2 + 1)
    ) / factorial(k - 1)


def W(k):
    return F(k, 2) - 1 / (2 * density(k))


def threshold(k, A, l):
    assert W(k) > A
    return (k - (2 + F(1, l)) * A) / (W(k) - A)


def supports():
    checks = 0
    for d in (4, 5, 6, 7):
        n, p = d + 5, d + 2
        for s in range(2, p + 1):
            for slots in combinations(range(p), s):
                checks += 1
                if s <= 4:
                    continue
                consecutive = slots[-1] - slots[0] == s - 1
                if s <= p - 1 and consecutive:
                    assert s - 3 <= d - 2 and n - (p - s) >= s - 3 + 6
                elif s <= d:
                    union = {i + j for i in slots for j in range(n - p + 1)}
                    assert len(union) >= s + 4
                else:
                    assert slots[0] == 0 and slots[-1] == p - 1
        a = p if d == 7 else p + 1
        for s in range(5, d + 1):
            for slots in combinations(range(a), s):
                checks += 1
                union = {i + j for i in slots for j in range(n - a + 1)}
                if len(union) < s + 4:
                    assert len(union) == max(union) - min(union) + 1
                    assert len(union) >= p - 1
                    for j in set(range(n)) - union:
                        assert j < min(union) or j > max(union)
                assert s + 4 <= n
        assert d - 2 <= n - 2 and d + 1 + 2 <= n
    print("Support patterns", checks)


def main():
    f6 = F(1843278661, 619634649)
    f7 = F(2481544970831731, 879752233213599)
    f8 = F(47316817313997889, 17381517847713381)
    for k, M, f in (
        (7, F(92720237, 118681920), f6),
        (8, F(90810695595467, 129884160000000), f7),
        (9, F(5078021051, 8064000000), f8),
    ):
        assert threshold(k, M, 3) == f
        assert (k - 1) / W(k - 1) < f < 3
        print(k, "three omissions", f)
    A0 = density(8) / (8 * density(9))
    A = F(4062817, 12000000)
    assert threshold(9, A0, 8) < F("2.672")
    assert threshold(9, A, 2) < F("2.667")
    assert 9 / W(9) < F("2.672")
    print("Nine-slot thresholds", threshold(9, A0, 8), threshold(9, A, 2))
    C = f6 + f7 + f8
    b = (5 + C) / 5
    floor = b - F(1, 2**14)
    assert F("2.703552717704962") < b < F("2.703552717704964")
    assert 0 < 5 / (C - 8) < F("9.657")
    assert F("2.672") < floor < b < f8 < f7 < f6 < 3
    print("Endpoint", b)
    print("Slope", 5 / (C - 8))
    c6 = F(611844975235, 205569990094)
    c7 = F(56309911777265, 19901404710906)
    c8 = F(296633, 108417)
    C0 = c6 + c7 + c8
    assert f8 < c8 < c7 < c6 < 3
    assert C0 - 5 > 0 and -5 + (C0 - 5) / f8 < 0
    guards = [
        6 + C0 - 5 * floor - (C0 - 5) * (1 - floor / f8),
        6 + c6 + c7 - 4 * floor,
        6 + c6 - 3 * floor + (4 - c6) * (1 - floor / c6),
        9 - 3 * floor,
    ]
    assert all(x < 1 for x in guards)
    print("Minimum margin", 1 - max(guards))
    supports()


if __name__ == "__main__":
    main()
