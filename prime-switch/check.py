"""Exact finite tests for the joint row estimate. Requires Python 3.10."""

from fractions import Fraction
from itertools import product


def square(z):
    # All real and imaginary parts below are small integers.
    x, y = int(z.real), int(z.imag)
    assert z == complex(x, y) and max(abs(x), abs(y)) < 10000
    return x * x + y * y


def rows():
    # Two contractions represented by Hadamard matrices divided by 2.
    # The two positive weights are a/4 and (4-a)/4.
    h = [[(-1) ** ((i & j).bit_count()) for j in range(4)] for i in range(4)]
    assert all(
        sum(h[i][j] * h[i][k] for i in range(4)) == 4 * int(j == k)
        for j, k in product(range(4), repeat=2)
    )
    count = improved = 0
    for a, b, c in product((1, 2, 3), range(4), range(4)):
        w = [a, 4 - a]
        m = [
            [
                [1 + 1j ** ((i - j) * b % 4), 1 - 1j ** ((i - j) * c % 4)]
                for j in range(4)
            ]
            for i in range(4)
        ]
        # R^2 multiplied by w[0] w[1]/4.
        r = [
            [sum(w[1 - t] * square(z) for t, z in enumerate(cell)) for cell in row]
            for row in m
        ]
        bound = max(map(sum, r))
        loose = sum(map(max, zip(*r)))
        assert bound <= loose
        for f in product((0, 1, -1, 1j), repeat=4):
            total = 0
            for i in range(4):
                g = [[h[(i + t) % 4][j] * f[j] for t in range(2)] for j in range(4)]
                y = sum(m[i][j][t] * g[j][t] for j, t in product(range(4), range(2)))
                point = sum(
                    w[t] * square(g[j][t]) for j, t in product(range(4), range(2))
                )
                assert square(y) * w[0] * w[1] <= sum(r[i]) * point
                total += square(y)
            assert total * w[0] * w[1] <= 16 * bound * sum(map(square, f))
            count += 1
            improved += bound < loose
    return count, improved


def tails():
    # Compare the paired kernel sum with its diagonal bound.
    count = subsets = 0
    for j, k in product(range(1, 81), repeat=2):
        assert 2 * Fraction(1, j * k) <= Fraction(1, j * j) + Fraction(1, k * k)
        count += 1
    for mask in range(1 << 10):
        mass = [Fraction((mask >> i) & 1, i + 1) for i in range(10)]
        s = sum(
            mass[i] * mass[j] / (1 + abs(i - j)) ** 2
            for i, j in product(range(10), repeat=2)
        )
        assert s <= 3 * sum(x * x for x in mass)
        subsets += 1
    return count, subsets


def exponents():
    count = 0
    for a in range(5000, 10001):
        # a/10000 > (2 + sqrt(2))/4 iff (2 - sqrt(2))*a/10000 > 1/2.
        assert (
            ((4 * a - 20000) ** 2 > 2 * 10000**2)
            == ((2 * a - 5000) ** 2 > 2 * a**2)
            == (a >= 8536)
        )
        count += 1
    return count


if __name__ == "__main__":
    print("row estimates, strict improvements", *rows())
    print("kernel inequalities, subsets", *tails())
    print("threshold comparisons", exponents())
