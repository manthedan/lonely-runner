"""Exact margins for the full graph and the disjoint column classes."""

from fractions import Fraction as F
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Assertions required.")


def threshold(k, c, A):
    density = sum(
        (-1) ** i * comb(k, i) * (F(k, 2) - i) ** (k - 1) for i in range(k // 2 + 1)
    ) / factorial(k - 1)
    W = (k - 1 / density) / 2
    assert W > A and 2 * W > F(k, 2) + A
    out = (k - (2 + c) * A) / (W - A)
    assert out > 2 + c
    return out


beta = F("2.698")
top = F("2.7042")
cut = F(".022")
loss = F(".0325")
sigma = F(".00649")
epsilon = F(1, 10**6)
assert 5 * (sigma + epsilon) < loss
assert beta > F(8, 3)
assert 1 - cut - loss > F(".944")
assert 2 * (2 - F(".944")) < beta

A7 = F(92720237, 118681920)
A8 = F(90810695595467, 129884160000000)
A9 = F(5078021051, 8064000000)
initial = threshold(9, F(1, 2), F(4062817, 12000000))
assert initial == F(50824132901545, 19058389960618) < beta
shift = threshold(10, F(".249999"), F(".8375"))
assert shift < F("2.70448") < beta + sigma
d7, d8, d9 = (threshold(k, (1 + cut) / 3, A) for k, A in ((7, A7), (8, A8), (9, A9)))
f = threshold(7, F(1, 3), A7)
f_minus = threshold(7, F(".944") / 3, A7)
g = threshold(8, F(1, 3), F(".631"))
assert top < d9 < d8 < d7 < 3
assert top + sigma < g < f < f_minus < 3
print("Initial and shifted", initial, shift)
print("Direct", d9, d8, d7)
print("Later", g, f, f_minus)

direct = 5 * beta - 5 - d7 - d8 - d9 + cut
early = 1 - cut - loss - 5 * sigma
later = 4 * beta - 5 - f - g - sigma
assert direct > F(".0014")
assert later > F(".0042")
assert min(direct, later, early) - 14 * epsilon > F(".001")
first = 1 - cut - loss - 3 * (3 - beta)
second = 3 * beta - 5 - cut - 2 * loss - f_minus
assert second > F(".0238")
assert min(first, second) - 14 * epsilon > cut
print("Full margins before increases", direct, later, early)
print("Class margins before increases", first, second)

descent = 2 - (4 - beta) / 2
assert descent == F("1.349")
step = descent / 1000
assert beta + 5 * step > top
assert step > (top - beta) / 10
reserve = beta - top - (4 - top) * loss / 2 + (2 - (4 - top) / 2) * cut
assert reserve > F(".0024")
print("One reduction reserve", reserve)
print("All exact comparisons passed.")
