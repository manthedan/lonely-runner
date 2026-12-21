"""Exact sample checks for the stability proof, independent of its asymptotics."""

from fractions import Fraction
from itertools import combinations
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def miss(n, speeds):
    arcs = sorted(
        (Fraction(n * j - 1, n * v), Fraction(n * j + 1, n * v))
        for v in speeds
        for j in range(v + 1)
    )
    covered_to = 0
    uncovered = 0
    for lo, hi in arcs:
        uncovered += max(lo - covered_to, 0)
        covered_to = max(covered_to, hi)
    return uncovered


def examples():
    squares = zeros = 0
    for n in range(5, 41):
        for r in range(1, (n - 1) // 4 + 1):
            speeds = [v if v < n - r else 2 * v for v in range(1, n)]
            # Count both orientations and all potentially deleted inverse residues.
            bound = sum(Fraction(2 * (2 * d + r), n * (n - d)) for d in range(1, r + 1))
            assert miss(n, speeds) <= bound <= Fraction(8 * r * r, n * n)
            squares += 1
    for d in (2, 3):
        for q in range(3 * d + 1, 122):
            if all(q % j == 0 for j in range(1, 2 * d + 1)):
                n = q + d
                speeds = [v if v != q else 2 * v for v in range(1, n)]
                assert miss(n, speeds) == 0
                zeros += 1
    print(f"Examples with the square bound {squares}, exact covers {zeros}")


def residues():
    windows = later = 0
    for n in range(3, 56):
        end = 0
        intervals = []
        for q in range(1, n):
            d = n - q
            for f in range(d, n):
                if gcd(f, q) > 1:
                    continue
                p = -pow(f, -1, q) % q
                intervals.append((Fraction(p, q), Fraction(n * p + 1, n * q)))
                if 4 * d >= n or 2 * f > 3 * d:
                    continue
                for dist in range(d, (n - 1) // 4 + 1):
                    for k in range(2, (n - 1) // (2 * dist) + 1):
                        w = k * (n - dist)
                        for e in range(1, k + 1):
                            assert (w * p + e) % q != 0
                            later += 1
        for left, right in sorted(intervals):
            assert end <= left < right <= 1
            end = right
            windows += 1
    print(f"Disjoint windows {windows}, exclusions of later insertions {later}")


def rational():
    tests = 0
    for n in range(3, 14):
        for g in (2, 3, 6, 10):
            for b in range(2, g + 1):
                if g % b:
                    continue
                for a in range(1, 2 * n * b + 1):
                    if gcd(a, b) != 1:
                        continue
                    active = 0
                    for q in range(1, n):
                        d = n - q
                        if a % q == 0 and (a // q) * d < b * max(Fraction(n, 2), 2 * d):
                            active += 1
                        # Sum the actual nonzero obstructions over the full lifted
                        # residue range, including nonunits for an upper bound.
                        total = 0
                        for e in range((-b * q) // n, (b * q + a) // n + 1):
                            if e == 0:
                                continue
                            hits = sum((a * u + e) % (b * q) == 0 for u in range(g * q))
                            low = max(0, n * e - b * q)
                            high = min(a, n * e + b * q)
                            total += hits * max(0, high - low)
                        assert n * total <= 6 * a * g * q
                        tests += 1
                    assert active <= 2 * b
    print(f"Nonzero costs for rational insertions {tests}")


def products():
    tested = 0
    for p, q in combinations((1009, 1031, 1061), 2):
        for k in (400, 401, 500):
            assert q**k > p ** (k + 1)
            for d in (p**k, (p**k + p ** (k + 1)) // 2, p ** (k + 1) - 1):
                f = p**k
                while f <= d:
                    assert f % p == 0
                    f = (f // p) * q
                assert 2 * f < 3 * d
                tested += 1
    print(f"Prime product interpolations {tested}")


if __name__ == "__main__":
    examples()
    residues()
    rational()
    products()
