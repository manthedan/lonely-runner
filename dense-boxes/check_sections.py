"""Exact finite checks of hit determinants and real slice normalizations."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, pairwise, product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def cross(x, y):
    a, b, c = x
    d, e, f = y
    return b * f - c * e, c * d - a * f, a * e - b * d


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def density(coeffs, s):
    # Push Lebesgue measure on [-1,1]^3 forward by this integer linear form.
    a = tuple(map(abs, coeffs))
    assert all(a)
    total = sum(
        (-1) ** sum(bits) * max(0, s + sum(a) - 2 * dot(a, bits)) ** 2
        for bits in product((0, 1), repeat=3)
    )
    return F(total, 2 * prod(a))


def intersections(speeds, N, mu):
    # A direct sweep on one time period, including both real lifts of zero.
    events = {F(0), F(1)}
    for v in speeds:
        for i in range(v + 1):
            for sign in (-1, 1):
                t = (i + sign * mu / N) / v
                if 0 < t < 1:
                    events.add(t)
    events = sorted(events)
    for t, u in pairwise(events):
        mid = (u + t) / 2
        nums = tuple(round(mid * v) for v in speeds)
        if all(abs(mid * v - m) <= mu / N for v, m in zip(speeds, nums, strict=True)):
            yield nums, u - t


def check_hits():
    tests = sections = nonzero = central = 0
    for v in combinations(range(1, 14), 3):
        g = gcd(*v)
        n = tuple(w // g for w in v)
        norm = dot(n, n)
        for N, mu in ((3, F(1)), (5, F(1)), (4, F(2, 3))):
            tests += 1
            actual = Counter()
            for m, length in intersections(v, N, mu):
                actual[cross(n, m)] += length
            assert (0, 0, 0) in actual
            for h, length in actual.items():
                # n x h / |n|^2 equals the perpendicular component of vt-m.
                u = tuple(F(x, norm) for x in cross(n, h))
                lower = max((-mu / N - y) / x for x, y in zip(v, u, strict=True))
                upper = min((mu / N - y) / x for x, y in zip(v, u, strict=True))
                assert length == g * (upper - lower)
                nonzero += int(all(h))

            # Test all primitive relations in this small coefficient box.
            for a in product(range(1, 5), range(-4, 5), range(-4, 5)):
                if not all(a) or gcd(*a) != 1 or dot(a, n):
                    continue
                value = sum(
                    length
                    for h, length in actual.items()
                    if all(h) and not any(cross(a, h))
                )
                main = mu**2 * density(a, 0)
                T = F(max(v), N * g)
                assert main - 4 * mu / T <= N**2 * value <= main
                sections += 1
                central += int(value > 0)
    assert central and nonzero
    print(f"{tests} triple sweeps, {nonzero} positive distinct-center levels")
    print(f"{sections} central sections, {central} with a positive hit contribution")


def check_planar_mesh():
    meshes = positive = 0
    points = [(x, y) for x, y in product(range(1, 4), range(-3, 4))]
    for rows in combinations(points, 3):
        h = cross(*zip(*rows, strict=True))
        if not all(h):
            continue
        D = gcd(*h)
        for N in (3, 6, 11):
            # X x Y = h/(IJ), so the unscaled section mesh is ND.
            step = N * D
            values = [density(h, j) for j in range(0, sum(map(abs, h)) + step, step)]
            assert values[-1] == 0
            assert all(a >= b >= 0 for a, b in pairwise(values))
            mass = 2 * step * sum(values[1:])
            assert 0 <= mass <= 8
            positive += int(mass > 0)
            meshes += 1
    assert positive
    print(f"{meshes} planar slice meshes, {positive} with a positive noncentral sum")


if __name__ == "__main__":
    check_hits()
    check_planar_mesh()
