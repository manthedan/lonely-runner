"""Finite checks for distinct-center lifts and transfers of coefficient lists."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, lcm, prod


def cross(x, y):
    return tuple(x[i - 2] * y[i - 1] - x[i - 1] * y[i - 2] for i in range(3))


def triple_lifts():
    units = list(product(range(-5, 6), repeat=3))
    records = lifts = wide = anisotropic = wraps = 0
    for w in product(range(1, 7), repeat=3):
        if gcd(*w) != 1:
            continue
        u = next(u for u in units if sum(i * j for i, j in zip(u, w)) == 1)
        for r in ((2, 2, 2), (2, 4, 7), (3, 6, 6), (6, 9, 4), (11, 13, 12)):
            # r contains the three radii multiplied by six.
            V = max(Fraction(6 * i, j) for i, j in zip(w, r))
            R = Fraction(prod(r), 216)
            scale = 3 * lcm(*w)
            intervals = []
            for wi, ri in zip(w, r):
                side = []
                for ni in range(-5, wi + 6):
                    lo = max(0, (3 * ni - ri) * (scale // (3 * wi)))
                    hi = min(scale, (3 * ni + ri) * (scale // (3 * wi)))
                    if hi > lo:
                        side.append((ni, lo, hi))
                intervals.append(side)
            observed = Counter()
            for t in product(*intervals):
                length = min(v[2] for v in t) - max(v[1] for v in t)
                if length > 0:
                    n = tuple(v[0] for v in t)
                    observed[cross(w, n)] += length
            for a in product(range(1, 5), range(-4, 5), range(-4, 5)):
                if not all(a) or gcd(*a) != 1 or sum(i * j for i, j in zip(a, w)):
                    continue
                J = max(Fraction(abs(i) * j, 6) for i, j in zip(a, r))
                if V * R < J:
                    continue
                records += 1
                anisotropic += len(set(r)) > 1
                total = 0
                for d in range(1, int(V * R / J) + 1):
                    n = tuple(-d * v for v in cross(u, a))
                    target = tuple(d * v for v in a)
                    assert cross(w, n) == target
                    num = observed[target]
                    assert num * V >= 2 * scale
                    total += num
                    lifts += 1
                    wide += d > 1
                    wraps += num > scale
                assert total * J >= R * scale
    assert records and wide and anisotropic and wraps
    print(
        "Normals, unequal, lifts, larger multiples, long overlaps",
        records,
        anisotropic,
        lifts,
        wide,
        wraps,
    )


def gcd_pairs():
    tests = same = distinct = 0
    for x, y in product(range(1, 15), repeat=2):
        g = gcd(x, y)
        for a, b in ((1, 2), (4, 3), (6, 6), (2, 7)):
            scale = 6 * lcm(x, y)
            for j in range(scale):
                # All radii in sixths. Avoid endpoints by a half tick.
                num = 2 * j + 1
                den = 2 * scale
                answer = 0
                for n in range(-1, g + 2):
                    diff = abs(g * num - n * den) * 6
                    both = x // g * diff <= den * a and y // g * diff <= den * b
                    projected = diff * max(x * b, y * a) <= den * g * a * b
                    assert both == projected
                    answer += both
                tests += 1
                same += answer
                distinct += answer > 1
    print("Pair phases, common centers, multiple centers", tests, same, distinct)


def lists():
    examples = records = equal = other = restricted = lost = 0
    for H in range(2, 9):
        for signs in (1, -1):
            # Positive weights are scaled so their maximum is H.
            all_records = {}
            for x, y, z, a, c in product(
                range(1, 10),
                range(1, 10),
                range(1, 10),
                range(1, H + 1),
                range(-H, H + 1),
            ):
                a *= signs
                T = -a * x - c * z
                if c and T and T % y == 0 and abs(T) <= H * y:
                    b = T // y
                    all_records[x, a, y, b, z, c] = 1 + (x + a * y + b * z + c) % H
            classes = defaultdict(set)
            M = Counter()
            L = Counter()

            def index(x, a, y, H=H):
                return y, (a * x) % y, (a * x) // (H * y)

            def allowed(y, z, c, H=H):
                lo = (-c * z) // (H * y)
                return {(y, (-c * z) % y, lo + r) for r in (-1, 0, 1)}

            for (x, a, y, b, z, c), mass in all_records.items():
                M[x, a, y] += mass
                L[y, z, c] += mass
                i = index(x, a, y)
                assert i in allowed(y, z, c)
                classes[i].add((x, a))
            inverse = defaultdict(set)
            for y, z, c in L:
                for i in allowed(y, z, c):
                    inverse[i].add((y, z, c))
            energy = sum(len(pts) ** 2 for pts in classes.values())
            seen = set()
            equal_here = 0
            for i, pts in classes.items():
                y = i[0]
                for (x, a), (u, d) in product(pts, repeat=2):
                    v = a * x - d * u
                    if not v:
                        equal_here += 1
                        continue
                    assert v % y == 0 and abs(v) <= H * y
                    rec = (x, u, y, a, -d, -v // y)
                    assert rec not in seen
                    seen.add(rec)
            assert len(seen) + equal_here == energy
            equal += equal_here
            other += len(seen)
            weighted_L = Counter()
            weighted_M = Counter()
            for (x, a, y, b, z, c), mass in all_records.items():
                i = index(x, a, y)
                weighted_M[i] += Fraction(mass, M[x, a, y])
                weighted_L[i] += mass * L[y, z, c]
            for i, pts in classes.items():
                assert weighted_M[i] == len(pts)
                assert weighted_L[i] <= H * len(pts) * sum(L[p] for p in inverse[i])
            assert sum(sum(L[p] for p in s) for s in inverse.values()) == 3 * sum(
                L.values()
            )
            for mod, R in product((3, 5, 11, 29, 71), (1, 2, 3, 8)):
                chosen = {(y, z, c) for y, z, c in L if (2 * y - z + c) % mod == 0}
                moved = set()
                for i, pts in classes.items():
                    if len(pts) <= R * len(inverse[i] & chosen):
                        moved.update((x, a, i[0]) for x, a in pts)
                assert len(moved) <= 3 * R * len(chosen)
                error = sum(
                    mass
                    for (x, a, y, b, z, c), mass in all_records.items()
                    if (y, z, c) in chosen and (x, a, y) not in moved
                )
                assert R * error <= H * energy
                lost += error > 0
                restricted += 1
            examples += 1
            records += len(all_records)
    assert lost
    print(
        "Systems, records, equal products, synthetic records",
        examples,
        records,
        equal,
        other,
    )
    print("Transfers, nonzero errors", restricted, lost)


if __name__ == "__main__":
    assert __debug__
    triple_lifts()
    gcd_pairs()
    lists()
