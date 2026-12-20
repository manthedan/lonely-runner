"""Exact finite comparisons for branching, sampling and center deletion."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import pairwise, product
from math import ceil, floor, gcd, prod


def hits(t, radii):
    for v, radius in radii.items():
        for n in range(ceil(v * t - radius), floor(v * t + radius) + 1):
            yield v, n


def center_counts(time, radii):
    return Counter(F(n, v) for v, n in hits(time, radii))


def residual(weights):
    return sum(weights.values()) - max(weights.values(), default=0)


def union_probability(q, orders):
    return F(sum(any(j % d == 0 for d in orders) for j in range(q)), q)


def sample(x, groups, b, mean):
    # Enumerate the independent choices, including absence.
    choices = []
    for w, entries in groups.items():
        earlier = mass = F(0)
        distribution = []
        for rad, d in sorted(entries, reverse=True):
            mass += F(1, d)
            p = min(mass / b, 1)
            if p > earlier:
                distribution.append((w, rad, p - earlier))
            earlier = p
        if earlier < 1:
            distribution.append((w, None, 1 - earlier))
        choices.append(distribution)

    total = size = F(0)
    actual = Counter()
    trials = 0
    for choice in product(*choices):
        p = prod(row[2] for row in choice)
        radii = {w: r for w, r, _ in choice if r is not None}
        total += p
        size += 2 * p * sum(radii.values())
        for z in center_counts(x, radii):
            actual[z] += p
        trials += 1
    assert total == 1 and b * size <= mean
    return trials, actual


def branches(q, x, radii, enumerate_choices):
    mean = 2 * sum(radii.values())
    contracted = defaultdict(list)
    by_speed = defaultdict(set)
    for v, r in radii.items():
        g = gcd(q, v)
        w, d = v // g, q // g
        by_speed[w].add(d)
        if r * d < F(1, 2):
            contracted[w].append((r * d, d))
    theta = max(union_probability(q, ds) for ds in by_speed.values())
    big = union_probability(q, set().union(*by_speed.values()))
    lam = max(sum(F(1, d) for d in ds) for ds in by_speed.values())
    assert theta <= min(lam, big)

    raw = []
    t_sum = y_sum = removed = 0
    center_branches = defaultdict(set)
    admissible = defaultdict(set)
    for j in range(q):
        counts = Counter()
        for v, n in hits((x + j) / q, radii):
            g = gcd(q, v)
            w, d = v // g, q // g
            m = d * n - w * j
            z = F(m, w)
            assert z == q * F(n, v) - j and abs(w * x - m) <= d * radii[v]
            assert (z.denominator * j + z.numerator) % d == 0
            counts[z] += 1
            if d * radii[v] >= F(1, 2):
                removed += 1
            else:
                center_branches[z].add(j)
                admissible[z].add(d)
        raw.append(sum(counts.values()))
        t_sum += residual(counts)
        y_sum += max(0, len(counts) - 1)
    assert F(removed, q) <= 2 * mean
    for z, active in center_branches.items():
        assert union_probability(q, admissible[z]) == F(len(active), q) <= big

    def upper(b):
        masses = Counter()
        for w, entries in contracted.items():
            m = round(w * x)
            mass = sum(F(1, d) for r, d in entries if abs(w * x - m) <= r)
            masses[F(m, w)] += min(b, mass)
        return F(removed, q) + residual(masses)

    assert F(y_sum, q) <= upper(theta)
    assert F(t_sum, q) <= upper(lam)
    for k in range(1, max(raw) + 1):
        assert k * (F(sum(n >= k for n in raw), q) - big) <= upper(lam)
    if enumerate_choices:
        trials, actual = sample(x, contracted, big, mean)
        for z, branches_at_z in center_branches.items():
            assert actual[z] * big >= F(3 * len(branches_at_z), 5 * q)
        return trials
    return 0


def check_branches():
    points = trials = collisions = 0
    for q in (1, 2, 3, 4, 5, 6, 8, 10, 12, 18, 24, 30):
        for speeds in (
            (1, 2, 3, 4, 6, 9),
            (2, 3, 5, 7, 11),
            (3, 6, 9, 12, 18, 27),
            (5, 10, 15, 20, 30, 60),
        ):
            for mode in range(3):
                if mode == 0:
                    radii = {v: F((v % 5) + 1, 11 * q) for v in speeds}
                elif mode == 1:
                    radii = {v: F(v % 7 + 1, 2 * q) for v in speeds}
                else:
                    radii = {v: F(2 * v % 9 + 1, 13) for v in speeds}
                for k in range(17):
                    trials += branches(q, F(k, 17), radii, mode == 0 and k <= 4)
                    points += 1
                collisions += int(len({v // gcd(v, q) for v in speeds}) < len(speeds))
    return points, trials, collisions


def mixed():
    instances = cells = triples = 0
    for first, second in product(
        ((1, 2, 3), (3, 4, 8), (6, 10, 15), (7, 14, 21)), repeat=2
    ):
        for r, s in ((F(1, 5), F(1, 8)), (F(1, 2), F(1, 4)), (F(4, 5), F(3, 2))):
            parts = {F(0), F(1)}
            a = dict.fromkeys(first, r)
            b = dict.fromkeys(second, s)
            for v, eps in (*a.items(), *b.items()):
                for i in range(v):
                    for sign in (1, -1):
                        parts.add(((i + sign * eps) / v) % 1)
            cuts = sorted(parts)
            lhs = middle = F(0)
            for x, y in pairwise(cuts):
                t = (x + y) / 2
                u = center_counts(t, a)
                w = center_counts(t, b)
                lng = y - x
                lhs += lng * residual(u) * max(w.values(), default=0) ** 2
                middle += lng * sum(
                    n * n * (sum(u.values()) - u[z]) for z, n in w.items()
                )
                cells += 1
            bound = (
                4
                * r
                * s
                * len(first)
                * sum(F(gcd(v, w), max(v, w)) for v, w in product(second, repeat=2))
            )
            assert lhs <= middle <= bound
            instances += 1
            triples += len(first) * len(second) ** 2
    return instances, cells, triples


if __name__ == "__main__":
    print(
        "fiber points, sampling choices, repeated contracted labels", check_branches()
    )
    print("mixed integrals, cells, triples", mixed())
