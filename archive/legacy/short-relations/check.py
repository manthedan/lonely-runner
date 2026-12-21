"""Exact finite checks for the overlap and short-relation estimates."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, pairwise, product
from math import gcd, lcm


def fall2(x):
    return x * (x - 1)


def verify_displacements():
    # Twice g, twice f from the first displacement. Four times F and G
    # from the two-displacement bound. All comparisons use integers.
    def costs(n):
        a = fall2(n)
        g2 = a * (min(max(2 * n - 4, 0), 13) - 12) + 32 * (n - 1)
        f2 = (n - 1) * (n - 4)
        four_f = -8 * n + 5 * a + 6 * (n == 2) + 2 * (n == 3)
        four_g = 2 * a * min(max(n - 2, 0), 8) - four_f
        return g2, f2, four_f, four_g

    data = [costs(i) for i in range(201)]
    count = 0
    for a, b, c in product(range(100), repeat=3):
        if a + b == 0 or a + c == 0:
            continue
        p, q = data[a + b], data[a + c]
        u, v = b + c, fall2(b) + fall2(c)
        assert p[0] + q[0] >= 2 * data[a][1] + 8 * u - 6 * v - 24 * b * c
        assert p[2] + q[2] >= -16 * a + 10 * fall2(a) + 8 * a * u - 16 * b * c
        assert 6 * (p[3] + q[3]) >= 4 * (
            136 - 112 * a - 44 * u + 29 * fall2(a) + 32 * a * u + 9 * v - 24 * b * c
        )
        count += 1
    print(
        f"Checked three integer inequalities on {count} positive count configurations"
    )

    # Equality at four inputs verifies each of these cubic or lower
    # degree identities on the whole line.
    for m in map(Q, (0, 1, 2, 3)):
        s, r = Q(1, 5), Q(2, 5)
        a, d = m - s, m - r
        f = -4 * a + Q(5, 2) * a * a + 4 * a * s - 4 * s * s
        g = (136 - 112 * d - 88 * r + 29 * d * d + 64 * d * r - 6 * r * r) / 6
        extra = Q(4, 3) * (m - Q(67, 40)) ** 2 + Q(1, 80)
        assert f + g == 6 * m * m - 18 * m + 20 + extra
        u = (6 - m) / 17
        assert (
            2 - 2 * (m - u) + (m - u) ** 2 / 2 + 4 * u - 9 * u * u
            == 2 - 2 * m + m * m / 2 + (6 - m) ** 2 / 34
        )
        for w in map(Q, (0, 1, 2, 3)):
            assert f + g + 6 * (m - 1) * (w - m) - w**3 == extra + (2 - w) * (
                w * w + 2 * w + 10 - 6 * m
            )
    eta = Q(1, 10**5)
    assert (2 * (1 + eta) / (1 - eta)) ** 3 < 8 + Q(1, 320)
    print("Verified polynomial identities and majorant constant")


def verify_arcs():
    # Check the full moment expansion and both oriented load bounds at
    # every time cell on explicit lists with centers of mixed multiplicity.
    cells = mixed_cells = large_cells = 0
    for n, speeds in [
        (12, tuple(range(1, 13))),
        (12, (84, 167, 168, 250, 333, 416, 499, 582, 665, 748, 831, 914)),
        (10, (2, 3, 5, 10, 15, 20, 25, 30, 40, 60)),
        (14, (1, 2, 3, 6, 7, 8, 10, 12, 16, 21, 24, 28, 29, 32)),
        (8, (7, 13, 35, 49, 70, 77, 91, 161)),
    ]:
        scale = n * lcm(*speeds)
        cuts = sorted(
            {0, scale}
            | {
                ((n * i + s) * (scale // (n * v))) % scale
                for v in speeds
                for i in range(v)
                for s in (-1, 1)
            }
        )
        loads = Counter()
        for left, right in pairwise(cuts):
            h = left + right
            centers = {}
            for v in speeds:
                m = (v * h + scale) // (2 * scale)
                if n * abs(v * h - 2 * m * scale) <= 2 * scale:
                    centers[v] = m * (scale // v) % scale
            picked = {}
            for v, center in centers.items():
                picked.setdefault(center, v)
            x, y = len(picked), len(centers) - len(picked)
            cells += 1
            if x < 3:
                continue
            mixed_cells += y > 0
            large_cells += x >= 11
            retained = set(picked.values())
            full = min(1, Q(8, x - 2))
            mixed = min(1, Q(2, x - 2))
            weight = Q(0)
            for triple in combinations(centers, 3):
                if len({centers[v] for v in triple}) < 3:
                    continue
                dropped = set(triple) - retained
                if len(dropped) > 1:
                    continue
                weight += 6 * (mixed if dropped else full)
                for anchor in dropped or triple:
                    for partner in triple:
                        if partner != anchor:
                            loads[anchor, partner] += (right - left) * (
                                3 * mixed if dropped else full
                            )
            assert weight == fall2(x) * min(x - 2, 8) + 3 * y * (x - 1) * min(x - 2, 2)
        assert max(loads.values(), default=0) * n**2 <= 56 * scale
    assert mixed_cells and large_cells
    print(f"Checked oriented scores on {cells} exact time cells")


def cross(x, y):
    a, b, c = x
    i, j, k = y
    return b * k - c * j, c * i - a * k, a * j - b * i


def verify_short():
    # Enumerate all center triples at pairwise different times that
    # give a common hit of positive length, using the largest speed to make the lifts unique.
    count = 0
    for n in (8, 12, 16):
        h = n // 4
        for x, y, z in combinations(range(1, 49), 3):
            g = gcd(x, y, z)
            direction = (x // g, y // g, z // g)
            heights = []
            for a, b in product(range(-h, h + 1), repeat=2):
                r = a * x + b * y
                if (a or b) and r % z == 0 and abs(r) <= h * z:
                    heights.append(max(abs(a), abs(b), abs(r) // z))
            if not heights:
                continue
            height = min(heights)
            hits = Counter()
            for k in range(z):
                i, j = ((2 * k * v + z) // (2 * z) for v in (x, y))
                if n * abs(i * z - k * x) >= x + z or n * abs(j * z - k * y) >= y + z:
                    continue
                if n * abs(i * y - j * x) >= x + y:
                    continue
                d = cross(direction, (i, j, k))
                if 0 in d:
                    continue
                mult = gcd(*d)
                assert max(map(abs, d)) == height * mult
                assert n * g * height * mult <= 2 * z
                hits[d] += 1
                count += 1
            assert sum(hits.values()) * n * height <= 4 * z
            assert max(hits.values(), default=0) <= g
    print(f"Checked {count} lifted triples for short directions")


if __name__ == "__main__":
    verify_displacements()
    verify_arcs()
    verify_short()
