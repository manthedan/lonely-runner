"""Exact finite checks for the fourth-moment rate estimate."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

T = Q(11, 8)
Z = (Q(11, 10), Q(21, 10))


def log_bounds(x: Q, n: int = 12) -> tuple[Q, Q]:
    """Use the series for twice the inverse hyperbolic tangent."""
    assert x >= 1
    y = (x - 1) / (x + 1)
    a = 2 * sum(y ** (2 * i + 1) / (2 * i + 1) for i in range(n))
    return a, a + 2 * y ** (2 * n + 1) / ((2 * n + 1) * (1 - y**2))


def patterns() -> None:
    count = 0
    seen = set()
    for levels in product(range(7), repeat=4):
        if levels.count(min(levels)) == 1:
            continue
        allowed = unequal = both = 0
        lower = Q(0)
        for pair in combinations(range(4), 2):
            left = [levels[i] for i in pair]
            right = [levels[i] for i in range(4) if i not in pair]
            permit = min(left) == min(right)
            distinct = left[0] != left[1]
            allowed += permit
            unequal += distinct
            both += permit and distinct
            value = Z[distinct]
            lower += log_bounds(value)[0] - (value - 1)
            if permit:
                lower += T * (1 - log_bounds(T)[1] + log_bounds(value)[0])
        seen.add((allowed, unequal, both))
        assert lower / 6 > Q(1005, 1000)
        count += 1
    assert seen == {(4, 5, 4), (4, 4, 4), (6, 3, 3), (6, 0, 0)}
    assert (1 + T) * log_bounds(1 + T)[1] - T < Q(680, 1000)
    assert Q(69, 100) * Q(143, 100) < 1
    assert Q(7, 5) < Q(141, 100) < Q(142, 100) < Q(143, 100)
    print("Tied-minimum patterns", count, "strict margins passed")


def densities() -> None:
    primes = (2, 3, 5, 7, 11)
    rows = list(product((False, True), repeat=len(primes)))
    table = []
    for row in rows:
        haar = prod(Q(1 if bit else p - 1, p) for p, bit in zip(primes, row))
        select = prod((T if bit else p) / (p + T) for p, bit in zip(primes, row))
        density = prod((1 + T * bit) / (1 + T / p) for p, bit in zip(primes, row))
        table.append((row, haar, select, density))
    assert sum(a for _, a, _, _ in table) == sum(b for _, _, b, _ in table) == 1
    tested = 0
    for zone, measure, _, xi in table:
        mass = sum(
            haar * weight
            for row, haar, _, _ in table
            for pick, _, weight, _ in table
            if tuple(a or b for a, b in zip(row, pick)) == zone
        )
        assert mass == measure * xi
        tested += len(table) ** 2
    for cap in [Q(i, 4) for i in range(1, 100)]:
        first = sum(a * min(cap, xi) for _, a, _, xi in table)
        second = sum(a * min(cap, xi) ** 2 for _, a, _, xi in table)
        assert second - first**2 <= cap
    print("Density checks", tested, "truncations", 99)


def local_factors() -> None:
    tests = 0
    for p in (5, 7, 11, 13, 17, 19, 23, 29):
        for z in Z:
            partial = Q(1)
            for j in range(1, 18):
                partial += (z**j - z ** (j - 1)) / p**j
                full = 1 + (z - 1) / (p - z)
                assert partial + (z / p) ** j * (z - 1) / (p - z) == full
                assert 0 <= full - 1 - (z - 1) / p <= Q(4, p * p)
                tests += 1
    print("Local factors", tests)


if __name__ == "__main__":
    patterns()
    densities()
    local_factors()
