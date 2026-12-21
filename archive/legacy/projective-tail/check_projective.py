"""Exact illustrations of the circle comparison and the triple count."""

from fractions import Fraction as F
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def pi_bounds():
    # Alternating bounds in Machin's identity.
    def atan(n, terms):
        return sum(F((-1) ** j, (2 * j + 1) * n ** (2 * j + 1)) for j in range(terms))

    lo = 16 * atan(5, 6) - 4 * atan(239, 3)
    hi = 16 * atan(5, 7) - 4 * atan(239, 2)
    assert F("3.14159") < lo < hi < F("3.14160")
    assert F(9 * 9, 16 * 100) * hi**2 < F(1, 2)
    return lo


def determinant(x, y):
    return x[0] * y[1] - x[1] * y[0]


def cell_integral(x, y, size, cutoff):
    # Integrate (a + u - v)_+ over x by y in quantile coordinates.
    # The endpoints x,y are given in units of 1/size.
    a, b = (F(i, size) for i in x)
    c, d = (F(i, size) for i in y)
    if c < a:
        c += 1
        d += 1

    def f(t):
        return max(0, cutoff + t) ** 3

    return F(f(b - c) - f(a - c) - f(b - d) + f(a - d), 6)


def circle():
    # Nonzero vectors in angular order on a half-circle. For each subset
    # take the support of the zonotope sum_i [-x_i,x_i] and its polar.
    vectors = [(1, 0), (3, 1), (2, 1), (1, 1), (0, 1), (-1, 2), (-1, 1), (-2, 1)]
    lo = pi_bounds()
    cases = tests = 0
    for n in range(2, len(vectors) + 1):
        for points in combinations(vectors, n):
            cases += 1
            dist = [[abs(determinant(x, y)) for y in points] for x in points]
            height = [sum(row) for row in dist]
            energy = sum(height)
            polar = sum(F(dist[i - 1][i], height[i - 1] * height[i]) for i in range(n))
            assert 2 * energy * polar < lo**2

            # Compare the area of each triangle to that of its polar sector.
            for i in range(n):
                area = F(0)
                for h in range(1, n):
                    j = (i + h) % n
                    area += F(dist[j - 1][j], height[j - 1] * height[j])
                    assert area >= F(dist[i][j], height[i] * height[j])

            # Spread each atom uniformly over its interval of cumulative mass.
            cells = [(sum(height[:i]), sum(height[: i + 1])) for i in range(n)]
            for a in (F(1, 7), F(1, 3), F(1, 2), F(3, 2 * n)):
                cost = F(0)
                cyclic = F(0)
                for i, j in product(range(n), repeat=2):
                    if i == j:
                        continue
                    area = cell_integral(cells[i], cells[j], energy, a)
                    cost += F(energy * dist[i][j], height[i] * height[j]) * area
                    gap = F((cells[j][0] - cells[i][0]) % energy, energy)
                    cyclic += max(0, a - gap)
                assert 12 * cost < lo**2 * a**3
                bound = sum(max(0, a * n - j) for j in range(1, n))
                assert cyclic >= bound
                assert 2 * bound >= a * n * max(0, a * n - 1)
                tests += 1
    print(cases, "polar polygons,", tests, "direction prices")


def max_loss(n, s):
    # Maximize 2(r-1) times the left side of (8). For 2<=r<=s it
    # increases up to r=s. For s<=r<=n use the vertex or the left endpoint.
    r = max(F(n + 1, 2), s)
    return 2 * (r - 1) * n * (n - r)


def triples():
    # Incidence version of (7) on all subsets of the projective plane over F_3.
    points = [
        x for x in product(range(3), repeat=3) if next((a for a in x if a), 0) == 1
    ]
    planes = [
        sum(
            1 << i
            for i, x in enumerate(points)
            if sum(a * b for a, b in zip(x, row)) % 3 == 0
        )
        for row in points
    ]
    assert len(points) == len(planes) == 13
    assert all(q.bit_count() == 4 for q in planes)
    assert all((a & b).bit_count() == 1 for a, b in combinations(planes, 2))
    checked = 0
    for mask in range(1 << len(points)):
        n = mask.bit_count()
        if n < 3:
            continue
        counts = [(mask & q).bit_count() for q in planes]
        assert sum(s * (s - 1) for s in counts) == n * (n - 1)
        s = max(counts)
        ind = n * (n - 1) * (n - 2) - sum(c * (c - 1) * (c - 2) for c in counts)
        price = (n - 1) * (n - s) * max(n, 3 * (s - 1))
        assert ind >= price >= max_loss(n, s)
        checked += 1
    print(checked, "subsets of the projective plane with at least three points")

    checked = 0
    for n in range(3, 129):
        for s in range(2, n + 1):
            assert (n - 1) * (n - s) * max(n, 3 * (s - 1)) >= max_loss(n, s)
            checked += 1
    print(checked, "size pairs for the triple inequality")


if __name__ == "__main__":
    circle()
    triples()
