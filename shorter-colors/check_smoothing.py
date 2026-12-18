"""Finite analogues of phase smoothing, maximal sums and the prime exponents."""

from collections import Counter
from fractions import Fraction
from itertools import product

if not __debug__:
    raise RuntimeError("Checks require assertions")


def finite_torus(modulus, slope, radius):
    """Use the line t -> (t, slope*t) and square perturbations."""
    shifts = tuple(product(range(-radius, radius + 1), repeat=2))
    points = tuple(product(range(modulus), repeat=2))
    line = tuple((t, slope * t % modulus) for t in range(modulus))

    def norm(x, y):
        return max(min(x, modulus - x), min(y, modulus - y))

    shortest = min(norm(x, y) for x, y in line[1:])
    dual = min(norm(x, y) for x, y in points[1:] if (x + slope * y) % modulus == 0)
    assert shortest == dual

    def add(v, u):
        return ((v[0] + u[0]) % modulus, (v[1] + u[1]) % modulus)

    counts = Counter(add(v, u) for v in line for u in shifts)
    assert sum(counts.values()) == len(line) * len(shifts)
    assert max(counts.values()) <= (1 + 2 * radius // shortest) ** 2
    density = Fraction(modulus * max(counts.values()), len(shifts))

    def functions(v):
        x, y = v
        return tuple(
            ((p * x % modulus) ** 2 + p * y + 3 * p) % 13 - 6 for p in (11, 13, 17, 19)
        )

    def maximal(items):
        return max(abs(sum(items[:j])) for j in range(1, len(items) + 1))

    values = {v: functions(v) for v in points}
    smooth = [
        tuple(sum(row) for row in zip(*(values[add(v, u)] for u in shifts)))
        for v in line
    ]
    for moment in (2, 6, 14):
        smoothed = Fraction(
            sum(maximal(row) ** moment for row in smooth),
            len(line) * len(shifts) ** moment,
        )
        average = Fraction(
            sum(counts[v] * maximal(values[v]) ** moment for v in points),
            len(line) * len(shifts),
        )
        independent = Fraction(
            sum(maximal(row) ** moment for row in values.values()), len(points)
        )
        assert smoothed <= average <= density * independent
    return len(counts)


def partitions(n, lower=1):
    if n == 0:
        yield ()
    for first in range(lower, n + 1):
        for tail in partitions(n - first, first):
            yield (first,) + tail


def check_profiles():
    total = 0
    for a in range(2, 17):
        for multiplicities in partitions(2 * a):
            lcount = len(multiplicities)
            singles = multiplicities.count(1)
            # A singleton must share a component with another prime.
            components = lcount - (singles + 1) // 2
            assert components <= a
            total += 1
    for b in range(1, 51):
        a = 3 * b + 1
        growth = Fraction(1, 2) + Fraction(b, 2 * a)
        assert growth < Fraction(5, 6)
        assert 1 + growth < Fraction(5, 3)
    print("Even-moment multiplicity profiles checked", total)
    print("Phase dimensions checked", 50)


if __name__ == "__main__":
    runs = slots = 0
    for params in product((17, 31, 43), (1, 3, 5, 9), (1, 2, 4, 7)):
        slots += finite_torus(*params)
        runs += 1
    print("Finite torus laws checked", runs)
    print("Positive mass cells checked", slots)
    print("Maximal moment inequalities checked", 3 * runs)
    check_profiles()
