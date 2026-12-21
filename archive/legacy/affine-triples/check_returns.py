"""Integer and rational replay of the two-speed estimate and chart change."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, pairwise, product
from math import gcd, prod

TAGS = (-3, -2, -1, 1, 2, 3)


def cells(speeds, size):
    cuts = {Fraction(), Fraction(1)}
    for speed in speeds:
        for index in range(speed + 1):
            for sign in (-1, 1):
                x = Fraction(index * size + sign, size * speed)
                if 0 < x < 1:
                    cuts.add(x)
    cuts = sorted(cuts)
    for start, end in pairwise(cuts):
        t = (start + end) / 2
        nums = tuple(round(t * speed) for speed in speeds)
        if all(
            abs(t * speed - n) * size <= 1 for speed, n in zip(speeds, nums)
        ) and len({Fraction(n, speed) for speed, n in zip(speeds, nums)}) == len(
            speeds
        ):
            yield end - start, nums


def check_pair(v, w, size, report):
    g = gcd(v, w)
    a, b = v // g, w // g
    hits = list(cells((v, w), size))
    for s, r in product(TAGS, repeat=2):
        for d in range(1, 14):
            if (s * w - r * v) % d:
                continue
            report["pair divisors"] += 1
            e = gcd(d, s * b - r * a)
            assert g % (d // e) == 0
            mass = 0
            for width, (n, m) in hits:
                if (s * m - r * n) % d:
                    continue
                mass += width
                det = a * m - b * n
                assert det and det % (e // gcd(e, s, r)) == 0
                shifts = sum(
                    (s * (m + j * b) - r * (n + j * a)) % d == 0 for j in range(g)
                )
                assert shifts == g * e // d
            if mass and d * size > max(a, b):
                report["large divisors with hits"] += 1
            assert mass * size**2 * d <= 8 * gcd(s, r)


def check_triple(speeds, size, report):
    for _, nums in cells(speeds, size):
        normal = tuple(
            speeds[j] * nums[k] - speeds[k] * nums[j]
            for j, k in ((1, 2), (2, 0), (0, 1))
        )
        a = tuple(x // gcd(*normal) for x in normal)
        assert all(a)
        report["triple cells"] += 1
        for u in product(TAGS, repeat=3):
            raw = tuple(x * y for x, y in zip(a, u))
            if sum(raw):
                continue
            report["auxiliary vectors"] += 1
            divisor = gcd(*raw)
            assert prod(u) % divisor == 0
            coef = tuple(c // divisor for c in raw)
            for i in range(3):
                j, k = sorted(set(range(3)) - {i})
                for d in range(1, abs(coef[i]) + 1):
                    if coef[i] % d:
                        continue
                    new = d // gcd(d, u[i])
                    if 1 < new < d:
                        report["proper reductions"] += 1
                    for values in (nums, speeds):
                        assert (u[k] * values[j] - u[j] * values[k]) % new == 0


def main():
    report = Counter()
    for size in (4, 7):
        for v, w in combinations(range(1, 15), 2):
            check_pair(v, w, size, report)
        for speeds in combinations(range(1, 12), 3):
            check_triple(speeds, size, report)
    assert report["large divisors with hits"] and report["proper reductions"]
    for key, count in report.items():
        print(key, count)


if __name__ == "__main__":
    main()
