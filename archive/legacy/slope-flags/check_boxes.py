"""Count residue lines, row boxes and two-position configurations."""

from itertools import product
from math import gcd, isqrt


def line(x, y, p):
    if x % p:
        return y * pow(x, -1, p) % p
    return p if y % p else None


def minima(p):
    pts = sorted(
        (max(abs(x), abs(y)), x, y)
        for x in range(-p, p + 1)
        for y in range(-p, p + 1)
        if x or y
    )
    shortest = {}
    second = {}
    for size, x, y in pts:
        l = line(x, y, p)
        ls = range(p + 1) if l is None else (l,)
        for label in ls:
            if label not in shortest:
                shortest[label] = (size, x, y)
            elif label not in second:
                _, a, b = shortest[label]
                if x * b != y * a:
                    second[label] = size
        if len(second) == p + 1:
            break
    assert len(shortest) == len(second) == p + 1
    for label, (size, x, y) in shortest.items():
        assert gcd(abs(x), abs(y)) == 1
        assert size <= isqrt(p)
        assert p <= 2 * size * second[label] <= 4 * p
    return shortest, second


def line_boxes(p):
    first, second = minima(p)
    tested = 0
    for L in (1, 2, 3, 5, 7, 11, 17, 31, 53):
        counts = [0] * (p + 1)
        common = 0
        for x, y in product(range(-L, L + 1), repeat=2):
            a = line(x, y, p)
            if a is None:
                common += 1
            else:
                counts[a] += 1
        for a, count in enumerate(counts):
            t = first[a][0]
            denom = min(L * L, t * L, p)
            assert (count + common) * denom <= 16 * L * L
            if count and L < second[a]:
                assert t <= L
            tested += 1
    return tested


def rank_drop(p):
    first, second = minima(p)
    tested = 0
    for L1, L2, L3 in ((2, 2, 1), (3, 2, 1), (3, 3, 2)):
        boxes = [list(product(range(-L, L + 1), repeat=2)) for L in (L1, L2, L3)]
        for x, y, z in product(*boxes):
            a = x[0] * y[1] - x[1] * y[0]
            b = x[0] * z[1] - x[1] * z[0]
            c = y[0] * z[1] - y[1] * z[0]
            if not (a or b or c) or a % p or b % p or c % p:
                continue
            labels = {line(*u, p) for u in (x, y, z)}
            labels.discard(None)
            assert len(labels) <= 1
            label = labels.pop() if labels else 0
            t = first[label][0]
            assert L1 >= second[label] and L2 >= t
            if z != (0, 0):
                assert L3 >= t
            gains = [min(L * L, L * t, p) for L in (L1, L2, L3)]
            assert 4 * gains[0] >= p
            assert gains[1] >= t * t
            if z != (0, 0):
                assert gains[2] >= t * t
            tested += 1
    return tested


if __name__ == "__main__":
    lines = sum(
        line_boxes(p) for p in (3, 5, 7, 11, 13, 17, 23, 31, 41, 47, 53, 71, 97)
    )
    pairs = sum(rank_drop(p) for p in (3, 5, 7, 11))
    print(f"boxes {lines:,} residue-line counts {pairs:,} independent rank drops")
