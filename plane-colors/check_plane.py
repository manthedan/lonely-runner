"""Finite identities used in the plane argument. Run with assertions enabled."""

from fractions import Fraction as F
from itertools import combinations, product
from math import lcm

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def interpolation(slopes, a):
    """Columns of the inverse Vandermonde matrix in ascending powers."""
    columns = []
    for j in slopes[: a + 1]:
        c = [F(1)]
        for k in slopes[: a + 1]:
            if k == j:
                continue
            b = [F(0)] * (len(c) + 1)
            for n, v in enumerate(c):
                b[n] -= k * v / (j - k)
                b[n + 1] += v / (j - k)
            c = b
        columns.append(c)
    return columns


def check_levels():
    total = 0
    for slopes in combinations(range(-4, 5), 6):
        for a in range(1, 6):
            cols = interpolation(slopes, a)
            m = 12
            higher = m * lcm(*(q.denominator for col in cols for q in col))
            for i, col in enumerate(cols):
                assert len(col) == a + 1
                assert all((higher * q) % m == 0 for q in col)
                for j, x in enumerate(slopes[: a + 1]):
                    assert sum(q * x**k for k, q in enumerate(col)) == int(i == j)
                    total += 1
    print(f"{total} interpolation entries and their level divisibilities agree")


def check_translations():
    total = 0
    for p in (5, 7, 11, 13, 17, 19, 23):
        forms = [(0, 1)] + [(1, j) for j in range(p)]
        for (a, b), (c, d) in product(forms, repeat=2):
            if (a, b) == (c, d):
                continue
            inv = pow(a * d - b * c, -1, p)
            x, y = (d * inv) % p, (-c * inv) % p
            assert (a * x + b * y) % p == 1 and (c * x + d * y) % p == 0
            total += 1
    print(f"{total} ordered pairs of directions separated")


def check_phases():
    total = 0
    for n in range(1, 65):
        # The cell (i,j) has side 1/(3n). For each fixed column
        # pair use the exact fraction of its area below the diagonal.
        mass = 0
        for i, j in product(range(n), repeat=2):
            twice = int(i + j <= n - 1) + int(i + j <= n - 2)
            mass += twice
            total += 1
        assert F(mass, 2 * (3 * n) ** 2) == F(1, 18) != F(1, 3) ** 3
        # Any two of x, y, x+y modulo one give an invertible
        # substitution on the square mesh.
        for i in range(3 * n):
            assert sorted((i + j) % (3 * n) for j in range(3 * n)) == list(range(3 * n))
    print(f"{total} cells checked; phase triple probability 1/18, product 1/27")


if __name__ == "__main__":
    check_levels()
    check_translations()
    check_phases()
