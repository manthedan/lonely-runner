"""Finite checks for the several-scale and residue arguments."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import factorial, gcd, lcm
from random import Random


def exponent_checks(c):
    def exp_series(x, k):
        return sum((-x) ** j / factorial(j) for j in range(k + 1))

    low, high = Fraction(2, 3), Fraction(7681, 10000)
    assert 2 * (1 - low) > exp_series(low, 16)
    assert 2 * (1 - high) < exp_series(high, 15)
    assert high * high / 2 < Fraction(295, 1000)
    assert exp_series(Fraction(1842, 1000), 15) > Fraction(158, 1000)
    c["Taylor and rational comparisons"] += 4
    for x in range(1, 401):
        for y in range(1, x + 1):
            # One of the possible extremal sequences has many equal entries
            # and a final remainder.
            k, r = divmod(x, y)
            bound = y * x if 2 * y <= x else y * y + (x - y) ** 2
            assert k * y * y + r * r <= bound
            c["part square bounds"] += 1


def levels(c):
    for m in (1, 2, 3, 4, 6, 12):
        for v in range(1, 49):
            for n in range(m * v):
                g = gcd(v, n)
                a = v // g
                b = (n // g) % m
                assert (n + m * v) // g % m == b
                for w in range(a, 49, a):
                    assert n * w % v == 0
                    assert gcd(n * w // v, w) == w // a
                    assert (n * w // v) % m == (w // a) * b % m
                    c["transferred residues"] += 1
                for p in (2, 3, 5, 7):
                    q = p
                    while v % q == 0:
                        r = 1
                        while (v // q) % (r * p) == 0:
                            r *= p
                        other = n + m * v // q
                        if n % (r * p) and other % (r * p):
                            assert gcd(v, other) == g and other // g % m == b
                            c["stable reduced marks"] += 1
                        else:
                            c["exposed reduced marks"] += 1
                        q *= p


def subgroup_checks(c):
    rng = Random(1297)
    for orders in ((2, 3), (2, 4), (4, 6), (2, 3, 4), (3, 5, 6), (2, 2, 2, 3)):
        size = lcm(*orders)
        hsets = [list(range(0, size, size // q)) for q in orders]
        shifts = list(product(*hsets))
        for dif in product((-1, 0, 1), repeat=len(orders)):
            d = lcm(*(q for q, e in zip(orders, dif, strict=True) if e))
            hist = Counter(
                sum(a * b for a, b in zip(h, dif, strict=True)) % size for h in shifts
            )
            assert set(hist) == set(range(0, size, size // d))
            assert set(hist.values()) == {len(shifts) // d}
            c["lcm distributions"] += 1
        for _ in range(12):
            f = [rng.randint(-3, 3) for _ in range(size)]
            b = [[rng.choice((-1, 1)) for _ in range(size // q)] for q in orders]
            lhs = 0
            for x, fx in enumerate(f):
                for test in b:
                    fx *= test[x % len(test)]
                lhs += fx
            rhs = 0
            for shift in shifts:
                cube = [0]
                for h in shift:
                    cube += [y + h for y in cube]
                for x in range(size):
                    y = 1
                    for a in cube:
                        y *= f[(x + a) % size]
                    rhs += y
            assert Fraction(lhs, size) ** (2 ** len(orders)) <= Fraction(
                rhs, size * len(shifts)
            )
            c["subgroup inequalities"] += 1


def main():
    counts = Counter()
    exponent_checks(counts)
    levels(counts)
    subgroup_checks(counts)
    for label, num in sorted(counts.items()):
        assert num
        print(label, num)


if __name__ == "__main__":
    main()
