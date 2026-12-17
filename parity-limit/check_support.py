"""Exact finite tests of selection.md by direct enumeration of supports.

Python 3.10 or later. Each test uses 5 to 7 distinct nonzero binary
directions in dimension three, optionally doubling some of the columns.
All capacities lie in (0,1] and sum to 4 + 1/denominator. For each choice
we test every assignment of marks, including marks that fail to induce a
character. Each integer bitset has one bit for each assignment of marks.
"""

from collections import Counter
from functools import cache
from itertools import combinations, product
from math import gcd


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def all_normals(vectors, dim):
    # Include every independent (dim-1)-tuple with its actual determinant
    # factor. This factor matters for the integral membership test.
    if dim == 3:
        for a, b in combinations(vectors, 2):
            normal = cross(a, b)
            if any(normal):
                yield normal
    elif dim == 2:
        for a, b in vectors:
            if a or b:
                yield (b, -a)
    elif dim == 1:
        yield (1,)


def projections(columns):
    # Project onto independent rows. This is injective on the real span.
    for rank in (3, 2, 1):
        for coords in combinations(range(3), rank):
            vectors = tuple(tuple(v[i] for i in coords) for v in columns)
            normals = tuple(sorted(set(all_normals(vectors, rank))))
            index = gcd(*(dot(a, v) for a in normals for v in vectors))
            if index:
                return vectors, normals, index
    raise ValueError("Support contains only zero columns")


def subset_sum(vectors, parity):
    return tuple(
        sum(v[i] for j, v in enumerate(vectors) if (parity >> j) & 1)
        for i in range(len(vectors[0]))
    )


@cache
def even_marks(n, mask):
    return sum(1 << c for c in range(1 << n) if (c & mask).bit_count() % 2 == 0)


def coverage(columns, support):
    """Return candidate integral sites and exact tests of open membership."""
    vectors, normals, index = projections([columns[j] for j in support])
    rank = len(vectors[0])

    # An integral representation with parity vector pi exists at x exactly
    # when x - V pi lies in 2 span_Z(V). Adding this column to 2V must
    # preserve the gcd of maximal minors, which is 2^rank times index.
    # Each new minor has a factor of 2^(rank-1), leaving the tests below.
    def signature(x):
        return tuple(dot(a, x) % (2 * index) for a in normals)

    valid = Counter()
    for parity in range(1 << len(support)):
        key = signature(subset_sum(vectors, parity))
        mask = sum(1 << j for i, j in enumerate(support) if (parity >> i) & 1)
        valid[key] |= even_marks(len(columns), mask)
    assert len(valid) == 1 << rank

    # In a full-dimensional zonotope the directions above include every
    # facet normal. The open box maps onto the interior, so all support
    # inequalities must be strict. Include both signs of each normal.
    facets = set()
    for a in normals:
        div = gcd(*a)
        a = tuple(x // div for x in a)
        facets.add(a)
        facets.add(tuple(-x for x in a))

    # The largest allowed capacity is one. Discard impossible sites and
    # inequalities that are automatic for all positive capacities.
    ranges = [
        range(
            1 + sum(min(v[i], 0) for v in vectors),
            sum(max(v[i], 0) for v in vectors),
        )
        for i in range(rank)
    ]
    inequalities = []
    for a in sorted(facets):
        weights = tuple(
            (j, dot(a, v)) for j, v in zip(support, vectors) if dot(a, v) > 0
        )
        inequalities.append((a, weights, sum(t for _, t in weights)))

    candidates = []
    for x in product(*ranges):
        tests = []
        for a, weights, limit in inequalities:
            left = dot(a, x)
            if left >= limit:
                break
            if left > 0:
                tests.append((left, weights))
        else:
            hit = valid[signature(x)]
            if hit:
                candidates.append((hit, tests))
    return candidates


def solve(columns, configs, denominator, stats):
    n = len(columns)
    assert all(sum(v) > 0 for v in columns)
    assert len(projections(columns)[0][0]) == 3
    stats["column sets"] += 1
    marks = (1 << (1 << n)) - 1
    supports = [
        subset
        for k in reversed(range(1, n + 1))
        for subset in combinations(range(n), k)
    ]
    label_cache = {}
    for numerators in configs:
        assert sum(numerators) == 4 * denominator + 1
        assert all(0 < x <= denominator for x in numerators)
        stats["lists"] += 1
        stats["marks"] += 1 << n
        unhit = marks
        for support in supports:
            if support not in label_cache:
                label_cache[support] = coverage(columns, support)
            for hit, tests in label_cache[support]:
                if not hit & unhit:
                    continue
                if all(
                    left * denominator < sum(numerators[j] * v for j, v in row)
                    for left, row in tests
                ):
                    unhit &= ~hit
                    if not unhit:
                        break
            if len(support) == n:
                stats["proper support required"] += unhit.bit_count()
            if not unhit:
                break
        assert not unhit, (columns, numerators, denominator, unhit)


def parts(n, total, denominator):
    if n == 0:
        if total == 0:
            yield ()
        return
    minimum = max(1, total - denominator * (n - 1))
    for j in range(minimum, min(denominator, total - n + 1) + 1):
        for rest in parts(n - 1, total - j, denominator):
            yield (j,) + rest


def exhaustive(denominator, scaled):
    stats = Counter()
    directions = list(product((0, 1), repeat=3))[1:]
    for n in (5, 6, 7):
        configs = list(parts(n, 4 * denominator + 1, denominator))
        for base in combinations(directions, n):
            if not scaled:
                solve(base, configs, denominator, stats)
                continue
            for scale in product((1, 2), repeat=n):
                if min(scale) == max(scale):
                    continue
                columns = tuple(tuple(s * x for x in v) for s, v in zip(scale, base))
                solve(columns, configs, denominator, stats)
    label = "Mixed scales" if scaled else "Binary"
    print(
        f"{label}  column sets {stats['column sets']}  lists {stats['lists']}"
        f"  marked lists {stats['marks']}"
        f"  requiring proper support {stats['proper support required']}"
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    exhaustive(5, False)
    exhaustive(3, True)
