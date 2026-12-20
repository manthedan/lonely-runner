"""Finite arithmetic and conditional averaging checks for relative cuts."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod


def pair(a, b):
    return max(a, b) // gcd(a, b)


def identities():
    count = 0
    for ref in (1, 12, 60, 2**80 * 3**5):
        ratios = {x: F(x, ref) for x in range(1, 31)}
        for x, y, z in product(ratios, repeat=3):
            v, w = ratios[x], ratios[y]
            a, b = v.denominator, w.denominator
            g = gcd(x, y, z)
            u = gcd(y, z) // g
            c = ratios[z].denominator
            assert gcd(x, y) * lcm(a, b) == ref * gcd(v.numerator, w.numerator)
            assert lcm(gcd(a, b), gcd(a, c)) * u % a == 0
            assert pair(x, y) <= pair(x, z) * pair(z, y)
            assert pair(y, z) * u * g == max(y, z)
            count += 1
    return count


def sampling():
    # exp(-log p/L) with L=1. The sample retains the indicated levels.
    vals = [1, 2, 3, 4, 6, 8, 12, 24, 27, 30, 54, 60, 90, 120, 180]
    levels = [(p, p**e) for p, h in [(2, 3), (3, 3), (5, 1)] for e in range(1, h + 1)]
    masks = list(product((0, 1), repeat=len(levels)))
    weights = {}
    for bits in masks:
        selected = [d for flag, (_, d) in zip(bits, levels) if flag]
        weight = prod(F(p - 1 if flag else 1, p) for flag, (p, _) in zip(bits, levels))
        weights[bits] = lcm(*selected), weight
    assert sum(w for _, w in weights.values()) == 1
    tested = 0
    for x, y, z in product(vals, repeat=3):
        allowed = gcd(y, z)
        tests = [
            i
            for i, (p, d) in enumerate(levels)
            if x % d and (d // gcd(x, d) >= 4 or d in (2, 3, 9))
        ]
        inside = prod(F(1, p) for p, d in levels if allowed % d)
        outside = 1 - prod(
            F(1, levels[i][0]) for i in tests if allowed % levels[i][1] == 0
        )
        actual = sum(
            w
            for bits, (q, w) in weights.items()
            if allowed % q == 0 and any(bits[i] for i in tests)
        )
        assert actual == inside * outside
        tested += 1
    return tested


def branches():
    # All intervals at a given center are nested, including under ties.
    n = 11
    cap = 2
    examples = [
        (12, [1, 2, 3, 4, 6, 8, 9, 10, 12, 15, 16, 18, 24, 30, 36, 48, 60]),
        (30, list(range(1, 32))),
    ]
    checked = collisions = 0
    for D, vals in examples:
        params = {v: (v // gcd(v, D), D // gcd(v, D), F(1 + v % 3, 2)) for v in vals}
        for j in range(17):
            theta = F(j, 17)
            records = []
            for v, (a, b, r) in params.items():
                for m in range(-D, a + D + 1):
                    if abs(a * theta - m) > r * b / n or gcd(m, a) > 3:
                        continue
                    records.append((v, a, b, r, m))
            orders = sorted({b for _, _, b, _, _ in records})
            for d in orders:
                restricted = [rec for rec in records if gcd(rec[2], d) == 1]
                counts = []
                for k in range(D):
                    seen = defaultdict(list)
                    for v, a, b, r, m in restricted:
                        if (m + a * k) % b:
                            continue
                        num = (m + a * k) // b
                        assert gcd(num, a) == gcd(m, a)
                        c = F(m, a)
                        assert (c + k) / D == F(num, v)
                        assert (c.denominator * k + c.numerator) % b == 0
                        seen[c].append(v)
                    counts.append(sum(min(cap, len(group)) for group in seen.values()))
                    for c, group in seen.items():
                        center = (c + k) / D
                        eligible = []
                        for v, (a, b, r) in params.items():
                            num = v * center
                            if (
                                gcd(b, d) > 1
                                or num.denominator != 1
                                or gcd(num.numerator, a) > 3
                            ):
                                continue
                            eligible.append((r / v, v))
                        selected = sorted(eligible, reverse=True)[:cap]
                        assert sum(v in group for _, v in selected) == min(
                            cap, len(group)
                        )
                        collisions += len(group) > cap
                for residue in range(d):
                    assert d * sum(counts[residue::d]) == sum(counts)
                    checked += 1
    assert collisions > 0
    return checked, collisions


if __name__ == "__main__":
    print("ratio and gcd identities", identities())
    print("level probabilities", sampling())
    print("conditional counts and collisions", *branches())
