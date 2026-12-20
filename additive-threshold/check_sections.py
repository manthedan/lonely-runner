"""Check rational weighted-jet thresholds with the ordered-slots volume code."""

import runpy
import sys
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
base = (
    Path(sys.argv[1])
    if len(sys.argv) > 1
    else Path(__file__).resolve().parents[1] / "ordered-slots"
)
volume = runpy.run_path(str(base / "check_volume.py"))["volume"]


thresholds = {4: F("2.9273"), 5: F("2.7973"), 6: F("2.727"), 7: F("2.68")}


def local(k):
    b = sum(
        (-1) ** j * comb(k, j) * (F(k, 2) - j) ** (k - 1) for j in range(k // 2 + 1)
    ) / factorial(k - 1)
    W = (k - 1 / b) / 2
    if k <= 7:
        forms = []
        for i in range(k - 2):
            forms.append((k - 1 - i,) + (0,) * i + (-1,) + (-2,) * (k - 2 - i) + (0,))
        for i in range(3):
            for J in combinations(range(i + 1, k - 1), 2 - i):
                paid = J[-1] if J else 0
                costs = [
                    (2 if j == paid else 1) * (int(j < i) - int(j in J))
                    for j in range(k - 1)
                ]
                forms.append((-sum(min(0, z) for z in costs), *costs, -2))
        M = volume((1,) * (k - 1) + (2,), forms) / b
        assert (W, M) == {
            6: (F(23, 11), F(9129609, 19712000)),
            7: (F(29689, 11774), F(72195591198877, 176643202680000)),
        }[k]
    else:
        M = F(1)
    assert W > 2 * M
    out = (k - F(8, 3) * M) / (W - M)
    assert out < thresholds[k - 2] < 3 and thresholds[k - 2] > F(8, 3)
    print("slots", k, "W", W, "M bound", M, "threshold", out, flush=True)


def compare():
    b = F("2.694")
    a = F("0.952")
    eps = F("0.00001")
    c6 = F(611844975235, 205569990094)
    c7 = F(56309911777265, 19901404710906)
    assert 9 - 3 * b < 1
    assert 6 + c6 - 3 * b + (4 - c6) * (1 - b / c6) < 1
    assert b / c7 > a
    f = thresholds
    assert f[4] * a > b and f[7] < b
    for d in [5, 6, 7]:
        lo = max(a, b / f[d - 1])
        hi = min(F(1), b / f[d])
        assert lo < hi
        for alpha in [lo, hi]:
            L = 1 + 2 * alpha - b
            n = d + 4
            P = F(0)
            cost = F(0)
            # At d=5,6, upper endpoint means a one-sided limit.
            for i, j in enumerate(range(d, 3, -1), 1):
                assert (
                    f[j] * alpha < b + P or i == 1 and f[j] * alpha == b
                ) and b + P < 3 * alpha
                new = (f[j - 1] * alpha - b if j > 4 else L) + i * eps
                assert new > P
                cost += (j - 2) * (new - P)
                P = new
            S = 2 * L + sum(f[j] * alpha - b for j in range(4, d)) + 20 * eps
            assert P >= L + eps and cost <= S
            price = S + (n + 1) * (1 - alpha) + 2 * eps
            assert price < F("0.997")
            print("d", d, "alpha", alpha, "price", price)


for k in range(6, 10):
    local(k)
compare()
