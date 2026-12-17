"""Exact finite reduction for the translated perturbation at total four.

Requires only the standard library. Run with python3 -IB check_compress.py.
"""

from itertools import combinations, permutations, product
from math import gcd

E, F, G = (1, 0, 0), (0, 1, 0), (0, 0, 1)
SEEDS = [
    (E, F, G),
    (E, (1, 2, 0), G),
    (E, F, (1, 1, 2)),
    (E, F, (-1, -1, 3)),
    (E, (-1, 4, -2), G),
    (E, (1, 2, 0), (1, 0, 2)),
]
EXCEPTION = (
    (0, 0, 1),
    (0, 1, -2),
    (0, 1, -1),
    (0, 1, 0),
    (-1, 1, 0),
    (1, -1, 1),
    (1, 0, -1),
    (1, 0, 0),
)
REQUIRED = {(0, -2, -1), (-1, 0, 1), (-1, 0, -1), (2, 2, 1)}
EXPECTED = [
    (0, 0, 0, 0, 0),
    (39, 39, 39, 800, 32),
    (34, 34, 34, 696, 48),
    (95, 84, 3, 63, 0),
    (766, 24, 0, 0, 0),
    (2783, 7, 7, 144, 0),
]


def minus(v):
    return tuple(-x for x in v)


def projective(v):
    return max(v, minus(v))


