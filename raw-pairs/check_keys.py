"""Check arbitrary assignments in the key bound and the graph transfer."""

from collections import defaultdict
from itertools import permutations
from math import gcd

labels = [31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73]


def key(x, y, U, W):
    d = gcd(x, W)
    return x, d, U * y * pow(W // d, -1, x // d) % (x // d)


def group(x):
    rows = defaultdict(list)
    settings = defaultdict(set)
    for y, z in permutations(labels, 2):
        seen = set()
        for b in range(1, 18):
            for c in range(1, 18):
                if (b * y - c * z) % x or gcd(b, c, (b * y - c * z) // x) != 1:
                    continue
                U = gcd(b, 6)
                W = gcd(c, 10)
                F = gcd(b // U, 5)
                G = gcd(c // W, 3)
                if (U, W, F, G) in seen:
                    continue
                seen.add((U, W, F, G))
                rows[y, U, W, F, G].append((z, b // (U * F), c // (W * G)))
                settings[key(x, y, U, W)].add((y, U, W))
    return rows, settings


def test(x):
    rows, settings = group(x)
    pairs, nonunit, largeg, distinct, forced = 0, 0, 0, 0, 0
    for (y, U, W, F, G), row in rows.items():
        g = gcd(W * G, x)
        d = gcd(W, x)
        _, _, r = key(x, y, U, W)
        for (v, R1, S1), (w, R2, S2) in permutations(row, 2):
            P1 = g * S1 * R2
            P2 = g * S2 * R1
            assert v != w and (P1 * v - P2 * w) % x == 0
            assert (F * R1 * r - d * G * S1 * v) % (x // d) == 0
            pairs += 1
            nonunit += int(d > 1)
            largeg += int(g > d)

    for vertices in settings.values():
        for (v, U, W), (w, A, B) in permutations(vertices, 2):
            assert (U * B * v - A * W * w) % x == 0
            distinct += int(v != w)
    # Eliminate y at a common x,y,c. Keep a prescribed directed graph
    # on x,z by retaining only pairs whose two endpoints both pass.
    graph = {(x, z) for z in labels if (z * x + z) % 7 < 4}
    base = defaultdict(list)
    for y, z in permutations(labels, 2):
        if (x, z) not in graph:
            continue
        for b in range(1, 13):
            for c in range(1, 13):
                a, r = divmod(c * z - b * y, x)
                if not a or r or gcd(a, b, c) > 1:
                    continue
                base[y, c].append((z, a, b))
    for (y, c), row in base.items():
        for (v, a, b), (w, A, B) in permutations(row, 2):
            if v == w:
                continue
            det = a * B - A * b
            if not det:
                continue
            J = gcd(x, y)
            P = J * det // c
            assert P * c == J * det and P * x == J * B * v - J * b * w
            for p in (5, 7, 11, 13):
                if (J * b * B * c) % p and det % p == 0:
                    primitive = P // gcd(P, J * B, J * b)
                    assert primitive % p == 0 and (x, v) in graph
                    # Pair v,x survives the shorter-key test.
                    assert key(v, x, abs(primitive) // p, 1)[0] == v
                    forced += 1
    return pairs, nonunit, largeg, distinct, forced


if __name__ == "__main__":
    total = [sum(col) for col in zip(*(test(x) for x in (27, 32, 36, 54, 60, 72, 84)))]
    print("pairs nonunit restored distinct-label forced", *total)
    assert min(total) > 0
