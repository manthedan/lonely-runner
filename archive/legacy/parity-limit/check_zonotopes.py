"""Exact finite consistency checks for the zonoid arguments in sites.md.

Run with Python 3.9 or later. All geometry uses integer facet inequalities.
"""

from itertools import combinations, product
from math import gcd
from random import Random


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def subtract(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def linear_rank(points):
    first = next((p for p in points if any(p)), None)
    if first is None:
        return 0
    normal = next((cross(first, p) for p in points if any(cross(first, p))), None)
    if normal is None:
        return 1
    return 3 if any(dot(normal, p) for p in points) else 2


def affine_rank(points):
    if not points:
        return -1
    return linear_rank([subtract(x, points[0]) for x in points])


def supporting_facets(columns, origin):
    seen = set()
    facets = []
    for a, b in combinations(columns, 2):
        n = cross(a, b)
        div = gcd(*n)
        if not div:
            continue
        if next(x for x in n if x) < 0:
            div = -div
        n = tuple(x // div for x in n)
        if n in seen:
            continue
        seen.add(n)
        lo = hi = dot(origin, n)
        for v in columns:
            val = dot(v, n)
            lo += min(val, 0)
            hi += max(val, 0)
        facets.append((n, lo, hi))
    return facets


def site_lists(columns, origin, den):
    """Coordinates scaled by den, returning integer points before scaling."""
    assert linear_rank(columns) == 3
    facets = supporting_facets(columns, origin)
    ranges = []
    for i in range(3):
        lo = origin[i] + sum(min(v[i], 0) for v in columns)
        hi = origin[i] + sum(max(v[i], 0) for v in columns)
        ranges.append(range(-((-lo) // den), hi // den + 1))
    body, interior, half_open = [], [], []
    for x in product(*ranges):
        values = [(den * dot(x, n), lo, hi) for n, lo, hi in facets]
        if all(lo <= v <= hi for v, lo, hi in values):
            body.append(x)
            if all(lo < v < hi for v, lo, hi in values):
                interior.append(x)
            # With origin zero, the half-open sum is the union of rho
            # times the closed body for 0 <= rho < 1.
            if not any(origin) and all(
                (lo == 0 or lo < v) and (hi == 0 or v < hi) for v, lo, hi in values
            ):
                half_open.append(x)
    return body, interior, half_open, facets


def transformed_in_body(four, facets, den, strict):
    total = tuple(sum(x) for x in zip(*four))
    for x in four:
        twice = subtract(subtract(total, x), x)
        if strict:
            if all(2 * lo < den * dot(twice, n) < 2 * hi for n, lo, hi in facets):
                return True
        else:
            if all(2 * lo <= den * dot(twice, n) <= 2 * hi for n, lo, hi in facets):
                return True
    return False


def closed_and_boundary():
    rng = Random(903221)
    tested = closed = inside = boundary = 0
    lattice_identity = [0, 0, 0]
    boundary_sites = 0
    chars = list(product((0, 1), repeat=3))[1:]
    while tested < 1500:
        den = rng.randrange(2, 5)
        cols = [
            tuple(rng.randrange(-3, 4) for _ in range(3))
            for _ in range(rng.randrange(3, 7))
        ]
        if linear_rank(cols) != 3:
            continue
        origin = tuple(rng.randrange(-5, 6) for _ in range(3))
        body, interior, _, facets = site_lists(cols, origin, den)
        boundary_pts = sorted(set(body) - set(interior))
        tested += 1
        for points, strict in [(body, False), (interior, True)]:
            for _ in range(6 if len(points) >= 4 else 0):
                four = rng.sample(points, 4)
                assert transformed_in_body(four, facets, den, strict), four
                if strict:
                    inside += 1
                else:
                    closed += 1
        if len(interior) >= 3 and boundary_pts:
            for _ in range(6):
                four = rng.sample(interior, 3) + [rng.choice(boundary_pts)]
                assert transformed_in_body(four, facets, den, True), four
                boundary += 1
        for char in chars:
            for points in (body, interior):
                if points and all(dot(x, char) % 2 for x in points):
                    dim = affine_rank(points)
                    assert dim + 1 == linear_rank(points)
                    lattice_identity[dim] += 1
                    if points is interior and dim == 2:
                        odd_boundary = [x for x in boundary_pts if dot(x, char) % 2]
                        assert affine_rank(points + odd_boundary) == 2
                        boundary_sites += len(odd_boundary)
    print(
        "translated full dimensional zonotopes",
        tested,
        "closed/interior/boundary quadruples",
        closed,
        inside,
        boundary,
    )
    print(
        "one-parity sets by affine dimension",
        lattice_identity,
        "odd boundary sites at affine dimension two",
        boundary_sites,
    )


def half_open():
    rng = Random(820833)
    chars = list(product((0, 1), repeat=3))[1:]
    tested = coplanar = forced = 0
    origin = (0, 0, 0)
    basis = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    while tested < 1200:
        den = rng.randrange(2, 6)
        vecs = list(basis)
        for _ in range(rng.randrange(3)):
            v = tuple(rng.randrange(-1, 3) for _ in range(3))
            if sum(v) > 0:
                vecs.append(v)
        weights = [rng.randrange(1, 2 * den + 1) for _ in vecs]
        cols = [tuple(t * w for t in v) for v, w in zip(vecs, weights)]
        _, _, half, _ = site_lists(cols, origin, den)
        points = [x for x in half if any(x)]
        for char in chars:
            all_odd = all(dot(char, x) % 2 for x in points)
            if sum(weights) > 4 * den:
                assert not all_odd
                forced += 1
            if points and all_odd:
                assert affine_rank(points) + 1 == linear_rank(points)
                coplanar += 1
        tested += 1
    _, _, half, _ = site_lists([(2, 0, 0), (0, 1, 0), (0, 0, 1)], origin, 1)
    assert set(half) == {origin, (1, 0, 0)}
    print(
        "half-open boxes",
        tested,
        "nonempty one-parity sets",
        coplanar,
        "strict surplus checks",
        forced,
    )


if __name__ == "__main__":
    closed_and_boundary()
    half_open()
