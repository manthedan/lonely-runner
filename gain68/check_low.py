"""Finite grouped low-speed test and the two affine endpoint checks."""

from fractions import Fraction as F
from math import gcd, prod

from core import CBASE, MU, C, D, E

assert __debug__
base = 120
DVS = [d for d in range(1, base + 1) if base % d == 0]
n = len(DVS)
assert n == 16
slope = F(4, 15)
density = prod((1 - F(1, p)) / (1 - F(1, p**e)) for p, e in [(2, 4), (3, 2), (5, 2)])
assert density == F(1, 3)
phi = [sum(gcd(d, j) == 1 for j in range(1, d + 1)) for d in DVS]
masks = [sum(1 << i for i, a in enumerate(DVS) if a % d == 0) for d in DVS]
H = [0] * n
for subset in range(1, 1 << n):
    i = subset.bit_length() - 1
    score = -88 * subset.bit_count()
    for pop, mask in zip(phi, masks):
        here = subset & mask
        if here:
            score += pop * (base // DVS[(here & -here).bit_length() - 1])
            here &= here - 1
            if here:
                score -= pop * (base // DVS[(here & -here).bit_length() - 1])
    H[i] = max(H[i], score)
for i in range(1, n):
    H[i] = max(H[i], H[i - 1])
assert base * (1 - slope) == 88
intercept = (
    F(4, 3)
    * density
    * sum(F(v - (H[i - 1] if i else 0), base * DVS[i]) for i, v in enumerate(H))
)
assert intercept == F(41, 324)
print(1 << n, "patterns, prefix maxima scaled by", base, H)
print("Low charge intercept", intercept)

assert __debug__
c = F("0.45")
x = F(4, 3 * 21)
a = 1 - c * (2 - x)
zeta = sum(F(1, i * i) for i in range(1, 101)) + F(1, 101)
assert F(1) / zeta < F("0.608")
tail = (
    F("0.608") * F(8, 9 * 20) * a * a * (1 + 1 / (F("0.4") - c * x)) / (2 * (2 - 3 * x))
)
assert tail < F("0.000456")
assert 10555 + 959 + 456 < 12000
assert 6041 + 818 + 456 < 7400
print("Tail below 456 millionths. AUX and MAIN constants pass.")
assert D == F("0.068") and E == F(".000005") and CBASE + E == F(".136006")
mu = MU
A = mu * F("1.001") - 1
R = mu * F("1.0004") - 1
assert C >= F(".837")
assert F(".837") + R - F("0.5504") * mu > 0
for old, use, ends in [
    (False, False, [(F(".47"), F(".108")), (F(".5"), F(".106"))]),
    (False, True, [(F(".5"), F(".106")), (F(".6"), F(".083"))]),
    (True, True, [(F(".6"), F(".083")), (mu, F(".006"))]),
]:
    slope = (ends[1][1] - ends[0][1]) / (ends[1][0] - ends[0][0])
    assert -1 < slope < 0
    for ell, z in ends:
        h = mu - ell - z
        charge = (F(4, 15) * ell - F(41, 324)) if use else F(0)
        if old:
            aux = F(".421") * h * ell - F(".0068")
            main = F(".4504") * h * ell - F(".008435")
        else:
            aux = F(".626") * h * ell - F(".0127") - F(".045") * ell
            main = F(".5504") * h * ell - F(".0074") - F(".03") * ell
        f = aux - A * (mu - ell) - D - F(".000005") + charge * F(1, 2)
        g = main - h * (R + F(".4746") * z) - F(".136006") + F(".837") * z + charge
        assert min(f, g) > F(".0003")
        print("Old" if old else "New", ell, z, "gaps", f, g)
