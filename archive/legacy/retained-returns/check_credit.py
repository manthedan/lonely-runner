"""Exhaustive credit and common-slope deletion tests on small lists."""

from collections import Counter
from fractions import Fraction as F
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def run(vs, multiplier, stats):
    # Prioritize the larger speed first, then delete some retained centers.
    available = {}
    for v in vs:
        for n in range(v):
            available.setdefault(F(n, v), []).append(v)
    retained = {
        z: max(choices)
        for z, choices in available.items()
        if gcd((z * max(choices)).numerator, gcd(6, max(choices))) == 1
    }
    size = len(vs)
    mass = sum(F(1, v) for v in retained.values())
    for i in range(1 << size):
        subset = {v for j, v in enumerate(vs) if i >> j & 1}
        largest = {
            z: F(1, min(subset.intersection(choices)))
            for z, choices in available.items()
            if subset.intersection(choices)
        }
        credit = sum(
            F(1, v)
            for z, v in retained.items()
            if multiplier * largest.get(z, 0) >= F(1, v)
        )
        assert credit <= multiplier * sum(largest.values())
        assert credit >= sum(F(1, v) for v in retained.values() if v in subset)
        loss = sum(max(0, F(1, v) - largest.get(z, 0)) for z, v in retained.items())
        assert mass - credit <= loss + mass / multiplier
        stats["credit tests"] += 1

    for d in [2, 3, 4, 5, 7, 8, 9]:
        core = [v for v in vs if v % d == 0]
        paid = sum(
            F(1, v)
            for z, v in retained.items()
            if all(u > multiplier * v or (u * z).denominator != 1 for u in core)
        )
        den = {v: d // gcd(v, d) for v in vs}
        for cutoff in sorted(set(den.values()) - {1}):
            outside = sum(F(1, v) for v in retained.values() if den[v] >= cutoff)
            assert outside <= paid + multiplier * size / cutoff
            stats["prime powers"] += 1
        for z, v in retained.items():
            if v in core:
                continue
            deleted = any(
                u <= multiplier * v and (u * z).denominator == 1 for u in core
            )
            for m in range(d):
                projected = z - F(m, d)
                assert deleted == any(
                    u <= multiplier * v and (u * projected).denominator == 1
                    for u in core
                )
                stats["projected deletions"] += 1


def main():
    stats = Counter()
    for vs in [
        [1, 2, 3, 4, 6, 8, 9, 12],
        [2, 3, 4, 6, 10, 14, 15, 20],
        [1, 2, 3, 5, 7, 14, 21, 28],
    ]:
        for b in [F(1), F(3, 2), F(3), F(7)]:
            run(vs, b, stats)
    for k in sorted(stats):
        print(k, stats[k])


if __name__ == "__main__":
    main()
