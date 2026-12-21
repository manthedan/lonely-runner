"""Finite checks for displacement, spacing and reciprocal incidence identities."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, lcm


def spacing():
    tests = products = 0
    for si, sj, di, dj in product(range(1, 17), range(1, 17), range(1, 5), range(1, 5)):
        step = lcm(si // gcd(si, di), sj // gcd(sj, dj))
        assert step * di * dj % lcm(si, sj) == 0
        for n in (-5, 0, 3):
            residues = [
                m
                for m in range(2 * step)
                if m * di % si == 0 and (m + n) * dj % sj == 0
            ]
            if residues:
                assert len(residues) == 2 and residues[1] - residues[0] == step
            tests += 1
        g = di * dj
        x = si // gcd(si, g)
        y = sj // gcd(sj, g)
        assert g * x * y % lcm(si, sj) == 0
        products += 1
    return tests, products


def reciprocals():
    slopes = sorted({Q(a, b) for a in range(-5, 6) for b in range(1, 9)})
    tests = recovered = 0
    for b in (Q(0), Q(1), Q(1, 5), Q(-3, 8), Q(2, 11)):
        for rj, rk in combinations([r for r in slopes if r != b], 2):
            zj, zk = 1 / (rj - b), 1 / (rk - b)
            aj, bj = zj.as_integer_ratio()
            ak, bk = zk.as_integer_ratio()
            det = aj * bk - ak * bj
            x = Q(abs(det), gcd(aj, ak) * gcd(bj, bk))
            assert (b - rk) / (rj - rk) == zj / (zj - zk)
            assert x == ((b - rk) / (rj - rk)).denominator
            for n in (1, -6, 10, 12, int(x), -2 * int(x)):
                m = -n * (b - rk) / (rj - rk)
                assert (m.denominator == 1) == (n % x == 0)
                tests += 1
            if bj < bk:
                aj, bj, ak, bk, det = ak, bk, aj, bj, -det
            bk2 = (pow(aj, -1, bj) * det - 1) % bj + 1
            ak2 = Q(aj * bk2 - det, bj)
            assert (ak, bk) == (ak2, bk2)
            recovered += 1
    return tests, recovered


def common_hits(V):
    N = 10
    period = N * lcm(*V)
    by_center = defaultdict(list)
    intervals = 0
    for v in V:
        radius = period // (N * v)
        for j in range(v):
            by_center[j * (period // v)].append(radius)
    for widths in by_center.values():
        largest = max(widths)
        for shift in (0, 1, period // 12, period // 5, period // 3):
            points = set()
            for r in widths:
                points.update(i for i in range(-r, r) if -r <= i + shift < r)
            assert points == set(range(-largest, largest - shift))
            assert len(points) == max(0, 2 * largest - shift)
            intervals += 1
    return intervals


def main():
    tests, products = spacing()
    recips, recovered = reciprocals()
    counts = sum(common_hits(V) for V in combinations(range(1, 13), 3))
    print("congruence tests", tests)
    print("common-grid products", products)
    print("reciprocal determinant tests", recips)
    print("denominator recoveries", recovered)
    print("interval comparisons", counts)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
