"""Finite arithmetic diagnostics for prime-lattices. Run with assertions."""

from fractions import Fraction as F
from itertools import product
from math import gcd, lcm


def check_powers():
    """Autocorrelation powers on a periodic mask and congruence restrictions."""
    tests = 0
    for size in range(2, 12):
        for bits in product((0, 1), repeat=size):
            pair = [
                sum(bits[i] * bits[(i + h) % size] for i in range(size))
                for h in range(size)
            ]
            for d in range(1, size + 1):
                if size % d:
                    continue
                for exponent in range(1, 6):
                    row = [x**exponent for x in pair]
                    assert d * sum(row[::d]) >= sum(row)
                    tests += 1
    print(f"Powers: {tests:,} inequalities")


def check_indices():
    """Index on a rational plane, including finite-image exceptions."""
    tests = 0
    for d in range(2, 11):
        rows = list(product(range(d), repeat=2))
        for a, b in rows:
            index = gcd(a, b, d)
            kernel = [(x, y) for x, y in rows if (a * x + b * y) % d == 0]
            assert len(kernel) == d * index
            # The image i Z intersects d Z in lcm(i,d) Z.
            # After dividing by d this gives (i/gcd(i,d)) Z.
            for c in range(d):
                if gcd(index, c) != 1:
                    continue
                all_kernel = sum(1 for z in range(d) if c * z % index == 0) * len(
                    kernel
                )
                assert all_kernel == d * d
                tests += 1
    print(f"Indices: {tests:,} plane restrictions")


def det(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def mul(a, b):
    return tuple(
        tuple(sum(a[i][j] * b[j][k] for j in range(2)) for k in range(2))
        for i in range(2)
    )


def inverse(a):
    scale = F(1, det(a))
    return ((a[1][1] * scale, -a[0][1] * scale), (-a[1][0] * scale, a[0][0] * scale))


def diagonal(a, b):
    return ((a, 0), (0, b))


def simple_matrices():
    for a, b in product(range(-3, 4), repeat=2):
        yield ((1 + a * b, a), (b, 1))


def check_modules():
    """Compatible p-adic lifts in successive finite quotients."""
    counts = lifts = 0
    for p in (2, 3, 5):
        for g in simple_matrices():
            u, w = zip(*inverse(g))
            assert all(t.denominator == 1 for t in (*u, *w))
            for n in range(1, 5):
                mod = p**n
                for j in range(-2, 3):
                    lift = [v / mod + j * z for v, z in zip(u, w)]
                    previous = [v * p / mod + (j + 2) * z for v, z in zip(u, w)]
                    assert sum(x * y for x, y in zip(g[0], lift)) == F(1, mod)
                    assert all(
                        (p * x - y).denominator == 1 for x, y in zip(lift, previous)
                    )
                    assert all((mod * x - v) % mod == 0 for x, v in zip(lift, u))
                    lifts += 1
                for sign in (-1, 1):
                    q = F(p) ** (2 * n * sign)
                    basis = mul(inverse(g), diagonal(1 / q, 1))
                    new = mul(mul(diagonal(q, 1), g), basis)
                    assert new == diagonal(1, 1)
                    t = F(p) ** (n * sign)
                    normal = mul(diagonal(t, t), basis)
                    assert det(normal) == 1
                    assert new == mul(mul(diagonal(t, 1 / t), g), normal)
                    counts += 1
    print(f"Modules: {lifts:,} lifts, {counts:,} changes of basis")


def rowtimes(row, a):
    return tuple(sum(x * y for x, y in zip(row, col)) for col in zip(*a))


def check_blocks():
    """Contractions after rational conjugation and arbitrary finite changes."""
    trials = 0
    for k in range(1, 6):
        matrices = list(simple_matrices())[::3]
        for a, b in zip(matrices, reversed(matrices)):
            c = mul(diagonal(F(1, k), k), a)
            z = mul(mul(inverse(c), diagonal(-1, 1)), c)
            left = rowtimes((1, 0), c)
            assert rowtimes(left, z) == tuple(-x for x in left)
            finite = mul(diagonal(F(1, 6), 6), b)
            clear = lcm(*(x.denominator for x in (*left, *rowtimes(left, finite))))
            v = tuple(clear * x for x in left)
            assert all(x.denominator == 1 for x in (*v, *rowtimes(v, finite)))
            for m in range(1, 9):
                real = mul(mul(inverse(c), diagonal(F(1, m), m)), c)
                assert rowtimes(v, mul(real, b)) == tuple(x / m for x in rowtimes(v, b))
                trials += 1
    print(f"Contractions: {trials:,} block tests")


def check_tubes():
    """Separated translates and cell-count bounds in small rational tubes."""
    tests = shifts = 0
    for n, q, spacing in product((2, 3, 4), (5, 7, 9), (2, 3)):
        # L(v)=v_0, P(v)_j=v_j-j v_0/q, B=[−1,1]^(n−1).
        length = q * spacing * 4
        points = []
        for t in range(0, length + 1, spacing):
            for offset in product((-1, 0, 1), repeat=n - 1):
                v = (t, *(j * t // q + x for j, x in enumerate(offset, 1)))
                if all(abs(q * x - j * t) <= q for j, x in enumerate(v[1:], 1)):
                    points.append(v)
        assert points
        # Count by cosets of (q,1,...,n-1) and hidden units.
        for r in range(q):
            count = sum(v[0] % q == r for v in points)
            volume = (length + q) * (2 * (n + 2)) ** (n - 1)
            assert q * count <= volume
            tests += 1
        # Separate at 2q, translate by q.
        step = (q, *range(1, n))
        representatives = {v[0]: v for v in points if v[0] % (2 * q) == 0}
        seen = set()
        for v in representatives.values():
            for j in (0, 1):
                u = tuple(x + j * y for x, y in zip(v, step))
                assert u not in seen
                assert all(abs(q * x - i * u[0]) <= q for i, x in enumerate(u[1:], 1))
                seen.add(u)
                shifts += 1
    print(f"Tubes: {tests:,} cosets, {shifts:,} translated vectors")


if __name__ == "__main__":
    check_powers()
    check_indices()
    check_modules()
    check_blocks()
    check_tubes()
