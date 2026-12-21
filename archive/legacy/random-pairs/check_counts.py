"""Finite identities for thinning rotations. Run with assertions enabled."""

from collections import Counter
from itertools import combinations, permutations
from math import prod


def bits(mask, n):
    return (i for i in range(n) if mask & (1 << i))


def joint_weight(mask, weights, base):
    return prod(weights[i] for i in bits(mask, len(weights))) * (
        base ** (len(weights) - mask.bit_count())
    )


def ordered_masks(n, order, a, m):
    def inside(x, y, slot):
        d = (a * (y - x) + m // 2) % m - m // 2
        return -4 + slot <= d < 2 + slot

    return Counter(
        sum(1 << i for i in points)
        for points in permutations(range(n), order)
        if all(inside(points[0], y, slot) for slot, y in enumerate(points[1:]))
    )


def joint_counts():
    base = 16
    tests = overlap = energies = 0
    for weights in (
        (16, 16, 15, 3, 3, 3, 2, 1),
        (12, 12, 12, 12, 12, 12, 12, 12),
        (16, 10, 8, 7, 6, 6, 6, 6),
        (15, 1, 1, 1, 1, 1, 1, 1),
    ):
        n = len(weights)
        total = base**n
        inclusions = [joint_weight(mask, weights, base) for mask in range(1 << n)]
        density = [
            prod(w if mask & (1 << i) else base - w for i, w in enumerate(weights))
            for mask in range(1 << n)
        ]
        assert sum(density) == total
        energy = 0
        for mask, weight in enumerate(density):
            counts = Counter(x + y for x in bits(mask, n) for y in bits(mask, n))
            energy += weight * sum(z**2 for z in counts.values())
        assert energy == sum(
            inclusions[(1 << x) | (1 << y) | (1 << z) | (1 << w)]
            for x in range(n)
            for y in range(n)
            for z in range(n)
            if 0 <= (w := x + y - z) < n
        )
        energies += 1
        for a in range(1, 14):
            for order in range(2, 5):
                counts = ordered_masks(n, order, a, 17)
                first = second = 0
                for mask, weight in enumerate(density):
                    size = sum(c for x, c in counts.items() if x & mask == x)
                    first += weight * size
                    second += weight * size**2
                assert first == sum(c * inclusions[x] for x, c in counts.items())
                covariance = 0
                for x, c in counts.items():
                    for y, d in counts.items():
                        joint = (
                            total * inclusions[x | y] - inclusions[x] * inclusions[y]
                        )
                        if x & y:
                            covariance += c * d * joint
                            overlap += 1
                        else:
                            assert joint == 0
                assert total * second - first**2 == covariance
                tests += 1
    assert overlap > 0
    print("Energy identities", energies, "joint moments", tests, "overlaps", overlap)


def count_rotations():
    period = 181
    cases = layers = 0
    for profile in (
        (70,) * 128,
        (100,) * 4 + (50,) * 20 + (1,) * 104,
        (87,) * 23 + (17,) * 105,
        tuple(100 // n for n in range(1, 101)),
    ):
        weights = {
            v: w - (profile[v] if v < len(profile) else 0)
            for v, w in enumerate(profile, 1)
            if v == len(profile) or w > profile[v]
        }
        assert sum(v * c for v, c in weights.items()) == sum(profile)
        for a in range(1, period):
            q = {
                v: next(
                    d
                    for d in range(1, v + 1)
                    if v * abs((a * d + period // 2) % period - period // 2) <= period
                )
                for v in weights
            }
            for start in (0, 37, 163):
                for width in (1, 9, 29, 47):
                    active = [
                        (a * n - start) % period < width
                        for n in range(1, len(profile) + 1)
                    ]
                    for cut in (0, 3, 11):
                        direct = sum(
                            p * (period * hit - width)
                            for p, hit in zip(profile[cut:], active[cut:])
                        )
                        bound = expanded = 0
                        for v, weight in weights.items():
                            if v <= cut:
                                continue
                            length = v - cut
                            error = period * sum(active[cut:v]) - width * length
                            cost = 4 * (1 + length // q[v]) * period + width * q[v]
                            assert abs(error) <= cost
                            expanded += weight * error
                            bound += weight * cost
                            layers += 1
                        assert expanded == direct
                        assert abs(direct) <= bound
                        cases += 1
    print("Weighted rotation tests", cases, "cutoffs", layers)


def occupied_arcs():
    cases = 0
    for q in (2, 3, 4):
        for size in range(2 * q, 13, q):
            for labels in combinations(range(1, 15), size):
                k = size // q
                # All labels up to 14. Add the maximal shift 1/(14 q k^2).
                period = 14 * q * k**2
                points = sorted((x * (14 * k**2 + 1)) % period for x in labels)
                distances = [
                    (y - x) % period for x, y in zip(points, points[1:] + points[:1])
                ]
                assert sum(d > 2 * 14 for d in distances) <= q
                cases += 1
    print("Cluster and gap tests", cases)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    joint_counts()
    count_rotations()
    occupied_arcs()
