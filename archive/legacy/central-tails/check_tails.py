"""Exact finite tests for random spacing, slabs and phase separation."""

from fractions import Fraction as F
from itertools import product
from math import ceil

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def harmonic():
    total = 0
    for a in range(1, 161):
        s = F()
        for b in range(a, 2 * a + 1):
            s += F(1, b)
            assert s <= 2
            total += 1
    print("Harmonic intervals", total)


def spacing(T, H, c):
    # Integrate h c over each subinterval satisfying |T+h c b|<=1.
    val = F()
    length = ceil((abs(T) + 1) / (H * c))
    for j in range(1, length + 1):
        for sign in (-1, 1):
            lo = max(H, (-sign * T - 1) / (j * c))
            hi = min(2 * H, (-sign * T + 1) / (j * c))
            if lo < hi:
                val += c * (hi**2 - lo**2) / (2 * H)
    return val


def spacing_checks():
    total = 0
    best = F()
    for a, H, c in product(
        range(-100, 101), (1, 3, 11, 50), (F(1, 24), F(2, 11), F(1), F(3, 2), F(9))
    ):
        score = spacing(F(a, 4), H, c)
        assert 0 <= score <= 8
        best = max(best, score)
        total += 1
    print("Spacing tests", total, "largest value", best)


def phase_checks():
    total = 0
    for K, R, A in product(range(1, 16), repeat=3):
        if A < R:
            continue
        H = 8 * K * A
        width = (A + 1) * K + R * K
        assert width <= 3 * A * K
        assert H - width > 1 and 2 * (width + 1) <= 8 * A * K
        total += 1
    print("Phase windows", total)


def slab_checks():
    total = 0
    for R, i, j in product((1, 2, 5, 10), range(61), range(-120, 121)):
        u, T = F(i, 6), F(j, 6)
        length = (
            max(0, min(R, (1 - T) / u) - max(-R, (-1 - T) / u))
            if u
            else 2 * R * int(abs(T) <= 1)
        )
        assert length * (1 + u) <= 4 * R
        assert length == 0 or abs(T) <= R * (1 + u)
        total += 1
    print("Slab averages", total)


if __name__ == "__main__":
    harmonic()
    spacing_checks()
    phase_checks()
    slab_checks()
