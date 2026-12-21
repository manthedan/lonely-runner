"""Check the real translation average using two exact overlap calculations."""

from fractions import Fraction as F
from itertools import pairwise, product
from math import lcm

if not __debug__:
    raise SystemExit("Run with Python assertions enabled.")


def overlap(x, a, b):
    """Length of [0,a] intersected with x+[0,b]."""
    return max(F(0), min(a, x + b) - max(F(0), x))


def integrate(x, a, b, delta):
    """Integrate the linear overlap against the triangular shift density."""
    points = {-delta, F(0), delta}
    points.update(h - x for h in (-b, 0, a - b, a) if -delta < h - x < delta)
    endpoints = sorted(points)
    total = F(0)
    for u, v in pairwise(endpoints):
        left = overlap(x + u, a, b)
        right = overlap(x + v, a, b)
        g0, g1 = delta - abs(u), delta - abs(v)
        total += (v - u) * ((2 * left + right) * g0 + (2 * right + left) * g1) / 6
    return total / delta**2


def convolution(x, a, b, delta):
    """Density of a sum of four intervals, with its origin recentered."""
    arity = (a, b, delta, delta)
    result = F(0)
    for mask in product((0, 1), repeat=4):
        h = x + b + delta - sum(bit * w for bit, w in zip(mask, arity))
        if h > 0:
            result += (-1) ** sum(mask) * h**3
    return result / (6 * delta**2)


def main():
    grids = entries = 0
    for v, w in product(range(1, 10), repeat=2):
        a, b = F(1, 16 * v), F(1, 16 * w)
        size = lcm(v, w)
        for delta in (F(1, 4), F(1, 23), F(1, 137), F(1, 451)):
            levels = []
            cap = min(a, b, a * b / delta)
            for j in range(size):
                x = F(j, size)
                if x > F(1, 2):
                    x -= 1
                value = integrate(x, a, b, delta)
                assert value == convolution(x, a, b, delta)
                assert F(0) <= value <= cap
                if abs(x) >= delta + max(a, b):
                    assert not value
                levels.append(value)
                entries += 1

            # The mean overlap over one period is a*b. On a circular grid
            # the variation bounds both this quadrature and the diagonal.
            variation = sum(
                abs(u - v0) for u, v0 in zip(levels, levels[1:] + levels[:1])
            )
            assert variation <= 2 * min(a, b)
            assert abs(sum(levels) - size * a * b) <= 2 * min(a, b)
            assert sum(levels[1:]) <= 4 * size * a * b
            grids += 1

    print(f"Checked {entries} averaged overlaps and {grids} periodic grid bounds.")


if __name__ == "__main__":
    main()
