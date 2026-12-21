"""Check the fixed periods, simultaneous center marks, and pair bound exactly."""

from collections import defaultdict
from fractions import Fraction
from math import gcd

SPEEDS = (2, 3, 4, 6, 8, 9, 10, 12, 15, 18, 20, 24, 30)


def check_level(d):
    period = d * d
    groups = defaultdict(dict)
    total = common = changes = comparisons = 0
    for v in SPEEDS:
        for n in range(period * v):
            groups[Fraction(n, v)][v] = -n % period
    for z, marks in groups.items():
        for v in marks:
            n = int(z * v)
            g = gcd(n, v)
            b = v // g
            red = (n // g) % period
            reconstructed = {w: -(w // b) * red % period for w in SPEEDS if w % b == 0}
            assert reconstructed == marks
            assert min(reconstructed) == min(marks)
            total += 1
            common += len(marks) > 1
            comparisons += len(marks)
            for beta in range(d):
                t = Fraction(1 + (n + beta) % 7, 9)
                shift = -beta + d * (beta > 0)
                T = d * (t + shift)
                assert 0 <= T < period
                # Start from the new numerator and undo the representative change.
                old = n - d * v * shift
                assert (d * v * beta - old) % period == marks[v]
                assert (T - z) / d == t - Fraction(old, d * v)
                changes += 1
    return total, common, comparisons, changes


def check_pairs(d):
    period = d * d
    tests = nonempty = distinct = 0
    for v in SPEEDS:
        for w in SPEEDS:
            for a, b in ((1, 17), (1, 83), (3, 44), (5, 23)):
                # r = a/b. Sum intersections of the two intervals of length
                # r over all periodic representatives at nonzero displacement.
                mass = count = 0
                for n in range(period * v):
                    center = n * w * b
                    distance = a * v * w
                    for m in range(
                        (center - distance) // (b * v) + 1,
                        (center + distance - 1) // (b * v) + 1,
                    ):
                        offset = abs(center - m * v * b)
                        if offset:
                            assert offset < distance
                            mass += distance - offset
                            count += 1
                # Counts and masses are integers. Divide the mass by b*v*w*M
                # to obtain the expected ordered pair count.
                assert b * count <= 2 * a * v * w * period
                assert b * mass <= 2 * a**2 * (v * w) ** 2 * period
                tests += 1
                nonempty += mass > 0
                distinct += count
    return tests, nonempty, distinct


def totals(rows):
    return tuple(map(sum, zip(*rows)))


print("levels d=1,...,6")
print(
    "numerators, shared, comparisons, changes",
    totals(check_level(d) for d in range(1, 7)),
)
print(
    "pair tests, nonempty, displacements",
    totals(check_pairs(d) for d in range(1, 7)),
)