def primitive(v):
    d = gcd(*v)
    return tuple(x // d for x in v)


def cross(a, b):
    x, y, z = a
    i, j, k = b
    return (y * k - z * j, z * i - x * k, x * j - y * i)


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def det(a, b, c):
    return dot(a, cross(b, c))


def dual(a, b, c):
    return (cross(b, c), cross(c, a), cross(a, b))


def rank_three(vectors):
    return any(det(*t) for t in combinations(vectors, 3))


SHORT = {
    d: [q for q in product(range(d), repeat=3) if 0 < sum(min(x, d - x) for x in q) < d]
    for d in range(1, 5)
}


def good_triple(t, bound):
    """Test determinant and exclude every residue violating (3)."""
    d = abs(det(*t))
    if d > bound:
        return False
    if d < 2:
        return True
    rows = tuple(zip(*t))
    return all(any(dot(r, q) % d for r in rows) for q in SHORT[d])


def candidates(seed):
    d = det(*seed)
    assert d > 0
    for q in product(range(-d, d + 1), repeat=3):
        if q != projective(q) or sum(map(abs, q)) < d:
            continue
        w = tuple(dot(q, row) for row in zip(*seed))
        if gcd(*w) != d:
            continue
        v = tuple(z // d for z in w)
        if v in seed:
            continue
        if all(good_triple((v, u, t), d) for u, t in combinations(seed, 2)):
            yield v


def systems(seed):
    """Increasing-index search, trying every compatible extension."""
    columns = seed + tuple(candidates(seed))
    d = det(*seed)
    bad = {
        (i, j, k)
        for i, j, k in combinations(range(len(columns)), 3)
        if not good_triple((columns[i], columns[j], columns[k]), d)
    }

    def visit(chosen, rest):
        if len(chosen) >= 8:
            yield tuple(columns[i] for i in chosen)
        for index, i in enumerate(rest):
            if len(chosen) + len(rest) - index < 8:
                break
            tail = [
                k
                for k in rest[index + 1 :]
                if all((j, i, k) not in bad for j in chosen)
            ]
            yield from visit(chosen + [i], tail)

    yield from visit([0, 1, 2], list(range(3, len(columns))))


def normals(columns):
    return {projective(primitive(cross(a, b))) for a, b in combinations(columns, 2)}


def midpoint_filter(columns):
    active = normals(columns)
    shortest = set(map(projective, columns))
    while True:
        additions = set()
        for u, v in combinations(shortest, 2):
            if any((x + y) % 2 for x, y in zip(u, v)):
                continue
            active = {f for f in active if not dot(f, u) * dot(f, v)}
            for w in (v, minus(v)):
                additions.add(projective(tuple((x + y) // 2 for x, y in zip(u, w))))
        if not rank_three(active):
            return
        if additions <= shortest:
            break
        shortest |= additions
        if len(shortest) > 13:
            return
    if gcd(*(det(*t) for t in combinations(columns, 3))) != 1:
        return
    return tuple(sorted(shortest)), tuple(sorted(active))


def eliminate(rows):
    """Integer row reduction of an augmented system, or None if inconsistent."""
    rows = list(rows)
    k = 0
    for i in range(len(rows[0]) - 1):
        pivot = next((j for j in range(k, len(rows)) if rows[j][i]), None)
        if pivot is None:
            continue
        rows[k], rows[pivot] = rows[pivot], rows[k]
        p = rows[k]
        for j, r in enumerate(rows):
            if j != k and r[i]:
                s = tuple(p[i] * a - r[i] * b for a, b in zip(r, p))
                rows[j] = primitive(s) if any(s) else s
        k += 1
    if any(r[-1] for r in rows[k:]):
        return
    return rows[:k]


def vertices(shortest, rows, balanced):
    """Supports of vertices of A alpha = b, alpha >= 0, by all column bases."""
    equations = [tuple(abs(dot(f, v)) for f in rows) + (1,) for v in shortest]
    if balanced:
        equations.extend(tuple(coord) + (0,) for coord in zip(*rows))
    reduced = eliminate(equations)
    if not reduced:
        return
    n = len(reduced)
    for js in combinations(range(len(rows)), n):
        restricted = [tuple(r[j] for j in js) + (r[-1],) for r in reduced]
        small = eliminate(restricted)
        if not small or len(small) != n:
            continue
        if all(r[i] * r[-1] >= 0 for i, r in enumerate(small)):
            yield {rows[j] for j, r in zip(js, small) if r[-1]}


def orientations(columns):
    """Enumerate signs up to simultaneous reversal, retaining pointed cones."""
    all_normals = normals(columns)
    for signs in product((1, -1), repeat=len(columns) - 1):
        oriented = tuple(
            v if s == 1 else minus(v) for v, s in zip(columns, (1,) + signs)
        )
        covered = set()
        for f in all_normals:
            vals = [dot(f, v) for v in oriented]
            if min(vals) >= 0 or max(vals) <= 0:
                covered.update(i for i, x in enumerate(vals) if x)
        if len(covered) == len(columns):
            yield oriented


def check_saturation(columns):
    """The columns on every spanned plane generate its full lattice."""
    for f in normals(columns):
        kernel = [v for v in columns if dot(f, v) == 0]
        assert gcd(*(x for t in combinations(kernel, 2) for x in cross(*t))) == 1


def allowed_rows(oriented, active):
    for f in active:
        for g in (f, minus(f)):
            if sum(max(0, dot(g, v)) for v in oriented) >= 2:
                yield g


def oriented_key(columns):
    """Minimum ordered list in coordinates of a unimodular column basis."""
    images = []
    for t in permutations(columns, 3):
        d = det(*t)
        if abs(d) != 1:
            continue
        a = dual(*t)
        images.append(tuple(sorted(tuple(d * dot(r, v) for r in a) for v in columns)))
    return min(images)


def main():
    if not __debug__:
        raise SystemExit("Run this verifier without Python optimization flags.")
    key = oriented_key(EXCEPTION)
    counts = []
    print("Seed, systems, midpoint closure, unsigned norm, pointed, balanced")
    for seed in SEEDS:
        assert 1 <= det(*seed) <= 4 and good_triple(seed, 4)
        a = b = c = d = e = 0
        for v in systems(seed):
            a += 1
            info = midpoint_filter(v)
            if info is None:
                continue
            b += 1
            shortest, normals_left = info
            active = set().union(*vertices(shortest, normals_left, False))
            if not rank_three(active):
                continue
            c += 1
            check_saturation(v)
            for u in orientations(v):
                d += 1
                rows = tuple(allowed_rows(u, active))
                possible = set().union(*vertices(shortest, rows, True))
                if not rank_three(possible):
                    continue
                assert oriented_key(u) == key
                e += 1
        counts.append((a, b, c, d, e))
        print(seed, a, b, c, d, e)
    assert counts == EXPECTED
    shortest, normals_left = midpoint_filter(EXCEPTION)
    rows = tuple(allowed_rows(EXCEPTION, normals_left))
    supports = list(vertices(shortest, rows, True))
    assert supports and all(s == REQUIRED for s in supports)
    print("Only one oriented class. Its required contact rows are", sorted(REQUIRED))


if __name__ == "__main__":
    main()
