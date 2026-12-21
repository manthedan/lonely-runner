"""Independent exact checks of the balanced one-stock case.

Python 3.10 or newer. No imports from the primary proof's checkers.
Quantities in each geometric case have been multiplied by the denominator n.
"""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from math import gcd

MAIN = ((0, 0, 1), (1, 0, 0), (1, 0, -1), (0, 1, 0), (1, 1, 0), (1, 1, -1))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return tuple(a[i - 2] * b[i - 1] - a[i - 1] * b[i - 2] for i in range(3))


def primitive(t):
    first = next(x for x in t if x)
    divisor = gcd(*t) if first > 0 else -gcd(*t)
    return tuple(x // divisor for x in t)


@cache
def directions(columns):
    return tuple(
        sorted(
            {
                primitive(cross(a, b))
                for a, b in combinations(columns, 2)
                if any(cross(a, b))
            }
        )
    )


def strips(columns, capacities):
    """All facet strips, independently of the formulas for horizontal levels."""
    for normal in directions(columns):
        parts = [dot(normal, v) * m for v, m in zip(columns, capacities)]
        yield normal, sum(min(0, x) for x in parts), sum(max(0, x) for x in parts)


def configurations(limit):
    for n in range(4, limit + 1):
        for m1 in range(1, n):
            for m2 in range(1, n - m1):
                m0 = n - m1 - m2
                for b1 in range(m1 + 1, n - m2):
                    yield n, b1, n - b1, n - m0, n - m1, n - m2


def grid_fibers(capacities, residual=False):
    """Enumerate all scaled integer points of the main zonotope."""
    n, _, _, _, v1, v2 = capacities
    inequalities = (
        tuple(strips(MAIN[1:], capacities[1:]))
        if residual
        else tuple(strips(MAIN, capacities))
    )
    result = defaultdict(list)
    for x, y in product(range(n + v1 + v2 + 1), range(2 * n + 1)):
        inside = True
        lower, upper = -3 * n, 2 * n
        for (a, b, c), lo, hi in inequalities:
            u = a * x + b * y
            if not c:
                if u < lo or u > hi:
                    break
                if u == lo or u == hi:
                    inside = False
            elif c == 1:
                lower = max(lower, lo - u)
                upper = min(upper, hi - u)
            else:
                assert c == -1
                lower = max(lower, u - hi)
                upper = min(upper, u - lo)
        else:
            for z in range(lower, upper + 1):
                interior = inside and lower < z < upper
                result[x % n, y % n, z % n].append((x, y, z, interior))
    assert len(result) == n**3
    return result


def passes_endpoint_test(capacities, point):
    """One necessary condition from the operation involving one unit of C."""
    n, b1, b2, _, v1, v2 = capacities
    x, y, z, _ = point
    if 0 < y < 2 * n:
        return True
    full = y == 2 * n
    taken_b = x - (v1 + v2 if full else 0)
    part = z + (v2 if full else 0)
    # The old A count equals part + the B2 count.
    low = max(0, part + max(0, taken_b - b1))
    high = min(n, part + min(b2, taken_b))
    assert low <= high
    # Add or remove n units of C1,C2. The C2 share ranges in (n-v1,v2).
    # If every old A count stays strictly inside (0,n) for some such share,
    # that move changes x and y by n but leaves z unchanged, reversing parity.
    return low <= n - v1 if full else high >= v1


def grid_check(limit=10):
    counts = Counter()
    for caps in configurations(limit):
        n = caps[0]
        counts["lists"] += 1
        _, b1, b2, _, v1, v2 = caps
        d1, d2 = b1 + v1 - n, b2 + v2 - n
        main_shifts = {(0, 0, 0), (d1 + d2, 0, n - d2)}
        mixed = {(d2, b2, n - d2), (d1, b1, 0)}
        holes = {
            t for t, P in grid_fibers(caps, True).items() if not any(q[-1] for q in P)
        }
        assert holes == main_shifts | mixed
        counts["residual_missing"] += len(holes)
        counts["zero_y_residues"] += n * n
        for target, points in grid_fibers(caps).items():
            counts["targets"] += 1
            counts["closed"] += len(points)
            interiors = [p for p in points if p[-1]]
            assert interiors
            for axis in (0, 1):
                # All strict representatives lift. Every response must have
                # the same parity of the integer offset in the chosen weight.
                def offset(p, axis=axis, n=n):
                    return p[axis] // n + p[2] // n

                parities = {offset(p) % 2 for p in interiors}
                assert (len(parities) == 1) == (target in main_shifts)
                if len(parities) > 1:
                    counts["mixed"] += 1
                    continue
                parity = next(iter(parities))
                eligible = [p for p in points if offset(p) % 2 == parity]
                counts["uniform"] += 1
                # Constrain all matching closed points, even before trying
                # the one-unit move at the top and bottom C layers.
                assert len({offset(p) for p in eligible}) == 1
                kept = [p for p in eligible if passes_endpoint_test(caps, p)]
                counts["excluded_endpoint"] += len(eligible) - len(kept)
                assert len({offset(p) for p in kept}) == 1, (caps, target, axis, kept)
                if len(kept) > 1:
                    counts["multiple"] += 1
    print("Scaled lattice grid", counts)
    return counts


def finite_check():
    """Enumerate actual integer subset sums and group by target and parity."""
    stats = Counter()
    for capacities in configurations(11):
        p = capacities[0]
        if p not in (5, 7, 11):
            continue
        for loss in (0, 1):
            # Use exact grid counts or one fewer on the five residual types.
            counts = (p - 1,) + tuple(m - loss for m in capacities[1:])
            assert all(m > 0 for m in counts)
            stats["lists"] += 1
            sums = {(0, 0, 0)}
            for (a, b, c), size in zip(MAIN, counts):
                sums = {
                    (x + j * a, y + j * b, z + j * c)
                    for x, y, z in sums
                    for j in range(size + 1)
                }
            stats["sums"] += len(sums)
            for axis in (0, 1):
                fibers = defaultdict(set)
                for point in sums:
                    key = tuple(k % p for k in point)
                    fibers[key].add(point[axis] + point[2])
                for key, weights in fibers.items():
                    if len({x % 2 for x in weights}) == 1:
                        assert len(weights) == 1, (counts, key, axis, weights)
                        stats["uniform"] += 1
                    else:
                        stats["mixed"] += 1
                # At empty exceptional subset delete the empty main choice.
                # Pointedness ensures the empty choice is the sole zero vector.
                ordinary = {
                    v[axis] + v[2]
                    for v in sums
                    if any(v) and all(x % p == 0 for x in v)
                }
                if ordinary and all(w % 2 for w in ordinary):
                    assert ordinary == {p}
                    stats["ordinary_odd"] += 1
    print("Integer subset sums", stats)
    return stats


def line_vector(v):
    return primitive(v)


def pair_system_check(limit=10):
    """Independently test all B signs and the putative fourth direction."""
    e1, e2 = (1, 0), (0, 1)
    edge = (1, -1)
    extra = (1, 1)
    simplex = ((0, 0, 1), (1, 0, 1), (0, 1, 1))
    result = Counter()
    for n in range(4, limit + 1):
        for m1 in range(1, n):
            for m2 in range(1, n - m1):
                m0 = n - m1 - m2
                if m0 <= 0:
                    continue
                edges = (edge, e2, e1)
                for b1 in range(1, n):
                    b2 = n - b1
                    weights = (b1, b2, m0, m1, m2)
                    for fourth in (False, True):
                        pairs = (
                            ((extra, e1), (extra, e2), (extra, edge))
                            if fourth
                            else ((e1, e2),)
                        )
                        for p, q in pairs:
                            for s, t in product((-1, 1), repeat=2):
                                B = (tuple(s * i for i in p), tuple(t * i for i in q))
                                vectors = B + edges
                                lines = Counter()
                                for v, m in zip(vectors, weights):
                                    lines[line_vector(v)] += m
                                if max(lines.values()) >= n:
                                    continue
                                total = (
                                    b1 * B[0][0] + b2 * B[1][0] + n - m1,
                                    b1 * B[0][1] + b2 * B[1][1] + n - m2,
                                )
                                if fourth:
                                    result["four_directions"] += 1
                                    assert lines[edge] != lines[extra] or any(
                                        x % (2 * n) != n for x in total
                                    )
                                    continue
                                columns = tuple((x, y, 0) for x, y in B) + simplex
                                capacities = (b1, b2, n - m0, n - m1, n - m2)
                                faces = tuple(strips(columns, capacities))
                                # Height one is the only possible lattice layer.
                                hit = any(
                                    all(
                                        lo < n * dot(f, (x, y, 1)) < hi
                                        for f, lo, hi in faces
                                    )
                                    for x, y in product(range(-1, 3), repeat=2)
                                )
                                result["signed_pairs"] += 1
                                assert hit == (s < 0 or t < 0)
                                result["hollow"] += int(not hit)
    print("Planar comparisons", result)
    return result


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python with assertions enabled.")
    grid_check()
    finite_check()
    pair_system_check()
