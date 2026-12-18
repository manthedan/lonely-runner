"""Independent exact example of the disjoint triple intervals in examples.md."""

from fractions import Fraction
from itertools import combinations, pairwise, product
from math import gcd


def pairwise_coprime(values):
    return all(gcd(x, y) == 1 for x, y in combinations(values, 2))


def shortest(speeds, relation):
    x, y, z = speeds
    h = max(map(abs, relation))
    count = 0
    for a, b in product(range(-h, h + 1), repeat=2):
        if a == b == 0:
            continue
        c, remainder = divmod(-a * x - b * y, z)
        if remainder or abs(c) > h:
            continue
        assert (a, b, c) in {relation, tuple(-v for v in relation)}
        count += 1
    assert count == 2


def centers(speeds, relation):
    x, y, z = speeds
    a, b, c = relation
    i = (-c * pow(y, -1, x)) % x
    j, k = (i * y + c) // x, (i * z - b) // x
    assert (y * k - z * j, z * i - x * k, x * j - y * i) == (a, b, c)
    assert all(gcd(m, v) == 1 for m, v in zip((i, j, k), speeds))
    assert len({Fraction(m, v) % 1 for m, v in zip((i, j, k), speeds)}) == 3
    return i


def triples():
    q, r, s = 601, 607, 613
    for a, b, c in product(range(13, 30), repeat=3):
        if not pairwise_coprime((a, b, c)):
            continue
        ratio = -q * a * pow(r * b, -1, s * c)
        for i in range(240, 360):
            j = ratio * i % (s * c)
            if not 240 <= j < 360:
                continue
            k, rem = divmod(q * a * i + r * b * j, s * c)
            if rem or not 300 <= k < 600:
                continue
            speeds = q * i, r * j, s * k
            if pairwise_coprime(speeds):
                yield speeds, (a, b, -c)


def main():
    n = 2400
    records = list(triples())
    assert records and len(dict(records)) == len(records)
    all_speeds = {x for speeds, _ in records for x in speeds}
    assert len(all_speeds) <= n
    intervals = []
    keys = set()
    for speeds, relation in records:
        shortest(speeds, relation)
        i = centers(speeds, relation)
        for j, c in enumerate(relation):
            key = speeds[:j] + speeds[j + 1 :], j, abs(c)
            assert key not in keys
            keys.add(key)
        x, h = speeds[0], max(speeds)
        radius = Fraction(1, 2 * n * h)
        center = Fraction(i, x)
        assert radius < center < 1 - radius
        intervals.append((center - radius, center + radius))
        for y in all_speeds:
            r = i * y % x
            distance = Fraction(min(r, x - r), x)
            if y in speeds:
                assert distance + y * radius < Fraction(1, n)
            else:
                assert distance - y * radius >= Fraction(1, n)
    intervals.sort()
    for (_, right), (left, _) in pairwise(intervals):
        assert right < left
    print("speeds", len(all_speeds))
    print("shortest relations", len(records))
    print("distinct opposite completions", len(keys))
    print("interval by speed tests", len(records) * len(all_speeds))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    main()
