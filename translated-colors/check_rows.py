"""Exact tests for two horizontal rows and the reversal of short directions."""

from collections import Counter
from itertools import product
from math import gcd
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions")


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def cross(x, y):
    a, b, c = x
    d, e, f = y
    return b * f - c * e, c * d - a * f, a * e - b * d


def row_moves():
    cases = 0
    for w in product(range(-2, 3), repeat=3):
        for u, v in product(list(product(range(-1, 2), repeat=3)), repeat=2):
            slope = cross(v, u)
            if not any(slope):
                continue
            direction = cross(w, v)
            assert not dot(w, direction)
            assert not dot(v, direction)
            assert dot(u, direction) == dot(slope, w)
            cases += 1
    print("Row moves", cases)


def reversal():
    rng = Random(20631)
    cases = 0
    for dim in (1, 2):
        for k in range(2, 7):
            for _ in range(32):
                forms = [rng.choice(list(product((-1, 1), repeat=3))) for _ in range(k)]
                w = [rng.randrange(-20, 21) for _ in range(3)]
                ns = [[rng.randrange(-6, 7) for _ in range(dim)] for _ in range(k)]
                x = [rng.randrange(-30, 31) for _ in range(dim)]
                y = rng.randrange(11)
                ys = [rng.randrange(11) for _ in range(k)]
                for mask in range(1, 2**k):
                    pos = [j for j in range(k) if mask >> j & 1]
                    index = rng.randrange(3)
                    t = rng.randrange(-12, 13)
                    z = rng.randrange(11)
                    w2 = w.copy()
                    w2[index] -= t
                    for i in range(dim):
                        step = sum(forms[j][index] * ns[j][i] for j in pos)
                        before = x[i] + sum(dot(forms[j], w) * ns[j][i] for j in pos)
                        after = (
                            x[i]
                            + t * step
                            + sum(dot(forms[j], w2) * ns[j][i] for j in pos)
                        )
                        assert before == after
                    ys2 = ys.copy()
                    ys2[pos[0]] -= z
                    assert (y + sum(ys[j] for j in pos)) % 11 == (
                        y + z + sum(ys2[j] for j in pos)
                    ) % 11
                    cases += 1
    print("Reversed short-coordinate moves", cases)


def kernel_pairs():
    rows = list(product(range(-1, 2), repeat=2))
    cases = 0
    for matrix in product(rows, repeat=4):
        x, y = zip(*matrix, strict=True)
        minors = [x[i] * y[j] - y[i] * x[j] for i in range(4) for j in range(i + 1, 4)]
        index = gcd(*minors)
        if not index:
            continue
        # The columns of the Gram matrix have the same dot-product expansion.
        assert dot(x, x) * dot(y, y) - dot(x, y) ** 2 == dot(minors, minors)
        assert dot(minors, minors) % (index**2) == 0
        sums = Counter((dot(x, t), dot(y, t)) for t in product(range(-1, 2), repeat=4))
        # Once the two parameters away from a pivot pair are fixed,
        # every target has at most one representation.
        assert max(sums.values()) <= 9
        assert sum(sums.values()) == 81
        cases += 1
    print("Full-rank four-step matrices", cases)


def contraction():
    # Fix one increment. The square after averaging at the other
    # increment can only decrease under convolution by extra shifts.
    total = 0
    for signs in product((-1, 1), repeat=7):
        for step in range(7):
            f = [signs[j] * signs[(j + step) % 7] for j in range(7)]
            for a, b in product(range(1, 5), repeat=2):
                shifts = [-a, 0, a]
                values = [sum(f[(j + s) % 7] for s in shifts) for j in range(7)]
                doubled = [
                    sum(values[(j + b * s) % 7] for s in (-1, 0, 1)) for j in range(7)
                ]
                assert dot(doubled, doubled) <= 9 * dot(values, values)
                total += 1
    print("Box norm contraction checks", total)


if __name__ == "__main__":
    row_moves()
    reversal()
    kernel_pairs()
    contraction()
