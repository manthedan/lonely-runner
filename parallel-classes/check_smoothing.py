"""Exact finite diagnostics for the two-coefficient and scale arguments."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd


def character_rows():
    # Modulo b the pushforward of the b^2 offsets is uniform on a subgroup.
    tests = trivial = repeated = noncoprime = 0
    for B in (1, 2, 3, 5):
        box = [n for n in product(range(-9, 10), repeat=2) if n != (0, 0)]
        weights = {(x, y): (x * x + y * 13 + 12) % 41 - 20 for x, y in box}
        outputs, rows, columns, pairs = (Counter() for _ in range(4))
        for b in range(B, 2 * B + 1):
            for x, y in box:
                tests += 1
                offsets = Counter(
                    (x * i + y * j) % b for i, j in product(range(b), repeat=2)
                )
                g = gcd(x, y, b)
                assert offsets == {t: b * g for t in range(0, b, g)}
                if len(offsets) > 1:
                    continue
                trivial += 1
                for r in range(-4 * B, 4 * B + 1):
                    if r:
                        noncoprime += gcd(r, b) > 1
                        key = r * x // b, r * y // b
                        outputs[key] += weights[x, y]
                        rows[x, y] += 1
                        columns[key] += 1
                        pairs[x, y, key] += 1
        repeated += sum(t > 1 for t in pairs.values())
        for (x, y), value in outputs.items():
            sources = []
            for r in range(-4 * B, 4 * B + 1):
                if r and x % r == 0 and y % r == 0:
                    for b in range(B, 2 * B + 1):
                        pt = b * x // r, b * y // r
                        if pt in weights:
                            sources.append(pt)
            assert len(sources) == columns[x, y]
            assert value == sum(weights[n] for n in sources)
        assert sum(v * v for v in outputs.values()) <= max(rows.values()) * max(
            columns.values()
        ) * sum(w * w for w in weights.values())
    assert repeated and noncoprime
    print(
        "offsets, trivial, repeated, noncoprime", tests, trivial, repeated, noncoprime
    )


def lifts():
    # One coordinate. The two-dimensional map is its Cartesian square.
    # Frequencies have period 1. Store z_i and w in units of 1/q,
    # theta in units of 1/(b q).
    count = tied = largest = 0
    q = 11
    for B in (1, 2, 3):
        for b, c in product(range(B, 2 * B + 1), range(-2 * B, 2 * B + 1)):
            if c in (0, b):
                continue
            for z1, z2 in product((1, 3, 6, 9), repeat=2):
                for w in range(-q, q + 1):
                    xi = (z1 + z2 + w) % q
                    by_theta = Counter()
                    for ell in range(-8 * B, 8 * B + 1):
                        err = -c * z1 + (b - c) * z2 - ell * q
                        if abs(err) > B * q:
                            continue
                        theta = b * z1 + err + (b - c) * w
                        assert (theta - (b - c) * xi) % q == 0
                        assert abs(theta - b * z1) <= 5 * b * q
                        sibling = b * (z1 + z2 + w) - theta
                        assert abs(sibling - b * z2) <= 5 * b * q
                        assert (sibling - c * xi) % q == 0
                        by_theta[theta % (b * q)] += 1
                        count += 1
                    largest = max(largest, max(by_theta.values()))
                    tied += sum(v > 1 for v in by_theta.values())
    assert tied and largest <= 3
    print("lift occurrences, ties, largest", count, tied, largest)


def families():
    tests = nonempty = nonprimitive = scales = cross = mass = 0
    for u, v in ((9, 9), (14, 7), (35, 3), (49, 2)):
        area = u * v

        def norm(pt, u=u, v=v):
            return max(abs(pt[0]) * v, abs(pt[1]) * u)

        def primitive(pt):
            return gcd(*pt) == 1

        points = [
            (a, b) for a, b in product(range(-u, u + 1), range(v + 1)) if b or a > 0
        ]
        family = {}
        shortest = {}
        through = defaultdict(set)
        for p in (17, 19, 23, 29, 31, 37, 41, 43):
            for j in range(p):
                s = {x for x in points if (x[0] - x[1] * j) % p == 0}
                if sum(map(primitive, s)) < 2:
                    continue
                label = (p, j)
                family[label] = s
                shortest[label] = min(s, key=lambda x: (norm(x), x))
                for x in s:
                    through[x].add(label)
        rows = Counter()
        shells = Counter()
        for i, j in combinations(family, 2):
            tests += 1
            both = family[i] & family[j]
            if not both:
                continue
            nonempty += 1
            pt = min(both, key=norm)
            if not primitive(pt):
                assert i[0] == j[0] == gcd(*pt)
                nonprimitive += 1
            assert both == {
                (pt[0] * k, pt[1] * k) for k in range(1, area // norm(pt) + 1)
            }
            if shortest[i] == shortest[j]:
                assert pt == shortest[i]
                continue
            cross += 1
            rows[i] += len(both)
            rows[j] += len(both)
            shells[pt] += 2
            for div in range(1, 9):
                assert div * sum(div * norm(x) <= area for x in both) <= len(both)
                scales += 1
        assert sum(rows.values()) == sum(
            count * (area // norm(pt)) for pt, count in shells.items()
        )
        for pt, count in shells.items():
            labels = through[pt]
            assert count == sum(
                shortest[i] != shortest[j] for i, j in product(labels, repeat=2)
            )
        mass += sum(rows.values())
    assert nonprimitive and cross and scales
    print("pairs, nonempty, nonprimitive", tests, nonempty, nonprimitive)
    print("cross, directed mass, scale checks", cross, mass, scales)


if __name__ == "__main__":
    character_rows()
    lifts()
    families()
