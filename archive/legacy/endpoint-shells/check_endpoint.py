"""Finite overlap, dilation, and height checks using exact arithmetic."""

from collections import Counter
from fractions import Fraction as F
from itertools import pairwise, product
from math import gcd, lcm, prod


def overlap_checks():
    count = 0
    for k in range(3, 13):
        for entries in product(range(4), repeat=5):
            if not any(entries):
                continue
            norm = sum(v**k for v in entries)
            # Take beta_i proportional to v_i^k and lambda=1/5.
            v = (0, 0, *entries, 0, 0)
            shifted = [v[i - 1] + v[i + 1] for i in range(1, len(v) - 1)]
            overlap = sum(x ** (k - 1) * z for x, z in zip(v[1:-1], shifted))
            term = sum(x ** (k - 2) * y**2 for x, y in pairwise(v))
            assert term <= overlap
            expanded = sum((5 * x + z) ** k for x, z in zip(v[1:-1], shifted))
            assert expanded * norm ** (k - 1) >= (5 * norm + overlap) ** k
            count += 1
    print("Adjacent shell tests", count)


def exponents():
    for k in range(3, 1003):
        delta = F(1, 100 * k**2)
        assert (1 - delta - F(1, 30)) * F(15, 14) > 1
        first = F(9 * k, 20) - 1
        assert first >= F(7, 20)
        assert first - F(20 * k, 30) <= -1
        small = 2 * k * delta * 20 * k - 1
        assert small == F(-3, 5)
        mixed = (first + F(1, 10) - small) / (2 * k) + small
        assert mixed <= F(-3, 8)
    print("Arithmetic exponent checks", 1000)


def dilations():
    # Expand two neighboring-shell translates in each of two primes,
    # with sample coefficients 1/2 and 1/3, and clear a factor six.
    axes = {
        F(2) ** i * F(3) ** j: (2 if i == 0 else 1) * (3 if j == 0 else 1)
        for i, j in product((-1, 0, 1), repeat=2)
    }
    assert len(axes) == 9
    for r, weight in axes.items():
        assert weight * r.numerator * r.denominator == 6

    # Scale these four rational supports together before computing heights.
    sets = [{F(1), F(3, 2)}, {F(1, 6), F(2)}, {F(2, 3), F(5)}, {F(7, 5), F(3)}]
    expanded = []
    for s in sets:
        h = Counter()
        for x, r in product(s, axes):
            h[x / r] += axes[r]
        expanded.append(h)
    scale = lcm(*(x.denominator for h in expanded for x in h))

    tested = 0
    for k in (3, 4):
        mass = Counter()
        for data in product(*(h.items() for h in expanded[:k])):
            values = tuple(int(scale * x) for x, weight in data)
            height = max(values) // gcd(*values)
            mass[height] += prod(weight for x, weight in data)
            tested += 1
        assert sum(mass.values()) == prod(len(s) * sum(axes.values()) for s in sets[:k])

        for cutoff in (1, 2, 5, 12, 21, 54):
            rows = []
            for h in expanded[:k]:
                rs = Counter()
                for x, weight in h.items():
                    for m in range(1, cutoff + 1):
                        rs[x / m] += weight
                rows.append(rs)
            total = sum(prod(row[t] for row in rows) for t in rows[0])
            assert total == sum((cutoff // h) * count for h, count in mass.items())
            assert total >= sum(count for h, count in mass.items() if h <= cutoff)
    print("Rational tuples", tested, "row sum comparisons", 12)


def divergence():
    total = 0
    for m in range(1, 9):
        block = range(m + 1, 2 * m + 1)
        for a, b, c in product(block, repeat=3):
            if gcd(a, b, c) != 1:
                continue
            for sign in (1, -1):
                counts = Counter(
                    (a * x + sign * b * y) % c for x, y in product(range(c), repeat=2)
                )
                assert len(counts) == c and set(counts.values()) == {c}
                total += 1
    print("Vertical residue tests", total)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    overlap_checks()
    exponents()
    dilations()
    divergence()
