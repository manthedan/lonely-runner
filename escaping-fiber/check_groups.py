"""Exact local checks for growing interval groups."""

from collections import Counter
from fractions import Fraction as F
from math import gcd


def interval(a, rank):
    offset = F((3 * a + rank) % 7 - 3, 4)
    return offset, offset + F(a % 5 + 2, 3)


def overlap(a, b):
    return max(F(0), min(a[1], b[1]) - max(a[0], b[0]))


def direct(j, length, base, rank):
    centers = {}
    for a in range(1, length + 1):
        speed = j * base * a
        window = tuple(x / speed for x in interval(a, rank))
        for r in range(speed):
            centers.setdefault(F(r, speed), (a, window))
    return centers


def check_groups():
    comparisons = 0
    matched = 0
    for length in range(1, 18):
        for base in (1, 2, 6):
            tab = {
                (j, rank): direct(j, length, base, rank)
                for j in range(1, 9)
                for rank in (1, 2)
            }
            for j in range(1, 9):
                first = tab[j, 1]
                for k in range(1, 9):
                    second = tab[k, 2]
                    direct_sum = F(0)
                    seen = Counter()
                    for r in first.keys() & second.keys():
                        a, left = first[r]
                        b, right = second[r]
                        d = (r * base).denominator
                        assert a == d // gcd(j, d)
                        assert b == d // gcd(k, d)
                        seen[d] += 1
                        matched += 1
                        direct_sum += overlap(left, right)
                    formula = F(0)
                    for d in range(1, length * min(j, k) + 1):
                        a, b = d // gcd(d, j), d // gcd(d, k)
                        if max(a, b) > length:
                            continue
                        phi = sum(gcd(x, d) == 1 for x in range(d))
                        assert seen.pop(d) == base * phi
                        left = tuple(x * F(gcd(j, d), j) for x in interval(a, 1))
                        right = tuple(x * F(gcd(k, d), k) for x in interval(b, 2))
                        formula += F(phi, d) * overlap(left, right)
                    assert not seen
                    assert direct_sum == formula
                    comparisons += 1
    print(f"{comparisons} overlap identities and {matched} matched pulled centers")


def check_prime():
    directions = 0
    shifts = 0
    for p in range(2, 301):
        if any(p % d == 0 for d in range(2, p)):
            continue
        weight = F(p - 1, p + 1)

        def prob(e, weight=weight, p=p):
            return weight / p ** abs(e)

        assert weight * (1 + F(2, p - 1)) == 1
        for e in range(-30, 31):
            nonnegative = max(e, 0)
            negative = max(-e, 0)
            for step in (-1, 1):
                x = max(e + step, 0) - nonnegative
                y = max(-e - step, 0) - negative
                assert x - y == step
                assert prob(e + step) * F(p) ** (x + y) == prob(e)
                directions += 1
        for n in range(1, 41):
            # Exact overlap multiplied by p^(n/2), including both tails.
            cross = F(0)
            for e in range(-n, 1):
                value_squared = prob(e) * prob(e + n) * p**n
                assert value_squared == weight**2
                cross += weight
            for e in (-n - 1, 1):
                value_squared = prob(e) * prob(e + n) * p**n
                assert value_squared == (weight / p) ** 2
                cross += weight / (p - 1)
            assert cross <= n + 1
            if n == 1:
                assert cross == F(2 * p, p + 1)
            shifts += 1
    print(f"{directions} valuation shifts and {shifts} geometric overlap identities")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    check_groups()
    check_prime()
