"""Rational polygon clipping for the area identity in pressure.md."""

from fractions import Fraction as Q
from itertools import pairwise


def cut(poly, a, b, t):
    # Retain points with a*x + b*y <= t.
    if not poly:
        return []
    out = []
    for (x, y), (u, v) in pairwise([*poly, poly[0]]):
        f = a * x + b * y - t
        g = a * u + b * v - t
        if f <= 0:
            out.append((x, y))
        if f * g < 0:
            c = f / (f - g)
            out.append((x + c * (u - x), y + c * (v - y)))
    return out


def area(poly):
    if not poly:
        return Q(0)
    return abs(sum(x * v - y * u for (x, y), (u, v) in pairwise([*poly, poly[0]]))) / 2


def check(n, v, w, s, threshold):
    a, b = Q(2, n * v), Q(2, n * w)
    c, d = min(a, threshold), min(b, threshold)
    bound = 4 * max(v, w)
    # Start with e_1 >= 0, e_2 <= 0, then clip by (30) and (31).
    poly = [(0, 0), (0, -bound), (bound, -bound), (bound, 0)]
    poly = cut(poly, a, -b, s * (a + b))
    poly = cut(poly, -a, b, -s * abs(a - b))
    poly = cut(poly, -a, 0, -s * (a - c))
    poly = cut(poly, 0, b, -s * (b - d))
    assert area(poly) == n**2 * v * w * s**2 * c * d / 2


def main():
    tests = 0
    n = 113
    for v in range(1, 15):
        for w in range(1, 15):
            for s in [Q(1), Q(6, 5), Q(7, 4), Q(2)]:
                for threshold in [
                    Q(0),
                    Q(1, n),
                    Q(2, n),
                    Q(3, n * (v + w)),
                    Q(2, n * v),
                ]:
                    check(n, v, w, s, threshold)
                    tests += 1
    print("clipped polygons", tests)


if __name__ == "__main__":
    main()
