"""Finite checks for the near-linear pair argument."""

from itertools import product
from math import gcd


def height(a, b):
    return max(a, b) // gcd(a, b)


def prime_bits():
    """Average independent complementary tests at the six gcd restrictions."""
    sums = {}
    count = 0
    for bits in product((0, 1), repeat=6):
        for quotient in product((0, 1), repeat=12):
            test = 1
            for k, s in enumerate(bits):
                if quotient[2 * k]:
                    test *= 2 * s
                if quotient[2 * k + 1]:
                    test *= 2 * (1 - s)

            if bits == (0,) * 6:
                sums[quotient] = test
            else:
                sums[quotient] += test
            count += 1
    for q, total in sums.items():
        allowed = all(q[2 * k] + q[2 * k + 1] <= 1 for k in range(6))
        assert total == 64 * allowed
    return count


def denominator_change():
    count = 0
    for a, z, g, d in product(range(1, 51), range(1, 9), range(1, 51), range(1, 16)):
        if g % d:
            continue
        step = a // gcd(a, z * d)
        assert height(d * step, a) <= z * (g // gcd(g, a))
        for n in range(1, 17):
            v = a * n
            if v % (z * d):
                continue
            w = v // (z * d)
            assert w % step == 0 and w // step <= n
            count += 1
    return count


def endpoints():
    count = 0
    coefficients = [-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]
    for y, z in product(range(1, 51), repeat=2):
        common = gcd(y, z)
        for a, b, c in product(coefficients, repeat=3):
            d = -(y * b + z * c)
            if d % a or d * a <= 0:
                continue
            x = d // a
            if gcd(x, common) == 1:
                assert a % common == 0
                count += 1
    return count


def translate_meetings():
    count = 0
    for r in range(1, 6):
        for a, b, x, y in product(range(1, 16), repeat=4):
            p = {x + a * i for i in range(-r, r + 1)}
            q = {y + b * i for i in range(-r, r + 1)}
            assert len(p & q) <= 1 + 2 * r // height(a, b)
            if p & q and a == b:
                assert q <= {x + a * i for i in range(-3 * r, 3 * r + 1)}
            count += 1
    return count


def corrections():
    count = 0
    n = 25

    def correction(m, r):
        return (m + r) ** 3 - m**3 - 6 * n * max(m - n, 0) * r

    for m, r in product(range(2 * n + 1), repeat=2):
        for a, b in product(range(m + 1), range(r + 1)):
            assert correction(a, b) <= correction(m, r)
            count += 1
    return count


if __name__ == "__main__":
    print("Pair bit products", prime_bits())
    print("Grid divisions", denominator_change())
    print("Path equations", endpoints())
    print("Translate intersections", translate_meetings())
    print("Cubic corrections", corrections())
