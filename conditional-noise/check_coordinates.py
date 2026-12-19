"""Exact finite tests for the clock displacement and dilation formulas."""

from fractions import Fraction as F
from math import gcd, lcm


def val(n, p):
    assert n > 0
    a = 0
    while n % p == 0:
        a += 1
        n //= p
    return a


dilations = fixed = 0
for p in (2, 3, 5):
    for i in range(1, 14):
        for j in range(1, 9):
            h = F(i, j)
            k = val(i, p) - val(j, p)
            unit = h * F(p) ** (-k)
            assert (unit.numerator * unit.denominator) % p
            for level in (0, 1, 4):
                for gamma in (F(-5, 2), F(11, 15), F(2)):
                    for rotation in (1, 1 + p):
                        new = rotation * unit * gamma / F(p**level)
                        scaled = h * rotation * (gamma * F(p) ** (-k)) / F(p**level)
                        assert new == scaled
                        dilations += 1
                        if k == 0:
                            assert new == h * rotation * gamma / F(p**level)
                            fixed += 1
print("dilation tests", dilations, "with fixed clock", fixed)

cases = nonzero = 0
for p, q in ((2, 3), (3, 2), (2, 5), (5, 2)):
    for height in range(4):
        order = p**height
        rotations = [k for k in range(order) if gcd(k, order) == 1]
        for d in (1, 2):
            for v in range(1, 10):
                for w in range(1, 10):
                    H = lcm(d * v, d * w)
                    L = lcm(H, order)
                    counts = {}
                    for k in rotations:
                        for i in range(H):
                            j = (k * (L // order) + i * (L // H)) % L
                            j = min(j, L - j)
                            if j:
                                counts[j] = counts.get(j, 0) + d * d * v * w // H
                    for b in (
                        0,
                        min(val(v, q), val(w, q)),
                        1 + max(val(v, q), val(w, q)),
                    ):
                        R = max(abs(val(v, q) - b), abs(val(w, q) - b))
                        for J in (R + 1, R + 2):
                            step = q ** (J - b + val(L, q))
                            assert step >= q ** (J - R)
                            for NA in (6, 23):
                                bound = 8 * d * d * v * w * order
                                weighted = sum(
                                    c * max(0, 2 * L - k * NA)
                                    for k, c in counts.items()
                                    if k % step == 0
                                )
                                assert weighted * NA * q ** (J - R) <= bound * L
                                cases += 1
                                nonzero += weighted > 0
assert nonzero > 0
print("coordinate tests", cases, "positive overlap", nonzero)

charges = shared = 0
for p in (2, 3, 5):
    for high in range(1, 29):
        for J in range(1, val(high, p) + 1):
            for h in range(5):
                for k in (0, 1, 3):
                    delta = F(k, p**h)
                    numerators = set()
                    for n in range(high):
                        for low in range(1, 18):
                            if val(low, p) + J > val(high, p):
                                continue
                            if ((F(n, high) + delta) * low).denominator == 1:
                                numerators.add(n)
                    assert len(numerators) * p**J <= high
                    charges += 1
                    shared += len(numerators)
print("shared center charges", charges, "shared numerators", shared)
