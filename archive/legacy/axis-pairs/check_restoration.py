"""Finite arithmetic checks for shifted-axis restoration."""

from collections import Counter
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def verify_scores():
    result = Counter()
    for x, z in product(range(91), repeat=2):
        if x:
            mult = (x - 1) * (x - 2 + 2 * z)
            value = 0 if x + z < 3 else 3 * mult * min(x + z - 2, 2)
            assert value >= 6 * (x - 2 + min(z, 1)) * max(1, x + z - 2)
            result["first score"] += 1
        if z:
            for cutoff in range(1, 16):
                value = 6 * max(x - 1, 0) * int(z <= cutoff * x)
                assert (value - 6 * (x - 1)) * cutoff >= -6 * z
                result["second score"] += 1
    return result


def verify_groups():
    result = Counter()
    # Enlarge the three disjoint sets of centers independently.
    for original in product(range(4), repeat=3):
        sets = [{j for j, group in enumerate(original) if group == i} for i in range(3)]
        for choices in product(range(8), repeat=3):
            enlarged = [
                s | {j for j in range(3) if (choices[i] >> j) & 1}
                for i, s in enumerate(sets)
            ]
            lower = sum(bool(s) for s in sets)
            for i, j in ((0, 1), (0, 2), (1, 2)):
                lower -= any(x != y for x in enlarged[i] for y in enlarged[j])
            assert lower <= any(sets)
            result["Bonferroni states"] += 1
    for G in range(1, 85):
        divisors = [i for i in range(1, G + 1) if G % i == 0]
        for d, e in product(divisors, repeat=2):
            for M in (1, 2, 3, 12, 25, 144):
                Q = G // gcd(G, M * d * e)
                for n in range(1, 8):
                    v = G * n // d
                    assert v % Q == 0 and (v // Q) % gcd(v, M) == 0
                    result["invariant residue shifts"] += 1
    return result


def verify_algebra():
    # All masses are integers in units of 1/N.
    N = 15

    def F(x, r):
        return (x + r) ** 3 - x**3 - 6 * N * max(x - N, 0) * r

    for x, a, r, s in product(range(N + 1), repeat=4):
        w = x + r
        b = a + s
        lhs = (
            w**3
            + 3 * w * w * b
            - 6 * N * r * max(x + a - N, 0)
            + 3 * r * a * a
            - 6 * N * s * max(x - N, 0)
        )
        rhs = (
            x**3 + 3 * x * x * a + F(x + a, r) + s * (3 * w * w - 6 * N * max(x - N, 0))
        )
        assert lhs == rhs
    result = Counter({"local cost": (N + 1) ** 4})
    N = 5
    for x, y, r, t, a, s in product(range(2 * N + 1), repeat=6):
        m = x + y + a
        if m + r + t + s > 2 * N:
            continue
        coeff = sum(
            3 * (u + h) ** 2 - 6 * N * max(u - N, 0) for u, h in ((x, r), (y, t))
        )
        assert 0 <= coeff <= 3 * (m + r + t) ** 2 - 6 * N * max(m - N, 0)
        assert F(x + a, r) + F(y + a, t) + s * coeff <= F(m, r + t + s)
        result["shared axis cost"] += 1
    return result


if __name__ == "__main__":
    for name, count in (verify_scores() + verify_groups() + verify_algebra()).items():
        print(f"{name} {count:,}")
