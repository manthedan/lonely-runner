"""Exact margins in the local determinant, shifted comparison and modular descent."""

from fractions import Fraction as F
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Assertions required.")


def density(k):
    return sum(
        (-1) ** i * comb(k, i) * (F(k, 2) - i) ** (k - 1) for i in range(k // 2 + 1)
    ) / factorial(k - 1)


def width(k):
    return (k - 1 / density(k)) / 2


mu = F("2.7")
sigma = F(".00448")
cutoff = F(".249999")
A = F(".8375")
M = {
    7: F(92720237, 118681920),
    8: F(90810695595467, 129884160000000),
    9: F(4062817, 12000000),
    10: A,
}
assert M[7] > F(".772")


def threshold(k, d):
    return (k - (2 + d) * M[k]) / (width(k) - M[k])


for k, m in M.items():
    assert width(k) > m and 2 * width(k) > F(k, 2) + m

f6 = threshold(7, F(1, 3))
f7 = threshold(8, F(1, 3))
assert f6 == F(1843278661, 619634649)
assert f7 == F(2481544970831731, 879752233213599)
assert threshold(9, F(1, 2)) < mu
assert threshold(10, cutoff) < mu + sigma
assert 4 * cutoff < 1
score = 6 + f6 + f7 - 4 * mu + sigma
assert 1 - score > F(".000005")
print("Nine slots", threshold(9, F(1, 2)))
print("Eight slots", f7)
print("Seven slots", f6)
print("Ten slots", threshold(10, cutoff))
print("Storage before margins", score)
print("Available margin", 1 - score)

slopes = {k: M[k] / (3 * (width(k) - M[k])) for k in (7, 8)}
bound = F("2.70419")
tmax = 3 * (bound - mu)
assert tmax == F(".01257")
assert sum(slopes.values()) < F(1, 3)
assert bound + sigma < f7
assert f7 + tmax * slopes[8] < f6
assert f6 + tmax * slopes[7] < 3
assert 2 * (1 + tmax) < mu
assert 5 * sigma < 1 - tmax
assert 2 - (F("1.3") - F(1, 3)) / 2 - F(1, 3) > F("1.18")
assert F(".65") >= F(1, 6) and F(".85") >= F("1.15") / (6 * F(".65"))
print("Combined slope", sum(slopes.values()))
print("All comparisons passed.")
