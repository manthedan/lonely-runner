"""Exact center displacement meshes and rational rows in support.md §§3–4."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm


def displacement_mesh():
    pairs = locations = 0
    for w, v in product(range(1, 41), repeat=2):
        h, m = gcd(w, v), lcm(w, v)
        counts = Counter(
            (i * (m // w) - j * (m // v)) % m for i in range(w) for j in range(v)
        )
        assert len(counts) == m
        assert min(counts.values()) == max(counts.values()) == h
        for step in [F(1, 300), F(1, 81), F(2, 25), F(7, 31)]:
            cutoff = (m * step.numerator) // step.denominator
            number = sum(c for r, c in counts.items() if 0 < min(r, m - r) <= cutoff)
            assert number == 2 * h * cutoff
            assert number <= 2 * step * w * v
            assert counts[0] == h
            pairs += 1
        locations += sum(counts.values())
    print(f"{pairs} displacement bounds on {locations} pairs of centers")


def rational_columns():
    # Horizontal basis diag(1/2,1/3), extended covolume 1,
    # integral row (5,-7), one offset 11, and a triangular
    # integral basis change. A rational column in the new frame
    # is cleared by D in the original speed and vertical coordinates.
    N, B = 6, F(19, 3)
    checked = 0
    for D in (1, 2, 3, 5):
        for a, b, c, h in product(range(-3, 4), repeat=4):
            # gamma acts on a rational column, retaining its layer h.
            j_1, j_2, n, k = (
                F(m, D) for m in (a - 2 * b + 3 * c + h, b + c + 2 * h, c - 3 * h, h)
            )
            y = (j_1 / 2, j_2 / 3)
            x = (10 * y[0] - 21 * y[1] + 11 * k) / B
            w = D * (5 * j_1 - 7 * j_2 + 11 * k)
            assert w.denominator == (D * n).denominator == 1
            assert x == w / (D * B)
            if x <= 0:
                continue
            u = -D * n / w
            assert (w * u).denominator == 1
            for T in (F(1, 17), F(-7, 5), F(113, 11)):
                z = N * ((5 * j_1 - 7 * j_2 + 11 * k) * T + n)
                assert z / x == N * B * (T - u)
                checked += 1
    print(f"{checked} positive rational lattice rows at sample times")


if __name__ == "__main__":
    displacement_mesh()
    rational_columns()
