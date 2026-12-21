"""Integral and finite-probability examples for the entropy argument."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def mm(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h


def frames():
    checks = 0
    samples = (
        (p, m, s)
        for p, m in product((2, 3, 5, 6, 10, 15, 21, 35, 105), (1, 3, 8))
        for s in range(p)
    )
    for p, m, s in samples:
        U = (p, 0, s * m, p)
        V = (p, 0, -s * m, p)
        for a, b in product((-3, 0, 2), (-1, 1, 4)):
            mat = (1 + a * b, a, b, 1)
            inverse = (1, -a, -b, 1 + a * b)
            target = (1, b, a, 1 + a * b)
            # The candidate C is represented by p*C here.
            candidate = mm(mm(inverse, U), target)
            assert mm(mm(V, mat), candidate) == tuple(p**2 * y for y in target)
            lift = mm(mat, (1, m * p**3, 0, 1))
            for scaled in (candidate, (p, 0, -1, p)):
                before = mm(mm(V, mat), scaled)
                after = mm(mm(V, lift), scaled)
                assert all((x - y) % (m * p**3) == 0 for x, y in zip(before, after))
                checks += 1
    print("Frame lift comparisons", checks)


def columns():
    repetitions = parallel = units = 0
    for p in (2, 3, 5, 6, 10, 14, 15, 21, 35):
        for g in (1, 2, 3, 5, 6):
            for j in range(1, 13):
                for s in range(p):
                    matches = sum((s - t) * g * j % p == 0 for t in range(p))
                    assert matches == gcd(p, g * j)
                    repetitions += 1
            slopes = defaultdict(list)
            for j, n, s in product(range(1, 13), range(-4, 5), range(p)):
                if gcd(j, n) > 1:
                    continue
                slopes[Fraction(n * p + s * g * j, p * j)].append((s, j))
            for lines in slopes.values():
                active = {s for s, j in lines if gcd(g * j, p) == 1}
                assert len(active) <= 1
                units += bool(active)
                for (s, j), (t, h) in product(lines, repeat=2):
                    den = p // gcd(p, (t - s) * g)
                    a, b = h // gcd(h, j), j // gcd(h, j)
                    assert den % (a * b) == 0
                    assert a * j % den == 0
                    parallel += 1
    print(
        "Raw repetitions, unit directions and parallel pairs",
        repetitions,
        units,
        parallel,
    )


def orientations():
    checks = 0
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        rows = [(x, y) for x, y in product(range(p), repeat=2) if x or y]
        for a, b, c, d in ((1, 0, 0, 1), (2, 1, -3, 4), (3, 5, 7, 1), (1, -2, 5, 3)):
            if (a * d - b * c) % p == 0:
                continue
            chosen = [(x, y) for x, y in rows if (a * x + b * y) % p]
            assert len(chosen) * (p + 1) == p * len(rows)
            assert p * sum((c * x + d * y) % p == 0 for x, y in chosen) == len(chosen)
            checks += 1
    print("Prime orientation comparisons", checks)


def information():
    checks = 0
    for r in range(1, 10):
        n = 2**r
        for mode in range(5):
            records = defaultdict(list)
            for x in product((0, 1), repeat=r):
                key = (
                    sum(x),
                    sum(x) % 2,
                    sum(x) > r // 2,
                    x[: max(1, r // 2)],
                    sum((j + 1) * b for j, b in enumerate(x)) % 7,
                )[mode]
                records[key].append(x)
            bias = Fraction(0)
            for row in records.values():
                size = len(row)
                parts = [sum(c) for c in zip(*row)]
                # Exponentiated subadditivity in each conditional distribution.
                assert prod(a**a * (size - a) ** (size - a) for a in parts) <= size ** (
                    (r - 1) * size
                )
                bias += sum(Fraction((2 * a - size) ** 2, 4 * size) for a in parts)
            # Natural log of the alphabet size is at most this integer.
            assert 2 * bias <= n * (len(records) - 1).bit_length()
            checks += 1
    print("Information comparisons", checks)


if __name__ == "__main__":
    frames()
    columns()
    orientations()
    information()
