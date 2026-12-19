"""Exact projection and distinct-triple bookkeeping in planar cells."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd


def det(v, w):
    return v[0] * w[1] - v[1] * w[0]


def direction(p, u):
    x, y = u
    assert gcd(x, y, p) == 1
    return (y * pow(x, -1, p)) % p if x % p else p


def directions(points, primes):
    """Point labels are the integer values of a linear form on points."""
    tuples = []
    for p in primes:
        parts = defaultdict(list)
        for u in points:
            parts[direction(p, u)].append(u)
        assert (
            sum(len(t) ** 3 for t in parts.values()) * (p + 1) ** 2 >= len(points) ** 3
        )
        for t in parts.values():
            for u, v, w in combinations(t, 3):
                coeffs = (det(v, w), det(w, u), det(u, v))
                assert all(d % p == 0 for d in coeffs)
                if not all(coeffs):
                    continue
                reduced = tuple(d // p for d in coeffs)
                labels = tuple(points[pt] for pt in (u, v, w))
                assert sum(a * x for a, x in zip(reduced, labels, strict=True)) == 0
                tuples.append((p, labels, reduced))
    return tuples


def grid():
    count = divided = 0
    for rows, cols, slope in product((3, 5, 8), (4, 6, 9), (-19, 0, 14)):
        pts = {
            (i, j + slope * i): i + 99 * j
            for i in range(1, rows + 1)
            for j in range(1, cols + 1)
            if gcd(i, j) == 1
        }
        assert len(pts) == len(set(pts.values()))
        for p, _, reduced in directions(pts, (2, 3, 5, 7)):
            count += 1
            assert max(map(abs, reduced)) * p <= rows * cols
            divided += p > 3
    return count, divided


def translated():
    primes = (2, 3, 5, 7)
    cells = count = 0
    records = Counter()
    before = defaultdict(set)
    triples = defaultdict(set)
    scale = 1009
    size = 160
    height = 16
    prescribed = {}
    all_labels = range(scale + 1, scale + size + 1)
    for anchor in all_labels:
        for step in range(1, 7):
            pts = {
                (i, 1): anchor + step * i
                for i in range(1, height + 1)
                if anchor + step * i in all_labels and gcd(i, anchor) == 1
            }
            if len(pts) < 10:
                continue
            cells += 1
            cell = (anchor, step)
            for (i, _), value in pts.items():
                key = anchor, value
                # Keep the first cell for each anchor/endpoint pair.
                prescribed.setdefault(key, (i, step))
            keep = {
                u: v for u, v in pts.items() if prescribed[anchor, v] == (u[0], step)
            }
            for y, z in combinations(keep.values(), 2):
                before[y, z].add(cell)
            for p, labels, coeffs in directions(keep, primes):
                count += 1
                triples[labels].add(coeffs)
                records[labels] += 1
                assert sum(coeffs) == 0
                assert max(map(abs, coeffs)) <= height // p
    assert count > 0
    for (y, z, _), m in records.items():
        assert m <= 2 * len(before[y, z])  # 2*3*5 > height
    frequencies = Counter(min(s) for s in triples.values())
    energy = sum(
        n * n for n in Counter(a - b for a in all_labels for b in all_labels).values()
    )
    assert all(n * n <= size * energy for n in frequencies.values())
    return cells, count, len(records), len(frequencies)


if __name__ == "__main__":
    print("grid triples with direction, prime above three", *grid())
    print("cells, projected triples, distinct triples, equations", *translated())
