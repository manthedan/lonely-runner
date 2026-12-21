"""Exact section integrals, Python 3.10+. Give an ordered-slots path if needed."""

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


def calc(k, d, target, value):
    l = k - d
    b = sum(
        (-1) ** j * comb(k, j) * (F(k, 2) - j) ** (k - 1) for j in range(k // 2 + 1)
    ) / factorial(k - 1)
    W = (k - 1 / b) / 2
    forms = []
    for i in range(k - 2):
        forms.append((k - 1 - i,) + (0,) * i + (-1,) + (-2,) * (k - 2 - i) + (0,))
    for i in range(l + 1):
        for J in combinations(range(i + 1, k - 1), l - i):
            forms.append(
                (l - i,) + tuple(int(a < i) - int(a in J) for a in range(k - 1)) + (-1,)
            )
    M = volume((1,) * (k - 1) + (l,), forms) / b
    bound = (k - (2 + F(2, l + 1)) * M) / (W - M)
    assert M == value
    assert 0 < M < W and 2 + F(2, l + 1) < bound < target
    print(
        "dimension, slots, section, weight, mean, threshold",
        d,
        k,
        b,
        W,
        M,
        bound,
        flush=True,
    )


if __name__ == "__main__":
    calc(6, 4, F("2.953"), F(4716827, 7776000))
    calc(8, 5, F("2.795"), F(1164419670589757243, 1299085782220800000))
    calc(9, 6, F("2.699"), F(1267386487316344560054661, 1543845112284829315500000))
