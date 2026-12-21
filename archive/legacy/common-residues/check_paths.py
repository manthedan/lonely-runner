"""Small deterministic checks of the path lattices and four determinants."""

from collections import defaultdict
from itertools import combinations, product
from math import gcd


def determinant(rows):
    if not rows:
        return 1
    return sum(
        (-1) ** i * x * determinant([r[:i] + r[i + 1 :] for r in rows[1:]])
        for i, x in enumerate(rows[0])
        if x
    )


def select(rows, columns):
    return [tuple(row[i] for i in columns) for row in rows]


def projections(q, slopes, offsets, starts):
    coords = range(len(slopes))
    images = [tuple((a * x + b) % q for a, b in zip(slopes, offsets)) for x in starts]
    diffs = [tuple(y - z for y, z in zip(row, images[0])) for row in images[1:]]
    for rank in range(min(len(slopes), len(diffs)), 0, -1):
        candidates = []
        for columns in combinations(coords, rank):
            matrix = select(diffs, columns)
            minors = []
            basis = None
            for indices in combinations(range(len(diffs)), rank):
                d = determinant([matrix[i] for i in indices])
                if d:
                    assert d % q ** (rank - 1) == 0
                    minors.append(d)
                    basis = indices
            if basis is not None:
                candidates.append((columns, gcd(*minors), basis))
        if candidates:
            break
    assert candidates
    charges = ((slopes[1], -slopes[0], 0), (0, slopes[2], -slopes[1]), (q, 2 * q, -q))
    tests = 0
    for columns, covolume, basis in candidates:
        b = covolume // q ** (rank - 1)
        matrix = select(diffs, columns)
        rows = [diffs[i] for i in basis]
        square = select(rows, columns)
        d = determinant(square)
        assert b > 0
        for i in range(rank):
            v = tuple(q * b * (i == j) for j in range(rank))
            for prior in combinations(matrix, rank - 1):
                assert determinant([*prior, v]) % covolume == 0
        projected = {}
        for j in coords:
            p = []
            for i in range(rank):
                cols = columns[:i] + (j,) + columns[i + 1 :]
                x, err = divmod(b * determinant(select(rows, cols)), d)
                assert not err
                p.append(x)
            for row, v in zip(diffs, matrix):
                assert sum(x * y for x, y in zip(p, v)) == b * row[j]
            projected[j] = p
        for theta in charges:
            total = gcd(*(sum(x * y for x, y in zip(theta, v)) for v in diffs))
            assert total % q == 0
            if total:
                L = total // q
                for i in range(rank):
                    e = sum(theta[j] * projected[j][i] for j in coords)
                    assert b * e % L == 0
                tests += 1
    return rank, len(candidates), tests


def paths():
    checked = projections_tested = lifts = 0
    ranks = set()
    for q in range(2, 16):
        units = [u for u in range(q) if gcd(u, q) == 1]
        for a, b in product(units, repeat=2):
            for offsets in ((0, 0, 0), (b, 1, a)):
                starts = sorted({i * (q - 1) // 6 for i in range(7)})
                rank, choices, cases = projections(q, (1, a, b), offsets, starts)
                ranks.add(rank)
                checked += 1
                projections_tested += choices
                lifts += cases
    assert ranks == {1, 2, 3}
    print(
        "paths", checked, "projections", projections_tested, "congruence tests", lifts
    )


def scaled_det(first, second, q):
    n, h = first
    m, k = second
    d, rest = divmod(n * k - m * h, q)
    assert rest == 0
    return d


def four_points():
    cases = 0
    composite = 0
    for q in (6, 10, 12, 15, 21, 24, 35, 60):
        groups = defaultdict(list)
        for n in range(1, 2 * q + 1):
            for h in range(1, 13):
                if gcd(n * h, q) == 1:
                    groups[n * pow(h, -1, q) % q].append((n, h))
        for points in groups.values():
            for p in combinations(points, 4):
                a, b, c, d, e, f = (scaled_det(x, y, q) for x, y in combinations(p, 2))
                if not all((a, b, c, d, e, f)):
                    continue
                assert c * d == b * e - a * f
                assert p[0][1] * d - p[1][1] * b + p[2][1] * a == 0
                for xy, u, v in ((p[2], b, d), (p[3], c, e)):
                    for i in range(2):
                        assert xy[i] * a == p[1][i] * u - p[0][i] * v
                g = gcd(a, b, d)
                m = abs(a) // g
                assert (p[0][1] * (d // g) - p[1][1] * (b // g)) % m == 0
                assert gcd(d // g, b // g, m) == 1
                cases += 1
                composite += gcd(p[0][1], p[1][1]) > 1
    assert composite
    print("four-point configurations", cases, "noncoprime first multipliers", composite)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    paths()
    four_points()
