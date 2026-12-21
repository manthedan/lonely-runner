"""Integral fibers of an explicit rational quartic, over varying quadratic fields."""

from fractions import Fraction as F
from itertools import combinations_with_replacement, pairwise
from math import isqrt, lcm

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def chow(t):
    # x+1/x=A with conjugate roots x,y (allowing degenerate fibers).
    # Each slot is represented by v_i+w_i x, resp. v_i+w_i y.
    a = 3 + 4 * t
    z = F(a * a - 9, 5)
    slot = [(1, 0), (0, 1), (a, -1), (-1, a), (a * a - 1, -a), (z, 0)]
    entries = []
    for i, j in combinations_with_replacement(range(len(slot)), 2):
        u, v = slot[i]
        r, s = slot[j]
        if i == j:
            entries.append(F(u * r + v * s + a * u * s))
        else:
            entries.append(F(2 * (u * r + v * s) + a * (u * s + v * r)))
    return tuple(entries)


def coefficients(rows):
    # Newton interpolation in the falling factorial basis, converted to powers.
    result = [F(0)] * len(rows)
    basis = [F(1)]
    degree = 0
    while rows:
        for j, b in enumerate(basis):
            result[j] += b * rows[0]
        rows = [b - a for a, b in pairwise(rows)]
        basis = [
            (v - degree * u) / (degree + 1)
            for v, u in zip([F(0)] + basis, basis + [F(0)], strict=True)
        ]
        degree += 1
    return tuple(result)


def run():
    for t in (0, 1):
        disc = (3 + 4 * t) ** 2 - 4
        assert isqrt(disc) ** 2 != disc
        assert all(entry.denominator == 1 for entry in chow(t))
    assert any(entry.denominator > 1 for entry in chow(2))
    polys = [coefficients(list(col)) for col in zip(*(chow(i) for i in range(5)))]
    assert len(polys) == 21
    assert any(poly[4] for poly in polys)
    scale = lcm(*(v.denominator for poly in polys for v in poly[1:]))
    assert scale == 25
    checked = 0
    for t in range(-100, 101):
        for poly, value in zip(polys, chow(t), strict=True):
            assert value == sum(a * t**j for j, a in enumerate(poly))
            checked += 1
        # All coefficients after rescaling are integral.
        assert all(entry.denominator == 1 for entry in chow(scale * t))
    print(f"{checked} coefficient evaluations, scale {scale}, 201 integral fibers")


if __name__ == "__main__":
    run()
