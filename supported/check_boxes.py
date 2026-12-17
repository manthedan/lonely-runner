"""Enumerate supported lattice points using exact integer arithmetic in rank three."""

from collections import Counter
from itertools import combinations, product
from math import gcd

DEN = 12


def cross(u, v):
    x, y, z = u
    a, b, c = v
    return y * c - z * b, z * a - x * c, x * b - y * a


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def index(columns, rank):
    """Gcd of all maximal minors, the index in the saturated lattice."""
    if rank == 3:
        return gcd(*(dot(cross(a, b), c) for a, b, c in combinations(columns, 3)))
    if rank == 2:
        return gcd(*(k for a, b in combinations(columns, 2) for k in cross(a, b)))
    return gcd(*(k for v in columns for k in v))


def sites(columns, weights):
    """Test all facet inequalities of the zonotope, including the lower faces."""
    assert len(columns) == len(weights) and index(columns, 3) == 1
    assert all(k >= 0 for v in columns for k in v)
    normals = set()
    for a, b in combinations(columns, 2):
        h = cross(a, b)
        if (d := gcd(*h)) > 0:
            for sign in (-1, 1):
                normals.add(tuple(sign * k // d for k in h))
    sides = []
    for h in normals:
        heights = [dot(v, h) for v in columns]
        bound = sum(w * max(0, k) for w, k in zip(weights, heights))
        # If bound > 0 it is a strict upper bound. Otherwise equality
        # imposes a supporting cone face, restricting the allowed columns.
        face = {i for i, k in enumerate(heights) if k == 0}
        sides.append((h, bound, face))
    sides.sort(key=lambda item: item[1])
    widths = [sum(w * k for w, k in zip(weights, row)) for row in zip(*columns)]
    candidates = []
    for x in product(*(range((k + DEN - 1) // DEN) for k in widths)):
        if not any(x):
            continue
        support = set(range(len(columns)))
        for h, bound, face in sides:
            value = DEN * dot(h, x)
            if value > bound or value == bound > 0:
                break
            if value == bound:
                support.intersection_update(face)
        else:
            active = [columns[i] for i in support]
            if len(active) == len(columns):
                candidates.append((x, 3, True))
            else:
                rank = 2 if index(active, 2) else 1
                eligible = index(active, rank) == index([*active, x], rank)
                candidates.append((x, rank, eligible))
    return candidates


def configurations():
    u, v, t = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    for count in (13, 25, 37):
        yield (u, v, t), (DEN, DEN, count)
    yield (u, v, t), (24, 24, 24)
    for n in (1, 2, 3, 4, 5, 7, 9):
        for k in sorted({0, 1, n - 1}):
            for d in (1, 2, 3):
                facet = ((d, 0, 0), (k, n, 0), (1 + k, n, 0))
                others = (t, (0, 1, 1), (1, 0, 1))
                for weights in ((9,) * 6, (11,) * 6, (7, 11, 11, 11, 11, 10)):
                    yield facet + others, weights


def test_marks():
    checked = Counter()
    for columns, weights in configurations():
        total = sum(weights)
        pts = sites(columns, weights)
        hits = [(x, rank) for x, rank, eligible in pts if eligible]
        checked["lists"] += 1
        checked["global sites"] += len(pts)
        checked["unsupported sites"] += len(pts) - len(hits)
        assert hits and total > 3 * DEN
        if total <= 4 * DEN:
            continue
        for q in (2, 3, 4, 5, 6, 7):
            for chi in product(range(q), repeat=3):
                checked["two-mark tests"] += 1
                nonzero = set()
                for x, _ in hits:
                    color = dot(x, chi) % q
                    if color == 0:
                        break
                    nonzero.add(color)
                    if len(nonzero) >= 2:
                        break
                else:
                    raise AssertionError((columns, weights, q, chi))
                if total > 5 * DEN and q == 3:
                    ranks = {rank for x, rank in hits if dot(x, chi) % q == 0}
                    assert ranks
                    checked["three-color tests"] += 1
                    checked["boundary-only successes"] += 3 not in ranks
    assert checked["unsupported sites"] and checked["boundary-only successes"]
    return checked


def sharp():
    basis = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    for m in (1, 2, 3):
        points = sites(basis, (DEN, DEN, m * DEN))
        assert sorted(x for x, _, eligible in points if eligible) == [
            (0, 0, j) for j in range(1, m)
        ]


if __name__ == "__main__":
    sharp()
    print("Sharp examples", 3)
    print("Lattice enumeration", dict(test_marks()))
