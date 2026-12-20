"""Finite arithmetic for joint removal. Use Python 3.10+ with assertions."""

from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import factorial, prod


def maps():
    divisions = cells = shifts = 0
    primes = [2, 3, 5, 7, 11]
    for n in range(2, 12):
        active = [p for p in primes if p <= n]
        mesh = factorial(n)
        largest = prod(p ** (2 * n) for p in active)
        bound = n * largest
        exps = list(range(n, 2 * n + 1))
        # Check one exponent change, other choices kept unchanged.
        for p in active:
            support = {p**i for i in exps}
            shifted = {p * z for z in support}
            assert len(shifted - support) == len(support - shifted) == 1
            assert len(support) == n + 1
            divisions += 1
        # Use endpoints and a common interior value in every coordinate.
        for powers in product(sorted({n, 2 * n, n + n // 2}), repeat=len(active)):
            divisor = prod(p**i for p, i in zip(active, powers))
            assert divisor <= largest and divisor % mesh == 0
            for denominator in range(1, n + 1):
                for p in active:
                    # Pull back the finite coset numerator/denominator + p K.
                    assert divisor % denominator == 0
                    assert divisor * p % mesh == 0
                    cells += 1
                for numerator in (-2, -1, 0, 1, 2):
                    delta = Fraction(numerator * divisor, denominator)
                    change = int(mesh * delta)
                    assert change == mesh * delta
                    assert abs(change) * n <= 2 * mesh * bound
                    assert divisor * abs(numerator) * n <= 2 * bound
                    shifts += 1
    return divisions, cells, shifts


def clusters():
    # Each mark (a,b) supplies those many hits at two sites.
    marks = list(product(range(3), repeat=2))
    choices = [list(combinations_with_replacement(marks, i)) for i in range(1, 4)]
    labels = [item for row in choices for item in row]
    cases = clipped = zeros = 0
    for first in labels:
        for second in labels:
            value = sum(x[0] * y[1] for x in first for y in second)
            assert value == sum(x[0] for x in first) * sum(y[1] for y in second)
            zeros += value == 0
            for limit in (1, 3, 5, 10):
                for other in (0, 2, 7):
                    assert min(limit, min(limit, value) + min(limit, other)) == min(
                        limit, value + other
                    )
                    clipped += value > limit or other > limit
                    cases += 1
    return cases, clipped, zeros


def residues():
    square = unequal = mixed = 0
    for d in range(2, 7):
        for values in product(range(5), repeat=d):
            # Component rates in the d cells, in units of one common mesh.
            gap = d * sum(a * a for a in values) - sum(values) ** 2
            assert gap == sum(
                (x - y) ** 2 for i, x in enumerate(values) for y in values[:i]
            )
            assert (gap == 0) == (len(set(values)) == 1)
            square += 1
            unequal += gap > 0
        for values in product(range(1 << d), repeat=2):
            total = sum(x.bit_count() for x in values)
            distinct = sum(bool(x) for x in values)
            assert total >= distinct
            assert (total == distinct) == all(x.bit_count() <= 1 for x in values)
            mixed += total > distinct
    return square, unequal, mixed


def bins():
    # Two mark types with rates in units of 1/60. The last test is
    # concentrated on the first type to model an approximation error.
    count = nontrivial = 0
    for n in (2, 3, 5, 7, 11, 13):
        table = {}
        for a, b in product(range(31), repeat=2):
            rate = Fraction(a + b, 60)
            probes = (
                rate,
                rate**2,
                Fraction(a, 60),
                Fraction(a * b, 3600),
                Fraction(7 * a, 60),
            )
            bucket = tuple(int(n * x) for x in probes)
            table.setdefault(bucket, []).append(probes)
        for group in table.values():
            for old, new in product(group, repeat=2):
                assert all(n * (y - x) < 1 for x, y in zip(old, new))
                count += 1
                nontrivial += old != new
    return count, nontrivial


def excess():
    total = tight = both = 0
    for k, common, left, right in product(range(1, 8), range(14), range(13), range(13)):
        a = common + left - k
        b = common + right - k
        if min(a, b) < 0:
            continue
        rhs = left - left * right + min(a, b)
        assert a >= rhs
        assert (a * b > 0) == (min(a, b) > 0)
        tight += a == rhs
        both += min(a, b) > 0
        total += 1
    assert Fraction(4, 1000) + Fraction(3, 100) ** 2 / 2 == Fraction(445, 100000)
    assert Fraction(445, 100000) < Fraction(461, 100000)
    return total, tight, both


if __name__ == "__main__":
    print("Affine averages", *maps())
    print("Member tests", *clusters())
    print("Residues", *residues())
    print("Bins", *bins())
    print("Excess", *excess())
