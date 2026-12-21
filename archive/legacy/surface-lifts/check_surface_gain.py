"""Exact intersection tables and the two hierarchy margins."""

from fractions import Fraction as Q
from itertools import product
from math import comb


def integral(first, last, coeff):
    return sum(
        Q(c, k + 1) * (last ** (k + 1) - first ** (k + 1)) for k, c in enumerate(coeff)
    )


def cost(d):
    quarter = Q(1, 4 * d * d)
    # Expand the lower bound for the rank fraction on the two half-intervals.
    left = [1, Q(1, d) - 2, 1 - Q(1, d) - quarter]
    right = [1 + Q(1, d) - quarter]
    right += [-2 * right[0], right[0]]
    area = integral(0, Q(1, 2), left) + integral(Q(1, 2), 1, right)
    assert area == Q(1, 3) + Q(1, 8 * d) - Q(1, 48 * d * d)
    return 2 - area / 3


def curve_gain(d, tau):
    # Put m=1 after scaling all indices. Compute the square integral of
    # the increments given by the two residual-rank functions.
    mass = 2 * d
    first = 32 * tau
    if 4 * tau == d:
        second = 0
    else:
        a = 2 * (d - 2 * tau)
        slope = Q(2, d - 4 * tau)
        second = slope**2 * integral(2 * tau, Q(a, 2), [a * a, -4 * a, 4])
    gain = Q(first + second, 2 * mass)
    assert gain == Q(4, 3) + Q(8, 3 * d) * tau
    return gain


def verify_margins():
    for d in range(8, 301):
        price = cost(d)
        assert price < 2 and 9 * price**2 < 4 * d
        assert curve_gain(d, Q(d, 4)) == 2
        # The weaker elementary line cutoff 1/2 suffices.
        rational = Q(1, 2) * (Q(d, 4) + curve_gain(d, Q(3, 2)))
        assert rational > price
        if d >= 9:
            assert rational > 2
    print("D=8 average cost", cost(8))
    print("D=8 squared margin", Q(32, 9) - cost(8) ** 2)
    print("D=8 rational gain at half", Q(1, 2) * (2 + curve_gain(8, Q(3, 2))))


def table():
    both = []
    ruling = []
    for x, y, z in product(range(8), range(1, 8), range(1, 8)):
        if x > y or x * y > z * z or x + y + 2 * z > 7:
            continue
        if x:
            both.append((x, y, z))
            assert x == 1 and (y == 1 or (y, z) == (2, 2))
        else:
            for a in range(1, z + 1):
                if z % a:
                    continue
                q = z // a
                ruling.append((a, y, q))
                if q == 1:
                    assert y + 2 * a >= 4 or a == y == 1
                else:
                    assert a == 1 and (q == 2 or q == 3 and y == 1)
                    if q == 2:
                        assert 3 * y // 4 <= 2
    print("positive squares (x,y,z)", both)
    print("ruling (a,y,q)", ruling)


def exponents():
    # Number of monomials at a fixed total degree m in two variables.
    square_count = 0
    for d in range(8, 31):
        for m in range(1, 13):
            h = 2 * d * m * m
            sizes = []
            r = 0
            while len(sizes) < h:
                sizes += [r] * (r + 1)
                r += 1
            assert sum(sizes[:h]) == sum(max(h - comb(a + 2, 2), 0) for a in range(r))
            for fibre in [1, 2]:
                limit = 2 * m * fibre + 1
                assert sum(i // limit for i in range(h)) == sum(
                    h - a * limit for a in range(1, 1 + h // limit)
                )
                square_count += 1
    print("local-order comparisons", square_count)


if __name__ == "__main__":
    table()
    verify_margins()
    exponents()
