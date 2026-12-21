"""Finite checks of the costs, the test family and the collapsed boundaries."""

from fractions import Fraction
from itertools import product
from math import gcd


def hits(v, l, j, n):
    return n * min(v * l % j, -v * l % j) < j


def doubled_cost(n):
    old = range(2, 2 * n, 2)
    # Include every boundary and a sample in every complementary interval.
    boundaries = sorted(
        {
            Fraction(n * a + sign, n * v) % 1
            for v in old
            for a in range(v)
            for sign in (-1, 1)
        }
    )
    probes = set(boundaries)
    probes.update(
        (a + b) / 2 % 1
        for a, b in zip(boundaries, boundaries[1:] + [1 + boundaries[0]])
    )
    missed = {
        t
        for t in probes
        if not any(hits(v, t.numerator, t.denominator, n) for v in old)
    }
    assert missed == {Fraction(l, 2 * n) for l in range(2 * n) if gcd(l, n) == 1}
    family = {
        frozenset(w for w in range(1, 2 * n) if hits(w, t.numerator, t.denominator, n))
        for t in missed
    }
    assert all(family)
    assert sum(map(len, family)) == len(set().union(*family))
    phi = sum(gcd(l, 2 * n) == 1 for l in range(2 * n))
    assert len(family) == phi // 2 + n % 2
    return len(probes)


def endpoints(n, cap):
    k = -(-cap // n)
    tests = 0
    for j in range(cap + 1, k * n + 1):
        for l in range(1, j):
            if gcd(l, j) != 1:
                continue
            a = {w for w in range(1, cap + 1) if hits(w, l, j, n)}
            inv = pow(l, -1, j)
            b = {h * inv % j for h in range(1 - k, k) if h}
            assert a == {w for w in b if w <= cap}
            assert 1 <= len(a) <= 2 * (k - 1)
            tests += 1
    return tests


def collapse():
    tests = 0
    for u, v, a, b in product(range(7), repeat=4):
        det = u * b - v * a
        if det <= 1:
            continue
        d = gcd(u + a, v + b)
        i, j = (u + a) // d, (v + b) // d
        assert det == d * (u * j - v * i)
        k = det // d
        if k < 2:
            continue
        # On the contact line, select X with Y in (0,1), X+Y>1.
        for num in range(1, 12):
            x = Fraction(num, 12)
            y = (k - i * x) / j
            if not (1 - x < y < 1):
                continue
            h = u * x + v * y
            g = a * x + b * y
            s = (v * y + x * y) / h
            assert s == (b * y - x * y) / g
            assert 0 < s < 1
            assert i * s / y - j * (1 - s) / x == 0
            tests += 1
    return tests


if __name__ == "__main__":
    print("Doubled-list probes", sum(doubled_cost(n) for n in range(3, 36)))
    print(
        "Rational tests",
        sum(endpoints(n, b) for n in range(3, 21) for b in range(n, 5 * n + 1)),
    )
    print("Collapsed contacts", collapse())
