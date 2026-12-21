"""Small exact checks for the proof of the weighted progression inequality."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, lcm


def centers():
    checks = 0
    for v in range(1, 33):
        for g in range(1, 22):
            # Project one orbit of centers at each possible denominator.
            by_denominator = {}
            for j in range(v):
                x = Q(j, v)
                y = (g * x) % 1
                assert y.denominator == x.denominator // gcd(x.denominator, g)
                by_denominator.setdefault(x.denominator, Counter())[y] += 1
            for d, counts in by_denominator.items():
                assert len(set(counts.values())) == 1
                q = d // gcd(d, g)
                assert len(counts) == sum(gcd(i, q) == 1 for i in range(q))
                for y, count in counts.items():
                    assert count == sum(
                        ((y + j) / g).denominator == d for j in range(g)
                    )
                checks += 1
    print("Projected center orbits", checks)


def shear():
    checks = 0
    for g, c, w, l in product(range(1, 19), range(1, 5), range(1, 10), range(1, 5)):
        size = g // gcd(l * c * w, g)
        counts = Counter(Q(l * c * w * j, g) % 1 for j in range(g))
        assert len(counts) == size
        assert set(counts.values()) == {g // size}
        for radius in [Q(0), Q(1, 13), Q(1, 6), Q(1, 2)]:
            hits = sum(n for x, n in counts.items() if min(x, 1 - x) <= radius)
            assert Q(hits, g) <= 2 * radius + Q(1, size)
            checks += 1
    print("Shrinking vector shift tests", checks)


def vertical():
    checks = 0
    # In a presentation where the horizontal and layer columns are
    # multiples of l, test the vertical equation modulo a multiple of l.
    for l in range(2, 13):
        v = 3 * l
        for delta in range(1, l):
            if gcd(delta, l) > 1:
                continue
            for w, u, eta, k in product(range(3), repeat=4):
                hits = {
                    s
                    for s in range(v)
                    if (w * l * u + delta * s + eta * l * k) % l == 0
                }
                assert hits == {0, l, 2 * l}
                for r in range(1, l):
                    if gcd(r, l) > 1:
                        continue
                    competitor = v * r // l
                    assert competitor < v
                    common = {s for s in range(v) if (competitor * s) % v == 0}
                    assert common == hits
                    checks += 1
    print("Lost winners under vertical congruences", checks)


def smaller_labels():
    checks = 0
    for labels in combinations(range(1, 18), 4):
        for v in labels:
            prior = [u for u in labels if u < v]
            divs = {v // gcd(u, v) for u in prior}
            for n in range(v):
                loser = any((u * n) % v == 0 for u in prior)
                assert loser == any(n % l == 0 for l in divs)
                checks += 1
    print("Election tests", checks)


def cuts():
    checks = 0
    for q1, q2, d, a, b in product(
        [2, 4, 8, 16, 32], [3, 9, 27], [1, 4, 15, 20, 56], range(1, 32), [1, 2, 5]
    ):
        loss = a * a * b

        def relax(q, step):
            return q // gcd(q, step)

        first = lcm(relax(q1, a), relax(q2, a))
        assert first == relax(lcm(q1, q2), a)
        final = relax(lcm(first, d), a)
        assert final % relax(lcm(q1, q2, d), loss) == 0
        checks += 1
    print("Simultaneous losses", checks)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    centers()
    shear()
    vertical()
    smaller_labels()
    cuts()
