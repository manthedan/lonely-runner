"""Exact examples for the packing with three lines through C = 17/6."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import ceil, floor

if not __debug__:
    raise RuntimeError("Enable assertions")

C = F(17, 6)
U = F(20, 13)


def geometry():
    lines = Counter()
    assert (1 - (F(17, 30) - F(13, 24))) * F(2, 3) == 1 / U
    for j, three in product(range(720), (True, False)):
        x = F(2 * j + 1, 1440)
        if F(13, 24) < x < F(17, 30):
            continue
        eps = F(1, 10_000)
        dz = eps**2
        if F(1, 12) < x < F(1, 6):
            z, y = F(1, 3) + dz, 3 - 2 * x - eps
            expected = [0]
            assert F(8, 3) < y < C
        elif F(1, 6) < x < F(1, 3):
            z, y = F(1, 3) + dz, C - x + eps
            expected = [-1, 0]
            assert F(5, 2) < y < F(8, 3)
            assert F(13, 6) < y - x < F(5, 2)
        elif F(7, 18) < x < F(17, 24) and three:
            z, y = F(1, 4) + dz, C - x + eps
            assert F(17, 8) < y < F(22, 9)
            expected = [0]
            if x > F(7, 12):
                assert F(17, 12) < y - x < F(5, 3)
                expected = [-1, 0]
        else:
            low = F(0)
            if x < F(1, 12):
                low = F(1, 3)
            elif x < F(7, 18):
                low = F(1, 4)
            elif x < F(13, 24):
                low = F(1, 5)
            upper = (1 - x) / (C - x)
            assert low < upper
            z = (low + upper) / 2
            y = (C + (1 - x) / z + x) / 2
            expected = []
        assert 0 < z < 1 and x + C * z < 2
        four = F(7, 18) < x < F(17, 24) and not three
        assert floor(min(C / x, 1 / z)) <= 2 + (x > F(1, 3)) + four
        left = (1 - x) / z
        right = min(C, (1 + x) / z)
        hits = range(ceil((left - y) / x), floor((right - y) / x) + 1)
        assert list(hits) == expected
        lines[1 + len(expected)] += 1
    print("Patches by line count", *(lines[k] for k in (1, 2, 3)))


def coupling():
    total = 0
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        marginals = [Counter() for _ in range(3)]
        distance = F(0)
        for x, y in product(range(p), repeat=2):
            forms = (x, y, (y - x) % p)
            if x == y == 0:
                w = F(0)
            elif 0 in forms:
                w = F(p, p - 1)
            else:
                w = F(p * (p - 3), (p - 1) * (p - 2))
            for ctr, r in zip(marginals, forms):
                ctr[r] += w
            distance += abs(w - 1)
            total += 1
        assert distance == 6
        assert all(all(c[j] == p for j in range(p)) for c in marginals)
    print("Three local marginals tested on entries", total)


def distribution(b):
    # Parities at p and q, with their joint probabilities.
    parities = [(0, 1, F(1, 4))]
    if b:
        parities.append((1, 0, F(3, 4)))
    else:
        parities.extend([(1, 0, F(1, 2)), (1, 1, F(1, 4))])
    j, k, diff = Counter(), Counter(), Counter()
    for a, c, prob in parities:
        for x in range(1 if b else 3):
            if b or a == 0:
                options = (1, 2) if x == 0 else ((-x) % 3,)
            elif c:
                options = (1, 2)
            else:
                options = ((x + 1) % 3, (x + 2) % 3)
            for y in options:
                w = prob / ((1 if b else 3) * len(options))
                assert a or c
                assert x or y
                j[a, x] += w
                k[c, y] += w
                diff[(c - a) % 2, (y - x) % 3] += w
    for a, x in product(range(2), range(3)):
        expect = F(1 + 2 * a, 4)
        assert j[a, x] == (expect * (x == 0) if b else expect / 3)
    return k, diff


def overlap():
    a, a_low = distribution(False)
    b, b_low = distribution(True)
    for h, r in product(range(2), range(3)):
        odd = F(h * int(bool(r)), 2)
        even = F(1 - h, 3)
        unit_even = F((1 - h) * int(bool(r)), 2)
        assert a[h, r] == (odd + even) / 2
        assert a_low[h, r] == (3 * odd + even) / 4
        assert b[h, r] == (odd + 3 * unit_even) / 4
        assert b_low[h, r] == odd
        cap = F(1, 6) if h else F(1, 9)
        assert 2 * a[h, r] / 3 <= cap
        assert a_low[h, r] / 3 + 2 * b[h, r] / 9 <= cap
    print("Compact overlap cells", 6)


def probability():
    def phi(x):
        return x**2 * ((U - 1) / 2 - x / 3)

    count = 0
    for i, j, k in combinations_with_replacement(range(41), 3):
        if i + j + k > 40:
            continue
        c, b, a = (F(r, 52) for r in (i, j, k))
        t = a + b + c
        d = b * c * (1 - a) - phi(a) - phi(b) - phi(c)
        assert d == -phi(a) - phi(t - a) + (U - t) * b * c
        assert d <= (1 - 3 * (U - 1) / 2) * t**2 / 9 <= t**2 / 36
        count += 1
    f = 1 - U + U**2 / 2 - U**3 / 6
    assert f - U**2 / 72 == F(103, 19773)
    print("Sorted probability triples", count, "miss bound", f - U**2 / 72)


if __name__ == "__main__":
    geometry()
    coupling()
    overlap()
    probability()
