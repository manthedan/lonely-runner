"""Finite lift and clipping identities and cylinder coupling checks."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, pairwise, product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("This audit requires assertions.")


def check_cylinders():
    # In each alphabet designate a subset of mass 1/p. Test every family
    # of intersections as exclusions, and all point cylinders as witnesses.
    sizes = (9, 5, 7)
    primes = (3, 5, 7)
    floor = [s // p for s, p in zip(sizes, primes, strict=True)]
    points = list(product(*(range(s) for s in sizes)))
    all_points = (1 << len(points)) - 1
    cylinders = []
    for mask in range(1, 1 << len(sizes)):
        cylinders.append(
            sum(
                1 << i
                for i, x in enumerate(points)
                if all(not (mask >> j & 1) or v < floor[j] for j, v in enumerate(x))
            )
        )

    avoids = {all_points}
    for c in cylinders:
        avoids |= {a & ~c for a in avoids}

    events = {}
    for mask in range(1, 1 << len(sizes)):
        selected = [j for j in range(len(sizes)) if mask >> j & 1]
        cost = sum(Fraction(1, primes[j]) for j in selected)
        cells = defaultdict(int)
        for i, x in enumerate(points):
            cells[tuple(x[j] for j in selected)] |= 1 << i
        for cell in cells.values():
            events[cell] = cost

    # Include unions with witnesses on different coordinate sets.
    pairs = list(events.items())
    for (u, a), (v, b) in combinations(pairs[::9], 2):
        events[u | v] = min(events.get(u | v, 1), max(a, b))

    count = 0
    for avoid in avoids:
        assert avoid
        for event, cost in events.items():
            assert cost < 1
            assert (cost.denominator - cost.numerator) * len(points) * (
                event & avoid
            ).bit_count() <= cost.denominator * event.bit_count() * avoid.bit_count()
            count += 1
    return count


def check_projection(speeds, modulus):
    # The unit for a clipping budget is 1/(3G).
    N = 12
    G = modulus
    assert len(set(speeds)) == len(speeds) <= N
    period = N * lcm(*speeds)
    pairs = {v: (v // gcd(v, G), G // gcd(v, G)) for v in speeds}
    cuts = {0, period}
    owner = {}
    groups = defaultdict(list)
    wraps = 0
    for v in sorted(speeds):
        a, b = pairs[v]
        wraps += 2 * b > N * a
        width = G * period // (N * v)
        for h in range(a):
            for edge in (-1, 1):
                cuts.add((h * (period // a) + edge * width) % period)
        for n in range(v):
            center = Fraction(n, v)
            if owner.setdefault(center, v) == v:
                groups[(G * center) % 1].append((v, n))

    # Direct CRT prediction and grouping original winners by their images.
    by_q = {}
    for z, bucket in groups.items():
        q, c = z.denominator, z.numerator
        observed = defaultdict(int)
        for v, n in bucket:
            a, b = pairs[v]
            assert q == a // gcd(a, n)
            observed[v] += 1
        predicted = defaultdict(int)
        for j in range(G):
            for v in sorted(speeds):
                a, b = pairs[v]
                if a % q == 0 and (q * j + c) % b == 0:
                    predicted[v] += 1
                    break
        assert observed == predicted == by_q.setdefault(q, observed)

    cuts = sorted(cuts)
    points = [2 * x for x in cuts] + [a + b for a, b in pairwise(cuts)]
    scale = 2 * period
    count = 0
    for budget in (1, G + 1, 2 * G):
        retention = {}
        for q, row in by_q.items():
            left = budget
            for v, size in sorted(row.items()):
                take = min(left, 3 * size)
                retention[q, v] = Fraction(take, size)
                left -= take

        weights = {}
        by_gcd = {}
        for v in speeds:
            for n in range(v):
                center = Fraction(n, v)
                w = 0
                if owner[center] == v:
                    q = (G * center).denominator
                    w = retention[q, v]
                assert w == by_gcd.setdefault((v, gcd(n, v)), w)
                weights[v, n] = w

        for x in points:
            # Keep real projected centers. Several period translates can
            # be active at the same x.
            rows = defaultdict(set)
            total = 0
            for j in range(G):
                for v in speeds:
                    n, r = divmod(v * (x + j * scale) + G * period, G * scale)
                    if abs(r - G * period) * N <= G * scale:
                        total += weights[v, n % v]
                        rows[Fraction(G * n, v) - j].add(j)
            clipped = sum(min(budget, 3 * len(lifts)) for lifts in rows.values())
            assert total == clipped
            count += 1
    return len(groups), wraps, count


def main():
    cases = [
        check_projection(speeds, modulus)
        for speeds in (
            (1, 2, 3, 4),
            (6, 10, 12, 15, 20, 21),
            (2, 5, 11, 19, 29),
            (3, 9, 18, 27, 45),
        )
        for modulus in (*range(1, 26), 42, 60, 105, 180)
    ]
    centers, wraps, tests = map(sum, zip(*cases, strict=True))
    print("Avoidance and certificate pairs", check_cylinders())
    print("Lists and moduli", len(cases))
    print("Projected centers", centers)
    print("Rows longer than a period", wraps)
    print("Endpoint and open-cell clipping identities", tests)


if __name__ == "__main__":
    main()
