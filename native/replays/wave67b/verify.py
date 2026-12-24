#!/usr/bin/env python3
"""Wave 67B. Standalone exact certificates, including the real parameter split."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


# Each poly is the RELATIVE INTERIOR of a point, segment or cyclic convex polygon.
# Vertices store homogeneous coordinates (D*z,E*z,z), z positive.
DOMAIN = [((0, 0, 1), (1, 1, 1), (1, 3, 1), (0, 3, 1)), ((1, 1, 1), (1, 3, 1))]
GRID = [(i, j) for i, j in product(range(6), range(4)) if i + j]
END = list(product(GRID + [(-1, 1)], [-1, 1]))


def split(poly, line, weak=False):
    """Split by aD+bE<c (or <=), keeping lower-dimensional pieces."""
    a, b, c = line
    vals = [a * x + b * y - c * z for x, y, z in poly]
    if min(vals) >= 0 or max(vals) <= 0:
        yield min(vals) < 0 or (weak and max(vals) == 0), poly
        return
    left, face, right = [], [], []
    for k, v in enumerate(vals):
        u = vals[k - 1]
        if u * v < 0:
            raw = tuple(abs(u) * x + abs(v) * y for x, y in zip(poly[k], poly[k - 1]))
            g = gcd(*raw)
            point = tuple(x // g for x in raw)
            for part in (left, face, right):
                if point not in part:
                    part.append(point)
        if v <= 0:
            left.append(poly[k])
        if v == 0:
            face.append(poly[k])
        if v >= 0:
            right.append(poly[k])
    check(len(face) in (1, 2), ("cut face", poly, line))
    yield True, tuple(left)
    yield weak, tuple(face)
    yield False, tuple(right)


def cells(domain, endpoint, shift=False, require_all=False):
    """Constant endpoint shapes. Optional new generators are e,d+e."""
    (p, q), h = endpoint

    def change(a, b, c):
        return (b, a + b, c) if shift else (a, b, c)

    # 0<D<=1, D<E<3, 0<T<3, 0<X,Y<1, X+Y>=1.
    tests = [
        (-1, 0, 0, False),
        (1, 0, 1, True),
        (1, -1, 0, False),
        (0, 1, 3, False),
        (-p, -q, 0, False),
        (p, q, 3, False),
        (-h, 0, q, False),
        (0, h, p, False),
        (h - p, -q, -q, False),
        (-p, -h - q, -p, False),
        (p - h, q + h, p + q, True),
    ]
    for a, b, c, weak in tests:
        new = []
        for poly in domain:
            for yes, part in split(poly, change(a, b, c), weak):
                if yes:
                    new.append(part)
                else:
                    check(not require_all, ("invalid replacement", endpoint, part))
        domain = new
    result = [(poly, ()) for poly in domain]
    for i, j in GRID:
        new = []
        for poly, w in result:
            todo = [poly]
            for line in [
                (i, j, 3),
                (h * i - p, h * j - q, j * p - i * q),
                (-h * i - p, -h * j - q, i * q - j * p),
            ]:
                rest = []
                for t in todo:
                    for yes, part in split(t, change(*line)):
                        if yes:
                            rest.append(part)
                        else:
                            new.append((part, w))
                todo = rest
            new.extend((part, w + ((i, j),)) for part in todo)
        result = new
    return result


def code(w):
    return " ".join(str(i) + str(j) for i, j in sorted(w) if i + j > 1)


# Value (signed endpoint, change basis). None uses the five-term ray.
DROP = {
    "02 11 21": (((0, 2), -1), False),
    "02 11 12 13": (((-1, 1), -1), True),
    "11 12 21 31": (((0, 2), -1), False),
    "11 12 22 23": (((-1, 1), -1), True),
    "11 20 21 30": (((3, 0), 1), False),
    "20 30 40 50": None,
    "11 12 21 22 23": (((-1, 1), -1), True),
    "11 12 21 22 32": (((1, 2), -1), False),
}


def catalogue():
    shapes = {}
    for ep in END:
        for poly, w in cells(DOMAIN, ep):
            s = code(w)
            check((1, 0) in w and (0, 1) in w, ("basis", ep, w))
            if s in ("02 11", "11 20"):
                a, b = (1, 2) if s == "02 11" else (2, 1)
                check(all(a * x + b * y == 3 * z for x, y, z in poly), ("height", s, poly))
            if s in DROP and DROP[s] is not None:
                new, shift = DROP[s]
                for part, r in cells([poly], new, shift, True):
                    image = {(j, i + j) if shift else (i, j) for i, j in r}
                    check(image < set(w), ("proper subset", part, w, r))
            shapes[s] = w
    check(len(shapes) == 29 and DROP.keys() <= shapes.keys(), "shape count")
    return {s: w for s, w in shapes.items() if s not in DROP}


def clutter(n):
    # Strict hits at plus endpoints. Minus endpoints give the same sets.
    rows = set()
    for v in range(1, 3 * n):
        for k in range(v):
            p = k * n + 1
            rows.add(tuple(u for u in range(1, 3 * n) if (u * p + v - 1) % (n * v) < 2 * v - 1))
    kept = []
    for row in sorted(rows, key=lambda r: (len(r), r)):
        if not any(s.issubset(row) for s in kept):
            kept.append(set(row))
    return [tuple(sorted(s)) for s in kept]


def predicted(n, shapes):
    # Independently generate all candidates from the classification.
    rows = {(n, 2 * n): "R2"}
    for d in range(1, n):
        for m in (3, 4, 5):
            if m * d < 3 * n and (
                (m + 1) * d >= 3 * n
                or any(gcd(v, d) == 1 and v <= (m + 1) * (n - d) for v in range(3 * n - d, 3 * n))
            ):
                rows[tuple(d * i for i in range(1, m + 1))] = "R" + str(m)
        for e in range(d + 1, 3 * n):
            if gcd(d, e) != 1:
                continue
            for (p, q), h in END:
                t = p * d + q * e
                x, y = q * n + h * d, p * n - h * e
                if not (0 < t < 3 * n and 0 < x < t and 0 < y < t and x + y >= t):
                    continue
                w = tuple(
                    (i, j) for i, j in GRID if i * d + j * e < 3 * n and abs(i * x - j * y) < t
                )
                s = code(w)
                if s in shapes:
                    row = tuple(sorted(i * d + j * e for i, j in w))
                    rows.setdefault(row, s)
    return {r: rows[r] for r in rows if not any(set(t) < set(r) for t in rows if len(t) < len(r))}


def check_catalogue(shapes):
    seen = set()
    for n in range(2, 18):
        rows = predicted(n, shapes)
        check(set(rows) == set(clutter(n)), ("classification", n))
        seen.update(rows.values())
    check(seen == set(shapes) | {"R2", "R3", "R4", "R5"}, "attainment")
    print("25 minimal shapes attained, endpoint comparison N=2..17")


# Homogeneous equations for six ordered positive speeds. A basis is a tuple of
# (pivot, primitive integer row) pairs, with every other pivot column cleared.
def eliminate(row, k, r):
    if not row[k]:
        return row
    v = tuple(x * r[k] - y * row[k] for x, y in zip(row, r))
    g = gcd(*v)
    return tuple(x // g for x in v) if g else v


def extend(basis, equations):
    for v in equations:
        for k, r in basis:
            v = eliminate(v, k, r)
        if not any(v):
            continue
        p = next(i for i, x in enumerate(v) if x)
        basis = tuple((k, eliminate(r, p, v)) for k, r in basis) + ((p, v),)
    return basis


def coordinates(basis):
    # Common positive denominator omitted. Free variables are actual speeds.
    piv = dict(basis)
    free = [i for i in range(6) if i not in piv]
    scale = 1
    for i, r in basis:
        scale *= abs(r[i])
    return [
        tuple(-piv[i][j] * scale // piv[i][i] if i in piv else scale * (i == j) for j in free)
        for i in range(6)
    ]


def diff(u, v):
    return tuple(x - y for x, y in zip(u, v))


def strict_feasible(ineq):
    # Fourier-Motzkin for homogeneous strict inequalities r.z > 0.
    while ineq and ineq[0]:
        ineq = [r[1:] for r in ineq if not r[0]] + [
            tuple(r[0] * y - s[0] * x for x, y in zip(r[1:], s[1:]))
            for r in ineq
            for s in ineq
            if r[0] > 0 > s[0]
        ]
    return not ineq


def orders(w):
    # Every possible strict order of i+j*(e/d) on (1,infinity).
    breaks = {Fraction(1)}
    for (i, j), (a, b) in combinations(w, 2):
        if j != b and Fraction(a - i, j - b) > 1:
            breaks.add(Fraction(a - i, j - b))
    cuts = sorted(breaks) + [max(breaks) + 1]
    return {
        tuple(sorted(w, key=lambda ij: 2 * ij[0] + (x + y) * ij[1])) for x, y in zip(cuts, cuts[1:])
    }


def assignments(shapes):
    patterns = [tuple((j, 0) for j in range(1, m + 1)) for m in (3, 4, 5)]
    for w in shapes.values():
        if len(w) <= 5:
            patterns.extend(sorted(orders(w)))
    for w in patterns:
        for pos in combinations(range(6), len(w)):
            d = pos[0]
            e = pos[w.index((0, 1))] if (0, 1) in w else -1
            eq = tuple(
                tuple((i == k) - a * (i == d) - b * (i == e) for i in range(6))
                for k, (a, b) in zip(pos, w)
                if k not in (d, e)
            )
            yield frozenset(pos), w, d, e, eq


def final_test(family, basis):
    # Missing forced sums exceed the largest speed. Some equal 3N.
    forced = []
    exact = []
    for _, w, d, e, _ in family:
        if e < 0:
            continue
        for a, b in [(1, 1), (2, 1), (1, 2), (3, 1), (1, 3)]:
            if (a, b) in w:
                continue
            if a >= 2 and (2, 0) not in w:
                continue
            if b >= 2 and (0, 2) not in w:
                continue
            forced.append((a, b, d, e))
            if len(w) == 4 and (1, 1) in w and a + b == 3:
                exact.append(tuple(a * (i == d) + b * (i == e) for i in range(6)))
    basis = extend(basis, [diff(x, y) for x, y in zip(exact, exact[1:])])
    v = coordinates(basis)
    tests = [v[0]] + [diff(y, x) for x, y in zip(v, v[1:])]
    for a, b, d, e in forced:
        tests.append(tuple(a * x + b * y - z for x, y, z in zip(v[d], v[e], v[-1])))
    check(not strict_feasible(tests), ("unexpected short family", family))


def short_mixed(shapes):
    candidates = sorted(assignments(shapes), key=lambda t: (sorted(t[0]), t[1]))
    bounds = set()

    def visit(start, basis, common, private, family):
        for idx in range(start, len(candidates)):
            item = candidates[idx]
            s, w, d, e, eq = item
            if not common - s or any(not r & s for r in private):
                continue
            if any(s <= q[0] or s >= q[0] for q in family):
                continue
            rows = extend(basis, eq)
            v = coordinates(rows)
            if any(not any(x > 0 for x in r) for r in v):
                continue
            if any(all(x >= y for x, y in zip(a, b)) for a, b in zip(v, v[1:])):
                continue
            f = family + [item]
            pairs = [(a, b) for _, _, a, b, _ in f if b >= 0]
            for a, b in pairs:
                u, t = gcd(*v[a]), gcd(*v[b])
                if all(t * x == u * y for x, y in zip(v[a], v[b])):
                    bounds.add((u + t) // gcd(u, t))
                    break
            else:
                core = common & s
                if len(f) >= 3 and pairs and len(set().union(*(j[0] for j in f))) + len(core) <= 6:
                    final_test(f, rows)
                if core:
                    visit(idx + 1, rows, core, [r & s for r in private] + [common - s], f)

    visit(0, (), frozenset(range(6)), [], [])
    check(max(bounds) == 13, ("coprime bound", bounds))


def short_rays():
    found = set()
    for m in (3, 4, 5):
        first = set(range(60, 60 * (m + 1), 60))
        more = []
        for d in range(61, 301):
            for k in (3, 4, 5):
                r = set(range(d, d * (k + 1), d))
                if r & first and not r <= first and len(r | first) <= 6:
                    more.append(r)
        for j in range(2, 6):
            for other in combinations(more, j):
                f = (first,) + other
                core = set.intersection(*f)
                if len(set.union(*f)) + len(core) > 6:
                    continue
                if all(set.intersection(*g) != core for g in combinations(f, j)):
                    found.add(tuple((min(r), len(r)) for r in f))
    check(found == {((60, m), (120, 3), (180, 3)) for m in (3, 4)}, ("rays", found))


def mask(row):
    return sum(1 << v for v in row)


def families(rows, limit=None):
    # All subfamilies irredundant for intersection. private[i] consists of
    # speeds present in every row except row i, absent from row i.
    def visit(start, union, core, private):
        if len(private) >= 3 and (limit is None or union.bit_count() + core.bit_count() <= limit):
            yield union, core
        if not core:
            return
        for i in range(start, len(rows)):
            r = rows[i]
            if limit is not None and (union | r).bit_count() > limit:
                continue
            if not core & ~r or any(not z & r for z in private):
                continue
            yield from visit(i + 1, union | r, core & r, [z & r for z in private] + [core & ~r])

    yield from visit(0, 0, -1, [])


def short_check(shapes):
    short_rays()
    short_mixed(shapes)
    for n in range(5, 13):
        rays = {mask((d, 2 * d, 3 * d, 4 * d, 6 * d, 9 * d)) for d in range(1, n)}
        for s, t in families([mask(r) for r in clutter(n) if 3 <= len(r) <= 5], 6):
            check(
                t == 0 and s in rays and n >= 10 and s == mask((1, 2, 3, 4, 6, 9)),
                ("small N", n, s, t),
            )
    print("All short intersection cuts without the pair reduce to ray supports for N>=5")


def bits(s):
    while s:
        b = s & -s
        yield b.bit_length() - 1
        s ^= b


def pitch_two(rows):
    # Coordinates indexed by speed, dual by indices in the sorted clutter.
    x = (
        0,
        35298,
        34012,
        30594,
        35298,
        31946,
        33940,
        39132,
        32482,
        35370,
        44651,
        39507,
        32124,
        30384,
        15885,
        17808,
        18792,
        19535,
        14217,
        22765,
        32484,
        23094,
        35382,
        33212,
        37032,
        32896,
        69520,
        19569,
        20529,
        18426,
        22769,
        19889,
        14548,
        25015,
        15265,
        18796,
        30748,
        13062,
        19558,
    )
    dual = {
        (0,): 49952,
        (1,): 4636,
        (3,): 18506,
        (4,): 5452,
        (5,): 35177,
        (6,): 42198,
        (7,): 29564,
        (36,): 9550,
        (54,): 20388,
        (1, 8, 74): 5401,
        (1, 8, 80): 9585,
        (2, 17, 74): 741,
        (3, 52, 73): 3865,
        (4, 26, 105): 923,
        (6, 24, 57): 2515,
        (8, 9, 72): 5190,
        (17, 18, 27): 3937,
        (17, 127, 129): 3053,
        (18, 19, 41): 4536,
        (26, 84, 147): 15509,
        (28, 42, 124): 11545,
        (28, 50, 81): 1277,
        (30, 33, 62): 14775,
        (34, 35, 123): 5008,
        (34, 60, 92): 231,
        (37, 148, 151): 20388,
        (40, 73, 77): 1967,
        (42, 46, 156): 70,
        (43, 44, 70): 7980,
        (46, 57, 124): 5008,
        (46, 105, 107): 14013,
        (48, 64, 146): 6403,
        (52, 86, 87): 7123,
        (66, 67, 71): 3962,
        (70, 71, 85): 392,
        (71, 124, 126): 539,
        (76, 77, 126): 2736,
    }
    check(len(x) == 39 and min(x) >= 0 and max(x) <= 99904 and min(dual.values()) > 0, "signs")

    def cost(s):
        return sum(x[i] for i in bits(s))

    check(min(map(cost, rows)) >= 99904, "edge cover")
    cuts = set(families(rows))
    check(
        len(cuts) == 70192 and min(cost(s) + cost(t) for s, t in cuts) >= 2 * 99904, "local cover"
    )
    load = Counter()
    value = 0
    active = []
    for f, y in dual.items():
        s, t = 0, -1
        for i in f:
            s |= rows[i]
            t &= rows[i]
        if len(f) == 1:
            t = 0
        else:
            check((s, t) in cuts and len(f) == 3, ("triangle", f))
        value += y * (1 if len(f) == 1 else 2)
        active.append(tuple(((s >> v) & 1) + ((t >> v) & 1) for v in range(1, 39)))
        for m in (s, t):
            for v in bits(m):
                load[v] += y
    check(all(load[v] == 49952 for v in range(1, 39)), "dual saturation")
    opt = Fraction(value, 49952)
    check(Fraction(sum(x), 99904) == opt == Fraction(532767, 49952), "pitch two")
    check(Fraction(10469, 1019) < opt < 11, "gap")
    print("Pitch two at N=13:", opt, "with", len(cuts), "distinct multirow cuts")

    # A single rank-one cut of pitch three excludes the entire optimal face.
    six = [4, 84, 85, 143, 146, 170]
    support = mask((4, 8, 11, 12, 15, 19, 23, 30, 34, 35, 38))
    check([i for i, r in enumerate(rows) if not r & ~support] == six, "induced rows")
    multipliers = (2, 1, 2, 2, 1, 3)
    for v in range(1, 39):
        y = sum(a for i, a in zip(six, multipliers) if rows[i] >> v & 1)
        check(0 <= y <= 5 and bool(y) == bool(support >> v & 1), "packing on six")
    w = {4: 1, 8: 1, 12: 3, 19: 2, 23: 2, 30: 2}
    check(
        sum(w.values()) == sum(multipliers) == 11
        and all(sum(w.get(v, 0) for v in bits(rows[i])) >= 5 for i in six),
        "six-row LP",
    )
    for i in six:
        check(
            any(
                all(rows[j] & mask(pair) for j in six if i != j)
                for pair in combinations(bits(support), 2)
            ),
            ("two hits", i),
        )
    form = tuple((support >> i) & 1 for i in range(1, 39))
    basis = extend((), active)
    check(len(basis) == len(extend(basis, [form])) == 37, "active span")
    check(cost(support) == 289584 < 3 * 99904, "strict separation")
    print("Six rows have LP 11/5 and force the pitch-three cut on all pitch-two optima")


def support_test(rows):
    # Row masks for residual families, vertex masks for exclusions.
    all_rows = (1 << len(rows)) - 1
    universe = (1 << 39) - 2
    at = [sum(1 << j for j, r in enumerate(rows) if r >> v & 1) for v in range(39)]
    avoid = {}
    for row in rows:
        for m in range(1, row.bit_count() + 1):
            for part in combinations(bits(row), m):
                left = all_rows
                for v in part:
                    left &= ~at[v]
                avoid[mask(part)] = left

    def visit(left, forbid, budget):
        if not left:
            yield 0
            return
        pack = left
        count = 0
        best = 8
        while pack:
            r = rows[(pack & -pack).bit_length() - 1] & ~forbid
            if not r:
                return
            count += 1
            if count > budget:
                return
            if r.bit_count() < best:
                best, branch = r.bit_count(), r
            pack &= avoid[r]
        for v in bits(branch):
            for m in visit(left & ~at[v], forbid, budget - 1):
                yield m | (1 << v)
            forbid |= 1 << v

    def holds(deleted):
        left = all_rows
        for v in bits(deleted):
            left &= ~at[v]
        return next(visit(left, 0, 12), None) is None

    check(holds(0), "full loss")
    covers = set(visit(all_rows, 0, 13))
    check(len(covers) == 8 and all(m.bit_count() == 13 for m in covers), "optimal covers")
    unused = universe
    for m in covers:
        unused &= ~m
    layer = {0}
    sizes = []
    for k in range(1, 6):
        candidates = {t | (1 << v) for t in layer for v in bits(unused & ~t)}
        layer = {
            t for t in candidates if all((t ^ (1 << v)) in layer for v in bits(t)) and holds(t)
        }
        sizes.append(len(layer))
        if k == 4:
            check(
                layer == {mask(r) for r in [(15, 30, 32, 35), (15, 30, 35, 38), (15, 32, 33, 35)]},
                ("deletions", layer),
            )
    check(sizes == [17, 90, 108, 3, 0], ("layers", sizes))
    critical = mask(
        (
            0,
            1,
            2,
            3,
            4,
            6,
            7,
            8,
            10,
            11,
            13,
            16,
            19,
            23,
            24,
            25,
            27,
            28,
            33,
            34,
            35,
            36,
            38,
            39,
            40,
            45,
            47,
            48,
            50,
            51,
            52,
            54,
            55,
            56,
            58,
            60,
            61,
            67,
            72,
            73,
            76,
            78,
            80,
            81,
            87,
            89,
            91,
            93,
            95,
            97,
            98,
            100,
            105,
            108,
            112,
            113,
            115,
            116,
            120,
            121,
            122,
            123,
            128,
            133,
            145,
            150,
            154,
            157,
            160,
            165,
            167,
            175,
        )
    )
    support = 0
    for i in bits(critical):
        support |= rows[i]
    check(support == universe ^ mask((15, 30, 32, 35)), "critical support")
    check(
        Counter(rows[i].bit_count() for i in bits(critical)) == {2: 1, 3: 6, 4: 29, 5: 36},
        "critical ranks",
    )
    check(next(visit(critical, 0, 12), None) is None, "critical bound")
    for i in bits(critical):
        witness = next(visit(critical ^ (1 << i), 0, 12), None)
        check(
            witness is not None
            and witness.bit_count() == 12
            and all(bool(rows[j] & witness) == (i != j) for j in bits(critical)),
            ("criticality", i),
        )
    print("72 inclusion-minimal constraints on 34 speeds force 13 hits")
    print("N=13: eight optimal covers, support deletion counts", sizes)


def main():
    shapes = catalogue()
    check_catalogue(shapes)
    short_check(shapes)
    rows = [mask(e) for e in clutter(13)]
    check(len(rows) == 195, "clutter size")
    pitch_two(rows)
    support_test(rows)


if __name__ == "__main__":
    main()
