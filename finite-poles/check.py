"""Finite checks for the weight bound after restoring two primes."""

from fractions import Fraction
from itertools import combinations_with_replacement, product
from random import Random


def restore(base, points, cap):
    # The coordinates are valuations at the finite set of test primes.
    primes = [p for p, exponent in enumerate(base) if exponent]
    lost = [{p for p in primes if row[p] == 0} for row in points]
    rows = {}
    changed = 0
    for q in primes:
        survivors = [i for i, row in enumerate(points) if row[q]]
        assert survivors == [i for i in range(len(points)) if q not in lost[i]]
        if len(survivors) > cap:
            continue
        after = [0] * len(base)
        for i in survivors:
            exceptions = {
                p
                for p in primes
                if base[p] - (p == q) >= 1 and points[i][p] - (p == q) == 0
            }
            assert lost[i] <= exceptions <= lost[i] | {q}
            changed += int(lost[i] != exceptions)
            for p in exceptions:
                if p != q:
                    after[p] += Fraction(1, cap * len(exceptions))
        rows[q] = after
    if len(rows) < 2:
        return 0, changed
    t = len(rows)
    small = [I for I in lost if 0 < 2 * len(I) < t]
    assert len(small) <= 2 * cap
    bound = {
        p: Fraction(2, t) + sum(Fraction(1, cap * len(I)) for I in small if p in I)
        for p in rows
    }
    assert sum(bound.values()) <= 4
    for q in rows:
        for p in rows:
            assert rows[q][p] <= bound[p]
    score = sum(rows[q][p] * rows[p][q] for q in rows for p in rows if q != p)
    assert score <= sum(bound.values()) ** 2 <= 16
    return score, changed


def verify():
    cases = changed = positive = beyond = 0
    maximum = 0

    def test(base, points, cap):
        nonlocal cases, changed, positive, beyond, maximum
        score, changes = restore(base, points, cap)
        cases += 1
        changed += changes
        positive += score > 0
        beyond += score > 0 and len(points) > cap
        maximum = max(maximum, score)

    for r in (2, 3, 4):
        normal = (1,) * r
        rows = list(product(range(2), repeat=r))
        for n in range(1, 5):
            for pts in combinations_with_replacement(rows, n):
                for cap in (1, 2, 4):
                    test(normal, pts, cap)
    rng = Random(7103)
    for _ in range(1200):
        r = rng.randint(2, 14)
        n = rng.randint(2, 20)
        base = tuple(rng.randrange(4) for _ in range(r))
        pts = [tuple(rng.randrange(4) for _ in base) for _ in range(n)]
        test(base, pts, rng.randint(1, n))
    # Each division keeps only one point, with one extra exception gained at q.
    square = restore((2, 2), [(0, 1), (1, 0)], 1)
    assert square == (Fraction(1, 2), 2)
    assert beyond and changed and maximum >= 2
    print("Output tests:", cases, "positive:", positive, "positive above cap:", beyond)
    print("Increases after division:", changed, "largest tested weight:", maximum)


if __name__ == "__main__":
    verify()
