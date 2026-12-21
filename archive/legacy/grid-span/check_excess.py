"""Check the clipping kernel and the residual counts in adjacent cells."""

from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def cells():
    cases = 0
    for length in range(2, 7):
        for x in product(range(4), repeat=length):
            y = tuple(int(a > 0) for a in x)
            r = tuple(a - b for a, b in zip(x, y, strict=True))
            assert sum(r) == sum(x) - sum(y)
            assert sum(a**2 for a in r) == sum(a**2 for a in x) - 2 * sum(x) + sum(y)
            for k in range(1, length):

                def cross(u, v, k=k, length=length):
                    return sum(a * v[(i + k) % length] for i, a in enumerate(u))

                assert cross(x, x) == cross(r, r) + cross(y, y) + cross(r, y) + cross(
                    y, r
                )
                assert 0 <= cross(r, y) <= sum(r)
                assert 0 <= cross(y, r) <= sum(r)
                delta = sum((a - r[(i + k) % length]) ** 2 for i, a in enumerate(r))
                one = sum((a - r[(i + 1) % length]) ** 2 for i, a in enumerate(r))
                assert delta == 2 * (sum(a * a for a in r) - cross(r, r))
                assert delta <= k * k * one
                if k == 1:
                    union_loss = sum(
                        max(0, a + x[(i + k) % length] - 1) for i, a in enumerate(x)
                    )
                    assert union_loss == 2 * sum(r) + cross(y, y)
                cases += 1
    print("Cell pairs", cases)


def clips():
    cases = 0
    for l, r, cap in product(range(1, 13), range(1, 13), range(14)):
        a, b = min(l, cap), min(r, cap)
        d, f, z = Q(abs(l - r), 2), Q(l + r, 2), Q(l + r - a - b, 2)
        for s in [Q(1), Q(10, 9), Q(5, 3), Q(2)]:
            lo, hi = max(s * d, s * z), s * f
            # Integrate by trapezoids, splitting at the positive-part corner.
            area = (hi - lo) * (lo + hi - 2 * s * z) / 2
            assert lo - s * z == s * abs(a - b) / 2
            assert area == s**2 * a * b / 2
            cases += 1
    print("Clipping integrals", cases)


def masses():
    cases = 0
    for i in range(1, 65):
        p = Q(i, 64)
        q = 1 - p
        a = 1 + p**2 / 2
        assert a + q == Q(3, 2) + q**2 / 2
        for j in range(129):
            b = Q(j, 64)
            assert a - (1 + b * p - b**2 / 2) == (b - p) ** 2 / 2
            cases += 1
        if p >= Q(1, 2):
            b = 2 * p - 1
            lower = q + 1 + (b * (p - q) - b * b / 2) / p
            assert lower == p + 1 / (2 * p) and lower**2 >= 2
    print("Mass comparisons", cases)


if __name__ == "__main__":
    cells()
    clips()
    masses()
