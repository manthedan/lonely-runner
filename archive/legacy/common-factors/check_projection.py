"""Exact interval integration of the pair projection, including its digit law."""

from collections import Counter
from fractions import Fraction as F
from itertools import pairwise, permutations
from math import gcd

PRIMES = (2, 3, 5)
COUNTS = Counter()


def level(v, p):
    j = 0
    while v % p == 0:
        v //= p
        j += 1
    return j


def intervals(speeds, width):
    bounds = {F(0), F(1)}
    for v in speeds:
        for n in range(v + 1):
            for sign in (-1, 1):
                x = (n + sign * width) / v
                if 0 < x < 1:
                    bounds.add(x)
    points = sorted(bounds)
    for lo, hi in pairwise(points):
        t = (lo + hi) / 2
        roots = [(v, round(v * t)) for v in speeds if abs(v * t - round(v * t)) < width]
        yield hi - lo, roots


def centers(roots):
    data = {}
    for v, n in roots:
        data.setdefault(F(n, v), []).append((v, n))
    return data


def displacement(x, y):
    v, m = x
    w, n = y
    return (v * n - w * m) // gcd(v, w)


def signature(roots, pair):
    data = centers(roots)
    base = [min(data[z]) for z in pair]
    return tuple(v for v, n in base), tuple(
        (v, displacement(base[0], (v, m))) for v, m in roots
    )


def select(roots, pair, p):
    data = centers(roots)
    a, b = [max(data[z], key=lambda r: level(r[0], p)) for z in pair]
    e = min(level(a[0], p), level(b[0], p))
    valid = [
        r for r in range(p) if all((m + r * (v // (p**e))) % p == 0 for v, m in (a, b))
    ]
    assert len(valid) == int(displacement(a, b) % p == 0)
    assert bool(valid) == any(
        displacement(x, y) % p == 0 for x in data[pair[0]] for y in data[pair[1]]
    )
    if not valid:
        return e, None, []
    r = valid[0]
    kept = [
        (v, n)
        for v, n in roots
        if level(v, p) >= e and (n + r * (v // (p**e))) % p == 0
    ]
    return e, r, kept


def compare(speeds, width, p):
    large = Counter()
    small = Counter()
    for mass, roots in intervals(speeds, width):
        for pair in permutations(centers(roots), 2):
            e, r, kept = select(roots, pair, p)
            if r is None:
                continue
            image = [(v, (n + r * (v // (p**e))) // p) for v, n in kept]
            newpair = tuple((z + F(r, p**e)) / p for z in pair)
            large[(e, r if e else None, signature(image, newpair))] += mass
            COUNTS["projection"] += 1
            COUNTS["positive cuts"] += e > 0
            COUNTS["cut zero"] += e == 0
            COUNTS["partial center"] += any(
                len(centers(kept).get(z, [])) < len(centers(roots)[z]) for z in pair
            )
            for q in PRIMES:
                if q == p:
                    continue
                selected = select(kept, pair, q)[2]
                moved = select(image, newpair, q)[2]
                assert [v for v, n in selected] == [v for v, n in moved]
                COUNTS["second selections"] += 1
    for mass, roots in intervals(speeds, width / p):
        data = centers(roots)
        for pair in permutations(data, 2):
            e = min(max(level(v, p) for v, n in data[z]) for z in pair)
            restricted = [x for x in roots if level(x[0], p) >= e]
            key = signature(restricted, pair)
            if e:
                for r in range(p):
                    small[(e, r, key)] += mass
            else:
                small[(e, None, key)] += p * mass
    assert large == small, (large - small, small - large)


def main():
    for speeds in [
        (1, 2, 3, 4, 6, 8, 9, 12, 18, 24),
        (3, 5, 6, 10, 12, 15, 18, 20, 25, 30),
    ]:
        for width in (F(2, 7), F(1, 8)):
            for p in PRIMES:
                compare(speeds, width, p)
    assert min(COUNTS.values()) > 0
    for name, count in sorted(COUNTS.items()):
        print(name, count)


if __name__ == "__main__":
    main()
