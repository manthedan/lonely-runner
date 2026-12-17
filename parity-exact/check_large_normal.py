"""Finite checks for the two inequalities in large_normal.md."""

from collections import Counter
from fractions import Fraction
from itertools import pairwise, product
from random import Random


def section(columns, h):
    # Integer weights sum to 3N. Coordinates returned at scale N.
    normals = {(x, y) for x, y, _ in columns if y}
    lower, upper = [], []
    for a, b in normals:
        slope = Fraction(a, b)
        values = [(x - slope * y) * w for x, y, w in columns]
        lower.append(slope * h + sum(min(0, v) for v in values))
        upper.append(slope * h + sum(max(0, v) for v in values))
    return max(lower), min(upper)


def interpolation():
    trials = 0
    for x, y in product(range(-30, 31), range(-16, 17)):
        for den in range(2, 13):
            for num in range(1, den):
                chord = (den - num) * max(0, x + y) + num * max(0, x + 2 * y)
                value = max(0, den * (x + y) + num * y)
                assert 0 <= chord - value <= num * max(0, abs(y) - 1)
                trials += 1
    print("Integer interpolation inequalities", trials)


def geometric():
    rng = Random(8081)
    stats = Counter()
    for a in (2, 3, 4):
        for _ in range(2500):
            den = 8
            # P has total two. A positive horizontal coefficient on both
            # signs in an adapted real shear guarantees pointedness.
            rays = [
                (a * x, y)
                for x, y in product(range(-1, 3), range(-2, 3))
                if 3 * a * x + 2 * y > 0
            ]
            if rng.randrange(3):
                rays = [(a, 0), (0, 1), (a, -1), (a, 1), (2 * a, -1)]
            labels = rng.sample(rays, 4)
            labels.extend([(1, 0), (1, rng.choice((-1, 0, 1)))])
            while True:
                cuts = [0] + sorted(rng.sample(range(1, 2 * den), 3)) + [2 * den]
                weights = [y - x for x, y in pairwise(cuts)]
                if max(weights) < den:
                    break
            b = rng.randrange(1, den)
            weights.extend((b, den - b))
            columns = [(x, y, w) for (x, y), w in zip(labels, weights)]
            minus, plus = [
                sum(w * max(0, s * y) for x, y, w in columns) for s in (-1, 1)
            ]
            if not min(plus, minus):
                continue
            l, u = section(columns, 0)
            assert l == 0
            if max(plus, minus) <= den:
                v = sum(
                    x * w * (minus if y > 0 else plus if y < 0 else den)
                    for x, y, w in columns
                )
                assert u * den >= v > (a + 1) * den * den
                stats["pairing"] += 1
            elif u > 2 * den:
                has_hit = False
                for s, reach in ((-1, minus), (1, plus)):
                    if reach > den:
                        lo, hi = section(columns, s * den)
                        has_hit |= (lo // den + 1) * den < hi
                assert has_hit
                stats["nonzero levels"] += 1
    assert min(stats.values()) > 20
    print(stats)


if __name__ == "__main__":
    interpolation()
    geometric()
