"""Exact calculations for the five-prime schedule and its applications."""

from fractions import Fraction as F
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Assertions required.")


def density(k):
    return sum(
        (-1) ** a * comb(k, a) * (F(k, 2) - a) ** (k - 1) for a in range(k // 2 + 1)
    ) / factorial(k - 1)


def W(k):
    return (k - 1 / density(k)) / 2


def rho(k):
    return k / W(k)


def threshold(k, h, amount):
    # Limiting determinant comparison, also covering the coefficient of
    # excess height e_0 in the modular argument.
    assert W(k) > amount
    assert 2 * W(k) > F(k, 2) + amount
    return (k - (2 + F(1, h)) * amount) / (W(k) - amount)


U = {
    6: F(29695004953, 63360000000),
    7: F(1924897644547, 4709600000000),
    8: F(40104870516717, 108236800000000),
}
M = {8: F(7063228433, 10080000000), 9: F(5078021051, 8064000000)}
c6 = F(611844975235, 205569990094)
c7 = F(56309911777265, 19901404710906)
c8 = F(296633, 108417)
f7 = F(29064087546319, 10302517519851)
f8 = F(47316817313997889, 17381517847713381)
for k, c in ((6, c6), (7, c7), (8, c8)):
    preliminary = density(k - 1) / ((k - 1) * density(k))
    radial = threshold(k, k - 1, preliminary)
    clipping = threshold(k, 2, U[k])
    assert radial <= c and clipping <= c
    if k > 6:
        assert 1 / (6 * density(k)) < U[k]
    print(k, "two omissions", radial, clipping, c)
assert threshold(8, 3, M[8]) == f7
assert threshold(9, 3, M[9]) == f8
print("three omissions", f7, f8)

assert (rho(7), rho(8), rho(9)) == (F(82418, 29689), F(2416, 893), F(4675014, 1764067))
C = c6 + f7 + f8
C0 = c6 + c7 + c8
B = (5 + C + rho(8)) / 6
bprime = (5 + C) / 5
epsilon = F(1, 2**13)
mu = B - epsilon
assert F("2.704189443196209") < B < F("2.704189443196210")
assert F("2.70") < mu < B < rho(8) < f8 < c8 < F(11, 4) < rho(7) < f7 < c7 < c6 < 3
assert c6 > F(374, 127)
assert rho(9) < mu and B + F(1, 2) > F(9, 8) * rho(7)
assert 2 * (3 - B) + sum(c - B for c in (rho(8), f8, f7, c6)) == 1
slope = 6 / (C + rho(8) - 8)
assert 0 < slope < F("1.861")
print("five-prime endpoint", B)
print("coefficient slope", slope)

# Weighted guards at the lower endpoint. Every expression here decreases
# as mu increases.
assert 8 < C < 9 and 5 < C0 < 9 and bprime < mu
assert 5 * (bprime - mu) + (9 - C) * (1 - mu / rho(8)) < 0
assert (C0 - 5) / f8 < 5
assert 5 + C0 - 5 * mu - (C0 - 5) * (1 - mu / f8) < 0
assert c6 + c7 > 5
assert 6 + c6 + c7 - 4 * mu < 1
assert 6 + c6 - 3 * mu + (4 - c6) * (1 - mu / c6) < 1
assert 9 - 3 * mu < 1
print("weighted and modular schedules passed")

# Bounds on raw weights. The enclosure log 2<.694 follows from the
# first terms of the exponential series.
a = F(".694")
assert sum(a**i / factorial(i) for i in range(9)) > 2
p, H, lam, R = F(".852"), F(".148"), F(".7040"), F(".7043")
assert mu - 2 > lam and B - 2 + F(".861") * epsilon < R
assert min((mu - 1) / 2, 1 - 2 * slope * epsilon) > p
assert max((3 - mu) / 2, slope * epsilon) < H
assert R / H > 3 and 1 + a + F(".57") * (R / H - 2) < F("3.27")
assert F("1.862") / H < 2 * F("1.410") / F(".1451")
ratio = F("1.04")
assert H / lam < ratio * F(".1451") / F(".7098")
assert F("3.27") * H**2 / (lam * p) < ratio * F("3.350") * F(".1451") ** 2 / (
    F(".7098") * F(".8549")
)
assert (ratio * 38 * F("1.063")) ** 2 * F(14, 13) ** 3 < 47**2
assert (2 * ratio * F(".134") * F("1.063") ** 14) ** 2 * (14 * a) ** 3 < 47**2
for x, A, pair, w in (
    (52, ".0946540", ".000199", ".00000122"),
    (60, ".0502879", ".001640", ".00001012"),
    (77, ".0137679", ".002827", ".00001745"),
    (81, ".0102268", ".002942", ".00001816"),
):
    margin = F(13, 124) - F(32, 2**20) - ratio * F(A)
    assert max(32 * F(pair), 96 * 27 * 2 * F(w)) < margin
    print(f"epsilon 2^-{x}, pair {pair}, weight {w}, margin {margin}")
