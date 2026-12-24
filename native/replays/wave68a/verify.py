"""Wave 68A. Standalone integer certificates for both rank-one bounds."""

from functools import lru_cache
from math import gcd
from fractions import Fraction


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def bits(a):
    while a:
        e = a & -a
        yield e.bit_length() - 1
        a -= e


def mask(vertices):
    return sum(1 << i for i in set(vertices))


def clutter(n):
    rows = set()
    for v in range(1, 3 * n):
        for h in range(v):
            p = n * h + 1
            rows.add(
                tuple(
                    i
                    for i in range(1, 3 * n)
                    if min(i * p % (n * v), -i * p % (n * v)) < v
                )
            )
    kept = []
    for row in sorted(rows, key=lambda r: (len(r), r)):
        z = mask(row)
        if not any(r & ~z == 0 for r in kept):
            kept.append(z)
    return kept


# Denominator and (weight, multiplier denominator, row indices with repetitions).
SMALL = {
    2: (2, [(1, 1, 0), (1, 1, 1), (1, 1, 2)]),
    3: (2, [(2, 1, 0), (1, 1, 2), (1, 1, 4), (1, 1, 7)]),
    4: (
        5,
        [(4, 1, 0), (3, 1, 2), (3, 1, 3), (2, 1, 4), (2, 1, 7), (1, 1, 9), (1, 1, 16)],
    ),
    5: (
        6,
        [
            (5, 1, 0),
            (1, 1, 1),
            (4, 1, 2),
            (1, 1, 12),
            (1, 2, 1, 3, 13),
            (1, 2, 1, 3, 26),
            (2, 2, 3, 11, 17),
            (1, 2, 4, 12, 16),
            (1, 2, 10, 18, 28),
            (1, 2, 14, 21, 24),
        ],
    ),
    6: (
        144,
        [
            (136, 1, 0),
            (36, 1, 1),
            (82, 1, 2),
            (4, 1, 3),
            (12, 1, 12),
            (26, 1, 14),
            (24, 2, 1, 3, 34),
            (18, 2, 4, 5, 12),
            (2, 2, 10, 13, 14),
            (8, 2, 11, 14, 25),
            (8, 2, 11, 29, 31),
            (8, 2, 13, 14, 17),
            (6, 2, 13, 18, 36),
            (32, 2, 13, 27, 36),
            (14, 2, 18, 27, 32),
            (62, 2, 3, 11, 15, 21, 36),
        ],
    ),
    7: (
        86,
        [
            (59, 1, 0),
            (46, 1, 3),
            (7, 2, 2, 10, 14),
            (11, 2, 10, 11, 18),
            (5, 2, 13, 14, 44),
            (6, 2, 15, 21, 25),
            (1, 2, 17, 18, 27),
            (13, 2, 17, 18, 28),
            (7, 2, 18, 21, 45),
            (2, 2, 1, 10, 15, 18, 29),
            (7, 2, 16, 18, 21, 23, 38),
            (31, 2, 1, 4, 24, 25, 38),
            (3, 1, 25),
            (2, 2, 1, 3, 4, 14, 21, 39, 47),
            (3, 2, 1, 2, 13, 18, 18, 27, 45),
            (4, 3, 0, 0, 9, 17, 18, 26, 27),
            (7, 3, 3, 13, 14, 38, 41, 41, 44),
            (14, 3, 4, 6, 6, 10, 11, 18, 18, 25, 25, 25),
            (16, 3, 0, 0, 0, 3, 3, 1, 1, 7, 12, 15, 19, 25, 25),
        ],
    ),
}


