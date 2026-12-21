"""Measure of the simultaneous intervals, with every numerator lift counted."""

from collections import Counter
from fractions import Fraction as F
from math import gcd

counts = Counter()


def test(x, y, c, B):
    z = (7 * x + 13 * y) // c
    assert c * z == 7 * x + 13 * y
    assert len({x, y, z}) == 3 and gcd(x, y, z) == 1
    J = gcd(x, y)
    R, M = F(1, B), max(x, y)
    T = 10 + F(200, c)
    H = M * R // (J * J * T * c)
    assert H
    lo = 2 * H * R / (M * T)
    hi = 8 * R * R * J / c
    total = F(0)
    small = 0
    # Positive displacements suffice by symmetry.
    for d in range(c, 2 * M // B + 1, c):
        if d % J:
            continue
        a = (-(d // J) * pow(y // J, -1, x // J)) % (x // J)
        b = (d + y * a) // x
        length = F(0)
        for k in range(J):
            nx = a + k * (x // J)
            ny = b + k * (y // J)
            assert x * ny - y * nx == d
            u = 7 * nx + 13 * ny
            if u % c:
                counts["lift misses"] += 1
                continue
            nz = u // c
            cross = (y * nz - z * ny, z * nx - x * nz, d)
            assert cross == (-(7 * d // c), -(13 * d // c), d)
            hits = ((x, nx), (y, ny), (z, nz))
            left = max((n - R) / m for m, n in hits)
            right = min((n + R) / m for m, n in hits)
            length += max(0, right - left)
            counts["solutions"] += 1
        assert length <= 2 * J * R / M
        counts["slices"] += 1
        if d % (J * J * c) == 0 and d // (J * J * c) <= H:
            small += 1
            assert length >= 2 * R / (M * T)
        total += 2 * length
    assert small == H
    assert lo <= total <= hi
    counts["witness displacements"] += H
    counts["windows"] += 1
    counts["mixed gcd"] += J > 1


for j, d, c in ((1, 10, 5), (1, 10, 10), (2, 10, 10), (2, 20, 4)):
    x = 18000 + j
    y = x + d
    for B in (6, 13):
        test(x, y, c, B)
        test(y, x, c, B)
assert min(counts.values()) > 0 and len(counts) == 6
for k, n in sorted(counts.items()):
    print(k, n)
