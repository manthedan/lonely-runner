"""Finite exact checks of gcd.md. Run with python3 -IB check_gcd.py.

Every projected cell and every lift is checked on the specified lists.
The asymptotic divisor estimate is outside these checks.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, pairwise, permutations, product
from math import ceil, floor, gcd


def raw_hit(speed, time, n):
    numerator = floor(speed * time + F(1, 2))
    if abs(speed * time - numerator) * n <= 1:
        return numerator
    return None


def centers(labels, hits):
    result = defaultdict(list)
    for speed in labels:
        if speed in hits:
            result[F(hits[speed], speed)].append(speed)
    return result


def score(triple, hits, retained, cap):
    if len({F(hits[x], x) for x in triple}) < 3:
        return 0
    dropped = [x for x in triple if x not in retained]
    if len(dropped) > 1 or any(gcd(x, hits[x]) > cap for x in dropped):
        return 0
    return min(1, F(2 if dropped else 8, len(retained) - 2))


def projected_probability(speed, n, g, theta):
    factor = gcd(speed, g)
    a, d = speed // factor, g // factor
    return F(floor(a * theta + F(d, n)) - ceil(a * theta - F(d, n)) + 1, d)


def projected_cells(labels, n, g):
    # These cuts include every preimage of a change of raw hit numerators.
    cuts = {F(0), F(1)}
    for speed in labels:
        for m in range(speed + 1):
            for sign in (-1, 1):
                cuts.add((g * F(m * n + sign, speed * n)) % 1)
    points = sorted(cuts)
    return [(b - a, (a + b) / 2) for a, b in pairwise(points)]


def verify_group(labels, n, g, cap, count):
    core = [x for x in labels if x % g == 0]
    mean, moment, pair_mean = Counter(), Counter(), Counter()
    u2 = 0
    for weight, theta in projected_cells(labels, n, g):
        count["cells"] += 1
        proj = {x // g: m for x in core if (m := raw_hit(x // g, theta, n)) is not None}
        by_center = centers(proj, proj)
        u = len(by_center)
        u2 += weight * u * u
        candidates = set()
        for present in by_center.values():
            local = {min(present)} | {x for x in present if gcd(x, proj[x]) <= cap}
            assert len(local) <= cap + 1
            candidates.update(g * x for x in local)
        q = {}
        for x, y in permutations(candidates, 2):
            if proj[x // g] * y != proj[y // g] * x:
                q[x, y] = min(1, F(24, u))
                pair_mean[x, y] += weight * q[x, y]
        assert sum(q.values()) <= 24 * (cap + 1) ** 2 * u
        lifting = Counter()
        for j in range(g):
            count["lifts"] += 1
            t = (theta + j) / g
            hits = {x: m for x in labels if (m := raw_hit(x, t, n)) is not None}
            lifting.update(hits.keys())
            active = centers(labels, hits)
            retained = {min(values) for values in active.values()}
            assert len(retained) >= u
            assert {x for x in hits if g * (x // g) == x} == {g * x for x in proj}
            for x, num in hits.items():
                if x % g == 0:
                    assert num == proj[x // g] + j * (x // g)
                    if x in retained or gcd(num, x) <= cap:
                        assert x in candidates
            for x, y in permutations((x for x in hits if x % g == 0), 2):
                for z in hits:
                    if z in (x, y):
                        continue
                    value = score((x, y, z), hits, retained, cap)
                    assert value <= q.get((x, y), 0)
                    count["positive scores"] += bool(value)
        probs = {x: projected_probability(x, n, g, theta) for x in labels}
        for x, px in probs.items():
            assert F(lifting[x], g) == px
            mean[x] += weight * px
            for y, py in probs.items():
                moment[x, y] += weight * px * py
    assert u2 <= 6
    assert all(value <= F(4, n * n) for value in pair_mean.values())
    assert all(mean[x] == F(2, n) for x in labels)
    for x, y in product(labels, repeat=2):
        a, d = x // gcd(x, g), g // gcd(x, g)
        b, e = y // gcd(y, g), g // gcd(y, g)
        extra = F(2 * gcd(a, b), n * max(e * a, d * b))
        assert moment[x, y] <= F(4, n * n) + extra
        count["moment pairs"] += 1
        count["long projected windows"] += 2 * d > n * a


def divisors(x):
    return [d for d in range(1, x + 1) if x % d == 0]


def coefficients(bound, maximum):
    # Invert by divisor recursion, independently of any prime factorization.
    a = {}
    for n in range(1, maximum + 1):
        a[n] = int(n < bound) - sum(a[d] for d in divisors(n) if d != n)
    return a


def verify_priority(labels, threshold, cutoff, minimum, count):
    supply = Counter(d for x in labels for d in divisors(x))
    popular = [d for d in supply if supply[d] >= minimum]
    positions = [(0, 1, 2), (0, 2, 1), (1, 2, 0)]
    inversion = {g: coefficients(g * threshold, max(labels)) for g in supply}
    for t in permutations(labels, 3):
        b = gcd(*t)
        gs = [gcd(t[i], t[j]) for i, j, _ in positions]
        expected = int(max(gs) >= threshold * b and max(t) > cutoff * b)
        mass = 0
        for idx, (i, j, k) in enumerate(positions):
            x, y, z = t[i], t[j], t[k]
            if gs[idx] not in popular or gs[idx] < b * threshold:
                continue
            assert gcd(gs[idx], z) == b
            # The maximum-speed restriction separates as a difference of products.
            separated = 1 - int(max(x, y) <= cutoff * b) * int(z <= cutoff * b)
            for h, r, _ in positions[:idx]:
                first = t[h if r == k else r]
                weights = inversion[b]
                terms = [(d, weights[d]) for d in popular if first % d == 0]
                square = sum(a for d, a in terms if z % d == 0) ** 2
                expanded = sum(
                    a * c
                    for d, a in terms
                    for e, c in terms
                    if z % d == 0 and z % e == 0
                )
                assert expanded == square
                if gcd(first, z) in popular:
                    assert square == int(gcd(first, z) < b * threshold)
                separated *= square
            assert separated >= 0
            mass += separated
        if all(g in popular for g in gs):
            assert mass == expected
            count["priority triples"] += 1
        else:
            count["rare triples"] += 1


def main():
    count = Counter()
    for labels in (
        [2, 3, 4, 6, 8, 9, 10, 12, 15, 18, 20],
        [2, 3, 5, 6, 9, 10, 12, 15, 20, 30, 60],
        [1, 6, 7, 11, 12, 17, 24, 30, 33, 36, 42],
    ):
        n = len(labels)
        for g in sorted({gcd(x, y) for x, y in combinations(labels, 2)}):
            verify_group(labels, n, g, cap=2, count=count)
        for threshold, cutoff, minimum in product([2, F(5, 2)], [0, 7, 19], [2, 3, 5]):
            verify_priority(labels, threshold, cutoff, minimum, count)
    for u, k in product(range(2, 100), [1, 2, 10]):
        factor = min(1, F(24, u))
        assert u * (u - 1) * (k + 1) ** 2 * factor <= 24 * (k + 1) ** 2 * u
        for x in range(max(3, u), u + 20):
            assert min(1, F(8, x - 2)) <= factor
    assert min(count.values()) > 0
    print("All exact gcd checks passed.")
    for name, value in sorted(count.items()):
        print(f"  {name}  {value}")


if __name__ == "__main__":
    main()
