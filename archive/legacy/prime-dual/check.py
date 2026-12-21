"""Exact finite checks for the finite-coordinate recurrence argument."""

from fractions import Fraction
from itertools import product


def square(z):
    return round(z.real) ** 2 + round(z.imag) ** 2


def test_wiener():
    # Compact G=C4 x C2, Haar probability on G and counting on its dual.
    # All character values are Gaussian integers in machine-exact range.
    group = list(product(range(4), range(2)))
    size = len(group)
    char = [[1j ** ((a * x + 2 * b * y) % 4) for x, y in group] for a, b in group]
    shifts = [
        [group.index(((a + x) % 4, (b + y) % 2)) for x, y in group] for a, b in group
    ]
    subgroups = [[0], [0, 1], [0, 4], [0, 5], [0, 1, 4, 5], list(range(8))]
    counts = [0, 0, 0]
    for pattern in product((0, 1), repeat=size):
        n = sum(pattern)
        gamma = [
            sum(pattern[i] * pattern[j] for i, j in enumerate(row)) for row in shifts
        ]
        spectrum = [square(sum(z * f for z, f in zip(row, pattern))) for row in char]
        assert gamma[0] == n and spectrum[0] == n * n
        for row, a in zip(char, spectrum):
            assert sum(z * f for z, f in zip(row, gamma)) == a
            counts[0] += 1
        spectrum[0] = 0
        for subgroup in subgroups:
            annihilator = [
                i for i, row in enumerate(char) if all(row[h] == 1 for h in subgroup)
            ]
            assert len(subgroup) * len(annihilator) == size
            for i, row in enumerate(char):
                smoothed = [spectrum[shifts[i][k]] * len(subgroup) for k in annihilator]
                transform = sum(row[h] * (size * gamma[h] - n * n) for h in subgroup)
                assert transform == sum(smoothed)
                counts[1] += 1
                for threshold in (1, 2, 4, 8, 16):
                    baseline = size * n
                    excess = max(0, sum(smoothed) - baseline)
                    height = threshold * len(subgroup)
                    lower = sum(x >= height for x in smoothed) * max(
                        0, height - baseline
                    )
                    assert excess >= lower
                    counts[2] += 1
    print("transforms, smoothings, thresholds", *counts)


def local_value(s, d, p, u):
    power = 1
    while d % p == 0:
        d //= p
        power *= p
    return Fraction((s * u * pow(d, -1, power)) % power, power)


def center(s, d, values):
    return sum(local_value(s, d, p, u) for p, u in zip((2, 3, 5), values)) % 1


def test_lift():
    lifts = defects = 0
    for values in product((-4, 1, 7), repeat=3):
        for p, u in zip((2, 3, 5), values):
            residue = 0
            for k in range(1, 6):
                d = p**k
                a = d * center(1, d, values)
                assert a.denominator == 1
                assert 0 <= a < d and (a - u) % d == 0
                assert (a - residue) % (d // p) == 0
                residue = a
                lifts += 1
        for d in (1, 6, 12, 90, 240):
            table = {x: center(x, d, values) for x in range(-20, 21)}
            for s, t in product(range(-10, 11), repeat=2):
                delta = table[s + t] - table[s] - table[t]
                assert delta in (-1, 0)
                defects += 1
    print("local lifts, defects", lifts, defects)


def test_projection():
    projections = 0
    for m in range(2, 10):
        for a, b, u, v in product(range(m), repeat=4):
            if (a * u + b * v) % m != 1:
                continue
            positions = set()
            for x, y in product(range(m), repeat=2):
                z = (a * x + b * y) % m
                h, k = (x - z * u) % m, (y - z * v) % m
                assert (a * h + b * k) % m == 0
                assert ((h + z * u) % m, (k + z * v) % m) == (x, y)
                positions.add((z, h, k))
                projections += 1
            assert len(positions) == m * m
            assert len({(h, k) for z, h, k in positions}) == m
    print("position projections", projections)


def test_splitting():
    tests = equalities = 0
    for values in product(range(4), repeat=8):
        pairs = list(zip(values[::2], values[1::2]))
        excess = sum((x + y) ** 2 - x**2 - y**2 for x, y in pairs)
        assert excess >= 0
        assert (excess == 0) == all(x == 0 or y == 0 for x, y in pairs)
        tests += 1
        equalities += excess == 0
    print("splits, equality cases", tests, equalities)


if __name__ == "__main__":
    test_wiener()
    test_lift()
    test_projection()
    test_splitting()