def small():
    for n, (den, terms) in SMALL.items():
        rows = clutter(n)
        load = [0] * (3 * n)
        value = 0
        for mass, q, *f in terms:
            check(mass > 0 and q > 0 and (n > 4 or q == 1), "dual sign")
            value += mass * ((len(f) + q - 1) // q)
            for v in range(1, 3 * n):
                load[v] += mass * ((sum((rows[i] >> v) & 1 for i in f) + q - 1) // q)
        check(max(load) <= den and value > den * (n - 1), (n, value, load))
        print("N", n, "packing", Fraction(value, den))


# Vertex 0 is unused.
w = (
    0,
    2,
    3,
    2,
    3,
    2,
    3,
    2,
    2,
    2,
    3,
    2,
    2,
    2,
    2,
    1,
    2,
    1,
    2,
    2,
    3,
    1,
    3,
    2,
    3,
    2,
    4,
    1,
    1,
    1,
    1,
    1,
    1,
    2,
    1,
    1,
    2,
    1,
    1,
)


def cost(a):
    return sum(w[i] for i in bits(a))


def project():
    rows = clutter(13)
    p, q = 1 << 13, 1 << 26
    check(len(rows) == 195 and rows[0] == p | q and cost(p | q) == 6, "pair")
    check(sum(w) == 72 and min(w[1:]) > 0 and len(w) == 39, "grid")
    ordinary = set(rows[1:])
    joins = {(x | y) & ~(p | q) for x in ordinary if x & p for y in ordinary if y & q}
    reduced = {
        z for z in joins if not any(t != z and t & ~z == 0 for t in ordinary | joins)
    }
    result = sorted(ordinary | reduced, key=lambda r: (cost(r), r.bit_count(), r))
    check(min(map(cost, result)) == 7, "projected minimum")
    return result


# Fractional covers of the residual instances. Entries are scaled by the first field.
RESIDUAL = [
    (2, {1: 1, 3: 1, 7: 1, 15: 1, 16: 1, 21: 1, 31: 1, 32: 1}),
    (2, {2: 1, 3: 1, 7: 1, 14: 1, 16: 1, 29: 1, 31: 1, 32: 1}),
    (2, {2: 2, 14: 1, 16: 1, 21: 1, 24: 1, 29: 1, 31: 1}),
    (2, {1: 1, 2: 1, 7: 1, 8: 1, 13: 1, 14: 1, 16: 1, 17: 1}),
    (2, {4: 1, 5: 1, 7: 1, 8: 1, 9: 1, 14: 1, 16: 1, 29: 1}),
    (2, {4: 1, 8: 1, 14: 1, 16: 1, 29: 1, 32: 1, 34: 1, 38: 1}),
    (2, {5: 1, 11: 1, 14: 1, 17: 1, 21: 1, 25: 1, 29: 1, 33: 1}),
    (2, {5: 1, 7: 1, 9: 1, 16: 1, 24: 1, 25: 1, 29: 1, 36: 1}),
    (2, {2: 1, 7: 1, 15: 1, 22: 1, 23: 1, 28: 1, 31: 1, 37: 1}),
    (2, {16: 2, 21: 1, 22: 1, 28: 1, 29: 1, 30: 2}),
    (3, {1: 1, 2: 1, 4: 1, 7: 2, 8: 1, 15: 1, 23: 1, 25: 1, 29: 1, 31: 1, 37: 1}),
    (2, {4: 1, 15: 1, 16: 1, 30: 1, 31: 1, 32: 1, 37: 1, 38: 1}),
    (2, {2: 1, 4: 1, 7: 2, 8: 1, 15: 1, 16: 1, 38: 1}),
    (2, {1: 1, 2: 1, 4: 1, 7: 1, 8: 1, 15: 1, 21: 1, 23: 1}),
    (6, {1:1, 2:3, 3:2, 4:2, 8:3, 13:2, 14:2, 15:2, 16:2, 30:1, 31:1, 34:1, 37:1}),
    (10, {4:5, 7:6, 12:5, 13:3, 16:3, 17:1, 21:3, 25:1, 29:3, 32:3, 34:1, 37:1}),
    (16, {1:2, 2:2, 13:7, 14:7, 15:1, 16:7, 23:6, 28:3, 29:3, 30:3, 31:3, 34:6, 37:6, 38:6}),
    (16, {1:2, 2:2, 13:7, 14:7, 15:1, 16:7, 23:6, 28:3, 29:3, 30:3, 31:3, 37:6, 38:6}),
    (6, {2:3, 8:1, 9:4, 15:3, 16:1, 23:2, 25:1, 29:1, 31:2, 37:3}),
]


def finite(k):
    rows = project()
    members = [list(bits(r)) for r in rows]
    incident = [mask(j for j, r in enumerate(rows) if (r >> i) & 1) for i in range(39)]
    n = sum(cost(r) <= 12 - k for r in rows)
    cheap = (1 << n) - 1
    extra = []
    calls = count = exceptions = 0

    @lru_cache(maxsize=150000)
    def hit(s):
        """Return a minimum-cardinality transversal of the indexed rows s."""
        if not s:
            return 0
        best = 0
        price = 100
        for i in members[(s & -s).bit_length() - 1]:
            rest = s & ~incident[i]
            if not rest:
                return 1 << i
            if price == 2:
                continue
            h = hit(rest)
            if h.bit_count() + 1 < price:
                price = h.bit_count() + 1
                best = h | 1 << i
        return best

    def cover(s, b):
        if b < 0:
            return -1
        if not s:
            return 0
        if b < 1:
            return -1
        h = hit(s)
        if h.bit_count() > b:
            return -1
        if not any(h >> i & 1 for i in extra):
            return h
        for i in members[(s & -s).bit_length() - 1]:
            u = cover(s & ~incident[i], b - 1 - extra.count(i))
            if u >= 0:
                return u | 1 << i
        return -1

    def lift(s, b, ban):
        """Test all capacity increases that can invalidate the current cover."""
        nonlocal calls, exceptions
        calls += 1
        h = cover(s, k - 1) if extra else hit(s)
        if h < 0 or h.bit_count() >= k:
            check(b == 0 and k == 5, ("unresolved", k, s, extra, b))
            exceptions += 1
            for d, x in RESIDUAL:
                if (
                    d <= 0
                    or min(x.values()) < 0
                    or sum(x.values()) + sum(x.get(i, 0) for i in extra) > d * (k - 1)
                ):
                    continue
                if all(sum(x.get(i, 0) for i in members[j]) >= d for j in bits(s)):
                    return
            raise ValueError(("missing cover", s, extra))
        if not extra and b < k - h.bit_count():
            return
        h &= ~ban
        while h:
            e = h & -h
            h -= e
            i = e.bit_length() - 1
            target = 2 + extra.count(i)
            if (
                w[i] <= b
                and (s & incident[i]).bit_count() >= target
                and (k != 5 or (s & cheap & incident[i]).bit_count() >= target)
            ):
                extra.append(i)
                lift(s, b - w[i], ban)
                extra.pop()
            ban |= e

    # Three tables indexed by 13 bits of the support. Return induced rows
    # and the outside weight in each cheap row (one five-bit field per row).
    def tables(start):
        live = [(1 << len(rows)) - 1]
        weights = [0]
        for i in range(start, start + 13):
            live += [m & ~incident[i] for m in live]
            v = w[i] * sum(1 << (5 * j) for j in bits(incident[i] & cheap))
            weights += [m + v for m in weights]
        return live[::-1], weights[::-1]

    (lo, u), (mid, v), (hi, z) = map(tables, [0, 13, 26])

    def induced(a):
        return lo[a & 8191] & mid[(a >> 13) & 8191] & hi[a >> 26]

    unit = sum(1 << (5 * j) for j in range(n))
    guard = unit << 4
    head = [(1 << j) - 1 for j in range(n)]
    index = {1 << (5 * j): j for j in range(n)}
    tails = [(0, 0)]
    for i in range(1, 39):
        tails += [(a | 1 << i, b + w[i]) for a, b in tails if b + w[i] < 6 - k]
    tails.pop(0)

    def visit(a, s, start, b):
        nonlocal count
        count += 1
        lift(s, b, 0)
        if b < 1:
            return
        for x, price in tails:
            if price > b or x & a:
                continue
            y = induced(a | x)
            if (y & cheap) == (s & cheap) and all(y & incident[i] for i in bits(x)):
                lift(y, b - price, 0)
        total = u[a & 8191] + v[(a >> 13) & 8191] + z[a >> 26]
        # High bit set exactly for fields 1 <= outside weight <= b.
        candidates = (
            (guard + min(b, 14) * unit - total) & (total + guard - unit) & guard
        ) >> (5 * start + 4)
        while candidates:
            e = candidates & -candidates
            candidates -= e
            j = start + index[e]
            m = a | rows[j]
            new = induced(m)
            if (new & ~s) & head[j]:
                continue
            visit(m, new, j + 1, b - ((total >> (5 * j)) & 31))

    visit(0, 0, 0, 6 * k - 1)
    expected = {
        2: (216, 718, 785, 0),
        3: (164, 57326, 77056, 0),
        4: (115, 1843671, 3371442, 0),
        5: (52, 2098225, 6256928, 19),
    }
    check(
        (n, count, calls, exceptions) == expected[k], (k, n, count, calls, exceptions)
    )
    print(
        "N 13, RHS",
        k,
        "cheap rows, unions, capacity nodes, fractional leaves",
        expected[k],
    )
    hit.cache_clear()


# Entry = ((p,q,h), decimal codes 10*i+j). 01 is written as 1.
SHAPES = (
    ((0, 0, 0), (10, 20, 30)),  # 0
    ((0, 0, 0), (10, 20, 30, 40)),  # 1
    ((3, 3, 1), (1, 10, 11, 12, 22)),  # 2
    ((-1, 1, -1), (1, 2, 10, 11, 12)),  # 3
    ((2, 1, 1), (1, 10, 11, 12, 22)),  # 4
    ((3, 1, 1), (1, 10, 11, 21)),  # 5
    ((-1, 1, -1), (1, 10, 11, 21)),  # 6
    ((-1, 1, -1), (1, 10, 11, 20, 21)),  # 7
    ((-1, 1, -1), (1, 10, 20, 30)),  # 8
    ((5, 3, 1), (1, 10, 11, 21)),  # 9
    ((5, 3, 1), (1, 10, 11, 12, 21)),  # 10
    ((-1, 1, -1), (1, 10, 11, 20, 30)),  # 11
    ((5, 2, 1), (1, 10, 11, 21, 31)),  # 12
    ((3, 1, 1), (1, 10, 11, 21, 22)),  # 13
    ((5, 2, 1), (1, 10, 11, 20, 21)),  # 14
    ((3, 3, 1), (1, 2, 10, 11, 12)),  # 15
    ((2, 2, 1), (1, 2, 10, 11, 12)),  # 16
    ((5, 1, 1), (1, 10, 11, 20, 21)),  # 17
)
# (a,b,shape,r,s,weight)
SINGLES = (
    (0, 0, 0, -1, -1, 333333),
    (1, 0, 0, -1, -1, 217070),
    (2, 0, 0, -1, -1, 424651),
    (3, 0, 0, -1, -1, 500030),
    (11, 0, 1, -1, -1, 105688),
    (12, 0, 0, -1, -1, 895801),
    (13, 0, 0, -1, -1, 932287),
    (14, 0, 0, -1, -1, 828346),
    (15, 0, 0, -1, -1, 808356),
    (0, 16, 2, 1, 3, 15652),
    (0, 16, 2, 4, 3, 27602),
    (0, 16, 2, 5, 3, 30527),
    (0, 16, 3, 1, 1, 4003),
    (0, 16, 3, 1, 2, 1315),
    (0, 16, 3, 1, 4, 44802),
    (0, 16, 3, 1, 5, 35633),
    (0, 16, 3, 2, 5, 44985),
    (0, 16, 3, 3, 1, 17572),
    (0, 16, 3, 3, 5, 37983),
    (0, 16, 3, 4, 1, 27654),
    (0, 16, 3, 5, 4, 80583),
    (0, 17, 3, 2, 5, 10569),
    (0, 17, 3, 4, 1, 298),
    (1, 16, 2, 1, 0, 14943),
    (1, 16, 2, 5, 0, 8654),
    (1, 16, 3, 1, 2, 23289),
    (1, 17, 2, 3, 4, 26269),
    (1, 17, 2, 5, 0, 1360),
    (1, 17, 3, 0, 5, 19377),
    (1, 17, 3, 1, 3, 343),
    (1, 17, 3, 1, 5, 37629),
    (1, 17, 3, 3, 1, 33792),
    (1, 17, 3, 4, 3, 1452),
    (1, 17, 3, 5, 1, 57675),
    (1, 17, 3, 5, 3, 9413),
    (1, 18, 4, 1, 0, 46620),
    (1, 18, 4, 3, 1, 14870),
    (1, 18, 4, 5, 3, 43389),
    (1, 18, 3, 2, 1, 46542),
    (1, 19, 3, 2, 1, 28390),
    (1, 19, 3, 4, 5, 4179),
    (1, 23, 5, 4, 3, 66916),
    (1, 29, 6, 4, 5, 2384),
    (2, 16, 2, 5, 3, 1247),
    (2, 16, 3, 1, 2, 57692),
    (2, 16, 3, 3, 4, 9952),
    (2, 16, 3, 5, 1, 17316),
    (2, 17, 4, 3, 2, 30383),
    (2, 17, 4, 5, 0, 4093),
    (2, 17, 3, 1, 2, 38198),
    (2, 17, 3, 2, 5, 322),
    (2, 17, 3, 5, 4, 73233),
    (2, 18, 4, 0, 5, 4157),
    (2, 18, 4, 2, 3, 45610),
    (2, 18, 4, 4, 1, 10868),
    (2, 18, 4, 4, 3, 18433),
    (2, 18, 3, 2, 1, 13779),
    (2, 18, 3, 4, 5, 30411),
    (3, 21, 3, 1, 0, 7489),
    (3, 21, 3, 1, 2, 58204),
    (3, 21, 3, 2, 1, 22186),
    (3, 21, 3, 2, 3, 13991),
    (3, 21, 3, 3, 2, 36178),
    (3, 21, 3, 4, 5, 36178),
    (3, 21, 3, 5, 0, 6502),
    (3, 21, 3, 5, 4, 62522),
    (3, 39, 7, 0, 5, 10971),
    (3, 39, 7, 2, 1, 2269),
    (3, 39, 7, 2, 3, 291),
    (3, 39, 7, 2, 5, 8410),
    (3, 39, 7, 4, 5, 10971),
    (3, 46, 8, 1, 4, 10971),
    (3, 46, 8, 3, 2, 10971),
    (3, 47, 8, 5, 2, 10971),
    (4, 16, 3, 1, 2, 38408),
    (4, 16, 3, 5, 4, 5012),
    (4, 17, 4, 1, 0, 54191),
    (4, 17, 4, 1, 3, 416),
    (4, 17, 4, 3, 1, 15854),
    (4, 17, 4, 3, 2, 22365),
    (4, 17, 4, 3, 4, 2204),
    (4, 17, 4, 3, 5, 6180),
    (4, 17, 4, 5, 0, 65958),
    (4, 17, 4, 5, 3, 16856),
    (4, 17, 3, 5, 4, 15083),
    (4, 20, 3, 0, 1, 33072),
    (4, 20, 3, 0, 5, 12775),
    (4, 20, 3, 1, 5, 3163),
    (4, 20, 3, 3, 2, 59847),
    (4, 20, 3, 3, 4, 10171),
    (4, 20, 3, 5, 4, 36021),
    (4, 22, 9, 1, 1, 582),
    (4, 23, 9, 2, 1, 38074),
    (4, 23, 9, 4, 5, 35744),
    (4, 24, 6, 1, 1, 28566),
    (4, 24, 6, 1, 5, 17768),
    (4, 24, 6, 2, 5, 53611),
    (4, 24, 6, 4, 1, 25695),
    (4, 24, 6, 4, 3, 27205),
    (4, 24, 6, 5, 1, 10288),
    (4, 24, 6, 5, 5, 13241),
    (4, 36, 7, 3, 4, 4157),
    (4, 36, 7, 5, 4, 582),
    (4, 37, 7, 0, 5, 13864),
    (4, 37, 7, 1, 0, 3622),
    (4, 37, 7, 2, 5, 4205),
    (4, 37, 7, 3, 1, 5146),
    (4, 37, 7, 3, 5, 937),
    (4, 37, 7, 4, 1, 7245),
    (4, 46, 8, 1, 2, 3622),
    (4, 46, 8, 3, 2, 761),
    (4, 46, 8, 3, 4, 2861),
    (4, 46, 8, 5, 4, 1280),
    (4, 47, 8, 5, 2, 2341),
    (5, 20, 3, 3, 4, 32067),
    (5, 22, 9, 0, 5, 29880),
    (5, 22, 9, 1, 4, 40764),
    (5, 22, 9, 3, 2, 27742),
    (5, 22, 9, 3, 4, 36100),
    (5, 22, 9, 5, 2, 44158),
    (5, 23, 9, 1, 4, 19017),
    (5, 23, 9, 3, 2, 4744),
    (5, 23, 9, 5, 2, 26617),
    (5, 34, 7, 1, 0, 38169),
    (5, 34, 7, 2, 3, 32436),
    (5, 34, 7, 4, 3, 41054),
    (5, 34, 7, 5, 3, 7926),
    (5, 35, 7, 0, 1, 14328),
    (5, 35, 7, 0, 5, 15504),
    (5, 35, 7, 1, 0, 20340),
    (5, 35, 7, 1, 3, 19766),
    (5, 35, 7, 2, 3, 63454),
    (5, 35, 7, 3, 1, 12218),
    (5, 35, 7, 4, 3, 54837),
    (5, 35, 7, 5, 0, 70350),
    (5, 44, 8, 1, 3, 6620),
    (5, 44, 8, 1, 4, 10994),
    (5, 44, 8, 3, 2, 478),
    (5, 44, 8, 3, 4, 17136),
    (5, 44, 8, 5, 1, 6469),
    (5, 44, 8, 5, 4, 11145),
    (6, 18, 3, 3, 2, 34795),
    (6, 18, 3, 3, 4, 51852),
    (6, 18, 3, 5, 4, 29076),
    (6, 19, 10, 2, 3, 9076),
    (6, 19, 10, 4, 5, 20843),
    (6, 19, 3, 5, 4, 19029),
    (6, 22, 9, 1, 0, 80248),
    (6, 22, 9, 1, 2, 36177),
    (6, 22, 9, 1, 5, 7173),
    (6, 22, 9, 2, 3, 53285),
    (6, 22, 9, 4, 5, 44849),
    (6, 22, 9, 5, 0, 62139),
    (6, 22, 9, 5, 4, 3552),
    (6, 23, 9, 1, 0, 27742),
    (6, 23, 9, 5, 0, 42873),
    (6, 32, 7, 0, 1, 266),
    (6, 32, 7, 0, 5, 1314),
    (6, 32, 7, 1, 0, 6663),
    (6, 32, 7, 2, 3, 9994),
    (6, 32, 7, 3, 2, 1581),
    (6, 32, 7, 4, 3, 6663),
    (6, 32, 7, 5, 0, 9994),
    (7, 15, 4, 1, 0, 11640),
    (7, 15, 4, 3, 1, 16615),
    (7, 15, 4, 3, 2, 17614),
    (7, 15, 4, 3, 4, 1345),
    (7, 15, 4, 3, 5, 14283),
    (7, 15, 4, 5, 0, 5973),
    (7, 15, 4, 5, 4, 16269),
    (7, 18, 10, 2, 1, 14188),
    (7, 18, 10, 4, 5, 9100),
    (7, 19, 10, 0, 1, 1581),
    (7, 19, 10, 2, 1, 49065),
    (7, 19, 10, 2, 3, 9103),
    (7, 19, 10, 4, 3, 24902),
    (7, 19, 10, 4, 5, 38353),
    (7, 19, 10, 5, 1, 7245),
    (7, 19, 3, 1, 2, 9774),
    (7, 19, 3, 3, 4, 38370),
    (7, 23, 9, 1, 0, 23165),
    (7, 23, 9, 1, 2, 105707),
    (7, 23, 9, 1, 3, 16377),
    (7, 23, 9, 5, 0, 48606),
    (7, 23, 9, 5, 4, 85239),
    (8, 14, 4, 1, 0, 17614),
    (8, 14, 4, 1, 2, 17614),
    (8, 14, 4, 1, 3, 218),
    (8, 14, 4, 3, 1, 6620),
    (8, 14, 4, 3, 4, 17614),
    (8, 14, 4, 5, 3, 6111),
    (8, 17, 10, 0, 5, 21193),
    (8, 17, 10, 2, 3, 64642),
    (8, 17, 3, 1, 0, 14541),
    (8, 17, 3, 1, 2, 6428),
    (8, 17, 3, 3, 2, 23329),
    (8, 17, 3, 3, 4, 23558),
    (8, 18, 10, 0, 1, 3357),
    (8, 18, 10, 0, 5, 48770),
    (8, 18, 10, 1, 2, 35576),
    (8, 18, 10, 2, 1, 31466),
    (8, 18, 10, 3, 2, 16064),
    (8, 18, 10, 4, 3, 18742),
    (8, 18, 10, 4, 5, 51718),
    (8, 18, 10, 5, 0, 52741),
    (8, 18, 10, 5, 4, 8539),
    (8, 20, 9, 1, 0, 40598),
    (8, 20, 9, 1, 2, 23703),
    (8, 20, 9, 1, 4, 665),
    (8, 20, 9, 2, 1, 53608),
    (8, 20, 9, 4, 5, 82296),
    (8, 20, 9, 5, 0, 69400),
    (8, 20, 9, 5, 2, 18128),
    (8, 29, 7, 0, 1, 8704),
    (8, 29, 7, 2, 3, 9703),
    (8, 29, 7, 4, 3, 9703),
    (8, 32, 11, 1, 1, 9703),
    (8, 32, 11, 5, 5, 2041),
    (9, 11, 4, 1, 0, 4681),
    (9, 11, 4, 1, 4, 1378),
    (9, 11, 4, 3, 2, 13617),
    (9, 11, 4, 3, 4, 45759),
    (9, 11, 4, 5, 0, 3774),
    (9, 11, 4, 5, 5, 10247),
    (9, 13, 4, 1, 0, 2041),
    (9, 13, 4, 1, 2, 1345),
    (9, 13, 4, 3, 1, 291),
    (9, 13, 4, 3, 2, 1695),
    (9, 16, 12, 0, 1, 3513),
    (9, 16, 12, 0, 5, 2131),
    (9, 16, 12, 2, 1, 146),
    (9, 17, 10, 4, 5, 19695),
    (9, 20, 9, 4, 3, 18926),
    (9, 20, 9, 5, 0, 20818),
    (9, 21, 9, 0, 1, 34830),
    (9, 21, 9, 0, 5, 17993),
    (9, 21, 9, 1, 0, 85651),
    (9, 21, 9, 2, 1, 40351),
    (9, 21, 9, 2, 3, 58793),
    (9, 21, 9, 4, 3, 26247),
    (9, 21, 9, 4, 5, 22692),
    (9, 21, 9, 5, 0, 65032),
    (9, 23, 7, 0, 5, 10994),
    (9, 23, 7, 1, 3, 8223),
    (9, 23, 7, 1, 5, 53553),
    (9, 23, 7, 2, 1, 60130),
    (9, 23, 7, 4, 3, 22953),
    (9, 23, 7, 4, 5, 51946),
    (9, 23, 7, 5, 1, 9685),
    (9, 23, 7, 5, 3, 15321),
    (9, 25, 7, 1, 5, 2128),
    (9, 25, 7, 5, 1, 27460),
    (9, 32, 11, 1, 1, 7662),
    (9, 32, 11, 5, 5, 7662),
    (10, 11, 13, 1, 3, 1751),
    (10, 11, 13, 3, 1, 11949),
    (10, 11, 13, 3, 5, 34947),
    (10, 11, 13, 5, 5, 17706),
    (10, 16, 10, 1, 0, 80468),
    (10, 16, 10, 2, 3, 5588),
    (10, 16, 10, 4, 3, 27483),
    (10, 16, 10, 5, 0, 36079),
    (10, 16, 3, 0, 1, 51505),
    (10, 19, 9, 1, 0, 3538),
    (10, 19, 9, 1, 2, 19678),
    (10, 19, 9, 3, 2, 15807),
    (10, 19, 9, 5, 0, 10033),
    (10, 20, 9, 1, 0, 15896),
    (10, 20, 9, 5, 0, 17961),
    (10, 22, 7, 0, 5, 1990),
    (10, 22, 7, 1, 3, 10702),
    (10, 22, 7, 1, 5, 25969),
    (10, 22, 7, 2, 1, 30955),
    (10, 22, 7, 2, 3, 34230),
    (10, 22, 7, 4, 3, 43292),
    (10, 22, 7, 5, 1, 73140),
    (10, 29, 11, 3, 1, 1990),
    (10, 29, 11, 5, 5, 2041),
    (11, 19, 9, 0, 1, 20761),
    (11, 19, 9, 1, 0, 61247),
    (11, 19, 9, 1, 2, 19480),
    (11, 19, 9, 1, 3, 1828),
    (11, 19, 9, 1, 4, 10868),
    (11, 19, 9, 1, 5, 35229),
    (11, 19, 9, 3, 1, 17023),
    (11, 19, 9, 3, 5, 25972),
    (11, 19, 9, 4, 5, 4237),
    (11, 19, 9, 5, 0, 24542),
    (11, 19, 9, 5, 3, 7258),
    (11, 19, 9, 5, 4, 13764),
    (11, 20, 14, 2, 1, 13663),
    (11, 20, 14, 4, 5, 1785),
    (11, 21, 7, 0, 5, 2606),
    (11, 23, 7, 0, 1, 4057),
    (11, 23, 7, 1, 5, 1785),
    (11, 23, 7, 2, 3, 19259),
    (11, 23, 7, 5, 1, 18597),
    (11, 27, 11, 5, 5, 10994),
    (12, 20, 7, 0, 1, 8413),
    (12, 46, 8, 0, 5, 7371),
    (12, 46, 8, 5, 2, 9703),
    (12, 47, 8, 2, 5, 7371),
    (12, 47, 8, 3, 1, 6081),
    (12, 47, 8, 4, 1, 7371),
    (13, 19, 7, 4, 5, 248),
    (13, 19, 7, 5, 1, 291),
    (13, 46, 8, 5, 4, 999),
    (13, 47, 8, 0, 1, 7662),
    (13, 47, 8, 2, 5, 1581),
    (13, 47, 8, 3, 5, 4330),
    (13, 47, 8, 4, 5, 1042),
    (14, 32, 11, 1, 1, 14325),
    (14, 32, 11, 2, 5, 10994),
    (14, 32, 11, 3, 1, 10553),
    (14, 32, 11, 3, 5, 440),
    (14, 32, 11, 5, 3, 1990),
    (14, 32, 11, 5, 5, 11335),
    (14, 46, 8, 0, 1, 6206),
    (14, 47, 8, 0, 5, 4787),
    (15, 46, 8, 1, 5, 2650),
    (15, 46, 8, 3, 4, 14325),
    (15, 47, 8, 0, 1, 14325),
    (15, 47, 8, 1, 5, 12674),
    (15, 47, 8, 2, 1, 6663),
    (15, 47, 8, 4, 1, 6663),
)
# (rho,weight, five (a,b,shape) descriptors)
CYCLES = (
    (3, 1042, ((4, 22, 9), (6, 22, 9), (8, 20, 9), (8, 16, 3), (10, 16, 3))),
    (2, 3331, ((9, 17, 10), (9, 17, 3), (15, 19, 11), (11, 19, 9), (11, 13, 10))),
    (2, 3331, ((5, 23, 9), (9, 15, 10), (9, 15, 15), (11, 19, 9), (11, 17, 3))),
    (1, 7662, ((12, 0, 0), (6, 24, 6), (15, 0, 0), (14, 15, 10), (12, 20, 7))),
    (0, 3331, ((13, 0, 0), (9, 13, 16), (9, 25, 7), (11, 17, 3), (11, 17, 10))),
    (0, 7662, ((13, 0, 0), (1, 25, 6), (9, 25, 7), (11, 17, 3), (11, 17, 10))),
    (1, 999, ((0, 24, 6), (6, 24, 6), (10, 16, 10), (10, 16, 3), (12, 20, 7))),
    (1, 8704, ((12, 0, 0), (0, 24, 6), (8, 24, 7), (10, 16, 3), (10, 16, 10))),
    (4, 6663, ((13, 0, 0), (1, 19, 3), (3, 19, 3), (3, 21, 3), (11, 13, 15))),
    (3, 999, ((14, 0, 0), (8, 20, 9), (4, 20, 3), (4, 22, 9), (10, 16, 3))),
    (2, 3331, ((14, 0, 0), (12, 15, 10), (12, 15, 17), (3, 21, 3), (14, 17, 17))),
    (4, 3331, ((1, 17, 3), (1, 19, 3), (7, 19, 3), (11, 13, 15), (11, 13, 10))),
    (3, 6620, ((4, 16, 3), (10, 22, 7), (6, 22, 9), (11, 14, 15), (11, 14, 10))),
    (5, 7662, ((12, 0, 0), (10, 14, 10), (14, 15, 10), (15, 0, 0), (12, 18, 9))),
    (3, 7662, ((4, 20, 3), (8, 32, 11), (8, 24, 7), (12, 14, 10), (12, 14, 17))),
    (2, 7662, ((14, 0, 0), (5, 23, 9), (7, 23, 9), (15, 47, 8), (14, 15, 10))),
)


def shape(a, b, tag):
    """Prove containment along the open unit segment with positive transverse perturbation."""
    (p, q, h), codes = SHAPES[tag]
    pairs = [divmod(c, 10) for c in codes]
    check(
        0 <= a < 16 and all(i * (a + 1) + j * (b + 1) <= 48 for i, j in pairs),
        "bin range",
    )
    if b == 0:
        m = len(pairs)
        check(pairs == [(i, 0) for i in range(1, m + 1)] and m in (3, 4), "ray")
        check((m + 1) * a >= 48 or m * (a + 1) <= 16 * (m - 2), "ray test")
        return pairs
    check(a < b < 48 and h in (-1, 1), "mixed")

    # Each affine form is stored as its two endpoint values and E derivative.
    def positive(form, strict=False):
        left, right, derivative = form
        return min(left, right) >= 0 and (
            left + right > 0 or derivative > 0 or (not strict and derivative == 0)
        )

    def form(i, j, k):
        return (i * a + j * b + k, i * (a + 1) + j * (b + 1) + k, j)

    for f in (
        form(p, q, 0),
        form(h, 0, 16 * q),
        form(0, -h, 16 * p),
        form(p - h, q, -16 * q),
        form(p, q + h, -16 * p),
    ):
        check(positive(f, True), ("phase", a, b, tag, f))
    check(positive(form(h - p, -h - q, 16 * (p + q))), "sum")
    for i in range(6):
        for j in range(4):
            if not i + j or (i, j) in pairs:
                continue
            check(
                positive(form(i, j, -48))
                or any(
                    positive(
                        form(
                            sign * h * i - p,
                            sign * h * j - q,
                            sign * 16 * (i * q - j * p),
                        )
                    )
                    for sign in (-1, 1)
                ),
                ("uncovered hit", a, b, tag, i, j),
            )
    return pairs


def packing():
    scale = 10**6
    load = [[Fraction(0) for _ in range(36)] for _ in range(48)]

    def add(u, l, mod, r, mass):
        check(
            0 <= u < u + l <= 48 and 36 % mod == 0 and mass > 0,
            "load domain",
        )
        for v in range(u, u + l):
            for j in range(r % mod, 36, mod):
                load[v][j] += mass

    base = boost = 0
    for a, b, tag, r, s, wgt in SINGLES:
        base += wgt
        if b:
            check(0 <= r < 6 and 0 <= s < 6 and gcd(r, s, 6) == 1, "residues")
        for i, j in shape(a, b, tag):
            u, l = i * a + j * b, i + j
            if b:
                g = gcd(i, j)
                # Twelve offsets modulo 72, all congruent to s-r modulo 6.
                check(72 % (6 * l) == 0, "offset period")
                for z in range(6 * l):
                    multiplicity = sum(
                        (l * r + j * (s - r + 6 * k) - z) % (6 * l) == 0
                        for k in range(12)
                    )
                    check(
                        multiplicity * l
                        == (12 * g if (z - i * r - j * s) % (6 * g) == 0 else 0),
                        "offset distribution",
                    )
                add(u, l, 6 * g, i * r + j * s, Fraction(6 * g * wgt, l))
            else:
                add(u, l, i, 0, wgt)

    for rho, wgt, group in CYCLES:
        check(0 <= rho < 6 and len(group) == 5, "cycle")
        boost += wgt
        sets = []
        for a, b, tag in group:
            if b:
                delta = b - a
                check(delta > 0 and gcd(a + rho, delta, 6) == 1, "cycle congruence")
                for prime in (2, 3):
                    while delta % prime == 0:
                        delta //= prime
                check(delta == 1, "smooth difference")
            sets.append({(i * a + j * b, i + j) for i, j in shape(a, b, tag)})
        for i in range(5):
            for j in range(i):
                check(
                    bool(sets[i] & sets[j]) == ((i - j) % 5 in (1, 4)),
                    "intersection graph",
                )
        for u, l in set.union(*sets):
            add(u, l, 6 * l, u + l * rho, 6 * wgt)

    peak = max(map(max, load))
    value = Fraction(base + 3 * boost, 16 * scale)
    check(peak <= scale and value == Fraction(12008071, 16000000), "packing")
    check(2 * base + 5 * boost < 24 * scale < 2 * base + 6 * boost, "rounding gain")
    print(
        "Asymptotic packing", value, "base", base, "cycle weight", boost, "peak", peak
    )


def separation():
    """The last cycle admits a simultaneous pitch-two point on many copies."""
    rho, _, group = CYCLES[-1]
    slots = {(i * a + j * b, i + j) for a, b, tag in group for i, j in shape(a, b, tag)}
    marks = [(14, 1), (28, 2), (23, 1), (30, 2), (15, 1)]
    check(rho == 2 and len(slots) == 15 and set(marks) <= slots, "marked cycle")
    check(
        all(1 <= l <= 3 for _, l in slots)
        and all(100 * j < 90 * (j + 1) for j in range(1, 9)),
        "intervals",
    )

    def lin(v, w, i, j):
        return (i * v[0] + j * w[0], i * v[1] + j * w[1])

    patterns = set()
    for v in slots:
        ray = frozenset(lin(v, v, i, 0) for i in range(1, 4))
        patterns.add(ray)
        for w in slots:
            # Two speeds in a mixed basis are coprime. Include equal labels too.
            if v > w:
                continue
            patterns.add(ray | {w})
            for i, j in ((0, 2), (1, 2), (2, 0), (2, 1)):
                patterns.add(frozenset((v, w, lin(v, w, 1, 1), lin(v, w, i, j))))
    allowed = {frozenset((marks[i - 1], marks[i])) for i in range(5)}
    for pattern in patterns:
        if pattern <= slots:
            marked = pattern.intersection(marks)
            check(len(marked) >= 3 or marked in allowed, ("pitch two", pattern, marked))
    print("Simultaneous pitch-two witness on the last cycle verified")


if __name__ == "__main__":
    small()
    packing()
    separation()
    for rhs in range(2, 6):
        finite(rhs)
