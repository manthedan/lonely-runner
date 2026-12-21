"""Exact checks for common thinning after separate elections."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, pairwise


def centers_at(t, speeds, n):
    by_center = defaultdict(set)
    for v in speeds:
        a = round(v * t)
        if n * abs(v * t - a) < 2:
            by_center[Fraction(a, v)].add(v)
    return by_center


def common_thinning():
    speeds = (1, 2, 3, 4, 6, 8, 9, 12, 15, 18, 21, 24)
    n = 13
    endpoints = {0, 1}
    for v in speeds:
        for a in range(v + 1):
            for x in (n * a - 2, n * a + 2):
                if 0 < x < n * v:
                    endpoints.add(Fraction(x, n * v))
    endpoints = sorted(endpoints)
    trials = blocked = masks = 0
    for s, t in pairwise(endpoints):
        centers = centers_at((s + t) / 2, speeds, n)
        if len(centers) < 3:
            continue
        active = sorted(set().union(*centers.values()))
        owners = {v: values for values in centers.values() for v in values}
        won = []
        for mask in range(1 << len(active)):
            keep = {v for i, v in enumerate(active) if mask >> i & 1}
            won.append(
                {min(values & keep) for values in centers.values() if values & keep}
            )
            masks += 1
        for triple in combinations(active, 3):
            if len({frozenset(owners[v]) for v in triple}) < 3:
                continue
            blockers = {w for v in triple for w in owners[v] if w < v}
            count = sum(set(triple) <= winners for winners in won)
            assert count == 2 ** (len(active) - len(blockers) - 3)
            assert count >= 1 and not blockers.intersection(triple)
            trials += 1
            blocked += bool(blockers)

    assert blocked > 0 and trials > blocked
    print(f"{trials} distinct triples, {blocked} blocked triples, {masks} masks")


def within_lists():
    tests = 0
    speeds = (1, 2, 3, 4, 6, 8, 12, 18)
    for mask in range(1, 1 << len(speeds)):
        kept = {v for i, v in enumerate(speeds) if mask >> i & 1}
        for v in kept:
            for a in range(v):
                old = min(w for w in speeds if w * a % v == 0)
                new = min(w for w in kept if w * a % v == 0)
                assert old <= new <= v
                if old == v:
                    assert new == v
                tests += 1
    print(f"{tests} restricted elections")


if __name__ == "__main__":
    common_thinning()
    within_lists()
