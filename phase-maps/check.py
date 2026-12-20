"""Exact finite checks on local comparisons, lines and relations."""

from fractions import Fraction
from itertools import combinations, product

PRIMES = (2, 3, 5, 7)


def local_tests():
    """One test using only q-data after the p-change of labels."""
    checks = agreements = weights = 0
    for p, q in product(PRIMES, repeat=2):
        if p == q:
            continue
        # At finite origin u use the line (1, j-u). A fixed map
        # multiplies its slope by k. Compare with (1, j+a-u).
        for k in range(q):
            hits = tilted = 0
            for u, j, a in product(range(q), range(p * q), range(p * q)):
                test = (k * (j - u) - (j + a - u)) % q == 0
                checks += 1
                hits += int(test)
                if a % p == 0:
                    agreements += 1
                    j0 = j % p
                    new_j = (j - j0) // p
                    new_a = a // p
                    new_u = (u - j0) * pow(p, -1, q) % q
                    new_test = (k * (new_j - new_u) - (new_j + new_a - new_u)) % q == 0
                    assert new_test == test
                    tilted += p * int(new_test)
            assert tilted == hits > 0
            weights += 1
    return checks, agreements, weights


def line_tests():
    maps = lines = rootless = 0
    for p in PRIMES:
        dirs = [(0, 1)] + [(1, i) for i in range(p)]
        for a, b, c, d in product(range(p), repeat=4):
            det = (a * d - b * c) % p
            if not det:
                continue
            maps += 1
            fixed = 0
            for x, y in dirs:
                u, v = (a * x + b * y) % p, (c * x + d * y) % p
                if (u * y - v * x) % p == 0:
                    fixed += 1
                    r = u if x else v
                    assert (r * r - (a + d) * r + det) % p == 0
                lines += 1
            if a == d and b == c == 0:
                assert fixed == p + 1
            else:
                assert fixed <= 2
            if all((t * t - (a + d) * t + det) % p for t in range(p)):
                rootless += 1
                assert fixed == 0
    return maps, lines, rootless


def volume_tests():
    tests = 0
    # Coordinates are physical and hidden, in that order.
    for a, b, c, d in product(range(-2, 3), repeat=4):
        det = a * d - b * c
        if not det:
            continue
        for q, t in product(PRIMES, (-3, -2, 1, 4)):
            u, v, w, z = t * a, q * t * b, Fraction(t * c, q), t * d
            new = abs(u * z - v * w)
            assert new == t * t * abs(det)
            assert w * w / new == Fraction(c * c, abs(det) * q * q)
            assert v * v / new == Fraction(b * b * q * q, abs(det))
            tests += 1
    return tests


def spaces(n):
    """Subspaces represented by row-reduced bases over F2."""
    for r in range(n + 1):
        for pivots in combinations(range(n), r):
            slots = [(i, j) for i in pivots for j in range(i + 1, n) if j not in pivots]
            for values in product((0, 1), repeat=len(slots)):
                basis = {i: 1 << i for i in pivots}
                for (i, j), v in zip(slots, values, strict=True):
                    basis[i] += v << j
                span = {0}
                for row in basis.values():
                    span |= {x ^ row for x in span}
                yield span


def relation_tests():
    count = surjective = proper = maps = 0
    for span in spaces(6):
        count += 1
        parts = (3, 12, 48)
        if any(len({x & p for x in span}) != 4 for p in parts):
            continue
        surjective += 1
        if len(span) == 64:
            continue
        mask = next(
            q
            for q in (15, 51, 60, 63)
            if len({x & q for x in span}) < 2 ** q.bit_count()
        )
        ann = [
            v
            for v in range(1, 64)
            if v & mask == v and all((x & v).bit_count() % 2 == 0 for x in span)
        ]
        assert ann
        projections = [{v & p for v in ann} for p in parts if p & mask]
        assert all(0 not in image and len(image) == len(ann) for image in projections)
        if len(ann) == 1:
            proper += 1
            continue
        assert len(ann) == 3
        i, j = [p for p in parts if p & mask][:2]
        graph = {v & i: v & j for v in ann + [0]}
        assert len(graph) == len(set(graph.values())) == 4
        assert all(graph[x ^ y] == graph[x] ^ graph[y] for x in graph for y in graph)
        maps += 1
    assert count == 2825 and proper + maps + 1 == surjective
    return count, surjective, proper, maps


if __name__ == "__main__":
    print("Local tests", local_tests())
    print("Maps, lines and rootless matrices", line_tests())
    print("Squared volume-ratio tests", volume_tests())
    print("Subspaces, full projections, proper images, maps", relation_tests())
