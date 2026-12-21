"""Finite arithmetic checks for phase collisions. Run with assertions enabled."""

from collections import Counter
from itertools import product
from math import gcd


def weighted_records(x, y, height):
    """One pair, with repeated completions, both signs and nonconstant weights."""
    g = gcd(x, y)
    for a, b, c in product(range(-height, height + 1), repeat=3):
        if c == 0 or gcd(a, b, c) != 1:
            continue
        z, rem = divmod(-a * x - b * y, c)
        if rem or z <= 0:
            continue
        u = g // gcd(g, z)
        assert c % u == 0
        yield a, b, c, z, abs(c) // u, 1 + (z + 3 * a + 2 * c) % 5


def second_moments():
    count = groups = proper = shifted = 0
    for x in range(4, 35):
        for y in range(1, x + 1):
            g = gcd(x, y)
            X, Y = x // g, y // g
            if X < 3:
                continue
            H = 4
            records = list(weighted_records(x, y, H))
            for step, bins, shift in ((1, 2, 0), (2, 5, 1), (3, 11, -2)):
                T = max(2, X // 2 + 1)
                S = list(range(0, T, step))
                K = 1 + H * ((T - 1) * bins + X) // (bins * X)
                lifts = []
                for r in S:
                    j = r * pow(Y, -1, X) % X + (r % 5 - 2) * X
                    k = (j * Y - r) // X
                    assert j * Y - k * X == r
                    lifts.append((r, j, k))
                weight = lhs = 0
                by_f = Counter()
                for a, b, c, z, f, w in records:
                    weight += w
                    by_f[f] += w
                    arcs = Counter()
                    hits = {}
                    for r, j, k in lifts:
                        # Choose real lifts to intervals of width 1/bins,
                        # starting at -shift/(2*bins) on the circle.
                        ell, num = divmod(2 * bins * j * z + shift * x, 2 * bins * x)
                        label = num // (2 * x)
                        B = a * j + b * k + c * ell
                        arcs[label] += 1
                        values = hits.setdefault(label, {})
                        assert values.setdefault(B, r % f) == r % f
                        assert len(values) <= K
                    lhs += w * sum(n * n for n in arcs.values())
                    count += 1
                    shifted += int(f != abs(c))
                off = sum(
                    w
                    for r in S
                    for s in S
                    if r != s
                    for f, w in by_f.items()
                    if (r - s) % f == 0
                )
                assert lhs <= K * (len(S) * weight + off)
                proper += int(1 < K < len(S) and off < len(S) * (len(S) - 1) * weight)
                groups += 1
    assert shifted > 0 and proper > 0
    print(
        "Records, nontrivial u, moment tests, nonsingleton tests:",
        count,
        shifted,
        groups,
        proper,
    )


def boxes():
    """Cover signed rank zero to rank three sums using common frequency boxes."""
    tested = 0
    for rank in range(4):
        X = 1_000_003
        for Y in (791, 78277, 565371):
            steps = (287101, 450001, -181111, 70274)[: rank + 1]
            bounds = (1, 2, 1, 2)[: rank + 1]
            cells = {}
            frequency = pow(Y, -1, X)
            # Delta = 1/3, use the exact subdivisions of Section 2.
            for r in range(30000):
                j = (frequency * r) % X
                remainders = tuple(j * p % X for p in steps)
                cell = tuple(
                    k * 3 * (rank + 1) * bound // X
                    for k, bound in zip(remainders, bounds)
                )
                cells.setdefault(cell, []).append(remainders)
            points = max(cells.values(), key=len)
            assert len(points) >= 2
            for coords in product(*(range(-b, b + 1) for b in bounds[1:])):
                values = [
                    v[0] + sum(a * t for a, t in zip(coords, v[1:])) for v in points
                ]
                assert 3 * (max(values) - min(values)) <= X
                tested += 1
    print("Signed sums in common arcs:", tested)


if __name__ == "__main__":
    second_moments()
    boxes()
