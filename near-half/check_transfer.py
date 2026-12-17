"""Exact tests for the one-divisor argument."""

from fractions import Fraction as F
from itertools import product
from math import factorial, floor, gcd


def test_numbers():
    delta, p, j = F(".00046"), F(".0945"), 17
    costs = []
    for k in range(1, j):
        costs.append(max(F(25, 4), F(25 * k * k, 4 * (5 * k - 4))))
        left, right = F(5, 4) * delta, F(5 * k, 4) * delta
        assert costs[-1] * delta == max(x * x / (x - delta) for x in (left, right))
    total = 2 * sum((j - k) * cost for k, cost in enumerate(costs, 1))
    assert total < 2590
    assert 2 * (j * (p - delta) - 1) == F("1.19736") > 2590 * delta == F("1.1914")
    assert all(t * (t - 1) >= 2 * (t - 1) for t in range(j + 1))
    x = F(".4055")
    assert sum(x**k / factorial(k) for k in range(6)) > F(3, 2)
    u = F(".06")
    assert F(1, 2) - x * (1 - u) + u**2 / 2 > 2 * u
    states = 0
    for common, outgoing, incoming in product(range(7), repeat=3):
        x = common + outgoing
        y = common + incoming
        assert int(x > 0 and y > 0) <= int(common > 0) + outgoing * incoming
        states += 1
    print(f"departure count states {states}, weighted sum {total} < 2590")


def rows(speeds, g):
    return {v: (v // gcd(v, g), g // gcd(v, g)) for v in speeds if v % g}


def hits(data, n, t):
    result = set()
    for v in data:
        k = floor(v * t + F(1, 2))
        if abs(v * t - k) <= F(1, n):
            result.add((v, k))
    return result


def projected(data, n, x, g, u):
    total = F(0)
    for a, d in data.values():
        lo = a * (x + g * u) - F(d, n)
        hi = a * x + F(d, n)
        mid = a * (x + g * u / 2)
        radius = F(d, n) - a * g * u / 2
        assert (lo, hi) == (mid - radius, mid + radius)
        total += max(0, floor(hi) + floor(-lo) + 1) * F(1, d)
    return total


def test_projection():
    n = 16
    speeds = [1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 24, 25, 30]
    comparisons = lifts = collisions = 0
    for g in (6, 12, 18, 25, 36, 44):
        data = rows(speeds, g)
        for x in (F(k, 13) for k in range(13)):
            start = [hits(data, n, (x + y) / g) for y in range(g)]
            for u in (F(0), F(1, n * 21), F(1, n * 7), F(1, n), F(3, n)):
                common = 0
                for y, first in enumerate(start):
                    last = hits(data, n, (x + y) / g + u)
                    common += len(first & last)
                    departed = {F(k, v) % 1 for v, k in first - last}
                    arrived = {F(k, v) % 1 for v, k in last - first}
                    assert not departed & arrived
                    collisions += len({F(k, v) for v, k in first}) < len(first)
                    lifts += 1
                assert F(common, g) == projected(data, n, x, g, u)
                comparisons += 1
    assert collisions
    print(f"projection comparisons {comparisons}, lifts {lifts}")
    print(f"lifts with coincident centers {collisions}")


if __name__ == "__main__":
    test_numbers()
    test_projection()
