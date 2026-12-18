"""Exact arithmetic for the height-two slice and its parity shifts."""

from itertools import product
from math import gcd


def sections():
    # Units 1/(2d). Corners of an open parallelogram need only closed lifts.
    tuples = corners = samples = 0
    for d in range(5, 18):
        n = 2 * d
        for a, b, c, e in product(range(2, n, 2), repeat=4):
            if a + b + c + e <= 3 * n:
                continue
            tuples += 1
            cx = (b + e - a - c) // 2
            cy = (c + e - a - b) // 2
            lp, lm = a + e - n, b + c - n
            assert 0 < lp < n and 0 < lm < n
            assert cx + cy == e - a and cx - cy == b - c
            for i, j in product(range(-1, 2), repeat=2):
                x = cx + (i * lp + j * lm) // 2
                y = cy + (i * lp - j * lm) // 2
                lo = max(0, x + y, n + x - b, n + y - c)
                hi = min(e, x + y + a, n + x, n + y)
                assert lo <= hi
                if i and j:
                    corners += 1
                else:
                    samples += 1
                    assert lo < hi
            assert max(0, n - b, n - c) < min(e, a, n)
    return tuples, corners, samples


def bases():
    total = even = heavy = 0
    for a, b, c, d in product(range(-9, 10), repeat=4):
        if abs(a * d - b * c) != 1:
            continue
        total += 1
        if (a + b + c + d) % 2 == 0:
            even += 1
            continue
        hits = 0
        for x, y in ((a + c, b + d), (a - c, b - d)):
            assert gcd(x, y) == 1 and (x + y) % 2 == 1
            assert x != y
            hits += x * y == 0
        assert hits <= 1
        heavy += hits
    return total, even, heavy


def subgroups():
    values = {1: 1, 2: 2, 4: 3}
    rows = 0
    for h, d, s in product(values, values, (1, 2)):
        if h * d > 4 or d < s or d // s > 2:
            continue
        assert 4 - values[h * s] >= d // s
        assert 4 - values[d] >= values[h]
        rows += 1
    return rows


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions")
    print("weights, corners, strict samples", *sections())
    print("bases, even centers, single overlaps", *bases())
    print("subgroup inequalities", subgroups())
