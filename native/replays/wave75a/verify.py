"""Wave 75A. Farey cells and projected search adapted from Wave 74A."""

from itertools import product
from multiprocessing import Pool
from fractions import Fraction
from functools import lru_cache


def gcd(a, b, *rest):
    while b:
        a, b = b, a % b
    return gcd(abs(a), *rest) if rest else abs(a)


def check(ok, detail):
    if not ok:
        raise AssertionError(detail)


def bits(a):
    while a:
        e = a & -a
        yield e.bit_length() - 1
        a -= e


def mask(vertices):
    return sum(1 << i for i in set(vertices))


@lru_cache(None)
def clutter(size, n):
    rows = set()
    for v in range(1, size):
        for h in range(v):
            p = n * h + 1
            rows.add(
                tuple(
                    i
                    for i in range(1, size)
                    if min(i * p % (n * v), -i * p % (n * v)) < v
                )
            )
    kept = []
    for row in sorted(rows, key=lambda r: (len(r), r)):
        z = mask(row)
        if not any(r & ~z == 0 for r in kept):
            kept.append(z)
    return kept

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


def cells(domain, endpoint):
    """Partition by the phase domain and every possible strict hit."""
    (p, q), h = endpoint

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
            for yes, part in split(poly, (a, b, c), weak):
                if yes:
                    new.append(part)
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
                    for yes, part in split(t, line):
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


def priced_cells(g):
    # Every nongrid mixed row is constant on a relative-open cell.
    for endpoint in END:
        for poly, w in cells(DOMAIN, endpoint):
            parts = [poly]
            for i, j in w:
                for t in range(1, 3*g):
                    line = (g * i, g * j, t)
                    parts = [piece for part in parts for _, piece in split(part, line)
                             if any(g * (i * a + j * b) != t * c for a, b, c in piece)]
            for part in parts:
                bins = []
                for i, j in w:
                    t = min(g * (i * a + j * b) // c for a, b, c in part)
                    check(0 <= t < 3*g and all(g * (i * a + j * b) <= (t + 1) * c
                                                for a, b, c in part), "bin")
                    bins.append(t)
                edge = None
                if code(w) in ("02 11", "11 20"):
                    u, v = (1, 2) if code(w) == "02 11" else (2, 1)
                    check(all(u * a + v * b == 3 * c for a, b, c in part), "height")
                    edge = u, v
                yield w, tuple(bins), edge


def weights():
    w = list(map(int, "0" + "23232322232222121223132324111111211211"))
    y, z = w.copy(), w.copy()
    y[19] -= 1
    z[20] -= 1
    z[30] += 1
    x = [2*a+b+int(i == 15) for i,(a,b) in enumerate(zip(y,z))]
    check(len(x) == 39 and min(x[1:]) > 0 and sum(x) == 215 and x[13]+x[26] == 18, "mixture")
    return y,z,x


def project():
    rows = clutter(39,13)
    p, q = 1 << 13, 1 << 26
    check(len(rows) == 195 and rows[0] == p | q, "pair")
    ordinary = set(rows[1:])
    joins = {(a | b) & ~(p | q) for a in ordinary if a & p for b in ordinary if b & q}
    reduced = {z for z in joins if not any(t != z and t & ~z == 0 for t in ordinary | joins)}
    return ordinary | reduced


def residual(s, members, extra, budget):
    # Exact packing simplex with slack columns. Bland's rule uses variable indices.
    sets = [members[j] for j in bits(s)]
    vertices = sorted({i for row in sets for i in row})
    n = len(sets)
    m = len(vertices)
    tab = [[Fraction(int(i in r)) for r in sets] +
           [Fraction(int(i == v)) for v in vertices] +
           [Fraction(1+extra.count(i))] for i in vertices]
    basis = list(range(n,n+m))
    obj = [Fraction(-1)]*n + [Fraction(0)]*(m+1)
    while True:
        j = next((j for j,t in enumerate(obj[:-1]) if t < 0), None)
        if j is None:
            dual = dict(zip(vertices, obj[n:n+m]))
            check(min(dual.values()) >= 0 and
                  all(sum(dual[i] for i in row) >= 1 for row in sets) and
                  sum(dual.values())+sum(dual[i] for i in extra) <= budget,
                  ("residual", s, extra, obj[-1], budget))
            return mask(i for u,i in enumerate(vertices) if obj[n+u] > 0)
        _,_,k = min((Fraction(r[-1],r[j]), basis[k], k)
                    for k,r in enumerate(tab) if r[j] > 0)
        basis[k] = j
        p = tab[k]
        p[:] = [Fraction(t,p[j]) for t in p]
        for r in tab+[obj]:
            if r is not p and r[j]:
                r[:] = [a-r[j]*b for a,b in zip(r,p)]


def finite(job):
    target, k, part, parts = job
    tie = target == 36
    delta = 6 - k + tie
    y,z,mix = weights()
    w = y if target == 19 else z
    def cost(r):
        return sum(w[i] for i in bits(r))

    rows = sorted((r for r in project() if not (tie and r >> 15 & 1)),
                  key=lambda r: (cost(r)>=7+delta, not (r>>target&1), cost(r), r))
    check(min(map(cost,rows)) >= 7 and min(w[1:]) >= 1, "auxiliary cover")
    members = [list(bits(r)) for r in rows]
    incident = [mask(j for j, r in enumerate(rows) if (r >> i) & 1) for i in range(39)]
    n = sum(cost(r) < 7 + delta for r in rows)
    cheap = (1 << n) - 1
    extra = []
    calls = exceptions = 0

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
        if s.bit_count() <= k or (target != 19 and not s & incident[target]):
            return
        calls += 1
        h = cover(s, k - 1) if extra else hit(s)
        if h < 0 or h.bit_count() >= k:
            exceptions += 1
            support = {i for j in bits(s) for i in members[j]}
            if not b and (sum(mix[i] for i in support)+sum(mix[i] for i in extra) > 18*k or
                          (not tie and 36 not in support and
                           sum(mix[i] for i in support)+sum(mix[i] for i in extra) == 18*k)):
                return
            h = residual(s, members, extra, k-1)
        elif not extra and b < k - h.bit_count():
            return
        h &= ~ban
        while h:
            e = h & -h
            h -= e
            i = e.bit_length() - 1
            need = 2 + extra.count(i)
            if (
                w[i] <= b
                and (s & incident[i]).bit_count() >= need
                and (delta != 1 or (s & cheap & incident[i]).bit_count() >= need)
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

    check(all(cost(r) <= 14 for r in rows[:n]), "field width")
    unit = sum(1 << (5 * j) for j in range(n))
    guard = unit << 4
    head = [(1 << j) - 1 for j in range(n)]
    index = {1 << (5 * j): j for j in range(n)}
    tails = [(0, 0)]
    for i in range(1, 39):
        tails += [(a | 1 << i, b + w[i]) for a, b in tails if b + w[i] < delta]
    tails.pop(0)

    def visit(a, s, start, b, depth):
        if target != 19 and start and not a >> target & 1 and w[target] >= delta:
            return
        if not tie or abs(((a>>19)&1) + ((a>>30)&1) - ((a>>20)&1)) <= b:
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
            if depth == 1 and (31*start+j) % parts != part:
                continue
            m = a | rows[j]
            new = induced(m)
            if (new & ~s) & head[j]:
                continue
            visit(m, new, j + 1, b - ((total >> (5 * j)) & 31), depth+1)

    visit(0, 0, 0, 6 * k - 1 + tie, 0)
    hit.cache_clear()
    return calls, exceptions



def thirteen():
    y,z,mix = weights()
    costs = sorted(sum(mix[i] for i in bits(r)) for r in project() if r >> 36 & 1)
    check(costs[:3] == [21,21,24] and 4*sum(mix)-1 == 859, "discount")
    jobs = []
    for target in (36,19,20):
        for k in range(6 if target == 36 else 5,1,-1):
            parts = 64 if (target,k) in ((36,6),(36,5)) else 20 if k>=4 else 1
            jobs.extend((target,k,j,parts) for j in range(parts))
    with Pool(14) as pool:
        result = pool.map(finite, jobs, chunksize=1)
    print("rank one", Fraction(859,72), "search calls", sum(v for v,e in result))

def template(M, a, b, tag):
    (p, q, h), codes = SHAPES[tag]
    pairs = [divmod(c, 10) for c in codes]
    check(0 < a < M and all(0 < i * a + j * b < 3 * M and 24 * (i * a + j * b) % M
                              for i, j in pairs), "strict slots")
    if tag < 2:
        m = len(pairs)
        check(b == 0 and pairs == [(i, 0) for i in range(1, m + 1)]
              and ((m + 1) * a > 3 * M or m * a < (m - 2) * M), "ray template")
        return pairs
    T, X, Y = p * a + q * b, q * M + h * a, p * M - h * b
    check(a < b < 3 * M and 0 < X < T and 0 < Y < T, "phase")
    check(X + Y > T or (p, q, h) == (-1, 1, -1), "mixed signs")
    for i, j in GRID:
        if (i, j) in pairs:
            continue
        z = abs(i * X - j * Y)
        speed = i * a + j * b
        if tag < 18:
            check(speed > 3 * M or z > T or (i, j) == (p, q), "open omission")
        else:
            # X/T and Y/T are constant on the boundary line.
            check(z >= T or speed > 3 * M or
                  ((i, j) == ((2, 1) if tag == 18 else (1, 2))), "edge omission")
    return pairs


SHAPES = (
    ((0, 0, 0), (10, 20, 30)),
    ((0, 0, 0), (10, 20, 30, 40)),
    ((3, 3, 1), (1, 10, 11, 12, 22)),
    ((-1, 1, -1), (1, 2, 10, 11, 12)),
    ((2, 1, 1), (1, 10, 11, 12, 22)),
    ((3, 1, 1), (1, 10, 11, 21)),
    ((-1, 1, -1), (1, 10, 11, 21)),
    ((-1, 1, -1), (1, 10, 11, 20, 21)),
    ((-1, 1, -1), (1, 10, 20, 30)),
    ((5, 3, 1), (1, 10, 11, 21)),
    ((5, 3, 1), (1, 10, 11, 12, 21)),
    ((-1, 1, -1), (1, 10, 11, 20, 30)),
    ((5, 2, 1), (1, 10, 11, 21, 31)),
    ((3, 1, 1), (1, 10, 11, 21, 22)),
    ((5, 2, 1), (1, 10, 11, 20, 21)),
    ((3, 3, 1), (1, 2, 10, 11, 12)),
    ((2, 2, 1), (1, 2, 10, 11, 12)),
    ((5, 1, 1), (1, 10, 11, 20, 21)),
    ((-1, 1, -1), (1, 10, 11, 20)),
    ((-1, 1, -1), (1, 10, 11, 2)),
)

PRICES = [
    (1,24,24,58812,[
        19682,19900,22321,19565,21750,19669,19682,19669,21750,19565,19669,19682,21750,19565,19682,19565,
        19682,19721,22321,19565,21750,19721,19682,19669,21750,19565,19669,19682,21750,19565,19682,19565,
        19656,20059,20059,19695,20059,20059,19942,19643,20471,19565,19643,19656,19838,19695,19942,19565,
        19630,20059,20653,19305,20653,20653,19942,19409,20059,19305,19409,19630,19899,19305,19942,19305,
        19708,19409,19812,19305,19734,19409,19708,19409,19734,19305,19409,19630,19812,19305,19838,19305,
        19708,19409,20146,19305,19734,19409,19708,19409,19734,19305,19409,19630,19760,19305,19838,19305,
        19448,19513,19552,19409,19552,19513,19448,19513,19552,19409,19513,19448,19552,19409,19448,19409,
        19448,19513,19552,19409,19552,19513,19448,19513,19552,19409,19513,19448,19552,19409,19448,19409,
        20974,20458,24583,20528,24349,20458,21325,20458,24349,20528,20458,20974,24583,20528,21325,20528,
        21524,19712,24583,20705,23829,19712,21325,19951,24011,20059,19951,21342,24583,20705,21325,20059,
        21182,29861,29948,21459,21052,29861,29107,29107,21078,20813,29107,21156,29948,21459,29107,20813,
        21182,29861,29861,20813,21052,29861,29818,30004,21078,20813,30004,20948,29861,20813,29818,20813,
        10682,10630,10786,10526,10786,10630,10682,10630,10786,10526,10630,10682,10812,10526,10682,10526,
        10682,10630,10786,10526,10786,10630,10682,10630,10786,10526,10630,10682,10786,10526,10682,10526,
        10760,10656,10890,10552,10864,10656,10786,10656,10864,10552,10656,10760,10890,10552,10786,10552,
        10864,10682,10968,10578,10968,10682,10864,10682,10968,10578,10682,10864,10968,10578,10864,10578,
        11098,10682,18551,10578,14547,10682,11011,10682,14781,10578,10682,10864,18551,10578,11011,10578,
        10890,10682,18551,10578,14547,10682,11245,10682,14781,10578,10682,10890,18551,10578,11245,10578,
        28353,14224,30100,12156,25294,14224,29107,14224,25866,12156,14224,28552,29861,12156,29753,12156,
        28353,14224,30100,12156,25294,14224,29107,14224,25866,12156,14224,28552,29861,12156,29753,12156,
        19825,19604,19951,19500,19929,19604,28353,19604,19929,19500,19604,20770,20705,19500,28999,19500,
        19825,19604,19951,19500,19929,19604,28353,19604,19929,19500,19604,20770,20705,19500,28999,19500,
        19825,19604,20202,19500,20016,19604,29250,19604,19929,19500,19604,20059,20059,19500,29250,19500,
        19617,19578,20202,19474,20016,19578,29250,19578,19721,19474,19578,20059,20059,19474,29250,19474,
        8935,8896,8935,8792,8935,8896,8935,8896,8935,8792,8896,8935,8935,8792,8935,8792,
        8935,8896,8935,8792,8935,8896,8935,8896,8935,8792,8896,8935,8935,8792,8935,8792,
        8935,8896,8935,8792,8935,8896,8935,8896,8935,8792,8896,8935,8935,8792,8935,8792,
        8935,9104,8935,9000,8935,9104,8935,9104,8935,9000,9104,9117,8935,9000,8935,9000,
        8935,9104,8935,9000,8909,9104,8935,9104,8909,9000,9104,9117,8935,9000,8935,9000,
        8935,9104,8935,9000,8909,9104,8935,9104,8909,9000,9104,9117,8935,9000,8935,9000,
        17805,9104,8935,9000,8909,9104,8935,9104,8909,9000,9104,17831,8935,9000,8935,9000,
        17805,9438,8935,9000,8857,9104,8935,9104,8857,9000,9104,17831,8935,9000,8935,9000,
        17805,9503,10097,9000,11011,10257,8935,9503,10747,9000,10097,18481,9503,9000,8935,9000,
        17805,10097,9503,8749,11011,10257,8935,9915,10747,8749,9503,18481,9503,8749,8935,8749,
        18013,7656,8935,8749,11011,7656,8935,7656,10747,8749,7656,18247,8935,8749,8935,8749,
        18013,7656,8935,8749,11011,7656,8935,7656,10747,8749,7656,18247,9166,8749,8935,8749,
    ]),
    (0,12,6,9,[
        3,3,4,3,3,3,3,4,3,3,3,3,3,3,3,3,
        3,3,3,3,3,3,3,3,3,5,5,3,5,3,3,5,
        4,3,3,4,2,2,2,2,2,2,2,2,2,2,2,2,
        2,2,2,2,2,2,5,2,3,2,3,5,3,3,3,3,
        3,5,3,3,3,3,3,5,1,1,1,1,1,1,1,1,
        1,1,1,1,1,1,1,1,1,1,3,1,1,1,1,2,
        3,1,2,1,1,2,3,1,1,1,1,2,
    ]),
    (2,12,6,9,[
        3,3,3,3,3,3,3,4,3,3,3,3,3,3,3,3,
        3,3,3,3,3,3,3,3,3,4,4,3,4,3,3,5,
        4,3,3,4,2,2,2,2,2,2,2,2,2,2,2,2,
        2,2,2,2,2,2,5,3,4,2,4,5,3,3,3,3,
        3,5,3,3,3,3,3,5,1,1,1,1,1,1,1,1,
        1,1,1,1,1,1,1,1,1,1,3,1,1,1,1,2,
        3,1,1,1,2,2,3,1,1,1,2,2,
    ]),
]
CONTACTS = [
    (3, 6, 266),(2, 11, 242),(5, 131, 301),(5, 151, 291),(5, 82, 321),(5, 102, 311),
    (3, 111, 246),(5, 92, 339),(0, 181, 0),(0, 191, 0),(5, 121, 342),(5, 141, 331),
    (0, 231, 0),(0, 208, 0),(0, 211, 0),(0, 221, 0),(1, 165, 0),(1, 171, 0),
    (5, 21, 341),(2, 61, 246),(5, 16, 360),(2, 22, 245),(18, 71, 581),(0, 236, 0),
    (3, 71, 276),(0, 216, 0),(0, 226, 0),(2, 31, 246),(0, 41, 0),(18, 6, 711),
    (0, 51, 0),(0, 188, 0),(0, 196, 0),(5, 141, 292),(18, 41, 641),(18, 61, 601),
    (1, 179, 0),(1, 166, 0),(5, 156, 301),(18, 16, 691),(18, 51, 621),(0, 201, 0),
    (4, 101, 242),(5, 122, 301),(3, 81, 276),(0, 218, 0),(0, 238, 0),(5, 221, 252),
    (18, 21, 681),(3, 91, 266),(0, 198, 0),(0, 228, 0),(0, 21, 0),(0, 26, 0),
    (0, 185, 0),(1, 169, 0),(8, 81, 683),(0, 31, 0),(0, 36, 0),(0, 46, 0),
    (0, 205, 0),(1, 161, 0),(1, 174, 0),(1, 176, 0),(2, 41, 242),(5, 232, 249),
    (8, 86, 683),(18, 26, 671),(18, 31, 661),(5, 31, 331),(5, 76, 331),(5, 101, 361),
    (5, 111, 351),(18, 1, 721),(18, 11, 701),(18, 46, 631),(18, 56, 611),(18, 121, 481),
    (18, 126, 471),
]

# Price lists use least representatives of the orbits fixing 3N.
def profiles():
    for n,m,g,den,p in PRICES:
        units = [a for a in range(m) if gcd(a,m) == 1 and 3*n*(a-1) % m == 0]
        reps = [min(a*r % m for a in units) for r in range(m)]
        order = sorted(set(reps))
        width = len(order)
        def cell(b, r):
            return width*b + order.index(reps[r % m])

        old = p
        if n == 1:
            old = [p[(b//2)*width+i] for b in range(3*g) for i in range(width)]
        x = old.copy()
        if n == 1:
            for b,r,d in ((11,0,78),(11,6,52),(11,18,182),(66,5,121),(67,5,121)):
                x[cell(b,r)] -= d
        check(len(x) == 3*g*width and min(x) >= 0 and max(x) <= den, "prices")

        def cost(w):
            return Fraction(sum(w[cell(b,r)] for b in range(3*g) for r in range(m)),g*m*den)

        primitive = [(r,s) for r,s in product(range(m), repeat=2) if gcd(r,s,m)==1]
        @lru_cache(None)
        def indices(slots, edge):
            labels = primitive if any(j for i,j in slots) else [(r,0) for r in range(m)]
            return {tuple(cell(0,i*r+j*s) for i,j in slots) for r,s in labels
                    if not edge or (edge[0]*r+edge[1]*s-3*n) % m == 0}

        def tests(slots,bins,edge):
            for ids in indices(slots,edge):
                yield tuple(t*width+i for t,i in zip(bins,ids))

        for slots,bins,edge in set(priced_cells(g)):
            for ids in tests(slots,bins,edge):
                check(sum(x[i] for i in ids) >= den, "mixed")
        for a,b,h in [(0,20,3),(20,30,4),(30,36,5),(36,45,4),(45,60,3)]:
            marks = sorted({Fraction(a,60),Fraction(b,60)} |
                           {Fraction(t,g*i) for i in range(1,h+1)
                            for t in range(3*g+1) if a*g*i < 60*t < b*g*i})
            for l,u in zip(marks,marks[1:]):
                for r in range(m):
                    check(sum(x[cell(g*i*(l+u)//2,i*r)] for i in range(1,h+1))>=den, "ray")
        if n != 1:
            check(cost(x) == Fraction(257,324) < Fraction(3360235,4234464), "even")
            continue
        coarse = [max(x[2*(i//(2*width))*width+i%width+j*width] for j in (0,1))
                  for i in range(len(x))]
        check(cost(x) == Fraction(3360235,4234464) < cost(coarse) ==
              Fraction(1680137,2117232) < cost(old) == Fraction(746741,940992), "odd")
        reached = set()
        for tag,a,b in CONTACTS:
            slots = tuple(template(241,a,b,tag))
            edge = None
            if tag >= 18:
                edge = (2,1) if tag == 18 else (1,2)
                check(edge[0]*a+edge[1]*b == 723, "slope")
                check(all(abs(i*edge[1]-j*edge[0]) in (1,2) for i,j in slots), "edge slots")
            else:
                check(all(12 % (i+j) == 0 for i,j in slots), "step")
            bins = [g*(i*a+j*b)//241 for i,j in slots]
            for ids in tests(slots,bins,edge):
                total = sum(old[i] for i in ids)
                reached.update(i for i in ids if total-old[i]+x[i] == den)
        check(reached == set(range(len(x))), "missing contact")
        print("odd caps",cost(x),cost(coarse),"contacts",len(reached))


def triangle():
    # (d,2d,3d,4d), (e,f,f+e,2f+e), (e,d,d+e,2d,2d+e).
    sets = []
    for a,b,tag,u,v in [(23,0,1,1,0),(20,49,5,1,2),(23,49,7,1,2)]:
        if b:
            check(abs(a*v-b*u) in (3,9) and b%3 and gcd(u,v)==1, "primitive family")
        slots = template(2160,60*a+u,60*b+v,tag)
        sets.append({(i*a+j*b,i*u+j*v) for i,j in slots})
    moves = set.union(*sets)
    check(not set.intersection(*sets) and len(moves)==9 and
          all(l in (1,2,3,4) for w,l in moves), "triangle")
    for n,m,_,den,p in PRICES:
        g = 12 if n==1 else 6
        units = [a for a in range(m) if gcd(a,m)==1 and 3*n*(a-1)%m==0]
        reps = [min(a*r%m for a in units) for r in range(m)]
        order = sorted(set(reps))
        total = sum(p[g*(60*w+l)//2160*len(order)+order.index(reps[w%m])] for w,l in moves)
        check(Fraction(total,den) == (Fraction(38747,19604) if n==1 else Fraction(17,9)) < 2,
              "triangle deficit")

def faces():
    rows = [list(bits(r)) for r in clutter(44,11)]
    speeds = set(range(1,44))
    check(len(rows)==265 and rows[0]==[11,22,33], "clutter")
    def leaf(live,normal,h,data):
        load = [0]*44
        total = 0
        for item in data.split():
            r,w = map(int,item.split(":"))
            check(0<=r<len(rows) and w>0, "packing entry")
            total += w
            for i in rows[r]:
                load[i] += w
        q = max([1]+[(load[i]+normal[i]-1)//normal[i] for i in live if normal[i]])
        check(all(load[i]<=q*normal[i] for i in live) and total>(h-1)*q, "first rounding")

    positive = set()
    multi = []
    for root,path in PATHS:
        check(root in speeds-positive, "new root")
        outer = {root}
        for j,seq,cols in path:
            check(j in speeds-outer, "outer")
            live = speeds-outer
            base = [int(i!=j) for i in range(44)]
            for v,data in seq:
                check(v in live and v!=j, "inner")
                normal = base.copy()
                normal[v] = 0
                leaf(live,normal,9,data)
                live.remove(v)
            price = [0]*44
            total = 0
            for w,changes,h,data in cols:
                check(w>0 and h>0, "joint multiplier")
                normal = base.copy()
                for i,d in changes:
                    check(i in live and i!=j and d>=0, "coefficient")
                    normal[i] = d
                leaf(live,normal,h,data)
                total += w*h
                for i in live:
                    price[i] += w*normal[i]
            q = max([1]+[price[i] for i in live])
            check(total>9*q and all(price[i]<=q*base[i] for i in live), "joint price")
            if len(cols)>1:
                multi.append((root,j,len(cols),Fraction(total,q)))
            outer.add(j)
        check(any(set(row) <= outer for row in rows) or outer & positive, "missing contradiction")
        positive.add(root)
    check(positive == set(range(1,24))-{5,15,20} | {26,27,29,30,31,33,40}, "support")
    check([z for z,pts in WALLS] == [[21,41,43],[23,43],[40,35,37,41,43]], "outer walls")
    for z,pts in WALLS:
        pairs = {(i,j) for i in speeds-set(z) for j in speeds-set(z) if i<j}
        for den,w in pts:
            check(den>0 and len(w)==43 and 0<=min(w)<=max(w)<=den, "cover box")
            x = [0]+w
            check(not sum(x[i] for i in z) and all(sum(x[i] for i in row)>=den
                                                    for row in rows), "blocking cover")
            cost = sum(x)
            pairs = {(i,j) for i,j in pairs if cost-x[i]-x[j]>8*den}
        check(not pairs,"unblocked pair")
    print("positive coordinates",len(positive),"joint prices",multi)

PATHS = [
    (22,[
        (10,[
            (20,'0:200 1:13 2:49 3:110 5:88 9:110 11:61 12:47 13:148 14:81 20:15 21:3 24:38 30:12 33:26 39:21 43:30 45:3 56:38 59:19 68:29 71:31 76:93 91:1 100:42 113:52 121:19 122:10 128:26 155:10 158:34 159:27 163:9 186:65 187:9 207:52'),
            (38,'0:196 2:6 3:44 5:112 9:148 10:101 11:122 12:119 13:94 14:109 17:7 20:33 24:8 32:12 33:42 35:20 37:11 38:32 42:10 48:4 56:54 71:6 73:2 74:4 76:68 91:27 104:13 113:52 148:24 155:13 162:23 207:99 224:2'),
            (26,'0:100 1:12 3:32 5:45 9:53 10:57 11:65 12:55 13:43 14:63 17:7 24:19 33:19 35:19 39:21 61:13 73:6 76:37 91:16 110:1 113:25 122:2 138:14 158:3 159:3 162:4 163:1 186:2 190:19 192:9 207:41 222:3'),
            (28,'0:100 2:18 3:29 5:24 9:53 10:47 11:59 12:35 13:35 14:71 17:29 24:18 33:18 35:18 56:18 59:18 68:12 73:18 75:12 112:29 113:18 128:29 138:18 158:18 186:6 207:35 222:12 224:12'),
            (34,'0:193 1:4 2:10 3:77 5:51 9:115 10:116 11:123 12:100 13:74 14:88 17:42 23:3 24:57 35:22 39:21 49:22 56:36 58:7 62:41 76:75 91:41 110:2 113:42 121:34 125:5 128:2 139:7 141:51 150:7 162:34 205:3 207:81 231:15 232:10'),
            (30,'0:200 1:10 3:146 5:76 8:5 9:37 10:67 11:26 12:71 13:133 14:43 17:53 20:28 32:4 39:81 56:52 62:57 68:24 73:2 76:102 104:10 112:22 113:57 121:48 138:67 159:66 162:5 186:68 187:36 192:13 224:2'),
            (39,'0:200 2:54 3:101 5:73 9:61 10:6 12:53 13:141 14:60 20:99 24:22 33:11 39:39 56:41 59:44 68:60 71:10 76:74 112:6 122:36 128:49 138:51 155:63 158:78 163:39 187:76 192:1 205:13 206:7 207:38 231:4'),
            (42,'0:36 2:4 3:23 5:19 9:8 11:8 13:32 20:1 21:4 24:6 38:1 39:22 56:3 68:11 71:4 73:4 110:4 113:7 121:19 138:3 141:1 148:13 155:1 158:11 186:23 192:2 205:2 231:17 261:1'),
            (43,'0:400 2:17 3:120 9:133 10:147 11:280 12:107 13:237 14:143 38:140 39:80 49:120 68:23 71:17 75:3 76:250 86:10 91:153 101:67 110:107 111:27 121:183 148:7 158:110 163:120 207:163 263:47'),
            (35,'0:200 1:9 2:19 3:160 5:160 9:46 10:57 11:40 12:61 13:123 33:11 39:108 59:19 62:15 68:78 73:24 91:14 101:9 112:8 113:43 121:104 138:38 155:72 163:40 186:40 192:61 207:15 224:24 228:13'),
            (36,'0:48 9:19 10:11 11:25 12:15 13:25 14:31 20:22 21:1 24:10 33:14 35:7 38:19 57:5 59:12 73:7 76:26 110:13 112:2 113:3 128:2 141:8 144:12 148:12 158:9 163:5 186:1 205:23'),
            (40,'0:48 2:8 3:23 5:13 9:28 10:13 11:25 12:13 14:25 17:15 24:7 33:14 59:13 62:4 63:3 71:15 73:4 76:12 110:3 112:10 121:10 128:18 139:2 144:18 155:9 192:10 207:17 243:5'),
            (25,'0:200 3:89 5:14 11:111 13:151 14:110 15:1 24:26 38:48 56:12 68:29 71:27 76:144 110:51 112:43 113:56 121:78 128:49 140:22 141:15 144:49 158:95 163:1 186:74 192:2 207:47 261:65'),
            (23,'0:24 2:6 3:4 9:22 10:1 11:9 12:10 13:12 14:17 20:11 24:10 33:4 39:2 49:6 59:11 61:1 73:7 76:7 101:2 110:1 113:2 144:5 148:3 155:1 186:4 207:12'),
            (41,'0:36 3:3 5:17 11:17 12:8 13:22 14:20 20:7 30:9 33:3 34:17 38:19 56:5 59:2 64:5 71:11 73:12 80:1 101:11 141:17 144:8 158:19 163:13 207:14 209:2'),
            (29,'0:12 3:2 5:11 9:9 11:9 13:5 14:6 20:1 33:1 39:1 64:2 65:1 71:5 73:3 113:4 121:6 141:2 144:5 158:3 162:1 163:2 205:7 228:1'),
            (37,'0:10 5:8 9:5 11:3 13:7 14:8 17:2 30:7 34:1 38:5 73:3 80:2 155:1 158:2 186:5 190:1 192:1 203:5 224:6 234:1 257:1'),
            (14,'0:2 5:2 9:2 11:1 12:2 13:2 14:2 30:1 113:1 186:1 203:1'),
            (31,'0:2 5:1 9:1 12:1 13:1 24:1 30:2 71:1 79:1 86:1 138:1 163:1 192:1 201:1 203:1'),
            (32,'0:5 5:3 12:2 14:4 17:1 24:1 30:3 34:1 42:5 71:3 79:1 80:2 146:2 163:1 192:4 203:5'),
            (15,'0:6 5:4 9:3 11:3 13:4 14:6 30:3 34:1 38:3 49:1 71:2 73:4 91:2 144:2 186:1 192:2 201:1 203:2'),
            (12,'0:3 3:2 11:1 12:3 13:2 24:3 33:1 38:3 49:1 59:1 79:1 86:1 121:2 158:2 192:1'),
            (21,'0:2 9:1 11:1 12:2 14:1 24:2 30:1 42:1 80:2 121:1 158:1 162:1 204:2'),
            (24,'0:3 5:3 9:3 11:1 12:3 14:2 29:2 33:1 49:1 59:1 79:1 80:2 162:1 203:3'),
            (27,'0:1 5:1 9:1 12:1 14:1 33:1 59:1 144:1 203:1'),
            (2,'0:2 3:2 5:2 9:1 12:2 38:1 49:2 59:2 79:2 210:1'),
        ],[
            (1, [], 10, '0:1 3:1 5:1 11:1 12:1 13:1 29:1 34:1 38:1 121:1'),
        ]),
        (4,[
            (2,'0:30 3:18 4:20 5:14 9:13 11:7 12:10 13:10 14:3 39:8 43:2 53:10 62:11 71:2 72:3 76:13 78:2 80:5 83:1 100:9 103:2 104:4 106:1 130:2 140:4 179:3 187:10 204:1 207:7 208:3 224:1 237:7 243:6'),
            (8,'0:100 3:53 4:100 5:25 7:12 8:14 12:20 14:21 15:2 17:73 32:10 43:24 54:6 62:31 67:4 72:6 73:12 76:33 121:43 123:21 128:4 137:5 140:38 173:16 179:43 186:34 202:2 204:2 208:18 209:15 226:26'),
            (16,'0:100 3:55 4:100 5:46 7:12 8:4 9:42 11:1 12:17 14:27 15:2 17:50 43:14 54:7 62:28 68:4 72:14 73:8 76:49 79:5 121:37 123:26 128:20 130:4 169:5 179:44 186:41 187:2 208:37 224:8 237:3 261:2'),
            (43,'0:60 3:30 4:46 7:20 9:10 11:6 12:18 13:14 14:5 17:29 20:10 43:16 53:14 55:4 59:10 62:27 68:5 71:1 72:4 73:4 76:28 78:21 80:28 83:5 101:7 106:14 140:13 172:1 179:10 187:16 207:12 243:2'),
            (28,'0:30 3:10 4:15 5:11 8:2 9:5 11:14 13:15 14:3 15:18 53:6 56:1 62:10 68:3 71:10 72:1 73:1 78:6 79:9 80:4 101:1 140:6 165:9 187:1 206:1 207:3 209:14 224:11 226:4 237:15 241:6 243:4'),
            (36,'0:23 4:12 5:11 8:6 11:5 12:1 13:12 14:1 15:11 21:2 39:1 43:5 53:4 55:5 62:2 67:1 68:3 71:10 73:5 76:3 79:10 83:9 121:9 122:2 165:7 180:1 184:1 203:2 208:2 209:10 233:4 237:3 241:10'),
            (12,'0:13 3:7 4:9 11:1 13:6 15:7 17:2 39:8 53:3 59:3 62:5 71:6 72:1 76:2 78:3 80:4 81:2 83:5 106:6 121:4 165:3 179:3 190:2 196:2 226:6 237:3 241:4 243:1'),
            (38,'0:18 3:4 4:14 5:6 8:4 13:4 15:9 17:3 37:5 53:3 55:8 56:4 71:4 73:1 76:4 78:2 79:4 82:3 121:7 186:1 187:2 209:6 210:3 224:8 226:1 237:7 241:6 243:5'),
            (42,'0:36 3:15 4:18 5:12 8:10 11:13 13:18 14:2 17:7 20:8 43:5 53:13 62:10 68:5 71:9 78:9 100:2 101:1 106:5 121:1 122:9 140:21 165:5 187:5 208:3 209:12 224:7 226:14 237:8 243:8'),
            (26,'0:6 3:3 4:4 11:3 13:4 14:2 15:7 17:1 61:1 71:2 76:5 79:3 80:2 83:3 89:2 123:3 140:1 165:2 179:2 196:2 207:2 209:3 224:1 243:1'),
            (14,'0:5 3:1 4:3 12:1 13:3 15:1 20:5 38:2 59:5 68:5 80:1 89:1 121:3 130:1 136:1 139:1 186:1 203:1 207:3 234:1 237:4 252:1'),
            (41,'0:6 3:1 4:3 13:3 20:4 21:1 42:1 59:5 62:2 68:2 80:2 83:1 106:1 130:4 139:1 165:1 207:3 209:1 224:3 237:4'),
            (34,'0:6 3:5 4:4 9:2 13:4 14:1 15:6 20:2 52:1 59:4 68:4 71:2 76:2 81:2 83:2 121:7 179:1 189:1 202:5 206:2 209:1 243:1 252:2'),
            (23,'0:6 3:1 4:4 9:1 13:2 15:3 21:1 39:1 43:1 68:2 76:4 83:2 112:2 121:6 179:4 187:2 204:1 206:2 209:2 234:2 237:1'),
            (20,'0:4 3:2 5:3 7:1 9:4 13:5 34:1 71:5 79:1 80:5 103:1 180:1 184:1 190:3 202:4 237:1'),
            (37,'0:2 4:3 5:1 17:2 34:1 38:2 76:1 80:2 86:2 123:1 140:1 180:1 184:1 190:1 223:2 237:1 243:1'),
            (6,'0:8 3:2 4:4 9:1 13:4 15:1 17:4 20:3 59:3 66:3 68:1 71:4 78:5 80:7 86:4 121:1 140:6 187:3 190:2 237:2'),
        ],[
            (1, [], 10, '0:14 4:6 5:13 7:6 13:12 20:5 38:9 59:5 62:5 66:6 71:12 80:5 89:4 121:9 123:4 140:3 163:12 179:1 196:4 202:4 203:5 209:13 241:6'),
        ]),
        (20,[
            (28,'0:48 1:24 2:15 3:23 5:20 9:21 11:4 12:17 13:27 14:24 30:3 44:1 45:5 49:21 54:22 68:16 71:10 73:4 102:4 113:6 130:1 139:2 148:1 155:17 159:9 172:3 178:5 179:14 201:6 205:14 206:1 207:5'),
            (40,'0:18 1:2 2:8 3:7 5:9 9:7 12:5 14:4 17:4 23:2 30:3 43:3 44:9 45:1 49:1 54:7 55:4 62:2 72:3 73:3 76:4 83:2 139:5 148:5 155:6 156:1 158:1 159:1 169:2 172:1 179:4 207:8 227:3'),
            (14,'0:100 1:39 2:37 3:32 5:46 9:40 11:10 12:50 13:49 14:46 30:15 39:4 45:14 49:40 54:34 65:11 67:4 68:35 91:1 106:14 113:8 130:8 140:8 148:11 155:32 158:16 172:3 178:10 179:39 190:3 205:21 206:9 207:21'),
            (38,'0:60 1:6 2:17 3:15 5:28 9:38 12:23 13:32 14:30 20:15 21:3 23:2 35:12 43:16 44:4 45:7 54:26 55:18 71:13 73:7 76:17 82:10 102:7 113:7 148:5 155:18 169:10 172:3 179:3 186:1 201:8 207:28'),
            (26,'0:100 1:61 2:16 3:30 5:31 9:5 11:27 12:21 13:32 14:64 30:13 43:34 44:30 45:22 49:36 54:23 60:2 61:25 71:13 73:17 76:33 83:6 98:1 103:5 106:3 113:10 158:40 179:26 190:3 192:21 206:47 224:16'),
            (35,'0:24 1:11 2:5 3:13 5:10 9:2 11:1 12:5 13:15 39:9 44:2 45:1 49:12 54:11 57:1 68:12 71:5 83:8 86:1 101:1 113:1 121:6 130:2 155:11 159:2 163:2 179:8 190:1 206:8 227:1 253:2'),
            (37,'0:30 1:17 3:11 5:5 9:4 11:4 13:20 20:7 30:5 39:9 45:10 49:1 54:4 55:2 56:4 62:3 68:2 73:4 76:24 83:11 148:8 155:15 158:5 159:5 169:15 201:7 203:2 205:9'),
            (36,'0:30 1:6 2:7 5:12 9:3 11:1 12:20 13:12 14:1 20:5 30:5 39:3 43:18 44:11 49:9 57:4 59:3 71:4 82:13 100:6 102:2 113:7 148:16 155:2 158:10 179:18 192:5 205:9 208:4 231:6'),
            (24,'0:48 1:1 2:11 3:2 5:16 12:24 20:17 24:3 30:1 43:27 44:29 45:5 49:20 54:2 56:18 71:12 82:28 100:11 113:19 128:18 139:1 144:3 148:18 156:1 158:19 179:28 231:12'),
            (34,'0:18 1:6 2:2 3:6 11:2 12:3 13:15 17:3 21:3 49:9 72:7 76:2 83:10 98:6 113:4 130:10 140:2 148:2 157:4 169:11 179:3 192:2 231:6 256:12'),
            (43,'0:9 2:3 3:3 11:1 12:2 13:7 17:4 19:3 43:9 58:1 59:2 98:3 140:1 148:7 150:1 158:1 159:5 169:1 176:2 179:3 204:6 205:1 231:8'),
            (25,'0:2 1:1 3:1 5:1 12:1 13:1 43:1 44:1 113:1 148:1 155:1 159:1 177:1 179:1 208:1 231:1'),
            (23,'0:2 9:1 12:1 13:2 19:2 43:1 49:1 76:1 148:2 169:1 177:1 256:2'),
            (12,'0:2 3:3 5:2 13:3 17:3 30:1 39:4 49:2 71:2 73:2 76:1 113:1 146:1 147:1 148:1 150:3 155:3 159:2 177:3 180:2'),
            (15,'0:3 9:3 30:3 45:2 49:2 71:1 72:1 76:1 98:3 144:1 162:3 208:1 256:2'),
        ],[
            (1, [], 10, '3:1 5:3 12:4 13:5 17:2 29:2 30:1 39:1 43:3 67:1 130:1 148:4 150:5 159:5 171:5 256:4'),
        ]),
        (3,[
            (28,'0:15 2:2 3:6 4:15 5:4 10:13 12:6 14:7 17:5 30:2 49:5 53:3 55:3 56:1 62:6 72:1 73:3 107:3 112:3 113:6 148:1 159:4 166:1 172:2 176:3 179:3 204:2 214:3 224:1 226:1'),
            (36,'0:5 2:1 4:6 5:3 10:5 14:2 21:1 30:2 49:2 53:4 55:1 62:3 72:1 73:1 76:1 82:3 89:1 104:1 113:1 150:1 179:1 204:1 214:2'),
            (26,'0:15 2:2 3:7 4:15 5:7 10:13 12:6 14:8 17:3 30:1 32:2 49:4 55:3 61:4 72:3 73:3 76:3 103:2 106:2 113:7 154:1 159:3 166:4 176:5 177:1 179:2 204:2'),
            (14,'0:15 2:2 3:10 4:15 5:7 10:13 12:8 14:2 17:5 30:4 49:7 53:4 55:1 56:2 62:8 82:1 106:1 107:1 112:1 113:5 148:2 166:3 176:3 179:1 214:6 220:2'),
            (34,'0:12 2:1 3:2 4:12 5:3 10:11 11:2 12:2 14:1 17:3 30:5 49:3 55:3 56:1 62:6 66:1 72:3 73:2 76:5 82:5 104:4 108:1 112:1 113:4 148:4 166:6 172:1 204:1 243:1'),
            (37,'0:15 2:3 3:7 4:16 5:3 10:13 14:6 17:2 30:9 32:1 49:3 53:13 62:10 72:2 73:2 76:5 83:1 86:2 94:1 104:2 106:3 112:6 177:2 196:1 204:2 214:6 220:1'),
            (24,'0:6 2:1 4:6 5:3 10:5 12:4 14:4 30:2 49:2 53:1 62:2 66:1 73:1 82:2 106:1 107:1 110:1 113:3 166:1 178:1 179:3'),
            (35,'0:11 2:1 3:11 4:15 5:3 10:13 12:6 17:8 30:1 49:5 53:6 56:1 62:8 82:3 83:1 88:3 89:4 98:2 104:3 113:5 154:1 172:1 176:3 178:1 179:3 214:9 242:1'),
            (32,'0:15 2:4 3:6 4:15 5:4 10:11 12:3 14:9 17:4 30:2 49:6 53:8 60:3 66:3 72:1 76:4 103:1 106:4 110:2 113:5 159:4 176:1 177:6 178:1 204:4 214:2 223:2'),
            (29,'0:3 3:2 4:3 5:2 10:3 14:1 17:1 32:1 49:1 53:1 62:2 73:1 113:1 167:1 179:1 214:1'),
            (39,'0:4 2:1 4:4 5:1 10:2 12:3 14:3 21:1 30:1 49:2 62:1 72:1 86:1 106:1 177:2 179:2 204:2 242:1'),
            (43,'0:1 4:1 12:1 21:1 49:1 148:1 176:1 204:1 243:1'),
            (16,'0:3 3:2 4:5 5:2 11:1 12:3 30:1 49:3 73:1 89:2 104:1 110:2 113:4 144:5 148:3 150:1 176:3 179:1 196:1'),
            (31,'0:2 4:2 5:1 10:2 12:2 30:1 49:1 83:1 106:1 113:1 148:1 176:1 179:1'),
            (27,'0:1 4:2 5:1 10:1 14:2 49:1 72:1 73:1 104:1 113:1 116:1 150:1 176:2 208:1 243:1'),
            (25,'4:1 5:1 14:1 72:1 115:1 150:1 179:1 208:1 241:1'),
            (38,'0:1 4:1 11:1 14:1 30:1 73:1 104:1 210:1 242:1'),
            (41,'0:2 3:2 4:2 5:1 10:2 11:1 12:2 19:1 30:1 49:1 60:2 179:1'),
            (12,'0:3 3:3 4:3 11:1 12:3 19:3 49:2 60:3 146:3 172:1 179:1'),
        ],[
            (1, [], 10, '0:3 4:3 10:3 11:1 12:3 30:3 49:2 83:3 98:3 172:1 179:1 204:3'),
        ]),
        (19,[
        ],[
            (1, [], 10, '0:9 1:10 3:6 4:12 5:2 10:12 12:7 36:2 39:4 42:8 49:3 53:2 73:1 76:2 89:2 113:2 128:4 130:3 148:4 165:3 175:1 179:3 190:2 213:1 225:1 252:3'),
        ]),
        (25,[
        ],[
            (1, [], 10, '0:24 1:22 2:8 3:9 4:30 7:2 10:17 11:2 12:13 38:5 41:1 42:17 46:3 53:13 55:11 62:11 76:11 82:16 83:3 89:6 112:8 130:11 140:12 144:2 157:4 178:3 179:1 204:5 220:4 226:2 245:1 252:6'),
        ]),
        (41,[
        ],[
            (1, [], 10, '0:8 1:7 3:5 4:9 5:1 10:7 12:5 14:2 29:1 34:1 37:9 42:5 46:1 47:1 49:4 68:1 73:4 89:1 99:1 130:4 139:2 148:2 164:2 165:2 177:4 179:1 252:1'),
        ]),
    ]),
    (1,[
        (5,[
            (41,'0:152 1:137 2:39 3:155 4:150 5:48 13:49 18:11 19:14 24:49 25:46 28:48 38:38 49:20 60:13 62:16 67:27 68:36 76:96 78:5 79:30 80:51 83:23 96:45 98:12 99:60 101:21 102:1 104:53 108:33 110:12 127:24 146:3 156:1 194:41 197:3 210:26 237:22'),
            (37,'0:130 1:143 2:43 3:174 4:115 5:64 9:6 10:6 13:31 21:14 24:18 27:65 36:26 38:25 45:4 60:1 61:36 62:25 64:1 65:1 68:24 76:63 79:18 80:4 81:70 96:66 101:87 103:7 104:111 107:26 111:54 146:4 194:25 197:5 202:14 214:85 241:2 243:17'),
            (35,'0:165 1:79 2:21 3:151 4:90 5:32 7:34 12:3 13:33 15:51 18:36 21:13 25:22 27:44 28:2 40:7 44:68 62:74 65:11 67:30 72:11 75:65 79:21 80:14 98:33 100:65 103:7 104:117 109:16 110:33 111:76 127:29 147:33 197:35 214:80 234:4 242:6'),
            (39,'0:30 1:27 2:6 3:40 4:53 5:17 12:12 13:4 15:6 18:9 19:2 24:7 25:28 36:16 38:4 44:11 60:8 62:19 67:3 68:1 69:4 76:35 78:7 79:1 94:10 96:30 100:17 103:5 104:12 108:20 127:7 147:16 210:1 214:5 237:5 241:11'),
            (26,'0:107 1:29 3:51 4:122 5:48 12:44 13:23 15:48 24:20 25:45 27:38 36:119 44:17 67:56 73:25 76:53 78:17 79:12 80:53 83:22 91:19 94:28 96:93 98:49 99:35 103:87 108:100 110:23 111:54 113:77 127:4 144:7 146:6 147:65 212:7 228:14'),
            (34,'0:87 1:20 3:43 4:77 5:8 12:5 13:8 18:57 21:16 24:17 25:35 26:12 36:56 44:9 66:7 76:59 78:1 88:4 89:1 100:43 104:24 108:46 111:16 113:4 118:3 130:11 137:13 144:37 146:24 151:6 194:28 204:11 241:10 242:12'),
            (24,'0:91 1:33 3:43 4:67 14:8 15:9 21:16 24:20 27:14 36:13 40:42 44:22 62:9 67:25 76:57 79:1 80:46 88:9 94:9 100:78 103:3 104:20 107:57 111:33 113:33 127:3 146:12 212:18 237:18'),
            (42,'0:57 1:30 2:12 3:55 4:27 5:33 13:41 18:20 21:10 24:67 28:29 36:33 40:1 44:26 62:22 83:1 96:37 98:37 107:4 110:41 111:32 121:27 127:29 128:3 130:4 146:2 147:14 148:10 151:5 214:67 230:33 242:3 243:2'),
            (31,'0:15 1:2 3:10 4:18 5:2 9:2 12:2 13:6 15:7 18:10 19:4 28:9 36:11 40:2 44:8 62:3 67:6 76:12 79:6 96:3 98:8 103:3 104:9 107:6 110:3 112:3 151:6 159:7 194:3 204:5 237:3'),
            (29,'0:8 3:6 4:2 5:6 13:6 14:2 15:1 18:4 23:6 27:2 36:7 76:2 80:2 94:8 96:2 98:6 103:8 107:2 110:6 111:8 113:1 127:6 144:6 146:2 151:6 208:1 214:14 261:2'),
            (36,'0:2 5:3 13:5 14:7 19:3 21:5 24:9 27:3 36:1 76:2 83:1 84:1 87:2 88:1 96:8 102:1 110:6 111:5 116:4 127:3 128:3 137:4 146:1 147:6 204:4 214:10'),
            (4,'0:14 3:8 4:4 13:1 14:2 18:5 21:8 24:12 36:6 68:4 79:5 94:2 96:2 98:7 104:4 106:4 110:1 111:11 127:4 128:3 137:1 204:3 214:12 243:9 261:1'),
            (16,'0:1 3:1 4:1 14:1 18:1 76:1 98:1 104:1 107:1 111:1 116:1 128:2 144:1 146:1 151:1 214:1'),
            (38,'0:7 3:6 4:2 5:1 14:1 21:3 22:6 27:1 44:3 76:1 96:2 98:2 104:2 106:3 111:7 113:4 116:2 127:3 137:6 210:2 212:2 214:6 243:6'),
            (25,'0:5 3:5 4:4 13:2 14:1 21:1 22:1 27:2 28:2 44:5 72:2 76:4 83:2 96:2 103:1 106:2 111:2 112:2 113:5 116:1 128:2 137:5 146:1 159:4 214:2'),
        ],[
            (1, [], 10, '0:9 3:7 4:8 5:3 13:4 18:7 19:5 22:4 44:5 49:9 60:5 68:3 96:2 98:2 104:8 110:4 127:4 128:3 137:5 147:3 212:5 214:3 217:1'),
        ]),
        (23,[
            (43,'0:777 1:630 2:353 3:644 4:478 7:36 11:148 12:75 13:366 21:17 27:403 36:176 42:65 51:177 52:125 54:221 57:112 58:206 59:231 60:143 68:69 72:13 73:33 76:613 77:120 79:45 84:103 98:98 100:274 103:71 108:211 111:53 127:93 147:17 160:59 188:477 189:46 194:198 234:41'),
            (41,'0:313 1:248 2:81 3:224 4:262 8:89 11:87 13:119 21:71 24:132 25:75 28:65 49:10 51:11 53:80 54:25 57:31 59:124 60:20 61:124 76:188 84:19 98:36 99:83 104:77 108:89 110:5 127:63 144:55 156:6 160:77 177:22 185:17 192:2 195:23 217:52 221:137 237:68'),
            (37,'0:87 1:38 2:17 3:71 4:37 11:13 13:44 15:35 20:10 24:35 27:12 28:13 36:27 45:25 52:44 54:9 56:13 57:7 60:38 62:10 68:19 76:65 81:1 107:2 111:20 144:4 155:10 156:7 160:8 177:4 178:7 185:6 188:53 194:8 218:8 237:2'),
            (28,'0:188 1:64 2:53 3:93 4:56 12:11 13:58 14:2 15:69 24:144 36:68 52:26 56:37 57:21 59:113 61:41 62:20 67:95 72:31 73:9 94:12 98:29 99:37 108:28 111:87 113:3 144:81 167:18 177:5 188:37 192:3 210:16 212:29 218:12 223:13 237:9'),
            (7,'0:819 1:405 2:27 3:500 4:403 13:396 15:198 24:597 25:121 36:180 52:215 54:29 57:87 58:122 59:302 61:198 62:8 82:114 94:59 99:230 100:81 103:281 108:299 111:201 112:181 113:311 127:217 144:256 160:115 170:38 178:201 185:181 188:374 210:58 237:206'),
            (31,'0:260 1:89 2:55 3:188 4:135 12:140 13:124 15:178 24:171 28:21 36:134 44:124 52:53 58:60 59:112 67:212 69:42 76:111 78:1 98:71 99:135 108:37 110:71 111:100 113:79 147:18 151:36 160:18 188:70 194:132 212:19 218:104 231:58 237:60'),
            (39,'0:22 1:7 2:17 3:15 4:15 12:7 13:6 14:8 15:10 25:20 27:6 52:4 56:21 59:4 66:3 67:11 68:9 69:2 76:16 84:13 88:1 91:3 103:5 127:19 147:13 214:3 221:27 230:3 231:12'),
            (29,'0:24 3:16 4:10 13:1 15:15 20:3 25:3 27:14 36:3 57:8 60:5 72:15 76:4 103:5 111:13 113:6 127:7 144:18 160:5 166:1 169:6 178:1 210:4 212:6 214:6 221:2'),
            (35,'0:1 3:1 4:1 11:1 12:1 57:2 59:1 72:1 78:1 83:1 84:1 91:2 104:2 111:1 113:1 127:2 143:1 147:1 185:1 189:1 220:1'),
            (36,'0:3 4:2 11:1 12:2 13:1 15:1 25:4 36:2 57:6 66:1 76:5 84:3 90:4 116:1 127:3 144:3 147:2 176:3 210:1 221:2 232:1'),
            (42,'4:2 12:5 21:1 36:3 56:4 67:1 81:1 84:2 90:1 91:2 108:1 116:1 127:2 144:2 147:2 185:2 214:1 220:3 258:5'),
            (38,'0:7 3:6 4:5 12:4 13:2 14:1 15:5 27:2 54:2 56:1 59:8 76:4 84:5 91:5 103:6 104:2 108:5 113:2 127:7 144:5 147:5 166:2 176:3 189:7 194:3 220:1'),
            (34,'0:1 4:7 12:9 13:1 15:4 21:1 36:6 56:7 58:1 59:2 60:3 72:1 76:8 83:2 84:2 90:2 91:2 108:2 110:1 113:1 144:2 147:7 171:1 185:7 189:8 220:1'),
            (30,'12:3 28:1 56:2 59:1 67:1 76:2 84:3 94:2 103:1 106:1 127:3 144:2 176:2 220:1'),
            (24,'0:2 3:1 4:3 14:1 24:2 27:1 36:1 59:1 68:1 76:1 79:1 90:2 91:1 107:1 127:2 144:2 155:1 217:1'),
        ],[
            (1, [], 10, '4:5 12:8 13:1 36:6 56:6 59:2 72:4 76:4 79:2 84:2 90:3 91:2 110:1 116:3 127:2 147:5 176:3 185:5 188:4 217:1 220:4'),
        ]),
        (36,[
            (27,'0:29 1:87 2:1 4:46 5:71 13:22 25:21 26:3 28:8 34:11 38:13 47:9 48:2 52:17 57:63 59:5 60:13 61:18 64:51 65:15 69:5 73:3 74:13 76:3 81:16 96:57 104:6 110:17 111:1 163:75 175:16 177:20 199:12 202:40 210:3 211:9'),
            (18,'0:2 1:4 4:13 5:10 7:8 11:17 18:11 20:6 24:10 25:3 28:4 30:4 34:5 36:10 40:7 46:22 54:6 58:1 59:6 60:2 64:5 65:3 67:3 70:17 75:2 80:3 96:17 99:2 103:9 163:8 170:2 180:6 181:7 185:4 202:2'),
            (42,'0:1 1:22 4:5 5:20 6:9 11:15 13:14 18:2 20:12 22:7 24:12 38:4 46:14 52:1 57:9 60:12 64:7 67:8 70:14 73:2 75:5 78:1 82:1 86:10 87:10 96:19 99:1 110:10 127:1 174:4 175:18 181:10 199:3 203:7 246:3 249:4'),
            (17,'0:24 1:38 4:18 5:36 13:24 18:3 27:6 34:12 35:7 38:20 40:2 46:10 54:4 57:35 60:9 64:26 65:1 70:11 71:6 73:12 75:5 86:2 96:32 103:5 110:8 157:12 163:30 170:12 174:1 175:24 177:1 203:28 246:4 249:23'),
            (25,'1:12 4:5 5:4 8:2 11:12 24:1 25:2 26:12 35:4 38:1 46:3 57:2 64:1 66:8 70:1 72:4 75:1 76:1 77:8 79:4 87:14 103:10 142:1 157:1 174:3 182:2 188:6 197:2 198:1 199:3 201:1 208:6'),
            (3,'4:1 11:3 18:1 25:1 26:1 30:1 34:1 49:1 64:1 66:1 70:1 77:1 87:2 96:1 103:2 145:1 175:1 199:1 209:2 249:1'),
            (24,'1:8 4:3 8:6 9:3 11:12 15:2 26:7 28:3 34:5 40:3 41:2 49:7 50:3 57:3 64:5 67:8 70:2 77:4 79:4 81:3 87:9 103:4 131:11 142:7 201:3 202:3'),
            (7,'1:2 4:2 8:2 11:5 24:1 25:2 34:2 40:2 46:1 49:2 50:1 77:1 79:1 81:2 87:3 96:1 99:2 103:2 105:1 131:2 142:2 170:1 175:1 199:1'),
            (43,'1:6 6:4 7:1 11:15 13:4 18:2 25:1 26:2 34:7 40:3 41:6 46:2 49:7 64:8 66:6 67:7 70:9 71:1 75:1 81:2 87:10 131:12 175:2 188:5 198:1 199:2 205:5 213:1'),
        ],[
            (1, [], 10, '1:175 5:189 8:284 11:211 15:225 24:102 26:116 28:7 40:116 41:109 46:15 49:182 57:138 64:182 67:153 70:124 73:51 77:36 87:116 96:116 131:247 141:29 142:247 153:29 175:153 177:73 213:22 241:167'),
        ]),
        (4,[
            (34,'0:35 3:42 4:53 5:51 11:14 15:33 18:30 21:5 24:4 25:7 34:32 40:53 51:1 52:6 58:45 61:17 64:32 65:23 66:28 70:5 71:3 75:8 78:8 80:51 81:9 97:65 98:5 102:5 108:5 130:7 142:7 163:35 180:5 190:10 191:43 201:30'),
            (37,'0:42 3:65 4:76 5:56 7:13 9:2 15:39 18:51 20:5 28:30 34:4 38:1 40:24 43:21 53:5 54:20 58:27 60:15 61:16 64:24 65:22 68:17 73:6 76:12 79:29 80:47 96:49 103:12 104:5 107:19 190:10 198:9 202:21 222:15 223:3'),
            (41,'0:31 3:31 4:16 5:29 13:12 18:7 21:15 28:13 35:11 40:19 53:29 54:1 56:15 58:8 59:2 61:8 64:21 67:14 68:2 71:23 79:18 80:9 94:8 96:22 98:19 107:11 109:1 110:2 127:8 142:14 163:29 199:7 210:18 261:19'),
            (35,'0:11 3:6 4:3 5:4 7:3 13:4 15:8 18:3 20:3 40:3 53:7 58:4 59:4 61:2 64:6 67:4 71:5 77:1 79:2 80:2 100:2 111:5 127:1 162:6 188:7 191:9 197:1 199:2 210:3'),
            (25,'0:3 3:2 4:9 5:8 11:2 12:2 13:2 15:6 21:3 28:2 36:6 40:3 54:4 58:2 59:3 62:2 64:4 67:2 71:1 74:2 80:5 94:6 96:12 107:6 111:2 160:2 163:6 190:3 191:4 202:3 223:4 241:1'),
            (27,'0:11 4:12 5:18 9:1 13:2 15:9 18:14 40:9 52:6 54:12 61:6 64:12 71:5 73:2 81:16 94:4 96:15 100:8 107:8 111:12 127:7 162:1 163:21 191:17 199:1 202:5 210:3 211:7 216:3 217:1 261:4'),
            (29,'0:2 3:24 4:7 5:11 9:2 11:9 13:2 15:9 18:2 20:5 28:2 52:8 58:3 59:7 61:8 64:11 67:4 71:4 77:2 81:9 94:8 96:21 102:10 103:3 111:6 127:13 170:5 210:3 223:4'),
            (42,'3:24 4:5 5:16 9:8 13:4 20:12 24:2 28:3 40:4 54:17 64:5 67:2 71:6 77:6 81:10 94:12 96:9 98:5 100:8 111:7 127:12 185:2 188:2 192:4 199:8 223:11 225:1'),
            (38,'3:4 4:2 11:2 12:2 15:1 20:1 24:1 40:2 54:1 59:1 67:1 71:1 79:2 81:1 94:2 96:3 103:2 111:1 127:1 210:1 241:1'),
            (31,'0:3 3:18 4:12 11:6 12:9 13:2 15:1 20:5 28:2 38:3 40:2 58:8 59:8 61:2 64:6 70:3 79:10 96:8 103:2 170:3 180:3 185:6 192:8 199:1 202:10 261:12'),
            (40,'3:7 5:1 11:6 52:5 59:4 64:2 67:1 71:2 77:3 79:2 94:6 96:3 100:3 127:6 180:1 185:1 192:3 210:1 223:2 261:1'),
            (8,'3:6 4:4 9:1 11:5 12:2 15:1 24:4 54:2 59:7 60:2 67:2 68:1 70:1 84:1 94:7 96:6 103:2 111:1 127:6 185:1 188:1 191:2 192:1'),
            (43,'0:7 3:15 4:7 9:4 11:5 13:7 18:5 42:1 58:1 64:2 67:2 68:5 77:6 79:8 80:8 94:8 96:3 103:7 127:7 169:6 201:8 225:7 261:3'),
            (39,'3:7 4:3 5:10 13:4 15:6 20:2 38:2 64:7 67:2 81:2 84:2 94:2 100:6 104:3 142:2 180:6 185:4 191:3 192:6 199:4 210:4 222:1 234:1'),
            (7,'3:7 4:4 5:3 11:4 13:1 20:1 24:1 54:2 59:1 77:2 79:3 80:4 94:6 96:4 102:4 127:4 142:3 180:1 192:2 210:3'),
        ],[
            (1, [], 10, '3:2 5:8 11:1 13:7 15:5 18:2 64:8 67:8 68:4 70:6 71:1 80:1 84:2 94:2 102:3 127:4 163:4 180:1 210:5 216:7 225:1'),
        ]),
        (22,[
            (43,'1:40 2:16 3:25 4:31 18:3 22:6 26:1 28:15 30:2 38:3 40:18 46:15 47:9 49:15 51:13 52:2 58:21 59:12 65:26 69:11 75:23 97:39 98:14 146:18 147:1 159:24 163:9 169:14 189:4 190:22 191:13 197:3 198:4 199:14 202:3'),
            (25,'1:9 2:9 3:8 4:4 24:7 28:3 40:5 46:6 53:1 59:7 65:8 69:2 75:6 76:1 89:3 97:14 102:1 104:1 111:3 141:1 142:3 146:3 156:1 159:9 162:2 178:1 180:9 189:4 190:2 191:8 197:1 198:2 199:1'),
            (39,'1:41 2:19 3:33 4:29 24:20 28:20 38:1 40:13 46:27 47:5 49:23 52:21 56:16 59:13 60:7 69:9 71:7 74:6 75:2 76:4 97:44 98:16 127:4 147:9 155:1 159:19 162:8 180:10 190:6 191:5 198:16 211:19 258:11'),
            (41,'1:11 3:6 4:8 13:1 18:1 24:4 28:1 40:1 47:5 49:3 51:3 56:3 58:2 59:4 60:1 61:1 65:6 69:1 73:2 74:2 97:4 98:6 104:1 108:1 146:6 159:4 180:1 197:7 210:1'),
            (34,'1:5 3:4 4:7 7:2 18:2 24:6 27:1 40:5 46:3 49:10 51:4 59:1 65:9 74:4 81:4 97:11 98:1 103:1 111:4 113:9 133:4 146:4 147:5 156:2 157:3 169:2 180:3 190:7 191:4 220:2'),
            (42,'1:9 3:6 4:1 18:6 24:3 28:5 40:2 45:2 51:3 54:6 65:6 71:2 73:2 75:5 96:6 98:1 101:6 111:10 126:3 146:9 147:3 155:1 158:2 180:5 190:1 191:6 193:2 197:9'),
            (6,'1:21 3:10 4:17 18:3 28:7 45:1 49:10 51:2 59:5 65:11 73:1 74:2 96:16 101:2 103:7 104:9 111:5 133:3 146:8 147:15 155:7 159:12 163:3 169:2 178:4 190:3 191:6 218:5 220:5'),
            (33,'1:5 3:3 4:14 7:4 18:9 24:4 38:5 40:5 45:9 49:10 54:5 59:3 65:12 73:7 75:5 96:11 103:8 111:5 113:11 126:5 146:13 155:1 159:14 160:1 176:5 190:3 191:11 197:13'),
            (7,'1:1 3:7 4:16 7:9 18:8 24:4 28:15 40:5 47:11 49:2 59:5 89:2 96:11 102:2 103:2 111:2 113:12 133:6 146:9 159:16 161:1 163:4 178:1 180:1 190:3 191:10 193:1 197:3'),
            (40,'1:8 3:4 28:3 47:2 49:1 54:4 65:4 71:1 73:1 75:5 96:3 146:4 147:1 159:4 175:1 180:3 195:8 197:4 206:1 217:1 220:4'),
            (30,'1:4 3:3 7:1 18:2 28:2 45:1 47:3 49:4 51:4 54:2 65:4 70:4 73:1 74:6 76:1 96:6 113:2 127:3 146:1 147:2 159:2 180:2 191:4 197:2'),
            (27,'1:3 4:5 24:1 47:3 49:1 64:1 65:5 74:3 76:1 96:3 113:2 127:2 147:1 155:2 158:2 191:3 197:2 205:1 206:1'),
            (26,'1:1 28:1 30:1 48:1 65:1 70:2 75:1 126:1 146:2 157:1 180:1 199:1 206:2 230:1'),
        ],[
            (1, [], 10, '3:8 4:4 7:1 18:5 20:4 24:1 27:1 40:8 45:3 49:4 59:5 69:5 74:8 96:3 101:1 146:6 151:4 155:3 157:1 169:2 180:3 197:2 206:1'),
        ]),
    ]),
    (9,[
        (1,[
            (41,'0:7 2:3 3:20 4:13 6:8 8:9 10:1 12:2 13:4 14:11 33:4 34:3 43:3 47:5 48:3 49:6 53:2 54:1 58:5 59:3 65:12 68:1 69:1 76:3 83:4 84:2 116:2 118:3 119:5 163:5 192:4 235:6 237:1'),
            (43,'0:21 2:1 3:36 4:26 7:20 13:6 14:15 32:5 34:11 36:14 42:1 44:8 47:7 48:6 49:1 52:2 59:8 65:11 72:16 76:6 79:2 84:4 118:1 121:17 147:7 149:4 159:1 162:11 163:1 176:5 188:8 212:3 234:4 245:3'),
            (37,'0:9 2:1 3:11 4:7 7:11 13:2 14:3 29:1 34:1 42:1 47:2 49:5 52:1 65:7 76:2 84:3 86:1 121:4 122:5 144:1 159:1 161:1 169:1 173:1 177:1 192:6 212:2 214:1 237:5'),
            (39,'0:9 2:2 3:18 4:8 7:15 12:2 13:4 14:7 32:3 34:4 44:2 49:2 52:2 59:7 72:5 75:1 76:3 83:3 84:3 89:3 116:1 118:2 122:5 126:1 142:2 147:5 151:4 159:2 162:5 177:1 192:3 212:5 221:1 227:1 237:5'),
            (24,'0:12 3:20 4:9 7:11 9:2 14:5 31:3 32:4 35:1 36:5 49:6 54:5 58:4 59:5 65:9 74:4 75:4 78:3 79:1 84:6 113:4 121:4 122:4 134:2 144:9 162:1 163:5 212:3 235:6 237:1 245:5'),
            (15,'0:8 3:18 4:15 7:10 9:3 14:7 34:1 36:1 43:2 49:4 59:2 65:5 79:1 83:3 84:1 113:7 116:1 119:9 142:2 147:4 153:1 161:1 162:2 163:8 188:1 193:3 212:5 221:6 231:2 237:7 242:6'),
            (35,'0:13 3:22 4:15 6:21 9:3 12:8 13:4 32:7 49:12 51:1 53:3 54:5 65:4 72:2 74:1 79:6 80:14 84:5 86:2 113:2 121:15 151:7 153:1 156:2 161:1 163:4 170:1 193:10 210:1 212:2 220:2 225:1 228:4'),
            (25,'0:17 3:30 4:13 6:12 13:8 14:13 32:10 35:4 36:14 54:4 59:6 65:12 76:18 78:2 80:2 83:1 84:1 89:6 113:4 116:3 121:4 122:4 142:4 144:10 151:12 163:2 188:8 192:5 193:4 237:7 245:5'),
            (29,'0:6 3:10 4:5 6:8 13:3 14:4 34:3 48:2 49:4 51:5 65:3 72:2 76:2 80:2 121:5 122:1 126:2 144:2 151:2 162:1 193:4 212:2 235:3'),
            (26,'0:2 3:6 4:3 6:5 12:2 14:3 30:1 34:2 49:2 54:3 65:1 76:1 81:1 83:1 84:4 86:1 122:4 134:1 147:4 192:4 202:2 212:3 242:2'),
            (33,'3:7 4:3 6:8 12:4 13:1 14:4 30:1 34:2 49:2 59:2 65:1 83:2 84:3 86:1 121:4 151:5 162:1 163:1 169:1 192:3 212:2 235:6 242:1 245:1'),
            (31,'0:6 3:6 4:6 6:4 34:1 40:1 49:2 59:1 65:1 121:5 137:1 147:4 188:1 192:4 202:1 212:3 228:1 235:2'),
            (32,'0:1 3:8 4:3 6:4 12:2 14:5 36:1 54:1 59:4 68:1 72:1 75:4 80:2 83:4 84:5 116:7 121:1 137:2 151:1 163:2 210:2 235:6'),
            (42,'3:3 4:1 6:2 14:3 33:1 40:1 65:1 68:1 83:1 84:2 116:2 151:1 162:1 192:1 228:1 235:1 242:2'),
            (30,'3:4 6:5 14:5 34:1 49:1 59:1 65:2 76:2 80:1 83:3 84:5 86:1 116:4 169:1 170:1 192:1 212:1 234:4'),
            (28,'3:3 4:2 6:3 14:3 33:3 59:1 65:2 75:1 84:1 88:1 147:2 151:1 192:2'),
            (12,'3:2 4:1 14:1 36:1 40:1 59:1 65:1 76:1 83:1 84:1 116:1 121:1 151:1 161:1 234:2'),
            (21,'0:1 3:3 4:2 6:3 14:2 68:2 81:1 83:1 84:1 116:2 121:1 151:1 162:3 212:1 234:2'),
            (23,'3:1 6:1 14:1 76:1 83:1 84:1 116:1 188:1 242:1'),
            (38,'3:1 4:1 6:1 14:1 34:1 65:1 151:1 162:1 234:1'),
            (34,'3:2 4:1 6:2 14:2 34:2 49:2 59:1 64:1 75:1 80:1 84:1 88:1 162:1'),
            (2,'0:1 3:2 4:1 6:2 14:1 49:2 59:1 68:1 75:1 79:1 80:1 83:1 84:1 162:1'),
        ],[
            (1, [], 10, '3:2 4:1 6:2 12:2 33:2 34:2 80:2 84:1 88:1 116:2 121:2 162:2'),
        ]),
    ]),
    (6,[
        (1,[
            (43,'0:181 2:143 3:151 4:122 6:49 11:19 13:57 29:14 32:1 40:47 41:21 43:10 48:18 53:62 54:16 59:97 60:60 61:62 70:6 71:24 72:60 74:7 76:84 121:36 127:64 133:1 138:8 157:4 159:15 189:6 194:13 202:96 204:14 206:35 223:1 230:5 264:6'),
            (15,'0:154 2:137 3:129 4:149 8:71 11:46 13:51 40:66 43:15 59:86 60:99 61:49 71:11 72:26 73:12 76:103 89:4 113:63 127:40 128:9 172:11 177:36 185:4 189:3 193:13 195:28 197:42 202:68 204:18 206:29 207:11 223:19 241:2 243:9'),
            (34,'0:353 2:152 3:258 4:318 6:142 11:47 13:70 40:225 41:6 45:43 51:57 52:13 58:1 59:134 60:175 61:72 72:103 76:254 80:29 81:34 113:180 120:68 133:15 141:12 156:14 157:11 171:12 182:11 189:49 190:50 192:26 194:15 202:73 208:72 210:14 217:20 220:7 241:72'),
            (35,'0:148 2:65 3:96 4:58 6:104 13:102 32:15 33:61 38:64 43:2 52:9 53:42 54:68 59:81 60:99 61:15 69:2 72:25 73:8 74:10 79:16 81:17 89:23 113:45 121:14 127:30 155:29 159:61 197:24 198:28 206:11 207:41 208:21 209:22 223:2 224:52 230:102'),
            (36,'0:200 2:97 4:36 6:27 13:64 30:15 33:72 36:14 38:35 40:22 53:98 54:65 59:36 60:93 62:42 72:6 76:118 80:20 87:29 113:12 121:4 126:70 127:32 155:30 159:46 201:30 202:33 205:61 208:49 223:30 230:46 241:20 249:60'),
            (41,'0:400 2:160 3:270 4:55 6:130 13:213 29:59 30:23 33:74 38:88 53:236 54:109 59:55 60:176 62:58 71:92 76:287 123:84 127:113 128:55 137:13 155:90 156:41 159:27 201:111 207:19 208:82 210:28 222:21 241:27 256:30'),
            (39,'0:99 2:51 3:49 4:38 6:2 9:1 13:48 32:31 33:2 36:36 40:12 48:1 52:27 59:38 60:30 61:7 71:14 74:1 76:35 122:15 126:13 127:35 153:6 155:14 159:28 169:35 202:47 204:41 205:10 223:29 225:6 230:15 241:1'),
            (40,'0:15 3:8 6:1 33:4 36:4 40:2 53:12 54:2 60:3 61:5 76:13 80:8 113:11 127:2 128:3 137:2 155:4 202:5 205:7 210:2 225:2 235:2 241:5'),
            (26,'0:35 3:26 4:9 6:1 9:6 11:7 13:26 33:4 35:5 36:19 42:8 48:8 53:17 54:21 60:13 61:17 70:12 76:35 79:2 80:19 81:1 113:38 122:2 126:3 127:8 133:3 153:3 182:2 201:24 205:16 207:6 225:1'),
            (25,'0:13 3:10 4:10 11:5 13:7 36:7 38:4 42:1 59:5 62:9 74:5 76:11 79:1 80:3 113:11 121:7 126:1 128:2 141:2 144:5 155:1 169:8 199:5 201:4 204:2 205:6 220:1 241:2'),
            (42,'0:20 3:15 4:16 9:8 11:1 13:20 36:15 51:11 56:5 60:12 74:9 80:5 113:26 121:4 127:4 128:2 155:4 160:5 169:3 182:5 197:5 201:20 205:10 225:3 228:3 230:6 258:8'),
            (27,'0:44 4:26 6:7 9:4 13:23 33:4 36:16 38:20 42:1 48:4 49:2 56:4 59:22 60:14 73:19 74:4 76:24 80:1 113:19 121:24 155:6 159:17 169:22 201:10 204:18 205:7 210:6 212:2 234:24'),
            (38,'0:12 3:14 4:5 6:2 9:3 11:1 13:12 38:1 40:4 48:3 54:1 59:2 74:4 76:3 113:7 121:9 127:3 141:1 151:1 155:5 160:2 169:10 201:9 205:2 210:3 225:8 241:2'),
            (24,'0:2 3:3 4:2 11:1 45:1 49:1 59:1 61:1 64:1 74:1 80:1 113:1 121:2 128:2 133:1 169:1 201:1 210:1 225:1'),
            (37,'0:3 3:1 4:1 13:2 36:2 49:1 54:1 72:1 80:1 121:3 128:1 157:2 169:1 188:1 205:2 225:2'),
            (14,'0:5 3:4 4:3 12:1 13:2 36:1 49:2 51:2 59:4 61:3 64:3 67:1 69:1 113:4 121:1 127:4 128:1 197:1 201:2 204:2 210:2'),
            (23,'0:7 3:1 4:9 11:3 13:8 36:8 49:1 51:1 59:2 60:5 61:1 72:4 76:6 113:7 121:3 128:1 133:1 151:1 160:1 193:3 204:9 210:1 234:1'),
            (5,'0:8 3:6 4:6 13:6 34:1 36:2 40:2 60:5 76:7 80:1 113:6 121:1 130:2 138:2 157:2 201:6 205:1 208:1'),
        ],[
            (1, [], 10, '11:3 38:2 59:3 64:2 113:1 118:2 146:1 151:1 163:3 170:3 193:3 203:1 208:2 222:1'),
        ]),
    ]),
    (2,[
        (12,[
            (35,'0:47 1:10 2:29 3:31 4:36 12:1 13:6 15:21 18:6 21:10 30:7 32:11 33:2 34:9 35:4 42:1 53:7 54:4 56:5 59:14 61:3 65:14 72:23 73:9 78:13 84:1 89:1 113:2 121:12 122:10 123:1 124:8 127:14 142:1 162:2 191:3 192:12'),
            (29,'0:74 1:29 2:64 3:79 4:57 11:21 13:36 14:5 15:46 18:20 32:31 34:28 36:2 43:6 51:3 53:25 56:5 57:3 58:8 59:26 60:17 65:8 71:24 72:18 73:13 89:6 94:6 113:7 118:26 121:20 122:18 124:16 127:10 142:7 165:2 180:7 212:6 232:30'),
            (39,'0:35 2:32 3:29 4:40 12:12 13:4 14:1 15:17 18:18 21:3 30:15 32:25 36:11 38:1 41:8 43:10 56:2 59:19 60:4 72:11 76:12 78:12 84:4 94:7 106:2 116:1 118:4 122:8 165:3 177:1 180:4 190:6 191:3 192:10 212:3 217:5 232:5'),
            (25,'0:48 1:7 2:26 3:43 4:38 11:8 12:4 13:10 15:26 21:9 33:11 35:12 38:15 41:8 42:2 54:22 57:10 65:17 71:3 72:19 76:18 78:12 79:3 80:4 91:9 106:1 110:6 113:14 116:12 118:7 121:19 124:15 192:19 197:5 243:5 261:2'),
            (43,'0:15 1:7 2:13 3:13 4:16 11:9 13:8 18:3 22:3 30:2 33:3 34:19 36:4 51:8 54:1 57:4 58:2 59:1 60:3 71:1 72:7 73:6 76:5 81:4 84:1 91:2 106:2 116:3 118:7 121:10 127:4 133:1 212:6 261:8'),
            (34,'0:8 1:1 2:4 3:6 4:12 11:5 12:1 13:10 14:10 15:5 18:4 20:11 24:3 30:2 34:16 36:6 51:12 59:1 65:2 72:4 73:6 78:4 81:5 113:7 116:10 120:8 125:2 128:6 133:4 137:1 192:6 217:11'),
            (16,'0:9 2:3 3:7 4:14 11:3 12:3 14:2 15:6 18:7 30:8 32:2 33:4 34:2 36:3 54:4 69:1 73:4 79:10 84:2 94:5 113:4 116:3 121:5 124:3 127:6 128:1 142:1 192:11 217:7 228:2 235:4 258:1'),
            (31,'0:34 2:12 4:22 12:2 13:14 18:1 20:7 30:11 33:4 34:12 38:11 51:3 54:11 65:1 76:11 78:9 81:2 106:17 113:13 120:10 121:4 123:2 124:1 137:13 192:22 212:17 217:2 249:18 258:3 261:12'),
            (41,'0:7 2:6 4:10 13:6 14:8 18:1 19:3 20:2 22:1 30:6 33:1 34:6 39:3 42:6 54:8 59:8 60:5 72:6 80:6 84:2 91:6 94:5 106:1 116:6 123:3 124:2 127:4 137:5 192:3 217:10 249:8 258:3'),
            (36,'0:2 4:2 9:1 13:1 15:1 19:1 34:2 42:1 54:1 57:1 72:1 80:1 81:1 91:1 113:3 121:1 212:1 232:1 249:2'),
            (38,'0:4 3:1 4:3 13:2 14:1 15:1 19:2 34:4 42:2 43:2 54:2 56:3 80:1 81:1 90:1 113:5 122:1 212:3 217:1 241:1 258:1'),
            (42,'0:5 3:2 4:5 13:2 14:1 19:2 30:3 36:2 42:2 54:2 56:3 60:1 80:3 81:1 91:1 113:4 121:2 124:4 192:2 212:2 217:2 232:3 243:1 261:3'),
            (28,'0:8 3:5 4:7 13:1 15:5 19:1 30:2 33:1 49:2 51:1 59:4 60:4 72:3 73:2 79:1 80:6 106:1 113:4 124:1 137:3 192:3 212:3'),
            (5,'0:6 3:6 4:7 9:1 13:1 14:1 15:5 20:2 34:2 43:2 60:1 72:1 76:5 81:1 91:1 113:7 116:1 121:6 123:2 124:1 217:2 243:6 245:1'),
            (30,'0:1 11:1 13:1 15:2 30:1 51:1 54:1 56:1 59:1 76:1 81:1 84:1 113:1 190:1 192:1 212:1'),
        ],[
            (1, [], 10, '0:2 2:1 4:6 11:1 14:1 30:5 36:3 39:2 59:6 80:1 81:4 91:6 122:5 192:6 217:4 257:2'),
        ]),
        (39,[
            (38,'0:171 1:64 2:75 3:103 4:122 8:70 12:2 13:71 14:27 15:44 18:32 21:52 29:4 30:36 32:121 34:26 35:8 43:22 44:15 52:64 56:77 59:10 71:65 76:113 78:40 89:14 94:9 115:5 116:1 118:29 122:13 188:48 202:9 203:7 209:13 210:26 220:20'),
            (23,'0:96 1:28 2:42 3:86 4:71 8:14 12:4 13:29 15:25 19:1 21:7 32:23 33:21 43:7 44:25 59:19 60:25 68:18 76:38 78:4 99:9 100:30 115:4 118:3 122:8 123:14 128:4 135:4 136:18 165:29 185:2 188:35 192:16 204:8 209:6 232:39'),
            (35,'0:57 1:1 2:62 3:48 4:40 6:14 7:11 8:11 10:21 12:43 13:6 15:17 18:72 21:9 30:17 32:12 33:21 34:11 35:55 40:2 43:43 68:16 71:36 78:12 86:7 88:17 89:40 122:3 123:7 162:9 180:3 185:26 188:17 190:27 191:18 227:5'),
            (43,'0:32 1:18 2:18 3:32 4:33 12:4 13:15 14:12 18:10 30:12 34:8 42:1 43:15 52:12 58:5 59:19 64:15 68:7 76:18 94:11 96:4 99:5 118:12 123:14 135:14 162:5 170:3 188:2 190:3 202:16 203:14 223:1 232:3'),
            (34,'0:16 1:7 2:8 3:20 4:6 5:5 10:4 13:11 14:2 15:8 30:4 31:6 34:11 35:1 40:3 56:3 68:9 71:7 72:1 104:4 118:8 122:4 135:1 142:5 162:2 165:8 169:1 180:8 192:2 202:11 208:1 232:6'),
            (37,'0:10 2:1 3:1 4:10 5:3 8:8 10:5 13:6 14:5 15:6 18:6 29:4 30:8 33:3 35:1 43:2 56:7 64:3 68:3 72:1 76:10 86:2 89:3 96:3 122:1 123:10 135:2 180:5 185:5 192:1 203:8 237:2'),
            (31,'0:8 2:13 3:15 4:8 5:7 10:3 12:9 13:7 15:12 18:1 29:3 30:4 32:3 33:2 34:12 40:3 44:1 71:12 75:1 89:2 100:4 118:16 122:1 123:9 142:10 162:9 180:15 203:9 223:2'),
            (36,'0:5 4:7 8:1 14:10 15:2 30:9 35:8 42:3 43:10 44:6 59:4 64:5 68:7 78:1 94:9 96:5 118:2 122:2 165:5 170:2 180:1 185:4 203:5 208:9 232:3 237:3 249:1'),
            (42,'0:3 3:10 4:9 5:7 13:7 14:6 30:1 33:3 42:7 43:3 44:3 64:4 68:6 78:2 94:2 96:6 116:11 118:3 123:2 127:6 169:7 185:4 191:5 202:1 209:1 210:8 232:6'),
            (27,'0:8 4:13 10:2 12:2 13:6 14:10 15:14 33:7 34:1 43:6 44:6 59:6 68:10 76:5 79:6 88:2 96:6 116:12 118:4 123:6 142:1 163:9 167:5 208:1 209:19 220:3'),
            (28,'0:6 2:3 3:6 4:4 13:2 14:2 15:6 30:5 35:2 42:2 59:4 64:1 68:1 71:2 72:2 79:2 94:2 118:2 123:2 170:4 202:1 208:2 210:2 223:1'),
            (20,'0:9 2:6 3:12 13:5 14:3 20:4 21:10 30:5 33:2 35:10 43:9 44:4 59:1 67:4 71:2 76:4 96:2 118:1 122:11 127:6 170:2 179:3 180:6 185:4 208:3 220:5'),
            (32,'0:4 3:4 4:2 10:6 20:1 21:5 34:2 76:4 117:2 122:4 123:1 127:2 142:4 163:2 166:1 180:2 202:1 208:2 210:1 220:2'),
            (41,'0:1 3:1 4:1 10:1 14:1 21:1 30:1 33:1 35:1 42:1 68:1 76:1 94:1 127:1 167:1 185:1 208:1'),
            (26,'0:4 2:3 3:9 4:1 10:1 13:5 15:4 30:5 34:2 35:1 42:4 76:4 88:2 94:5 122:8 142:1 166:1 179:5 185:3 202:4 210:2 220:4 223:1'),
        ],[
            (1, [], 10, '0:152 2:48 3:162 4:67 10:38 13:114 20:86 21:86 29:114 35:19 38:57 42:143 59:48 68:181 76:19 89:19 94:29 118:48 122:133 162:38 166:67 179:48 202:57 208:38'),
        ]),
        (34,[
            (37,'0:29 1:16 2:2 3:20 4:23 8:10 11:1 13:7 15:4 19:2 21:4 25:1 31:7 34:11 45:10 51:7 57:5 61:4 62:4 68:5 72:3 73:3 76:15 80:8 101:3 115:1 121:7 185:1 189:10 192:5 202:8 204:1 232:4 243:2'),
            (35,'0:84 1:46 2:31 3:60 4:88 8:24 11:4 12:12 15:25 21:30 31:12 34:43 35:5 41:3 45:16 58:14 59:18 61:21 65:4 68:9 72:42 73:23 78:20 80:32 113:7 119:10 121:33 125:5 142:2 162:11 167:10 180:2 185:6 189:35 208:13 209:3 228:9'),
            (32,'0:53 1:54 2:7 3:76 4:94 6:17 8:7 11:24 12:23 15:16 24:3 34:31 45:34 51:6 58:36 59:11 68:21 72:11 76:42 78:13 80:32 81:10 99:19 100:3 116:1 118:47 121:19 144:3 189:18 192:5 202:37 209:24 210:7 231:3 262:6'),
            (43,'0:28 1:16 2:11 3:21 4:16 7:7 11:2 13:14 21:7 31:10 34:13 51:2 59:5 61:1 68:9 73:9 91:3 98:2 100:1 116:2 118:2 121:6 135:7 162:2 167:12 189:7 202:10 228:1 232:11 243:4'),
            (38,'0:24 1:8 3:13 4:18 8:8 11:6 13:3 15:9 21:7 24:1 26:2 31:10 34:2 35:5 45:7 51:2 59:7 73:15 89:4 108:2 113:5 118:6 121:9 142:4 144:9 162:9 167:2 170:4 202:6 210:11 220:10 242:10 258:5'),
            (23,'0:14 3:7 4:9 8:7 11:1 15:6 21:5 31:6 45:9 59:3 66:1 73:7 76:2 99:4 113:1 116:1 121:5 125:5 128:2 144:4 167:4 185:1 189:2 192:3 208:1 210:4 221:2 232:3 242:2'),
            (36,'0:11 4:6 5:5 8:5 15:2 18:2 21:6 30:2 31:9 34:6 35:4 40:3 45:6 65:3 73:6 75:2 86:4 89:2 110:1 113:3 118:3 121:2 142:7 144:5 162:5 170:5 180:3 185:2 203:6 221:6 243:5'),
            (20,'0:4 3:6 11:1 12:2 13:1 18:2 30:1 31:2 34:5 35:3 71:5 80:2 97:3 113:2 121:2 130:4 144:5 162:2 180:4 189:1 201:1 202:3 256:1 262:3'),
            (28,'0:6 3:9 4:2 5:2 12:1 34:5 38:2 64:1 68:1 71:4 75:2 80:3 89:3 97:1 100:4 113:6 118:2 142:6 144:3 167:4 189:2 192:3 202:1 243:1 262:1'),
            (29,'0:4 2:1 3:5 4:1 5:3 8:1 11:1 20:1 34:5 61:1 62:1 68:1 71:5 73:1 89:1 97:4 113:3 121:5 142:7 144:4 162:1 167:3 180:3 243:3 256:1'),
            (42,'0:4 4:2 12:2 30:6 38:2 68:1 78:1 80:1 83:2 91:3 110:3 118:2 121:1 122:1 142:4 162:4 180:2 202:1 203:3 242:3 243:1 258:2'),
            (30,'0:3 12:3 21:4 30:3 34:4 35:1 65:2 76:2 83:1 89:3 97:1 104:1 110:1 117:1 118:2 136:1 142:6 144:3 162:4 167:3 202:1 203:6 243:3'),
        ],[
            (1, [], 10, '0:18 3:15 4:17 10:13 12:1 30:5 31:4 34:15 38:17 64:7 71:7 75:5 83:1 89:2 91:20 117:1 118:1 122:8 142:3 156:2 162:4 189:11 190:1 192:4 207:3'),
        ]),
        (26,[
            (38,'0:37 1:21 3:37 4:31 8:11 11:1 13:14 32:18 33:1 34:13 35:3 43:2 45:20 53:7 54:10 71:9 73:4 76:23 79:9 80:5 94:11 96:11 98:5 113:7 122:7 127:14 186:10 188:16 190:2 191:2 200:12 203:3 220:2 223:10'),
            (35,'0:200 1:13 2:75 3:151 4:62 10:38 13:11 15:78 30:3 33:36 35:106 43:54 45:60 53:54 54:84 61:40 65:49 71:41 73:29 79:16 91:36 99:73 113:11 122:25 124:49 127:55 188:61 208:20 221:5 222:22 223:24 227:30'),
            (31,'0:175 2:58 3:105 4:130 7:17 8:53 11:25 13:17 30:37 32:59 33:31 34:28 35:38 45:106 53:54 54:16 58:25 65:25 73:30 76:129 79:5 99:105 122:39 135:35 185:3 188:78 197:7 203:65 222:15 223:1 238:15 261:95'),
            (42,'0:3 1:1 3:3 4:5 7:1 14:1 30:1 32:2 60:2 80:3 94:1 96:1 116:1 135:1 144:2 185:1 188:3 208:1 209:1 232:5 261:2'),
            (16,'0:12 3:12 4:9 7:1 14:7 33:9 35:11 43:1 53:5 54:6 60:5 73:3 76:9 77:1 94:7 96:5 116:1 117:1 127:9 134:1 144:18 146:1 188:9 200:1 203:2 204:1 205:1 221:2 223:6 261:8'),
            (41,'0:6 1:5 3:12 4:16 10:1 13:3 14:7 42:1 43:6 49:6 54:4 60:11 76:13 80:16 84:1 94:6 96:4 116:8 127:1 135:2 183:1 185:8 186:7 207:3 208:3 209:2 221:7 261:5'),
            (32,'0:7 1:1 3:7 4:6 15:5 35:1 44:3 54:1 60:5 71:1 76:6 80:4 99:1 113:1 127:1 159:1 188:6'),
            (36,'4:3 10:1 13:2 14:4 30:2 32:2 33:2 43:1 44:1 53:1 65:1 73:1 76:3 88:1 94:5 127:1 135:1 139:1 183:1 185:3 204:2 209:1 243:1'),
            (28,'4:1 13:2 14:2 30:1 33:2 42:1 54:1 73:1 88:1 94:3 113:2 135:1 139:1 183:1 185:1 203:1 212:1 225:1 243:1'),
            (25,'0:4 3:4 4:7 10:3 13:3 14:5 32:5 33:3 43:1 44:1 54:2 65:1 76:9 88:1 94:5 113:5 115:1 135:4 139:1 159:1 185:5 188:2 190:1 203:4 204:2 243:4 261:5'),
            (43,'0:1 3:1 4:1 9:1 10:1 13:3 14:2 30:3 33:2 34:1 51:2 60:2 73:3 88:1 94:3 127:2 133:1 183:1 188:1 212:1'),
            (29,'0:2 4:3 13:2 14:3 15:2 29:1 32:1 34:2 43:3 45:2 49:1 51:2 73:1 76:1 94:3 113:1 122:2 185:3 209:4 212:1 220:2 243:1'),
            (20,'9:1 13:5 14:1 30:3 34:2 43:3 54:2 60:1 73:1 88:3 91:2 94:3 114:1 116:1 122:3 133:1 185:1 186:2 209:4 212:4'),
            (22,'3:1 4:2 10:3 13:4 30:4 34:3 41:2 42:4 51:2 73:1 76:1 84:1 88:3 94:7 122:5 133:1 185:2 188:3 209:5 210:2 212:5'),
        ],[
            (1, [], 10, '0:2 4:2 9:2 10:1 14:2 30:1 112:2 186:2 204:1 209:1 224:2 243:1'),
        ]),
        (7,[
            (14,'0:18 2:3 3:14 4:20 7:3 8:1 11:1 15:2 18:12 21:4 32:10 34:6 45:6 57:5 59:10 113:1 116:2 119:2 121:10 124:4 127:2 128:8 137:2 144:8 186:1 188:3 208:1 237:1 243:2 261:1'),
            (35,'0:24 1:3 2:8 3:23 4:20 13:4 15:2 18:5 21:1 32:6 33:2 34:8 40:4 42:4 43:11 45:2 54:4 59:11 79:3 80:2 91:2 101:11 113:11 121:10 124:1 192:9 242:1 243:4'),
            (38,'0:5 1:1 2:2 3:6 4:7 8:1 9:1 18:3 21:1 32:3 34:2 40:2 43:2 45:2 59:4 94:2 118:2 121:4 144:2 160:1 186:1 189:1 204:1 210:1'),
            (24,'0:32 3:24 4:36 7:4 8:2 11:2 20:2 21:4 30:2 32:15 34:10 43:8 45:7 58:4 59:26 80:1 86:2 95:2 101:22 121:14 123:6 128:15 144:27 162:3 202:5 203:10 238:1 261:6'),
            (32,'0:13 2:8 3:11 4:14 8:3 16:2 18:10 19:4 34:2 35:2 42:2 43:6 45:1 54:2 59:9 116:3 118:3 121:10 123:4 124:1 137:3 140:1 144:4 192:5 204:3 205:2 237:2 241:1'),
            (36,'0:12 4:15 14:1 16:1 18:3 19:10 21:1 32:9 34:2 43:2 45:4 57:1 58:3 59:11 62:1 79:1 86:9 87:4 118:3 121:6 128:13 144:10 148:1 208:1'),
            (42,'0:16 3:17 4:13 10:6 13:7 18:15 19:2 29:2 33:5 42:1 56:1 113:4 116:2 118:4 121:15 124:12 127:2 128:12 139:2 144:7 162:3 172:6 178:1 186:2 192:4 193:3 208:1 256:2 261:3'),
            (31,'0:12 2:4 3:15 4:13 13:1 18:11 33:1 34:3 45:10 59:4 113:1 118:2 121:13 124:8 128:9 133:1 138:1 167:1 186:3 188:1 192:1 193:2 261:4'),
            (28,'0:10 3:11 4:10 13:8 14:9 18:2 19:8 30:1 33:10 34:9 35:2 42:10 56:3 59:6 88:3 94:10 113:7 118:7 128:7 136:1 139:1 144:9 159:3 169:7 192:4 204:6 243:3'),
            (29,'0:4 3:4 4:4 13:1 18:3 19:2 32:1 34:1 43:5 53:1 58:1 59:3 62:2 88:1 94:1 113:2 121:4 139:1 144:4 162:1 207:2 243:1 248:1'),
            (20,'0:2 3:2 13:4 14:1 30:2 34:2 43:2 54:1 83:1 88:2 91:4 116:2 121:3 128:2 186:1 188:1 192:1 208:2'),
            (25,'0:3 3:5 4:5 13:3 14:5 21:7 33:3 35:3 42:7 59:2 84:1 88:7 91:4 104:1 116:9 121:7 128:5 144:2 159:1 186:3 192:8 204:5 208:2 243:8 248:1'),
            (43,'3:1 4:2 10:1 13:4 14:5 19:5 33:3 34:5 42:1 51:3 58:1 88:1 91:1 116:5 118:1 128:1 133:4 186:1 188:1 204:5 243:1'),
            (37,'0:2 3:2 4:2 13:1 14:1 18:1 42:1 49:2 88:1 91:1 104:1 114:1 121:2 128:2 192:3 204:1 243:2'),
            (22,'3:1 4:2 18:1 19:1 42:1 116:2 121:2 133:1 162:1 192:1 208:1 210:1 242:2'),
            (41,'0:1 4:1 14:1 30:1 42:1 104:1 192:1 208:1 242:1'),
            (16,'0:2 3:2 4:2 9:1 17:1 34:1 39:1 112:1 121:2 144:2 186:2'),
            (4,'0:3 3:1 4:3 9:1 14:2 19:2 32:1 42:2 59:3 104:1 121:1 204:2 210:1 243:3'),
        ],[
            (1, [], 10, '3:2 4:4 9:3 10:4 14:2 17:3 19:1 30:1 42:1 49:3 56:2 59:1 113:4 116:4 150:4 192:1'),
        ]),
        (1,[
            (35,'0:16 2:10 3:11 4:11 8:7 12:2 13:1 30:4 33:3 38:2 45:4 53:1 59:9 64:3 67:3 68:14 69:1 71:1 72:1 73:7 75:1 119:2 121:10 130:4 137:2 141:4 188:8 219:1 220:3 228:7 229:1'),
            (43,'0:26 2:21 3:20 4:18 6:3 10:2 12:4 13:6 30:7 33:9 34:1 38:4 59:14 64:1 65:6 67:3 68:29 69:4 71:2 73:10 76:15 118:3 121:13 127:1 130:9 138:3 188:16'),
            (25,'0:21 3:23 4:12 8:6 11:3 12:5 13:5 33:9 40:13 45:23 53:7 57:2 59:2 64:2 67:1 68:28 69:7 74:2 75:3 76:24 86:1 113:7 118:9 121:6 130:7 141:4 170:1 179:2 188:13 205:4'),
            (36,'0:7 4:5 8:6 11:1 13:1 30:5 33:1 34:1 45:2 51:1 59:5 64:1 67:2 68:7 69:1 73:6 76:2 118:1 121:5 144:1 188:1 204:2 235:2'),
            (24,'0:4 2:1 4:5 8:4 11:1 30:4 40:1 59:5 64:1 67:1 68:5 69:1 73:5 76:1 81:1 121:5 144:1 217:1 235:2'),
            (38,'0:4 2:2 3:2 4:3 8:2 13:1 30:2 33:1 38:1 45:1 59:2 63:1 67:1 73:3 76:2 118:1 121:3 130:1 141:1 188:2 220:5'),
            (37,'0:5 4:3 8:5 11:2 13:2 29:2 30:1 33:1 45:3 51:2 64:1 65:1 68:7 69:2 73:3 76:4 121:3 130:1 137:1 188:3 207:2 213:1 217:2'),
            (3,'0:6 2:2 3:8 4:6 10:2 11:1 12:9 13:4 30:1 33:2 59:5 64:5 65:5 66:2 67:3 68:16 69:5 73:5 76:11 113:11 118:10 180:5 188:5 235:3 256:3'),
            (28,'0:3 3:1 4:3 8:4 9:1 12:3 30:1 59:6 64:4 67:4 68:6 69:3 73:6 113:3 118:4 141:1 143:1 144:1 188:1 212:1 234:1'),
            (42,'0:3 3:4 4:1 8:1 12:2 13:1 45:4 51:1 67:1 68:5 113:1 118:2 121:2 128:2 141:3 180:2 188:1 228:2 231:3 256:1'),
            (32,'0:3 3:6 4:4 8:3 9:1 12:4 30:1 45:7 59:2 64:2 67:2 68:8 69:2 76:7 113:1 118:4 121:3 127:1 133:2 141:3 180:3 188:4 207:3'),
            (41,'3:1 4:1 8:1 11:1 12:1 33:1 45:2 68:2 69:1 76:2 118:1 128:1 180:1 218:1'),
            (27,'4:1 9:2 33:1 69:1 76:2 121:1 128:1 144:2 180:1 188:1 212:2 218:2'),
            (5,'0:1 4:1 9:3 29:1 30:1 33:1 64:2 67:3 68:1 69:3 73:1 76:3 121:1 127:1 128:3 144:2 212:4 218:3'),
            (20,'0:1 3:3 9:1 11:1 13:3 30:1 68:2 113:2 118:1 121:2 127:1 170:1 180:2 188:2 231:3'),
            (30,'3:2 9:1 11:1 13:1 29:1 51:1 68:1 69:1 76:1 121:1 128:1 133:1 144:1 180:1 185:1 188:1'),
            (33,'3:5 4:5 9:4 11:1 30:1 59:5 64:4 68:1 113:3 118:2 121:1 127:2 133:3 144:1 188:4 223:2'),
            (8,'0:4 3:2 4:1 30:1 33:3 59:2 68:4 69:3 73:2 76:2 113:3 121:1 128:1 180:3 188:1 212:2'),
            (4,'0:2 3:1 4:2 7:1 59:2 64:2 68:2 188:2 205:1 223:2'),
        ],[
            (1, [], 10, '0:2 2:2 3:2 10:2 29:2 33:1 50:1 58:2 66:1 69:2 143:2 144:2'),
        ]),
    ]),
    (3,[
        (39,[
            (43,'0:51 1:50 3:48 4:34 6:12 9:9 13:23 34:1 40:21 41:1 43:32 46:3 49:2 52:23 58:1 59:20 60:3 64:21 67:1 68:8 70:3 75:5 76:22 79:11 81:2 99:5 108:5 118:9 127:4 129:2 135:15 147:1 157:5 188:11 189:5 200:10 202:3 204:7'),
            (35,'0:150 1:165 3:109 4:82 8:91 9:50 13:64 15:4 40:43 41:54 43:111 44:3 49:32 52:61 59:79 62:15 64:77 66:3 68:3 70:1 77:11 79:46 99:17 103:8 104:5 122:31 129:27 141:33 142:21 170:25 171:2 192:13 193:20 208:51 217:39 220:24 221:10 230:42'),
            (37,'0:161 1:123 3:77 4:131 6:70 8:44 9:39 13:47 15:45 24:16 29:31 40:81 43:85 49:40 52:47 56:91 64:47 69:2 70:5 76:87 79:28 81:11 96:15 128:5 129:6 135:67 141:16 153:2 158:3 171:16 188:46 217:24 220:2 221:22 230:12 241:67 249:8'),
            (41,'0:81 1:75 3:78 4:43 8:22 10:5 12:19 13:23 32:5 40:28 43:50 47:10 50:8 56:2 59:33 64:37 76:40 79:15 98:19 100:5 118:19 128:3 135:29 142:35 155:10 165:10 170:12 171:8 177:20 192:6 193:2 209:20 210:27 220:1 231:2 241:10'),
            (24,'0:23 1:10 3:22 4:14 7:17 9:25 15:38 36:1 41:3 43:19 44:13 48:2 52:8 56:15 64:3 67:3 68:5 75:18 78:18 79:1 126:8 127:5 128:15 135:11 142:27 143:12 151:11 169:2 170:9 171:13 181:1 209:2 218:9 230:11 239:2'),
            (13,'0:21 1:5 3:29 4:3 7:5 9:15 13:11 15:31 36:2 43:12 44:13 52:11 59:3 67:1 75:14 76:2 127:6 128:16 142:22 147:3 151:15 171:10 177:8 178:2 193:2 205:4 208:3 214:1 220:5 221:7 230:6 242:9'),
            (15,'0:8 1:3 4:11 7:5 9:18 13:17 14:4 15:5 36:20 41:12 44:1 56:5 66:3 67:7 70:3 76:10 79:3 89:9 99:9 103:13 118:22 128:1 143:7 147:3 153:14 155:2 189:4 190:4 191:17 208:4 223:4 231:3'),
            (34,'0:7 1:8 3:6 6:4 9:10 12:1 13:5 24:3 36:9 41:3 56:6 69:1 72:5 76:8 78:8 89:5 98:5 99:1 108:1 118:4 122:6 129:1 142:12 143:1 147:2 151:7 170:10 171:2 208:6 221:2 231:2 241:2'),
            (5,'0:2 1:2 3:6 4:1 9:5 12:5 13:6 15:3 36:1 43:6 67:1 76:1 79:6 89:7 98:3 99:3 118:4 122:2 126:4 127:1 129:2 135:6 142:1 151:5 153:3 159:1 204:1 208:5 223:3 230:1'),
            (21,'0:3 1:1 6:3 9:1 12:4 13:6 14:1 15:7 36:1 52:5 99:1 122:1 126:3 127:2 135:1 151:6 155:2 170:2 171:1 188:5 190:4 191:5 193:5 214:1 223:4 237:1 241:2'),
        ],[
            (1, [], 10, '0:27 1:10 5:19 6:27 9:2 13:16 15:8 52:38 56:21 59:4 69:3 70:7 79:32 96:2 99:8 118:19 122:10 126:21 135:28 153:38 170:4 177:6 188:10 190:1 191:26 193:11 221:1 230:37'),
        ]),
        (25,[
            (41,'0:177 1:193 3:112 4:91 6:88 11:23 13:31 40:37 41:37 43:90 53:31 54:25 57:43 58:23 59:44 64:46 67:7 76:78 77:12 79:47 97:4 108:2 119:7 128:33 130:35 135:31 142:77 144:7 170:10 207:21 208:1 220:5 221:54 231:9 241:35 242:21 256:20'),
            (37,'0:200 1:125 3:131 4:124 7:69 13:39 15:60 40:66 41:12 43:65 45:22 53:39 54:38 57:51 62:48 64:45 72:5 76:108 79:2 80:52 111:15 121:12 124:3 135:35 141:22 153:23 154:16 157:14 189:66 192:7 204:9 205:8 221:26 230:15 241:40'),
            (24,'0:387 1:92 3:238 4:179 7:162 11:13 15:148 41:126 43:204 44:148 54:115 56:41 57:15 59:66 64:149 67:14 68:41 75:60 76:100 77:13 79:9 108:54 111:106 113:101 121:60 128:138 130:15 135:60 142:115 143:13 144:37 146:10 160:22 170:76 191:51 230:36'),
            (15,'0:1000 1:585 3:628 4:757 7:86 13:162 15:388 36:286 40:392 43:470 44:291 57:121 59:156 62:209 66:136 67:3 75:224 76:306 79:150 110:26 113:26 135:175 142:81 146:78 156:19 160:102 176:104 188:171 189:121 190:224 220:27 221:304 241:155 242:62'),
            (43,'0:159 1:91 3:119 4:46 6:44 12:41 13:64 26:25 32:6 36:37 41:8 42:30 43:25 53:34 54:52 62:36 64:9 70:5 72:50 75:23 76:72 79:21 80:94 111:84 121:103 128:2 130:17 135:9 143:11 151:41 157:26 159:31 170:50 189:64 205:81'),
            (21,'0:21 3:36 6:14 12:39 13:31 15:46 24:3 36:10 40:4 43:31 53:22 54:7 64:6 89:9 103:11 113:8 121:4 122:2 130:9 135:19 142:29 143:5 144:9 151:39 170:3 171:10 190:3 193:16 194:3 204:2 205:10 208:9 220:12 241:10'),
            (35,'0:29 3:40 5:1 6:20 12:30 13:21 15:45 43:26 44:9 53:21 62:14 75:12 78:14 111:13 113:6 122:9 130:14 142:26 151:31 153:8 157:7 170:8 171:17 193:14 208:20 220:6 221:5 227:3 230:5 242:17'),
            (32,'0:6 1:2 3:3 4:1 12:1 15:2 24:1 36:4 54:4 59:2 76:3 78:1 111:1 121:2 130:2 142:5 144:2 151:1 153:2 193:1 208:3 221:1 231:2 241:4 261:1'),
            (34,'0:7 1:3 3:4 6:2 12:2 15:3 31:1 36:3 41:1 76:1 108:1 111:2 121:2 128:1 130:2 135:3 142:7 144:4 151:2 169:2 170:5 193:2 208:3 231:6 242:5'),
            (26,'0:8 3:5 5:1 6:1 13:4 15:6 36:3 43:1 48:1 53:4 54:5 79:2 113:1 122:1 135:4 142:5 144:2 153:2 158:1 159:1 208:4 220:2 230:4 231:3 242:1 259:1'),
            (33,'3:9 5:10 6:3 12:2 13:8 15:2 32:5 42:1 43:2 53:7 54:1 59:2 68:4 76:3 79:3 88:1 121:5 128:6 130:2 135:2 138:4 144:1 151:11 170:1 205:1 208:2 220:1 230:2'),
            (42,'0:12 3:18 5:8 6:2 13:7 26:9 32:1 33:5 40:4 43:4 53:15 54:4 68:3 74:8 75:6 111:3 121:15 128:13 129:1 135:4 141:2 144:12 151:8 160:1 205:2 220:1 230:2'),
            (36,'0:12 4:10 6:3 15:11 27:1 40:2 42:1 43:1 59:10 68:2 76:10 79:9 87:7 121:1 126:1 128:1 141:1 144:2 153:1 157:1 159:8 170:2 208:5 241:1'),
            (30,'0:3 3:3 15:2 32:1 53:1 59:2 76:3 111:1 128:3 129:2 141:1 144:3'),
            (19,'0:2 3:2 4:1 15:1 27:1 33:1 59:1 76:2 128:2 129:1 141:1 144:1 160:1'),
        ],[
            (1, [], 10, '0:13 3:13 4:14 5:5 6:5 15:8 32:10 40:1 43:7 48:5 59:14 62:3 76:11 79:14 111:4 128:3 153:1 158:12 169:3 170:1 205:5 220:7 241:4'),
        ]),
        (12,[
            (35,'0:9 1:6 3:12 4:4 9:6 13:5 15:6 19:3 40:2 41:5 47:2 49:5 51:7 54:4 57:2 60:3 64:4 72:2 75:5 81:3 126:2 127:8 133:2 134:3 137:1 141:3 156:2 160:1 193:1 217:1 228:2'),
            (24,'0:118 1:123 3:150 4:103 9:70 11:12 15:76 27:1 33:1 36:21 40:25 41:43 42:4 47:16 49:26 54:97 57:7 59:72 60:77 64:51 70:29 73:43 74:4 75:6 77:6 80:50 81:33 127:57 128:19 133:50 134:26 142:64 146:3 156:32 160:12 228:67 235:29'),
            (43,'0:27 1:34 3:36 4:18 9:33 13:24 18:4 19:14 27:2 31:3 34:4 36:14 40:15 41:17 49:26 51:27 54:15 57:18 64:13 69:2 70:10 72:8 75:24 79:3 81:11 108:3 111:3 118:1 127:32 133:18 134:10 137:7 216:3 236:10'),
            (21,'0:65 1:49 3:83 4:18 9:35 13:44 15:51 36:8 40:21 41:11 51:45 54:16 57:1 60:5 64:39 65:8 69:4 70:5 72:29 73:16 126:1 127:65 130:3 133:13 134:22 137:27 142:28 146:1 147:6 156:44 176:18 193:20 241:10'),
            (15,'0:62 1:46 3:66 4:82 5:21 9:17 13:1 15:31 18:2 34:21 36:34 40:16 41:31 42:1 47:20 49:34 57:21 59:14 72:30 75:18 78:3 81:18 127:48 128:2 130:6 133:11 142:17 160:39 176:12 182:14 217:12 228:36 241:20 258:4'),
            (26,'0:78 1:29 3:81 4:3 5:2 9:20 13:55 15:39 24:22 26:6 34:12 36:19 41:4 47:13 49:33 51:55 54:42 60:48 70:3 75:31 76:16 80:19 111:2 122:20 127:33 142:36 153:25 182:3 217:19 228:32 241:13'),
            (33,'3:11 4:14 5:3 9:27 13:2 18:6 19:19 24:2 48:3 49:17 51:15 57:7 59:4 64:1 73:2 76:3 80:18 118:5 126:14 127:4 128:12 130:1 133:9 137:6 141:1 151:3 156:7 160:3 217:10 228:14 235:6'),
            (41,'0:15 3:12 4:6 18:9 19:2 24:1 26:1 27:1 33:3 34:1 47:8 49:3 51:7 57:2 59:5 69:2 74:7 76:6 80:3 108:1 127:9 128:6 129:2 135:4 156:4 193:1 235:3 241:1'),
            (34,'3:5 9:8 15:4 19:3 24:1 36:3 47:1 51:3 57:3 69:1 76:1 80:2 81:4 88:1 121:1 128:5 129:2 137:1 141:3 142:1 151:7 169:1 228:2 229:3'),
            (31,'0:1 3:5 4:1 9:6 15:1 18:2 19:2 36:2 40:1 49:1 51:3 54:1 59:1 73:2 76:3 81:4 111:1 121:2 128:4 129:2 137:1 141:2 151:6 160:2 229:2'),
            (42,'0:2 1:1 3:8 4:2 9:10 19:4 36:4 42:1 43:9 54:4 57:4 69:8 74:1 80:12 94:6 111:1 116:1 127:1 128:6 151:10 169:4 214:2 227:1'),
            (30,'0:1 3:2 9:2 13:1 15:3 36:1 47:1 49:1 57:1 59:1 76:1 79:1 88:2 127:2 137:1 141:2 159:1 169:1 225:1'),
            (32,'0:5 3:6 4:3 9:3 15:7 24:1 34:1 36:2 48:2 49:5 54:2 57:2 59:1 74:2 76:2 79:3 80:4 127:6 137:2 141:2 151:1 169:2 214:1 225:2'),
        ],[
            (1, [], 10, '0:1 3:12 4:11 9:11 15:2 27:10 33:8 40:6 49:3 59:2 64:2 75:2 76:8 88:1 121:2 128:6 134:2 141:1 151:8 158:1 160:10'),
        ]),
        (31,[
            (35,'0:8 1:1 3:6 4:9 6:6 8:4 9:8 13:1 20:4 33:3 34:8 40:4 45:10 47:1 49:2 53:1 54:4 59:4 64:2 67:2 70:4 73:8 81:1 99:7 101:4 133:8 142:2 143:1 188:6 207:2'),
            (37,'0:37 1:12 3:34 4:30 6:18 8:8 9:20 13:9 20:5 32:1 33:14 34:27 37:3 40:14 45:41 49:7 51:14 54:9 64:4 70:16 73:14 76:22 81:1 96:3 101:39 123:1 130:1 133:20 135:4 180:6 188:31 201:5 205:8 207:4 228:4 241:5'),
            (33,'1:18 3:25 4:28 6:16 8:7 9:37 11:1 12:10 13:6 30:10 33:8 34:11 40:2 45:20 51:6 54:2 59:18 64:5 67:12 73:11 78:3 99:30 118:1 128:13 133:16 134:19 142:14 160:13 188:7 197:5 205:4 218:7 231:2'),
            (34,'0:57 3:15 4:42 6:37 8:8 9:3 20:25 30:7 34:29 40:10 41:7 45:14 49:13 58:11 59:15 64:5 70:9 73:40 81:16 98:29 99:6 134:3 135:3 142:10 143:21 156:6 171:18 189:15 205:5 219:4 231:3 241:4'),
            (28,'0:16 3:4 4:9 6:4 8:8 29:2 30:2 33:4 34:6 45:1 51:1 54:4 59:8 67:2 70:2 73:10 74:1 81:6 98:10 100:4 128:2 138:1 142:3 143:8 157:2 158:1 193:3 205:2 219:1 241:1 260:2'),
            (38,'0:27 1:8 3:19 4:27 6:27 8:3 9:21 20:12 33:7 34:21 40:14 41:3 45:32 48:3 54:11 59:12 67:10 69:1 70:7 73:24 81:2 98:28 133:2 134:16 142:14 143:5 160:10 188:16 205:5 231:6'),
            (24,'0:24 3:12 4:15 6:4 8:8 20:6 30:3 33:1 45:1 49:11 58:11 59:4 64:8 70:3 73:5 76:8 81:6 100:6 121:2 128:5 135:13 142:6 143:9 171:9 203:7 260:12'),
            (43,'0:9 3:6 4:6 6:3 10:3 13:3 29:2 34:1 49:2 58:3 64:2 67:1 76:3 81:1 99:6 121:2 128:5 135:1 159:2 174:2 188:4 205:1 219:2 260:3'),
            (30,'0:2 3:2 8:1 9:2 34:1 45:2 49:1 69:1 76:1 99:2 118:1 128:2 134:1 142:3 143:1 171:4 204:1 228:1 241:1 249:1 260:2'),
            (42,'0:7 3:5 4:6 8:2 18:1 19:1 33:2 45:4 58:1 64:1 99:3 121:1 128:3 135:2 142:1 158:3 160:1 180:1 188:4 205:2 231:6 241:1 260:2'),
            (32,'0:11 3:6 4:14 8:8 9:4 15:7 19:4 30:2 45:1 49:12 58:10 59:2 64:13 70:1 76:2 99:3 122:1 134:4 137:10 171:1 188:3 207:8 241:1 249:1 260:1'),
            (41,'0:9 3:8 4:8 8:1 12:1 33:5 34:3 45:6 49:4 58:6 59:1 64:3 65:1 70:1 73:2 76:2 99:8 128:9 135:1 142:1 180:2 185:1 259:2'),
            (36,'4:3 7:1 9:3 15:1 29:1 49:1 59:1 64:2 87:1 99:2 122:1 134:3 143:1 188:1 205:2 212:1'),
            (20,'3:4 9:6 13:4 15:1 49:4 64:1 67:1 76:1 98:3 122:3 128:5 133:4 151:1 180:5 188:1 205:1 212:2 262:2'),
            (27,'4:4 7:2 9:5 15:2 33:1 49:2 59:3 64:2 86:1 98:3 122:2 128:1 133:4 141:1 143:3 180:1 188:1 205:2 212:2 218:1'),
            (23,'0:2 3:7 4:4 7:1 9:6 10:6 15:4 33:4 49:2 50:4 59:2 70:4 76:4 77:2 98:4 128:6 133:4 188:2 205:1'),
        ],[
            (1, [], 10, '0:5 3:15 7:1 9:13 10:3 15:6 29:10 38:14 59:4 64:11 65:2 71:5 89:4 98:12 122:2 133:13 142:18 157:5 180:14 205:3 242:4'),
        ]),
        (4,[
            (35,'0:14 3:9 4:12 7:2 8:5 9:1 11:1 13:4 15:6 31:1 33:1 34:6 42:4 43:2 54:4 57:4 68:8 78:1 79:1 80:10 92:2 99:5 100:1 101:2 127:4 134:2 137:1 189:7 209:3 210:1 228:8'),
            (32,'0:95 3:64 4:90 6:14 7:8 8:13 11:5 15:43 19:18 23:3 34:27 42:5 43:21 54:10 57:36 68:29 70:5 72:20 76:13 78:17 79:10 80:73 90:7 98:11 99:3 101:10 127:20 133:5 137:7 188:33 189:15 210:43 232:33 262:5'),
            (43,'0:15 3:21 4:22 7:13 9:11 11:9 12:2 13:10 31:5 34:11 42:10 51:1 57:10 68:14 70:2 73:5 79:1 80:25 84:2 88:10 92:9 94:10 98:3 99:11 100:1 101:2 127:15 128:8 134:9 136:1 170:4 181:1 189:12 228:13'),
            (37,'0:13 3:8 4:12 8:7 9:2 13:2 15:8 27:1 31:1 34:3 40:1 43:9 51:3 57:6 60:1 79:4 80:9 94:2 101:3 128:5 182:2 189:4 201:1 220:3 221:6 228:6'),
            (29,'0:32 3:25 4:18 8:11 9:4 13:7 15:21 33:13 42:7 43:2 57:11 59:3 68:10 75:3 80:10 81:3 99:15 122:2 127:9 129:1 133:4 135:2 142:11 160:5 170:11 178:5 210:16 221:4 228:19 243:10'),
            (41,'0:13 3:18 4:3 8:1 11:3 12:3 14:11 19:1 34:1 41:3 54:19 68:6 73:12 79:9 91:12 92:15 94:1 98:1 128:16 133:11 134:6 136:7 142:27 170:8 210:13 221:8 228:2 242:18 243:2'),
            (13,'0:2 3:3 4:2 9:1 15:2 54:1 68:1 80:2 92:1 128:2 134:1 142:1 188:2 210:1 228:2 242:1'),
            (27,'0:6 4:2 7:7 9:1 14:1 15:2 41:6 54:2 57:2 68:1 69:1 73:6 78:2 79:6 89:1 99:4 100:1 122:6 128:1 130:2 133:2 142:4 189:4'),
            (5,'0:2 4:1 7:2 14:1 31:1 41:3 70:1 73:2 79:3 99:3 121:1 122:1 130:2 133:1 142:1 209:1'),
        ],[
            (1, [], 10, '0:22 4:45 7:115 9:83 11:95 15:116 40:10 54:128 57:175 70:155 75:45 77:26 78:83 79:72 92:23 99:60 122:60 130:15 133:54 162:85 170:12 185:98 189:105 191:25 192:15 200:75 243:19'),
        ]),
        (1,[
            (24,'0:2 4:4 6:3 9:5 29:1 30:1 45:1 48:1 49:6 51:2 56:3 57:2 65:3 71:1 73:2 114:5 127:4 130:1 133:3 135:1 138:1 144:6 151:1 212:1'),
            (36,'0:2 4:3 6:2 9:2 29:1 30:1 43:1 44:1 49:2 54:1 57:3 65:2 73:1 114:2 127:2 134:1 135:1 144:3 151:1 221:1'),
            (15,'4:2 7:1 9:1 49:2 56:2 65:1 114:1 116:1 127:1 132:1 133:1 144:1 220:1 243:1'),
            (40,'0:5 3:4 6:5 9:6 14:1 29:3 31:1 43:2 49:7 51:12 65:2 73:7 80:4 114:5 116:2 121:1 127:6 133:2 135:1 137:5 144:8 151:4 152:1 156:1 158:3 206:1 220:2 228:1'),
            (41,'0:11 3:2 4:12 6:10 12:2 13:8 14:3 29:4 30:7 42:1 43:6 49:8 51:2 56:9 59:3 68:1 73:4 116:4 127:5 133:4 135:2 137:1 144:7 157:1 158:3 170:1 220:8'),
            (34,'3:1 4:3 6:3 9:3 13:2 29:1 39:2 49:4 65:1 70:1 73:2 114:2 116:2 133:3 137:1 142:1 144:3 151:2 169:2 191:2 220:1'),
            (33,'4:5 6:2 9:4 29:1 30:5 44:1 49:5 51:1 56:4 73:1 127:4 132:2 133:2 135:1 137:1 144:5 151:1 212:3 220:1'),
            (32,'0:1 3:1 4:2 6:2 9:2 45:1 49:3 56:1 69:1 71:1 80:1 114:2 116:1 127:1 133:2 144:1 169:1 191:1 220:1'),
            (43,'0:2 3:1 4:2 6:3 9:2 13:4 43:1 49:2 69:1 70:1 73:1 114:2 116:2 127:1 151:1 159:2 169:2 191:2 228:1'),
            (38,'0:4 3:1 4:4 6:3 29:2 43:4 59:2 114:1 116:1 136:2 144:3 191:2 208:1 220:4'),
            (26,'0:7 3:1 4:6 6:1 13:3 14:1 49:8 73:3 89:2 114:7 116:1 127:7 133:1 135:1 144:5 158:2 191:4 193:4 212:4 220:1'),
        ],[
            (1, [], 10, '0:234 3:426 4:213 6:468 9:766 13:298 29:255 42:85 49:404 59:213 69:191 73:574 114:319 121:426 127:234 128:298 133:213 136:383 141:511 144:702 151:553 158:234 169:787 212:106 227:128'),
        ]),
    ]),
    (4,[
        (37,[
            (41,'0:181 1:117 2:18 3:156 4:90 5:10 6:13 8:25 10:73 11:3 13:89 14:6 18:26 25:38 30:38 40:44 43:1 46:4 49:41 51:31 53:6 54:73 57:44 58:19 60:40 61:24 62:5 72:7 76:149 96:9 144:16 155:62 156:18 158:29 159:10 192:25 197:10 201:20 220:44'),
            (31,'0:45 1:37 2:4 3:39 4:20 5:1 7:2 9:2 10:1 13:24 18:7 24:2 36:2 38:5 45:19 49:5 52:19 54:8 61:10 62:10 69:2 74:1 76:30 83:1 111:1 149:3 156:20 158:3 159:13 188:11 190:6 192:4 202:12 204:2 212:4 230:9 258:2'),
            (43,'0:93 1:67 2:12 3:78 4:78 7:4 10:18 13:17 14:7 23:15 25:13 30:2 40:22 43:7 47:7 49:12 57:19 60:55 68:11 73:3 76:65 79:1 80:2 111:4 121:19 146:19 149:7 159:22 169:21 178:1 188:59 202:8 212:11 228:10 243:23'),
            (34,'0:192 1:83 2:28 3:103 4:145 7:69 10:2 13:47 14:8 25:104 27:6 30:66 38:34 40:14 46:31 49:71 52:4 57:83 60:47 76:122 80:12 84:8 89:8 104:7 122:23 144:63 156:25 169:43 190:6 192:64 204:8 211:13 220:47 221:11 227:7 243:16'),
            (35,'0:96 1:47 2:37 3:56 4:69 5:4 7:7 10:3 13:22 27:7 29:13 40:27 43:19 45:29 49:25 53:15 57:38 60:29 84:4 86:2 89:4 104:37 111:4 121:2 153:1 155:22 159:38 178:11 188:32 191:4 212:30 220:29 227:8 228:3 230:31 243:9'),
            (24,'0:5 1:3 2:2 3:2 4:6 5:1 9:1 11:1 25:2 27:2 43:3 56:4 57:1 60:3 76:4 84:2 115:3 128:1 144:6 159:4 178:2 202:2 212:3 230:1 249:1'),
            (39,'0:42 1:25 2:4 3:33 4:13 10:7 13:35 14:6 18:5 27:6 30:8 36:9 38:6 43:7 46:2 52:22 60:13 76:29 94:6 96:6 155:28 158:1 159:19 177:6 178:8 188:12 204:15 220:8 227:6 230:6'),
            (36,'0:19 1:8 2:1 4:15 13:5 14:5 19:6 25:5 27:1 29:4 36:8 43:8 48:2 49:2 53:5 57:12 60:1 76:11 111:4 115:5 144:12 146:5 155:6 159:11 176:4 182:1 192:2 197:2 204:12 212:11 230:2 243:1'),
            (26,'0:17 1:10 2:2 3:12 4:11 13:7 14:3 27:8 30:4 36:3 42:3 43:3 49:4 53:4 54:5 60:10 76:13 111:2 115:3 144:8 153:1 159:3 188:5 191:6 197:3 204:2 212:2 220:5 243:3'),
            (42,'0:6 3:6 4:1 13:4 18:4 27:1 38:2 39:1 42:2 43:1 60:1 111:2 115:1 121:2 128:1 144:3 155:4 169:4 172:1 178:1 192:1 204:1 212:1 220:3 227:3'),
            (20,'0:14 3:8 13:13 18:8 19:5 30:1 36:6 43:3 76:9 104:2 115:1 128:2 133:1 137:2 144:2 155:12 159:6 169:7 176:2 178:6 204:4 205:3 220:6'),
            (16,'0:8 2:3 3:8 4:8 18:1 19:4 39:5 40:4 42:4 49:4 53:7 56:7 62:1 76:9 84:7 94:7 104:1 112:2 128:2 144:9 146:3 155:7 159:7 192:1 220:6'),
            (6,'0:17 1:4 3:16 4:11 10:7 13:7 18:9 27:4 42:5 49:7 53:5 56:2 76:8 112:1 115:1 121:4 137:9 155:3 159:5 172:2 185:1 188:3 192:5 212:2 220:8 243:4'),
            (28,'0:6 2:3 3:2 4:4 10:3 13:3 14:1 19:4 23:2 36:1 38:4 42:4 49:2 53:2 56:4 62:1 84:2 94:2 112:1 155:3 159:4 172:3 204:3 212:3 220:3 225:3'),
            (5,'0:2 2:1 3:3 4:3 10:2 25:1 38:2 39:1 49:1 60:1 62:1 76:2 94:1 104:1 121:1 197:1 220:1'),
            (40,'0:2 2:2 3:1 10:1 11:1 19:1 27:2 36:1 38:2 53:1 56:2 58:1 76:1 155:1 172:2 192:1 197:1 212:1 220:1'),
            (25,'0:2 3:1 4:3 10:2 11:2 13:2 23:1 36:2 38:2 53:1 56:3 76:3 84:1 94:2 111:1 121:1 159:1 188:1 197:1 220:1'),
            (33,'3:1 4:1 13:3 18:1 19:2 39:3 51:2 56:1 60:2 76:3 84:2 159:1 188:1 197:1 205:1'),
            (15,'0:11 3:5 4:10 7:5 10:5 13:7 18:5 28:5 38:5 39:1 49:6 56:5 58:6 69:7 74:3 76:2 111:2 114:7 161:1 172:2 197:1 205:2'),
            (3,'0:3 3:1 10:1 23:1 27:2 49:2 51:3 56:2 76:1 80:2 114:2 121:1 159:1 161:1 188:1 212:1 220:1'),
        ],[
            (1, [], 10, '13:1 36:1 39:1 51:1 69:1 111:1 114:1 133:1 141:1 205:1'),
        ]),
        (24,[
            (35,'0:70 1:73 3:60 4:69 12:30 28:5 40:5 41:2 43:12 44:63 45:14 46:13 48:8 49:43 54:19 56:40 59:14 62:33 65:2 67:12 68:3 70:15 75:14 84:10 104:22 113:27 127:2 142:6 147:10 153:5 155:5 159:21 162:27 197:12 210:20 228:25'),
            (43,'0:37 1:42 3:39 4:44 12:22 14:1 28:1 43:3 44:44 48:11 49:24 53:8 54:9 56:14 59:12 61:18 62:8 65:2 69:2 71:1 74:2 76:19 100:5 102:5 108:7 116:18 127:8 138:7 146:16 151:5 159:6 162:18 194:7 197:7 202:11 228:6'),
            (25,'0:157 1:127 3:149 4:120 10:9 12:43 24:15 25:23 28:14 36:4 44:92 46:26 48:8 53:1 54:78 58:2 59:37 62:112 76:131 84:11 89:1 108:21 113:47 116:26 126:10 142:59 144:73 153:6 155:51 159:31 162:26 185:25 190:15 191:15 202:26 232:25'),
            (34,'0:38 1:41 3:35 4:36 12:22 20:1 25:10 30:13 44:18 45:20 49:22 51:7 56:9 59:12 60:8 61:26 73:4 76:26 82:5 102:7 104:1 113:5 133:1 142:17 146:5 147:17 151:13 156:11 162:20 169:7 180:5 210:22 217:7 258:1'),
            (36,'0:43 1:38 4:27 5:5 9:1 12:11 30:22 44:14 48:9 49:18 52:22 54:7 57:3 59:13 61:20 67:3 73:24 76:19 84:2 100:12 111:5 127:20 142:1 144:20 147:17 155:23 159:11 162:15 198:6 210:14 212:1 222:2 235:9 249:33'),
            (41,'0:31 1:21 2:10 3:26 4:23 12:5 25:5 28:2 30:5 45:9 49:1 54:9 56:1 59:16 61:14 67:3 69:2 73:1 76:2 89:1 100:4 106:4 127:7 138:5 142:3 144:17 155:13 159:17 162:10 210:6 218:5 222:2 258:17'),
            (23,'0:8 1:6 3:10 4:9 9:10 43:1 44:6 48:2 49:12 52:9 56:5 73:1 100:3 103:2 104:4 113:11 116:1 127:1 144:3 147:9 151:2 155:5 185:3 210:6 212:8 218:2 228:3 253:3 258:3'),
            (14,'0:8 1:5 3:5 4:10 5:10 30:8 40:1 44:1 49:4 59:4 67:4 100:3 113:5 127:2 130:2 142:8 144:7 146:1 147:9 151:8 159:10 180:1 190:13 197:2 210:8 211:13 218:1'),
            (40,'0:4 5:4 9:1 30:4 42:2 44:3 46:1 49:3 52:6 67:1 71:6 86:8 100:3 103:2 113:5 127:1 133:4 147:5 155:3 159:3 163:1 178:2 210:3 218:1 223:1'),
            (26,'0:7 1:3 4:4 5:9 24:4 30:7 44:10 49:5 52:2 61:1 67:6 71:6 75:3 86:8 89:5 103:1 113:7 126:1 127:1 133:7 138:4 144:1 146:1 147:4 159:10 162:7 191:8 199:2 210:5 222:2'),
            (38,'4:4 5:2 15:1 30:3 43:1 44:4 59:2 74:4 76:2 86:5 102:2 113:2 133:1 138:2 147:2 150:4 155:2 163:1 169:2 199:1 210:2 253:1'),
            (28,'0:3 4:4 5:2 9:2 30:4 36:2 44:2 49:2 56:2 59:2 67:1 71:6 74:2 86:8 100:8 113:6 138:6 146:4 147:5 150:4 159:6 178:5 185:1 199:1 218:1'),
        ],[
            (1, [], 10, '0:5 4:9 5:1 30:2 43:7 44:9 49:1 58:3 73:2 86:5 113:7 127:1 150:3 159:6 162:2 163:2 190:2 198:1 232:1 253:7 258:6'),
        ]),
        (35,[
            (28,'0:76 1:73 3:73 4:41 8:7 10:6 12:24 13:58 40:15 42:4 46:15 49:35 53:24 54:10 57:1 59:36 69:1 72:37 75:20 79:9 84:1 86:19 89:12 98:27 113:27 143:10 147:2 151:23 156:17 159:20 176:14 188:7 192:8 194:7 200:14 208:7 210:22 223:12'),
            (39,'0:60 1:69 2:22 3:61 4:54 12:40 13:43 30:9 38:6 43:11 44:21 46:9 48:19 49:44 59:36 62:28 69:3 72:19 82:10 89:32 98:16 104:15 127:13 147:6 151:21 155:6 159:5 162:29 177:4 188:20 190:11 208:18 210:13 220:13 223:5 227:4 230:16'),
            (29,'0:95 1:65 3:65 4:53 5:3 6:8 7:15 11:2 13:39 44:35 46:27 49:14 53:41 57:10 58:3 59:27 67:2 72:35 74:2 82:2 98:26 111:6 113:35 127:11 130:2 151:2 156:45 157:4 159:44 163:11 169:1 190:6 194:12 197:3 208:17 228:50'),
            (31,'0:8 1:6 3:16 4:9 10:2 12:8 13:7 38:5 40:1 41:4 49:6 58:1 59:3 75:3 99:5 104:5 113:6 119:4 143:6 147:1 156:3 159:2 176:6 188:3 192:2 197:4 228:4'),
            (32,'0:24 1:20 3:23 4:27 12:12 30:1 43:9 46:12 49:1 57:4 59:19 71:1 72:7 80:12 83:4 84:9 98:13 104:3 113:15 127:3 137:5 147:12 156:8 159:8 176:6 188:8 197:3 200:6 208:9 227:16'),
            (41,'0:4 3:3 4:3 12:3 13:1 40:3 43:4 49:2 54:1 57:2 62:2 84:3 91:4 98:1 99:1 104:1 114:3 154:1 162:1 167:1 170:1 176:1 208:2 220:3 227:1 242:3 243:3'),
            (42,'0:14 3:18 4:14 5:2 12:8 21:3 25:2 30:2 40:6 41:9 43:9 54:6 57:6 83:4 84:1 99:9 111:8 113:18 143:1 147:9 151:9 156:1 188:9 189:3 192:1 220:2 227:10 228:3 243:14'),
            (34,'0:3 1:1 3:4 4:5 12:4 40:3 41:3 49:4 57:2 59:1 68:1 73:1 84:2 88:2 91:2 103:2 104:2 113:4 143:2 147:2 157:1 189:3 192:1 243:2'),
            (26,'0:11 1:3 3:12 4:13 12:4 13:1 41:6 73:1 79:3 84:2 88:3 91:3 103:4 104:4 110:1 112:1 113:9 127:7 147:5 154:2 159:8 188:14 190:2 212:2 220:2 227:6 228:1 243:7'),
            (36,'0:2 4:3 12:3 21:4 43:2 57:1 59:3 68:2 79:1 83:1 84:2 86:2 88:1 113:1 127:2 136:1 147:3 155:2 159:2 188:1 208:2 243:1'),
            (20,'0:2 3:2 13:2 40:1 43:1 54:1 68:1 91:1 98:1 113:1 155:1 159:1 178:1 228:1'),
            (23,'0:6 3:9 4:9 10:2 12:6 21:2 42:7 49:2 59:6 62:1 68:4 79:3 84:3 98:3 103:1 104:3 110:3 113:9 127:1 136:4 147:6 151:3 176:3 188:3 227:1'),
        ],[
            (1, [], 10, '0:26 3:14 4:29 5:17 12:5 18:14 21:13 30:21 38:48 56:9 69:14 84:5 86:24 88:12 89:7 98:4 151:5 155:14 159:38 162:5 188:34 220:10 227:10 228:9 243:48'),
        ]),
        (43,[
            (39,'0:138 1:120 2:16 3:141 4:117 10:23 12:52 13:83 14:10 43:37 44:35 46:25 48:35 49:22 52:60 56:28 59:54 62:80 67:23 72:7 75:36 76:82 78:6 87:12 98:12 99:49 108:19 116:49 118:15 127:43 147:13 151:12 159:41 162:38 188:20 202:60 204:1'),
            (23,'0:110 1:145 3:160 4:110 6:5 10:30 11:40 12:15 13:90 25:15 43:10 44:50 48:40 49:40 51:25 53:35 54:15 57:5 58:5 59:15 60:20 62:95 72:40 76:145 98:30 108:10 116:55 127:40 147:30 148:35 151:50 176:15 188:45 200:15 204:25'),
            (28,'0:15 1:9 2:1 3:7 4:7 10:1 13:7 18:2 29:2 38:2 49:1 51:4 57:4 59:3 60:1 61:1 65:5 72:1 75:9 86:3 98:4 116:1 118:1 130:3 138:2 146:7 148:1 159:12 176:2 191:1 202:11'),
            (26,'0:17 1:13 3:5 4:14 10:2 12:1 29:4 41:1 43:1 49:3 53:1 54:1 58:1 61:2 65:6 71:2 76:6 78:2 80:4 82:2 98:3 110:1 127:3 146:9 158:2 159:9 162:5 190:10 197:1 201:4 202:8 228:3 243:1'),
            (41,'0:6 3:2 4:3 10:4 12:1 18:6 40:3 57:3 59:2 65:1 72:1 75:3 87:1 108:1 130:4 146:3 158:1 159:5 162:2 197:1 201:3 229:1'),
            (34,'0:5 1:1 3:2 4:5 9:1 18:4 38:1 40:4 44:4 49:2 58:1 59:2 65:2 68:1 72:2 74:1 76:2 86:2 111:2 121:2 130:1 146:4 148:2 151:3 157:2 169:1 190:3 202:3'),
            (36,'0:10 1:1 4:12 18:13 38:2 40:10 43:3 44:10 49:2 57:7 59:2 65:4 69:2 76:1 82:2 86:3 87:2 96:1 111:1 121:2 127:1 146:6 148:6 151:1 158:3 159:10 175:2 188:5 197:4 229:2 230:8'),
            (32,'0:5 3:6 4:6 12:1 18:9 38:4 43:2 44:6 59:3 71:1 76:2 96:1 116:1 127:1 130:2 146:4 148:4 158:3 159:5 176:1 188:2 190:4 197:4 202:1 214:1 227:1 229:4'),
            (17,'0:3 3:2 4:4 18:2 40:4 44:2 59:1 68:1 94:1 96:1 121:1 146:1 148:1 159:3 162:1 190:2 228:2 230:1 243:1'),
        ],[
            (1, [], 10, '0:5 2:1 4:6 11:1 28:7 32:6 33:8 40:4 43:4 44:5 49:14 65:3 67:6 69:2 75:1 86:3 107:8 138:7 146:8 147:1 148:9 159:1 188:10 190:4 197:10 214:3'),
        ]),
        (20,[
            (23,'0:293 1:192 3:332 8:16 9:42 12:65 13:339 24:55 43:43 44:22 49:111 54:15 59:8 67:30 76:250 99:145 102:8 113:161 116:47 126:53 127:25 135:30 144:39 151:107 153:8 155:30 156:178 169:68 170:30 171:60 177:197 192:22 208:68 210:78 221:32 231:22'),
            (41,'0:128 1:126 3:154 5:14 8:17 12:51 13:177 14:7 18:16 40:1 43:11 49:61 54:63 67:1 71:23 75:72 76:53 97:15 98:10 104:19 118:57 127:24 130:21 146:23 155:12 156:92 157:21 159:46 162:22 177:43 180:72 201:23 208:46 210:89'),
            (40,'0:15 1:12 3:14 5:11 9:8 14:2 40:11 41:5 44:18 49:8 59:2 71:8 76:9 86:13 98:13 113:20 116:4 146:14 147:4 151:21 153:5 156:2 157:8 159:7 162:4 163:1 177:7 180:12 190:9 202:4 211:2 214:16'),
            (25,'0:89 1:91 3:77 5:84 13:150 14:27 43:10 44:28 71:23 75:31 76:86 86:50 96:25 113:63 116:46 126:45 130:53 146:23 151:86 156:61 157:100 159:14 177:53 180:65 188:23 190:39 191:19 201:77 208:14 214:28 220:11 221:21'),
            (39,'0:7 1:1 5:4 9:11 12:1 13:16 18:5 29:4 30:14 49:12 60:2 67:2 71:8 76:4 86:8 98:14 126:11 147:8 150:1 151:16 157:4 163:4 169:2 175:4 177:1 180:5 190:7 208:4 210:5 214:9'),
            (28,'0:2 1:1 3:1 9:3 49:4 54:3 59:1 65:2 71:2 73:1 86:2 96:1 98:3 113:4 129:1 146:4 147:1 151:2 156:1 176:1 208:1'),
            (31,'0:1 3:4 9:5 13:3 44:1 49:3 54:3 65:1 71:1 73:1 76:2 96:3 98:2 102:1 113:6 147:2 151:2 156:3 157:1 175:1 180:2 228:1'),
            (10,'0:8 3:1 5:9 9:7 18:4 25:1 30:4 43:2 49:15 57:4 65:14 71:9 72:1 86:5 97:2 98:5 104:2 116:16 127:15 144:5 146:19 151:14 156:1 159:7 162:4 189:2 190:13 210:9'),
            (32,'0:3 5:2 30:3 49:3 54:1 71:4 80:1 82:6 98:3 104:1 113:3 127:3 130:2 134:1 144:2 146:3 151:1 156:1 169:1 180:3 214:2'),
            (36,'9:4 13:2 14:3 18:1 27:5 30:4 40:2 73:2 86:4 88:7 102:1 121:1 127:1 144:3 146:2 156:2 180:7 208:1 210:3 214:5'),
            (30,'0:3 3:1 5:2 9:2 12:1 13:7 25:1 30:5 49:1 73:1 83:1 86:7 88:5 97:1 98:4 104:1 113:2 116:1 127:2 130:4 146:1 157:2 169:4 180:4 210:4 214:6'),
            (29,'0:1 3:1 9:1 27:2 71:1 86:2 88:2 113:2 130:2 144:2 146:1 156:1 158:1 179:1 180:2 210:1 214:2'),
            (42,'0:1 3:1 5:2 13:3 24:1 30:2 54:2 75:1 83:2 116:1 130:2 133:1 156:1 180:1 201:1 203:1 210:1 214:1 216:1'),
            (12,'3:2 9:1 12:2 13:4 24:2 27:2 30:1 73:4 83:4 88:6 91:2 113:1 116:2 127:5 147:2 156:6 176:1 179:3 180:2'),
        ],[
            (1, [], 10, '0:1 3:1 9:1 24:4 27:4 30:1 49:1 71:5 83:8 88:8 116:8 127:1 130:7 144:9 155:2 179:7 188:2 203:8 214:4'),
        ]),
        (38,[
            (32,'0:38 1:16 3:44 4:13 5:6 10:39 12:8 14:8 18:6 24:12 48:10 51:5 52:15 57:9 59:12 69:8 76:42 84:8 89:8 98:6 104:6 108:7 113:36 116:2 127:12 142:32 146:7 147:5 151:4 155:18 156:3 177:20 210:12 220:3 241:9'),
            (41,'0:36 1:33 3:38 4:4 5:3 12:9 13:39 25:2 30:10 38:10 48:6 51:1 53:19 76:38 89:6 96:2 97:2 98:4 108:2 116:5 142:5 144:2 155:13 156:25 162:10 167:10 177:7 208:6 210:32 218:1 242:7'),
            (28,'0:19 1:12 3:28 4:17 10:19 13:4 14:8 25:6 41:6 42:9 52:15 59:17 66:1 86:21 89:5 98:3 108:3 111:4 112:33 113:48 142:34 147:36 151:35 155:1 156:7 167:4 177:18 183:6 208:8 210:3 212:2 220:26 223:31'),
            (31,'0:10 1:5 3:15 4:2 9:6 10:8 12:4 13:4 28:2 52:5 59:1 65:1 69:1 76:14 89:3 96:2 98:5 103:2 111:4 113:15 142:9 147:4 151:8 155:9 162:4 167:3 177:7 204:5 241:3'),
            (39,'0:14 1:6 3:6 4:26 10:5 13:6 14:20 18:4 19:2 25:22 30:2 42:7 46:25 52:4 56:16 59:3 76:24 84:5 88:6 112:2 116:22 127:23 151:10 162:5 188:6 189:2 208:13 218:1 220:11'),
            (42,'0:11 3:11 4:18 5:5 14:7 25:15 38:1 41:4 42:9 53:1 57:13 65:1 84:3 96:1 111:4 113:11 116:13 127:10 144:10 146:11 150:2 151:6 162:3 176:3 178:2 181:2 210:2 220:11 228:12 243:3'),
            (34,'0:6 3:8 4:6 9:1 25:3 41:2 57:4 59:2 65:3 76:4 84:1 104:3 111:1 112:5 113:9 116:3 134:5 142:4 144:4 146:4 147:3 156:5 167:6 210:3 220:4 243:1'),
            (23,'0:9 3:14 4:8 9:8 13:6 25:7 42:2 48:4 53:6 57:6 59:6 76:9 84:5 88:1 103:6 104:3 111:1 112:3 113:9 116:11 127:11 144:14 155:8 176:2 212:1 214:3 218:1 220:6'),
            (25,'0:2 3:1 4:3 5:4 14:2 42:2 48:1 59:4 65:3 86:2 89:3 96:1 104:3 113:5 116:3 142:5 146:7 151:4 176:2 190:2 208:2 220:5 243:1'),
            (36,'0:1 4:1 5:3 30:2 48:1 51:2 57:2 65:2 73:1 76:1 86:1 89:1 96:1 116:2 127:1 142:3 146:2 151:1 155:1 210:3 243:2'),
            (26,'0:3 3:4 4:4 5:3 14:1 25:1 30:2 42:1 48:2 51:3 76:4 98:2 104:1 113:1 116:4 127:3 142:3 146:1 162:1 190:3 197:2 210:1 220:3 243:6'),
            (29,'0:2 3:1 4:1 18:3 51:1 59:2 76:1 80:1 86:2 89:1 127:2 141:1 146:2 150:1 155:2 210:1 220:2'),
            (19,'0:1 3:2 4:2 5:1 12:3 30:3 38:5 59:2 73:2 84:3 88:1 89:1 98:1 104:2 116:2 144:1 147:1 155:3 188:2 243:3'),
        ],[
            (1, [], 10, '3:4 9:3 30:1 38:2 46:1 48:1 59:1 73:2 76:2 84:2 89:1 104:2 111:3 116:5 141:1 150:3 155:5 176:5 210:4 220:2 243:5'),
        ]),
        (27,[
            (36,'0:31 1:15 4:34 10:31 12:17 13:14 36:24 49:25 53:1 57:11 72:4 73:2 89:1 96:2 99:4 110:27 113:7 116:10 118:16 127:1 128:8 147:3 154:2 155:14 159:21 162:21 165:9 180:3 188:4 204:7 208:1 212:3 227:21'),
            (32,'0:19 1:7 4:14 10:24 12:2 14:3 18:4 36:11 49:8 53:1 56:8 69:2 72:3 84:3 110:13 113:10 116:3 127:2 142:3 155:10 159:11 163:5 165:9 190:1 227:2 247:2 258:14'),
            (34,'0:29 1:16 4:41 10:47 12:27 13:8 14:5 36:18 49:43 56:9 62:17 72:6 76:6 86:1 89:8 98:7 110:37 113:15 116:24 118:3 121:3 128:10 135:5 142:11 144:5 151:19 162:36 167:11 190:4 218:10 220:1 227:11'),
            (41,'0:39 1:34 2:2 4:32 8:9 10:28 12:6 13:28 14:13 33:2 49:32 53:28 62:15 65:4 76:4 98:4 110:21 116:21 128:17 144:2 148:2 155:26 159:24 162:32 208:17 218:21 227:6 228:2 258:15'),
            (28,'0:33 1:23 4:31 5:10 10:19 12:5 13:16 36:10 49:14 53:17 56:17 69:1 72:10 75:2 86:24 98:8 110:7 113:23 116:2 128:15 144:2 147:12 151:15 154:22 159:12 188:2 192:12 212:14 220:17'),
            (26,'0:74 1:37 4:75 10:59 12:7 13:25 14:19 36:59 42:3 48:25 49:57 53:14 72:32 86:6 98:21 104:8 110:33 113:41 116:22 144:13 147:4 159:34 166:11 188:7 190:60 192:8 212:16 218:1 258:43'),
            (29,'0:38 1:24 4:33 10:39 13:5 36:24 49:25 52:15 56:13 68:4 69:10 72:6 73:1 86:5 98:3 110:21 113:24 144:2 150:10 155:15 159:23 162:13 190:7 212:4 227:23 237:2'),
            (39,'4:3 10:2 13:4 18:1 56:1 83:4 86:2 98:1 104:1 112:4 116:6 128:7 147:1 150:3 155:3 159:2 188:4 190:1 192:1 212:1 217:3 258:3'),
            (23,'0:1 4:3 10:1 13:1 49:2 53:1 104:1 110:3 113:1 116:3 128:3 136:1 144:1 148:3 151:1 188:2 192:1 212:1 217:1 258:2'),
            (25,'0:3 1:1 4:4 5:2 38:2 65:2 86:2 89:1 96:2 113:3 116:1 141:1 144:1 155:1 159:5 188:2 190:3 237:1 243:3 258:3'),
            (31,'0:4 4:7 10:5 18:7 38:7 49:5 65:4 83:1 86:3 89:1 98:2 113:2 141:2 147:4 148:1 150:3 158:2 159:4 188:2 190:5 192:2 217:1 228:4'),
            (5,'0:1 4:4 14:1 18:1 38:5 49:3 68:2 84:1 86:3 98:3 110:1 116:4 150:3 155:1 159:2 214:1 227:2 243:5'),
        ],[
            (1, [], 10, '4:1 12:2 18:2 38:2 56:2 59:2 84:1 147:2 162:1 176:1 188:2 192:1'),
        ]),
        (2,[
            (28,'0:22 3:24 4:23 10:3 11:7 12:2 24:3 25:1 27:1 28:2 36:6 42:3 49:9 53:5 59:6 70:7 72:5 98:4 99:17 110:2 128:21 146:16 151:3 157:14 166:2 185:6 188:3 192:1 208:3 223:3 225:14 241:12'),
            (41,'0:9 3:15 4:10 10:4 11:6 24:2 28:1 38:1 49:5 53:5 58:1 70:4 76:2 96:3 99:7 104:1 127:3 128:11 146:4 155:3 157:7 185:3 227:8 241:7'),
            (34,'0:3 3:5 4:5 10:2 11:3 36:1 38:1 49:2 70:1 72:1 99:4 103:1 110:1 128:4 146:2 151:1 157:3 168:1 185:2 227:3 241:2 258:1'),
            (39,'0:32 3:48 4:30 5:7 10:4 13:18 25:2 28:5 46:17 59:9 66:8 99:18 103:8 112:7 127:28 128:20 147:2 150:1 151:11 155:6 157:23 168:9 185:3 188:26 223:15 225:24 241:7'),
            (32,'0:13 3:14 4:9 10:4 11:2 36:1 38:4 53:3 59:5 66:3 70:2 99:5 104:5 106:1 111:4 127:10 146:5 151:2 155:4 157:5 188:5 223:4 225:6 241:5'),
            (25,'0:3 3:7 4:5 5:1 11:2 28:3 53:1 111:1 112:1 128:7 144:7 154:2 157:4 158:2 185:4 223:5 225:2'),
            (26,'0:5 3:16 4:17 9:2 10:3 11:6 12:5 13:1 28:3 49:7 51:1 61:2 99:15 127:14 133:2 146:4 147:10 157:11 158:1 185:9 192:3 197:2 223:1 225:11 249:2'),
            (36,'0:4 4:7 11:3 13:1 49:2 51:1 73:1 87:3 99:7 110:1 127:5 128:3 144:1 146:2 147:4 148:1 151:1 157:6 185:3 192:1 212:1 225:6 249:3'),
            (33,'3:2 4:3 10:1 11:1 49:2 98:2 110:1 127:1 128:2 146:2 150:2 157:1 185:1 192:1 212:1 223:1 225:1'),
            (12,'0:3 3:3 4:1 28:2 49:1 51:1 58:1 59:1 69:2 103:1 127:3 147:3 158:2 225:1'),
            (23,'0:3 3:5 4:4 10:5 12:1 49:4 51:1 58:3 68:2 69:1 98:4 104:1 127:3 128:2 150:1 151:1 188:1 225:1'),
            (40,'0:4 3:4 10:1 28:1 38:3 49:2 71:2 89:1 98:3 127:1 144:3 157:2 158:2 180:3 188:1 225:2'),
            (31,'0:3 3:2 4:2 10:3 38:1 69:1 98:2 141:2 157:3 162:1 180:1 201:1 205:1 225:2'),
            (16,'0:1 3:1 4:1 98:1 127:1 144:1 157:1 188:1 225:1'),
            (29,'0:2 3:1 4:1 10:2 28:1 59:1 69:1 98:1 127:1 141:1 157:1 158:1 162:1 208:1 225:1'),
            (15,'0:2 3:2 4:2 10:2 28:1 38:2 49:1 58:1 59:1 68:1 69:1 98:1'),
            (5,'0:2 3:2 10:2 27:2 38:1 89:2 141:1 157:2 201:1 225:2'),
        ],[
            (1, [], 10, '3:1 10:2 12:2 27:1 38:2 51:2 56:1 58:1 59:2 98:1 158:1 162:1 185:2 188:2'),
        ]),
    ]),
    (7,[
        (37,[
            (43,'0:183 1:151 2:9 3:153 4:133 6:13 10:19 11:17 13:49 18:31 25:12 30:7 33:1 38:12 41:16 49:13 52:21 54:32 56:25 60:61 61:13 64:66 68:47 69:15 73:13 76:180 80:55 81:3 106:5 137:7 188:93 189:13 194:63 197:13 202:15 212:34 213:15 216:4 230:7'),
            (41,'0:1167 1:916 2:449 3:681 4:827 5:41 8:786 10:142 11:793 13:729 18:461 25:338 28:163 32:173 38:243 41:55 53:118 54:651 56:171 57:90 60:328 61:193 64:680 65:349 68:441 69:102 70:342 76:1959 89:226 104:41 106:41 155:493 177:178 217:833 220:274 221:358 249:184'),
            (39,'0:366 1:186 2:86 3:315 4:136 5:34 13:230 15:112 24:44 25:23 38:45 40:5 41:51 48:16 52:185 60:123 62:21 64:84 68:165 69:34 76:281 122:15 155:104 159:7 169:25 177:14 182:11 188:114 190:29 191:22 202:119 211:55 212:3 214:40 217:7 220:2 230:75 257:27'),
            (35,'0:54 1:5 2:27 3:35 4:52 5:6 7:20 9:14 11:26 13:29 15:61 24:4 45:17 49:26 54:48 57:16 60:2 64:19 65:46 68:4 72:11 73:5 74:8 80:7 104:13 111:11 121:8 156:25 190:10 194:2 195:38 197:12 217:34 220:22 221:38 228:18 230:40'),
            (34,'0:37 1:37 2:3 3:26 4:30 5:3 11:19 13:20 15:10 19:1 24:8 36:13 45:3 47:5 51:20 57:11 60:2 64:11 65:21 69:1 70:8 76:50 80:3 81:8 121:8 144:1 156:10 169:9 194:19 202:22 217:23 221:33 241:5 258:1'),
            (36,'0:35 1:1 2:9 4:16 9:4 11:9 13:6 15:34 36:6 54:29 57:5 64:14 65:10 69:11 70:2 73:11 76:13 111:13 121:4 128:4 144:9 146:11 155:18 159:1 188:5 194:6 197:13 204:10 212:12 213:3 221:24 223:2 225:4 230:18 257:21'),
            (26,'0:9 1:8 2:7 3:1 4:8 5:1 11:7 13:2 15:3 36:7 54:9 61:3 64:8 65:5 70:9 76:15 106:6 144:2 153:2 190:3 202:2 212:6 214:2 217:6 218:3 220:15 223:2 224:1 258:1'),
            (25,'0:27 1:10 2:12 3:21 4:13 5:1 11:8 13:15 15:10 36:4 38:6 53:2 54:21 56:5 64:9 65:11 68:16 69:9 76:26 96:5 106:10 121:4 128:6 155:14 192:1 194:5 197:3 213:1 220:15 225:7 258:2'),
            (6,'0:1 1:2 3:1 4:1 9:4 11:2 15:1 18:3 19:1 45:1 54:1 64:4 68:3 69:5 76:6 144:2 155:2 169:2 188:1 212:6 213:2 217:5 218:1 230:1'),
            (40,'0:3 2:2 9:2 11:2 15:1 18:2 19:1 20:1 24:1 36:2 38:2 45:2 51:1 54:1 64:2 68:3 76:6 107:1 146:1 155:2 169:2 178:1 194:1 195:4 205:2 212:5 213:2 217:3 218:1'),
            (42,'0:3 2:18 4:6 5:7 9:12 11:6 13:6 18:7 19:5 24:2 36:12 45:4 54:1 64:2 68:7 69:20 74:7 101:3 106:2 111:4 128:6 155:7 169:23 197:11 201:3 205:13 212:18 216:15 224:2 230:19'),
            (24,'0:5 2:2 3:4 4:7 5:1 9:1 11:7 15:11 20:2 36:2 40:1 45:5 49:1 64:5 68:5 69:8 74:2 76:13 106:1 144:1 146:1 155:2 159:2 169:8 194:5 201:4 212:9 216:10'),
            (4,'0:1 4:1 9:1 11:2 13:3 18:2 19:2 36:3 54:1 64:1 69:3 76:4 169:1 194:1 199:1 205:2 214:1 216:1 220:2 257:1'),
            (5,'0:1 4:1 9:1 13:1 18:1 19:1 36:1 69:1 76:2 144:1 155:1 159:1 204:1 212:1 214:1 216:1'),
            (30,'11:2 13:1 18:2 36:2 45:1 54:1 69:2 76:2 169:1 216:1 218:1 220:1'),
            (29,'0:3 4:4 9:1 13:3 18:2 19:3 36:3 39:1 48:2 49:1 69:1 74:1 76:4 146:2 155:4 158:1 169:1 205:5 212:2'),
        ],[
            (1, [], 10, '0:123 2:36 4:118 13:59 18:9 19:155 24:36 36:59 38:64 39:77 47:59 49:18 54:82 69:18 76:123 146:45 155:182 158:82 192:41 204:123 212:141 216:77 220:77'),
        ]),
        (41,[
            (5,'0:22 1:33 2:7 3:18 4:18 8:5 12:26 13:17 33:2 48:3 49:4 64:17 65:24 66:4 67:26 68:11 69:13 71:6 72:1 73:2 75:1 76:38 79:6 99:6 108:9 118:1 119:5 127:10 156:1 194:2 195:13 208:3 210:8 217:16 220:5 221:9 234:1'),
            (35,'0:26 1:45 2:12 3:23 4:34 8:11 12:34 13:12 24:1 33:3 48:3 57:12 58:18 59:40 64:19 65:8 66:12 67:14 69:3 70:11 72:9 73:12 79:15 99:14 127:4 162:13 163:2 194:5 197:19 210:10 217:10 218:3 220:24 228:5 236:3'),
            (39,'0:40 1:47 2:22 3:36 4:35 8:26 10:2 12:60 13:27 48:7 56:1 59:48 61:14 64:33 66:24 67:40 69:38 71:23 72:3 75:1 76:40 79:12 96:9 99:14 108:29 116:21 118:10 127:27 162:34 177:1 200:12 217:7 218:26 221:37 236:1 237:3'),
            (42,'0:61 1:64 2:36 3:53 8:1 11:39 13:49 51:20 53:2 54:72 57:9 60:12 64:6 65:46 67:6 68:38 69:17 71:4 72:6 99:26 108:5 110:5 142:34 160:10 185:2 194:4 195:22 197:10 210:15 217:28 220:14 221:6 231:90'),
            (29,'0:135 1:132 2:50 3:88 4:69 8:11 11:65 13:52 33:18 45:1 48:1 51:18 53:67 57:60 58:19 59:79 61:27 64:97 65:68 67:46 69:46 72:4 73:31 76:121 99:52 108:16 126:33 134:24 156:15 197:35 210:44 218:4 220:91 221:1'),
            (30,'0:3 1:4 2:3 8:2 12:7 13:3 21:1 38:1 54:3 59:2 65:4 66:4 68:4 70:5 72:2 76:4 79:3 99:2 108:3 116:2 127:1 128:2 144:1 163:4 176:3 201:1 217:7'),
            (24,'0:3 1:29 2:1 3:15 4:34 8:7 11:4 12:41 28:11 58:4 61:4 64:7 65:19 67:14 68:20 70:2 71:10 76:34 77:13 79:14 91:7 100:1 116:10 127:3 137:8 144:7 194:7 195:12 201:12 210:1 217:33 236:7'),
            (17,'0:2 1:8 3:18 4:12 8:8 12:34 13:20 38:11 59:5 64:2 65:10 70:4 76:29 77:5 79:2 90:4 96:8 99:16 116:21 118:4 127:2 128:6 137:1 144:3 146:5 176:24 192:7 195:9 217:18'),
            (28,'0:5 1:3 3:1 8:3 11:2 12:5 13:1 31:4 33:2 59:4 65:1 66:9 72:12 108:9 118:2 137:2 142:3 145:4 156:4 176:3 183:4 201:8 207:1 217:1 236:7'),
            (3,'3:1 4:4 11:1 12:8 13:4 21:1 49:2 59:1 65:3 66:5 72:1 76:6 77:1 91:1 99:2 108:4 116:3 118:2 120:1 156:4 161:1 197:5 201:1 207:3 217:1 221:3 236:4'),
            (32,'0:3 1:4 3:2 4:3 6:1 8:2 11:2 12:1 59:1 64:4 66:1 76:4 79:1 108:2 116:2 127:2 134:2 137:5 142:2 176:2 207:1 216:1 221:2 236:1'),
            (33,'1:2 3:10 4:5 11:1 12:8 13:1 31:2 41:6 64:2 65:2 66:1 76:5 79:1 91:8 96:2 128:10 134:7 142:6 144:4 145:4 156:2 176:6 183:2 186:3 207:2'),
            (12,'0:5 1:1 3:2 4:2 13:1 28:1 31:1 41:3 64:2 65:1 66:1 76:6 91:1 108:3 116:3 127:2 128:4 142:3 156:2 170:3 217:1 236:3'),
            (27,'0:2 4:1 13:1 33:1 40:1 65:1 76:2 99:1 108:1 116:1 156:1 167:1 207:1 221:1 236:1'),
        ],[
            (1, [], 10, '1:4 3:6 11:6 26:2 33:2 40:6 47:1 67:4 70:6 76:1 77:1 134:5 144:1 170:2 221:5 242:3'),
        ]),
        (35,[
            (28,'0:63 1:12 2:11 3:50 4:31 7:30 12:37 13:32 15:58 44:17 48:8 52:21 54:8 59:31 60:18 64:14 65:20 67:40 68:24 69:16 72:39 73:8 75:42 79:6 98:8 111:22 113:19 147:21 151:6 159:6 188:21 191:19 194:23 212:1 217:7 218:16 223:11'),
            (39,'0:57 1:7 2:32 3:24 4:35 7:32 12:43 13:38 15:61 25:7 49:1 52:8 59:25 61:25 66:37 68:30 69:14 72:14 75:35 79:1 82:6 84:7 99:2 104:12 109:12 147:29 151:31 163:1 188:8 190:58 198:6 210:5 212:30 214:15 220:6 221:17 230:39'),
            (42,'0:61 1:40 3:34 4:32 7:27 12:39 13:27 24:4 54:5 57:43 58:7 64:36 65:39 67:63 68:5 71:25 72:5 78:3 81:6 99:5 110:10 111:41 113:46 121:13 127:10 133:23 147:10 151:4 160:19 189:26 195:16 217:13 220:4 221:33 228:34 230:3'),
            (24,'0:6 3:11 4:13 12:10 15:12 25:3 44:7 49:2 58:4 64:1 65:1 67:3 68:9 69:2 70:1 79:4 81:2 103:1 113:4 127:4 147:1 151:2 163:4 183:3 190:5 194:3 197:5 228:6'),
            (5,'0:46 1:7 3:66 4:44 7:16 12:54 13:47 15:43 44:20 49:12 65:19 67:33 68:6 69:8 75:46 99:16 110:34 113:16 121:34 127:8 134:12 137:14 147:32 151:9 159:3 194:15 195:13 197:32 214:22 220:34 221:7 227:21 228:19 230:1'),
            (19,'0:3 3:2 4:2 11:1 13:2 15:2 57:1 59:2 64:1 99:1 103:1 113:2 127:2 147:1 151:1 163:2 167:2 188:2 189:1 190:1 227:1'),
            (30,'0:5 1:4 2:5 3:7 9:3 11:5 12:3 13:8 15:4 46:2 49:1 51:8 57:3 58:2 59:6 111:8 113:1 121:2 134:5 157:2 159:1 161:9 167:1 176:8 183:1 188:3 189:3 190:6 194:5 197:5 221:11'),
            (31,'0:1 4:5 9:5 11:3 13:1 15:4 48:4 59:6 64:3 65:2 73:2 77:4 99:1 110:1 111:3 113:4 122:1 147:1 161:7 170:1 176:2 188:3 189:3 190:4 194:3 206:2'),
            (17,'0:1 1:1 3:1 4:3 12:1 46:1 48:1 57:2 58:1 59:1 60:1 63:1 65:1 75:1 90:1 91:1 127:2 161:1 183:1 220:2 221:1'),
        ],[
            (1, [], 10, '0:1 4:9 11:14 15:4 25:1 46:1 48:3 49:3 57:14 60:1 64:10 65:4 72:1 81:4 82:1 91:4 111:6 113:7 127:7 131:4 149:1 161:10 183:6 189:11 214:5 220:4'),
        ]),
        (28,[
            (39,'0:82 1:30 2:56 3:84 4:55 12:118 13:56 15:110 36:60 44:41 52:47 56:6 59:47 61:51 67:99 68:27 69:73 72:40 74:8 75:110 79:9 84:8 86:26 96:26 108:35 118:4 147:37 151:35 183:34 188:27 191:39 210:32 212:22 218:11 220:26 221:22 223:17'),
            (42,'0:114 1:94 3:47 4:24 7:1 12:86 13:61 24:3 27:5 36:105 51:32 54:39 57:57 64:35 65:32 67:105 68:60 70:29 71:41 73:46 75:92 81:46 98:12 111:85 113:70 118:36 144:36 160:23 189:49 194:13 195:11 212:15 217:22 218:28 220:41 223:18'),
            (5,'0:175 1:88 3:124 4:155 12:225 13:75 15:119 36:192 44:21 49:76 65:84 67:232 68:132 69:33 70:44 71:74 73:240 75:86 79:155 80:90 81:55 97:66 98:18 108:25 111:84 113:121 116:6 118:66 147:3 151:85 195:84 204:3 214:13 216:8 220:159'),
            (25,'0:157 1:10 2:22 3:106 4:72 12:43 13:49 15:129 36:62 44:56 53:36 54:69 57:68 59:21 64:26 65:32 67:23 68:24 70:31 72:62 74:12 75:101 108:26 111:36 113:40 144:32 146:15 159:26 183:42 188:21 189:68 194:76 223:25'),
            (40,'0:18 2:1 3:7 9:7 11:6 15:18 18:2 36:5 50:2 51:26 57:6 59:13 60:14 64:1 67:3 68:2 71:2 73:11 75:17 77:6 98:9 110:1 113:8 146:8 147:11 151:2 188:10 189:9 195:2 212:15 218:4 234:3'),
            (34,'0:4 3:3 4:6 11:11 13:2 15:9 34:3 36:6 49:1 51:9 59:7 60:3 64:2 65:6 72:3 73:7 74:1 75:4 98:6 118:3 144:1 147:10 151:3 200:3 210:3 216:5 220:1'),
            (31,'0:3 3:1 4:2 9:3 11:1 15:2 36:2 51:2 59:3 64:4 67:3 70:1 73:3 74:2 75:1 96:1 98:3 111:1 113:5 147:1 159:1 160:2 188:3 212:4 216:3 222:1'),
            (36,'0:8 2:2 4:4 11:1 15:6 34:1 36:4 48:2 51:1 54:5 57:6 59:4 63:1 64:1 70:2 72:4 73:3 75:2 99:1 111:2 146:6 188:5 210:4 212:6 225:1'),
            (30,'0:17 1:1 2:6 9:5 12:14 49:1 51:16 59:30 67:14 70:2 72:21 73:15 79:2 84:14 94:15 98:2 111:4 126:16 144:7 146:20 147:1 169:6 191:16 200:14 212:6 216:5 220:13 261:14'),
            (33,'2:1 3:1 4:8 11:4 15:5 36:1 56:1 59:2 60:5 63:4 73:2 75:5 98:1 146:3 151:4 188:4 212:6 216:4 220:3 261:1'),
            (15,'0:9 3:1 4:5 15:1 36:7 49:1 59:6 67:4 70:4 71:2 72:1 73:1 74:3 75:2 81:1 93:8 126:1 147:7 188:2 191:5 209:1 220:6'),
            (3,'0:10 3:6 4:2 12:2 23:2 27:7 49:3 54:7 56:2 59:3 64:6 69:4 70:6 72:3 73:2 75:6 93:3 169:3 210:3 216:2 220:9 236:6 264:9'),
            (24,'0:1 3:1 6:3 9:3 15:3 27:1 33:1 42:1 48:1 49:1 54:4 59:2 64:3 70:3 73:2 75:1 81:1 151:2 209:1'),
            (38,'0:4 1:1 3:2 4:2 9:2 27:1 33:1 48:2 54:1 56:2 59:1 70:4 71:1 75:5 81:3 93:4 126:4 147:3 169:3 188:2 205:2 220:2'),
        ],[
            (1, [], 10, '0:2 4:1 27:1 36:2 49:1 54:1 56:1 59:1 64:2 70:1 72:1 73:1 116:1 220:2 260:1'),
        ]),
        (32,[
            (39,'0:33 1:32 2:26 3:9 4:55 12:67 20:32 36:51 44:14 58:6 59:19 67:41 69:23 71:9 76:78 81:32 82:2 84:22 96:22 108:15 122:11 127:17 147:5 151:23 163:3 188:6 190:66 210:6 214:2 220:10 221:42 231:3 237:4 241:18 257:8'),
            (5,'0:47 1:36 3:61 4:74 9:4 12:49 15:7 18:18 36:28 44:22 64:6 67:26 68:12 69:26 71:14 76:86 78:14 80:19 81:1 99:17 108:23 113:9 118:4 121:26 127:19 137:7 147:26 156:7 197:44 217:5 220:11 221:38 241:13 257:11'),
            (25,'0:72 1:45 3:34 4:64 12:28 15:6 21:3 36:48 44:22 54:13 57:44 58:25 59:28 64:27 67:24 69:4 71:9 76:47 80:20 84:8 96:2 103:18 111:25 113:33 121:12 188:33 189:15 190:23 197:19 220:29 237:10 241:22'),
            (40,'0:12 1:6 3:5 9:7 11:3 14:7 20:11 36:3 51:29 59:17 64:1 68:1 71:3 77:11 81:8 98:3 99:6 108:3 110:1 113:13 127:14 147:10 156:1 163:13 188:13 190:12 214:1 217:7 221:6 231:13 257:2'),
            (43,'0:20 1:13 3:20 4:15 9:7 11:9 18:11 20:4 36:2 44:13 48:3 51:19 58:2 59:13 60:20 64:6 76:10 81:10 99:6 111:2 121:7 127:13 146:2 147:4 163:13 176:2 188:17 190:3 216:13 231:11'),
            (11,'1:1 4:6 9:1 11:4 12:5 20:6 36:1 51:4 58:1 59:3 64:1 76:5 81:4 98:2 113:3 126:4 127:2 147:5 156:1 163:2 190:7 220:1 221:7 231:2 257:3'),
            (9,'0:9 1:3 4:3 20:1 51:5 59:3 60:1 67:1 76:2 99:4 118:2 122:2 127:1 134:3 142:1 144:2 146:1 151:2 197:7 216:9 221:2 231:2 232:1 239:6'),
            (17,'0:7 3:4 4:2 14:1 15:1 36:6 54:4 59:1 76:1 83:1 84:3 97:2 98:1 111:3 113:1 118:4 122:2 126:1 144:4 151:2 163:5 180:1 231:2 239:4 257:3'),
            (1,'0:1 7:1 11:4 36:2 49:3 51:1 67:1 81:4 82:3 84:3 118:1 120:2 121:1 133:1 142:1 151:1 163:2 189:2 197:2 220:1 231:2 235:1 257:1'),
            (15,'0:1 1:1 11:2 15:1 36:1 59:1 67:1 81:2 82:1 84:3 97:1 99:2 108:1 113:1 156:1 163:1 197:1 231:2 235:1'),
        ],[
            (1, [], 10, '1:8 6:3 11:24 15:7 36:6 51:6 54:6 76:17 80:3 81:21 82:6 84:18 97:6 99:15 108:18 120:1 121:8 151:16 171:3 197:15 214:3 231:7'),
        ]),
        (8,[
            (5,'0:4 1:15 3:1 4:7 12:16 28:1 33:1 49:2 61:4 62:3 65:19 67:10 68:5 69:6 70:6 72:2 76:18 91:1 94:2 127:2 128:3 151:3 197:1 205:7 213:3 218:12 220:7 221:1'),
            (24,'0:10 1:27 4:33 7:11 11:6 12:45 15:7 28:19 33:1 36:8 48:1 61:9 65:35 67:26 68:43 70:27 76:52 91:5 108:3 113:15 116:5 127:7 151:12 170:1 190:20 194:4 202:6 212:7 218:37 231:8'),
            (27,'0:44 1:56 4:72 12:56 18:10 26:16 32:4 36:32 52:1 58:4 59:17 61:12 65:48 68:4 69:27 73:13 76:83 94:9 108:9 113:21 127:12 151:24 188:28 189:17 190:42 194:19 205:4 212:20 214:27 218:32 221:47'),
            (23,'1:2 3:3 4:1 11:3 21:2 58:1 70:3 76:1 127:2 151:1 170:3 181:1 185:2 188:1 194:1 204:1 212:1 220:1 221:1 231:2'),
            (43,'1:1 3:2 4:3 11:5 18:1 30:2 40:3 58:1 65:1 68:2 70:3 75:1 94:2 96:1 127:2 157:3 162:2 170:3 181:4 189:1 190:3 205:1 211:1 230:1'),
            (30,'0:1 3:1 5:2 11:3 18:2 30:3 40:3 65:2 67:1 70:4 96:1 113:1 127:1 142:2 157:2 162:3 170:4 175:1 181:1 185:3 190:2 208:1 220:3 230:3'),
            (42,'0:6 1:1 4:8 11:9 18:3 40:8 48:1 65:5 67:1 70:3 75:15 90:7 96:4 113:1 122:2 127:2 142:5 151:4 158:7 180:6 190:10 205:5 211:10 220:5 221:1'),
            (34,'0:2 3:1 4:3 11:4 15:3 40:3 70:3 75:6 90:3 151:1 156:2 157:3 170:2 180:1 185:1 190:1 205:2 211:5 218:1 220:2 221:1'),
            (26,'3:2 4:1 11:2 12:2 15:2 30:1 65:2 67:2 70:3 75:4 96:2 127:2 157:2 177:1 185:2 190:1 205:1 220:1'),
        ],[
            (1, [], 10, '3:2 4:4 11:8 18:8 40:8 59:7 68:6 69:4 71:1 75:1 151:8 162:6 175:2 180:2 190:4 220:2'),
        ]),
        (18,[
            (36,'0:15 1:5 2:1 7:4 12:3 13:17 15:6 20:2 44:1 52:6 61:3 64:9 66:11 67:1 68:3 76:6 77:3 79:6 91:4 111:1 127:3 144:8 147:3 160:2 162:9 188:1 194:7 231:2 237:4'),
            (5,'0:69 1:42 2:28 4:22 7:10 12:30 13:49 14:1 15:21 20:5 64:70 65:29 66:49 67:29 68:26 70:13 76:68 77:4 79:11 84:16 91:4 98:28 127:16 133:11 144:13 147:18 194:47 211:1 212:21 220:24 237:22 258:21'),
            (43,'0:166 1:140 2:14 4:37 7:33 11:22 12:13 13:101 20:6 36:9 52:69 64:118 65:9 66:31 67:62 68:69 70:31 76:169 77:5 79:30 84:29 91:40 98:13 111:1 127:19 146:43 147:3 162:31 167:1 189:85 194:126 212:90'),
            (25,'0:53 1:1 2:17 4:17 12:8 13:35 15:42 36:17 44:12 46:2 62:1 64:42 66:23 67:10 70:8 79:14 103:3 144:28 160:7 162:16 166:10 194:25 220:20 223:2 231:1 237:27 239:8 241:5 258:38'),
            (42,'0:21 1:2 2:4 4:7 9:9 13:16 20:16 36:1 52:16 61:13 64:8 67:7 77:7 84:1 91:2 98:11 122:6 127:11 133:1 142:7 144:15 147:9 162:1 178:1 189:4 210:1 211:14 228:14 235:13 258:14'),
            (29,'0:7 2:2 4:2 9:1 13:5 15:5 20:1 52:2 61:2 64:5 66:2 67:1 70:1 76:8 77:1 98:2 127:1 144:5 146:1 170:1 194:2 211:2 212:1 220:1 234:5'),
            (39,'4:3 12:4 13:1 15:2 40:2 52:1 61:2 68:1 76:2 79:3 84:1 91:2 127:1 147:5 162:3 179:1 185:2 189:4 234:1 239:2'),
            (23,'4:4 12:6 15:3 20:1 61:2 76:5 79:2 84:2 91:3 128:1 133:2 147:7 170:1 179:1 185:3 189:5 194:3 212:4 220:1 234:1'),
            (11,'4:5 11:5 12:3 13:3 15:6 20:2 38:1 40:1 51:2 61:1 64:3 65:2 68:3 76:2 79:6 147:8 162:6 176:1 189:1 202:2 210:2 243:3'),
            (26,'0:2 4:3 12:3 13:1 15:2 34:2 51:1 61:2 64:1 65:2 79:3 84:1 91:1 97:2 133:3 146:3 147:2 162:2 180:1 185:1 189:2 197:2 202:1 239:1'),
        ],[
            (1, [], 10, '0:2 4:10 12:10 20:6 40:3 59:10 64:2 68:6 76:2 84:2 97:6 118:6 133:9 146:4 147:8 162:1 180:2 185:2 194:6 197:3 234:9'),
        ]),
        (1,[
            (20,'0:3 2:3 3:3 9:3 12:1 13:7 33:3 36:1 57:4 64:2 67:3 68:1 73:1 76:6 77:1 79:1 82:2 122:1 128:1 143:2 144:2 175:2 190:1 203:2 218:3 233:1'),
            (3,'0:8 2:12 3:8 4:3 12:2 13:12 32:3 57:5 58:2 63:6 64:5 66:5 68:6 73:7 76:6 77:1 79:9 81:1 82:1 144:3 175:5 188:2 190:2 203:3 212:2 218:6 221:1 233:4'),
            (34,'0:8 2:7 3:7 4:2 7:1 9:4 13:5 36:1 41:3 57:8 64:7 66:5 68:3 73:3 76:9 82:2 122:1 142:5 143:4 144:1 167:3 189:1 204:1 205:1 218:4 233:1 242:3'),
            (43,'0:3 2:2 3:2 4:1 10:1 13:2 32:1 57:1 64:2 66:1 68:1 73:2 76:1 79:1 82:1 127:1 188:1 190:1'),
            (39,'0:1 2:3 3:2 4:1 9:1 10:1 12:1 13:3 42:1 64:1 68:2 76:2 77:1 79:2 122:1 127:1 175:3 188:1 218:2 223:1 233:2'),
            (42,'0:12 2:5 3:10 4:8 13:1 32:7 53:2 57:2 64:3 65:2 66:2 73:12 128:4 135:2 142:3 144:7 160:6 190:2 203:1 205:1 221:3 242:6'),
            (38,'0:8 2:3 3:7 4:5 9:2 10:1 13:4 32:4 33:3 38:4 53:3 57:4 65:1 73:5 76:5 79:5 142:1 144:6 175:2 190:1 205:2 218:2 233:2 241:3'),
            (2,'0:4 3:2 4:1 9:3 13:7 36:4 53:1 58:4 63:1 64:6 66:5 73:1 76:3 79:4 128:4 135:1 144:8 160:1 190:2 213:1 218:4 233:2'),
            (5,'0:5 2:3 3:4 4:2 13:5 32:1 36:1 64:5 66:3 68:1 73:5 76:2 79:4 89:2 121:1 124:1 128:3 139:2 144:4 218:2 221:2 233:2'),
            (30,'0:8 2:9 3:8 12:1 13:4 32:1 53:8 57:1 59:3 68:3 73:10 79:7 128:1 139:1 142:6 144:1 174:2 185:2 188:1 190:2 221:5 233:2'),
            (24,'0:1 3:1 4:2 33:1 36:1 59:1 64:1 73:2 77:1 79:1 128:1 139:1 144:2 190:1'),
            (26,'0:3 2:3 3:2 13:3 64:2 66:1 73:2 76:1 79:2 82:1 122:1 188:1 214:1 221:2'),
        ],[
            (1, [], 10, '0:5 2:8 3:8 4:9 9:3 57:8 58:4 59:9 64:9 73:5 77:1 118:1 128:1 144:1 188:8 218:1 233:1 240:1'),
        ]),
    ]),
    (8,[
        (35,[
            (28,'0:191 2:110 3:111 4:75 7:10 8:50 9:9 13:121 15:80 24:43 32:10 40:19 42:18 44:34 46:57 51:66 52:25 57:11 62:11 64:12 66:12 67:5 68:45 72:34 73:31 75:62 77:9 79:93 80:36 81:9 100:30 109:47 130:10 142:4 160:45 170:7 189:32 192:13 234:19 235:10'),
            (43,'0:192 1:25 2:124 3:89 4:89 7:34 9:8 10:10 13:98 20:42 25:6 40:29 43:96 44:13 46:28 51:54 57:12 58:1 59:47 62:6 64:111 68:39 79:96 80:20 81:7 82:57 98:28 100:2 103:41 109:9 110:33 111:14 121:9 134:8 162:11 189:75 194:7 228:43 234:8'),
            (37,'0:4 2:4 3:4 4:2 5:2 8:1 13:3 15:2 43:2 45:2 52:2 57:2 62:1 64:2 68:1 77:2 79:2 81:1 89:1 104:2 141:1 177:1 189:1 220:1 228:2 235:1'),
            (41,'0:20 1:2 2:17 3:11 4:9 8:2 11:4 13:9 20:5 40:3 43:10 45:5 51:2 57:4 58:1 59:4 64:11 77:4 78:3 79:9 82:6 98:5 100:2 104:7 110:3 142:6 160:1 162:1 167:4 180:3 210:1 220:8 228:5 235:4 242:2'),
            (39,'0:73 2:49 3:61 4:26 5:27 7:10 13:73 15:49 24:6 43:40 44:16 46:3 52:53 58:7 62:26 64:10 66:20 68:36 75:29 77:16 78:11 79:33 82:1 104:18 122:2 142:1 143:6 147:15 151:11 162:1 189:12 190:28 208:10 210:5 221:5 235:27'),
            (17,'0:83 2:51 3:85 4:68 9:17 13:32 15:37 38:15 40:7 44:37 51:1 53:2 54:18 64:32 68:3 79:10 80:3 83:5 103:15 104:33 110:15 121:11 127:6 133:15 134:3 147:12 160:64 162:7 163:2 180:6 210:21 221:40 228:26 243:28'),
            (32,'0:12 2:3 3:11 4:15 7:9 11:15 12:2 15:9 43:7 44:8 49:1 59:3 64:4 67:4 72:17 75:2 79:3 80:2 81:18 82:11 104:3 109:7 111:11 121:18 131:1 142:5 145:10 156:9 189:12 197:16 208:1 210:1'),
            (42,'0:9 2:7 3:2 4:5 5:3 7:5 11:6 13:6 25:5 31:6 43:6 57:4 66:6 77:3 82:2 83:2 109:10 121:5 142:7 143:7 156:3 171:2 189:6 197:5 228:12 235:6 242:3 243:3'),
            (36,'0:4 2:3 4:1 7:1 11:8 13:9 15:7 32:1 43:1 62:1 64:5 66:2 68:1 77:2 79:5 81:3 86:6 88:4 104:2 110:3 131:1 142:1 143:5 156:4 167:4 194:1 208:3 210:2 228:2 234:5'),
            (26,'0:8 2:6 3:9 4:6 11:2 13:3 15:6 43:4 44:4 49:2 61:4 63:2 64:3 79:6 81:4 88:2 103:1 104:3 109:2 142:2 162:3 167:3 189:3 190:1 197:2 220:5 228:1 243:1'),
            (30,'0:20 2:8 3:10 5:1 11:3 13:11 15:1 40:4 43:6 44:11 49:2 62:7 66:11 72:1 104:8 109:14 121:15 141:13 143:4 178:13 189:8 194:2 197:4 220:2 228:8 234:14 243:2'),
            (31,'0:1 3:1 4:2 15:1 33:1 40:1 59:1 63:1 75:1 77:1 81:1 156:2 189:1 206:1 234:1'),
        ],[
            (1, [], 10, '0:40 3:41 4:28 13:2 25:8 33:16 40:9 43:25 59:21 63:6 64:18 72:22 77:7 81:8 91:32 109:1 111:5 112:2 131:1 141:13 156:48 178:20 189:7 206:6 210:33 220:2 234:7 243:8'),
        ]),
        (41,[
            (37,'0:78 1:20 2:47 3:56 4:51 8:18 10:1 11:22 13:46 18:19 20:8 24:9 25:6 34:6 40:13 41:20 43:28 50:4 51:45 56:8 58:21 60:3 61:14 64:36 68:22 76:41 79:53 97:22 101:2 106:14 128:1 144:32 180:1 201:4 233:22 237:4 241:14'),
            (5,'0:179 1:27 2:94 3:127 4:165 12:21 13:35 18:2 20:3 32:58 34:16 38:20 40:27 41:1 43:42 47:9 64:35 66:4 68:3 73:20 76:117 78:13 79:45 80:86 82:12 83:5 89:11 98:29 99:69 100:29 108:40 128:59 130:3 134:21 144:70 236:1 237:54 241:65'),
            (25,'0:23 1:8 2:16 3:8 4:13 8:14 11:7 13:16 21:6 42:3 43:4 53:2 54:4 56:4 57:7 58:7 59:5 64:16 66:3 68:3 76:6 77:1 78:4 79:12 80:1 97:5 108:10 142:1 144:6 160:3 162:7 167:7 192:3 220:1 237:1 241:4'),
            (29,'0:41 1:18 2:24 3:28 4:15 11:7 13:26 34:6 43:12 51:6 57:6 58:5 59:15 64:22 67:5 73:8 76:7 77:5 98:14 99:7 100:3 108:6 127:6 134:1 135:4 142:7 144:6 160:15 162:10 164:20 180:2 210:18 231:6 235:10 239:2 241:2'),
            (17,'0:51 1:27 2:13 3:41 4:32 10:1 12:9 13:28 18:2 20:16 38:13 40:3 41:4 50:1 51:13 54:14 58:9 59:17 64:22 68:9 73:14 77:3 78:10 79:33 91:2 98:13 127:12 133:1 144:19 162:10 163:10 192:17 210:18 217:6'),
            (3,'0:11 2:8 11:13 13:9 20:1 30:3 33:3 50:10 51:4 57:3 58:11 64:1 66:5 72:9 77:2 78:15 91:7 98:4 99:1 108:11 118:1 144:4 145:9 162:4 164:5 197:1 201:15 209:1 217:9 234:8 235:11 236:2'),
            (12,'1:4 3:1 4:4 11:5 12:3 13:2 40:4 47:2 50:1 51:1 64:2 72:1 78:6 83:1 108:4 116:1 118:2 127:3 128:1 131:2 133:1 142:2 170:1 192:3 217:2 233:1 236:5'),
            (2,'0:5 8:2 11:3 13:4 41:2 43:6 47:1 50:3 51:1 64:4 66:3 68:1 77:1 78:2 98:4 108:4 128:2 134:2 144:1 145:5 201:4 233:4 235:1 236:1'),
            (30,'0:1 1:4 3:2 8:1 11:2 12:1 13:2 34:2 43:3 51:2 58:2 67:1 68:1 78:3 98:1 116:1 118:1 128:2 142:1 164:2 201:2 217:2 233:1 236:1'),
            (42,'0:1 2:3 3:1 4:6 8:3 11:3 18:3 31:1 33:3 43:1 58:2 64:2 71:1 77:1 78:4 91:1 108:2 116:3 118:1 133:1 186:2 217:1 231:1 233:1 242:1'),
            (43,'0:1 1:6 4:7 11:6 31:3 34:2 41:1 59:2 64:4 68:2 71:1 77:1 78:1 91:1 131:4 134:1 136:1 145:1 207:7 234:1 236:6'),
        ],[
            (1, [], 10, '1:25 4:12 8:33 11:35 31:18 33:6 43:12 59:33 67:1 78:1 79:2 92:10 98:1 116:11 118:1 120:11 136:2 142:24 177:10 180:12 186:1 192:24 209:1 210:2 217:35 236:3'),
        ]),
        (36,[
            (37,'0:72 1:46 2:12 4:44 7:2 9:18 11:6 13:49 14:3 20:4 21:17 32:16 36:34 52:49 57:45 61:5 64:35 68:2 76:53 77:21 79:32 81:24 83:3 86:25 87:2 94:4 96:7 103:14 111:7 144:42 202:19 203:14 204:14 214:3 230:7 237:30 241:27'),
            (28,'0:76428 2:57082 4:13733 7:28487 9:21710 11:1862 13:74530 15:42918 24:17905 36:6884 46:4028 52:61280 57:27261 64:9140 67:24987 68:17923 72:12301 75:35649 77:23572 79:57082 80:11674 81:8756 86:25470 87:28084 100:8254 102:5935 110:19185 111:5801 143:12077 144:20322 146:6491 160:1468 188:5389 193:2740 202:7547 237:11074 241:5040'),
            (43,'0:43 1:8 2:13 4:13 7:18 9:5 13:35 20:16 25:1 36:4 43:13 44:8 46:4 52:20 57:12 62:4 64:19 76:22 77:5 79:20 81:3 82:15 87:6 91:4 103:4 110:15 121:7 146:13 147:2 162:3 188:13 202:9 231:6 234:2'),
            (23,'0:7 2:3 4:1 7:2 9:1 12:2 13:9 15:4 21:2 36:1 52:6 57:1 58:3 61:1 66:1 67:2 77:3 78:1 79:4 103:2 110:2 122:1 127:2 144:7 204:1 231:5 233:6 237:1'),
            (25,'0:10 2:2 4:6 5:10 13:6 15:10 40:1 43:1 44:3 46:7 53:1 57:3 62:1 64:14 76:6 79:4 80:1 86:5 89:5 118:4 121:4 142:8 144:4 146:4 162:8 177:3 180:5 197:3 203:13 237:8 239:2 241:7'),
            (13,'0:14 4:10 5:9 9:7 13:14 15:5 18:12 30:1 34:12 43:3 44:4 52:12 64:18 73:3 76:9 77:2 81:3 86:2 96:2 110:2 127:6 134:4 142:6 146:19 147:5 162:10 180:8 203:23 235:18 239:7 243:2'),
            (7,'0:3 4:2 9:6 13:2 44:2 52:2 57:1 61:3 78:4 79:4 86:1 89:4 99:5 100:1 103:3 118:2 122:7 127:1 134:1 142:1 146:6 147:1 160:1 162:2 163:1 175:1 198:3 209:1 233:4'),
            (5,'0:1 9:4 13:1 14:2 18:4 64:5 67:1 73:2 76:5 79:2 82:1 89:4 96:1 100:2 118:1 122:2 142:3 144:1 146:4 147:2 198:3 203:3 211:4 239:1'),
            (11,'2:4 4:1 5:3 9:6 13:4 52:1 57:7 61:1 64:3 67:5 70:1 76:2 78:1 79:1 89:2 99:5 103:1 122:5 142:3 147:5 160:2 163:5 200:2 203:2 211:4 223:1'),
            (1,'0:5 4:2 9:4 14:1 44:2 52:2 61:1 64:8 76:4 79:6 118:10 142:6 144:3 146:5 162:5 175:4 180:1 197:2 198:2 203:4 209:1 211:3 239:5'),
        ],[
            (1, [], 10, '2:2 4:11 5:28 9:2 13:1 15:22 18:6 46:4 52:13 57:24 60:1 61:1 64:17 75:2 96:12 99:11 103:6 142:6 147:24 162:19 163:2 175:6 197:6 198:12 200:1 202:6 211:8 239:20'),
        ]),
        (15,[
            (37,'0:122 2:138 3:97 4:171 5:3 9:75 13:29 15:62 36:6 58:37 65:11 68:5 73:1 76:85 77:29 79:42 81:41 97:34 101:51 103:11 106:1 107:38 128:56 144:44 146:18 160:4 178:29 189:66 190:31 191:32 212:32 223:29 237:54 238:15 243:70 258:36'),
            (43,'0:3951 2:3212 3:2420 4:4074 9:1049 13:926 20:384 36:507 44:618 56:591 59:593 66:786 67:140 68:1759 71:635 76:1540 77:291 79:2378 81:718 98:1254 100:58 108:1900 127:302 128:980 133:758 146:838 147:331 160:489 162:1584 163:344 189:1310 190:89 223:140 234:146 243:1510 261:1404'),
            (38,'0:86 2:37 3:20 4:88 5:5 11:9 13:12 15:63 40:26 66:12 71:10 73:20 76:23 78:17 79:15 98:17 108:16 127:12 144:49 147:14 160:20 162:26 189:10 190:18 191:13 194:1 210:24 218:14 231:2 237:54 241:59 243:2 258:19'),
            (25,'0:89 2:29 3:41 4:72 5:10 11:1 13:28 15:60 36:11 44:12 58:5 62:33 66:8 67:14 71:15 75:12 76:12 79:28 110:20 128:19 144:59 180:6 185:11 189:21 190:39 192:17 202:8 232:31 237:48 241:25 243:10 258:7 261:10'),
            (23,'0:7 2:6 3:5 4:16 9:5 11:2 14:1 15:3 20:7 36:4 59:3 61:2 73:3 76:4 78:1 79:5 81:9 98:6 127:4 144:10 160:1 185:1 192:9 212:1 218:8 235:5 242:1'),
            (34,'0:6 3:1 4:11 5:1 9:9 13:4 18:10 34:6 36:5 38:1 44:1 75:4 76:1 78:4 81:5 89:3 100:5 142:1 146:15 163:9 180:2 190:4 192:1 202:10 218:10 243:1'),
            (39,'0:14 2:13 3:15 4:25 5:13 9:18 13:23 15:11 18:23 42:9 44:21 71:4 75:2 76:11 77:16 79:21 127:9 147:14 162:5 163:3 179:3 180:20 188:2 191:16 202:12 210:14 218:17 223:12 225:2 235:25'),
            (42,'0:15 2:4 3:3 4:16 5:3 9:1 13:4 36:2 44:1 61:6 71:2 73:4 77:2 144:11 146:3 147:1 160:5 180:4 190:9 192:2 202:5 203:2 217:2 225:4 235:15 241:8 243:5 258:7 261:16'),
            (5,'0:36 2:2 3:21 4:46 9:12 13:2 15:25 18:19 20:2 44:15 61:11 67:2 71:2 73:27 76:15 79:33 81:2 103:2 127:11 144:21 147:10 197:12 202:5 210:7 223:2 234:27 241:18 243:8'),
            (24,'0:4 4:20 11:16 15:20 44:2 59:9 61:6 65:3 73:3 81:4 144:4 146:2 147:12 160:11 163:17 185:2 190:3 210:14 217:8 218:6'),
            (20,'0:4 2:3 3:1 9:3 11:1 13:8 18:5 36:5 67:1 75:7 77:1 96:3 144:1 146:4 160:1 176:3 180:4 188:4 190:4 191:3 192:1 234:2'),
            (7,'0:4 2:2 3:2 4:5 9:1 11:2 13:2 15:2 18:3 36:3 49:2 96:2 146:2 160:4 163:2 180:2 188:3 190:3 192:4 193:1 205:2 243:5'),
            (22,'2:2 4:2 13:2 18:4 36:4 71:1 75:3 79:3 81:1 96:2 142:2 146:3 147:1 180:4 188:1 190:2 192:1 218:4 220:3 223:1 234:2 241:2'),
        ],[
            (1, [], 10, '0:4 2:1 4:4 5:1 9:3 11:4 17:3 38:1 59:1 65:2 73:1 144:3 160:2 163:2 190:2 192:1 203:1 243:1'),
        ]),
        (30,[
            (43,'0:22 1:6 2:8 3:19 9:4 12:4 13:22 32:2 36:11 43:2 52:22 53:1 62:4 68:5 73:1 76:19 79:11 80:8 97:8 100:3 102:2 107:2 108:8 121:9 123:4 128:1 138:5 143:8 146:8 169:6 202:6 223:1 262:1'),
            (37,'0:82 2:35 3:67 9:16 13:77 15:35 36:24 52:65 62:23 68:2 69:8 76:29 79:24 80:13 81:5 97:18 101:14 104:10 107:23 123:30 130:9 141:15 144:48 146:16 159:1 169:21 171:5 190:9 202:18 223:13 224:2 237:8 241:4 258:46'),
            (38,'0:16 2:11 3:12 6:4 9:2 12:2 13:11 15:3 32:3 40:5 46:2 52:10 53:2 54:2 74:3 76:9 79:6 80:5 89:1 98:8 104:2 108:7 121:3 142:6 144:7 169:5 190:1 223:1 230:2 237:4 239:3 258:3'),
            (23,'0:91 2:29 3:52 12:9 13:77 15:11 36:48 52:72 67:3 69:2 70:7 72:4 76:42 79:35 100:26 104:12 108:45 121:23 123:31 128:23 138:13 144:71 169:25 189:3 217:2 223:6 230:7 238:7 241:16 258:15 261:4 262:1'),
            (25,'0:4 2:11 3:12 5:4 12:9 13:4 36:1 40:2 44:1 58:4 62:3 76:5 79:5 80:12 86:5 89:4 97:14 121:3 123:4 130:1 142:14 143:1 159:5 160:1 169:6 170:3 171:3 203:1 219:1 230:3'),
            (34,'0:3 2:3 3:7 9:1 12:4 13:4 18:1 34:4 49:1 52:4 61:3 72:1 76:3 80:4 86:1 97:2 100:5 133:3 142:4 147:3 169:2 171:2 202:1'),
            (40,'0:7 2:2 3:6 9:1 12:1 18:2 32:1 40:5 44:2 49:1 52:9 73:1 76:3 79:2 80:7 86:1 98:7 123:4 127:2 133:1 147:1 159:3 218:1 230:3 235:2'),
            (39,'0:18 2:7 3:17 5:1 13:21 15:2 36:7 44:2 52:16 76:2 79:8 96:3 100:16 104:3 123:15 127:6 142:8 147:6 159:9 169:8 209:4 216:1 218:3 224:6 230:7 232:6'),
            (26,'0:7 2:2 3:7 12:1 13:2 36:1 51:6 54:2 61:1 73:1 76:2 79:2 80:6 98:5 123:3 127:1 133:1 142:2 146:1 147:1 159:4 201:2 228:4 261:2'),
            (27,'0:3 13:1 18:3 36:1 51:3 73:1 80:3 100:1 121:1 130:1 133:1 141:1 147:1 159:3 160:1 203:3 228:2 235:3'),
            (42,'0:6 2:1 3:5 13:3 18:1 40:3 51:4 54:1 80:1 100:5 123:3 141:2 146:5 203:1 230:6 235:1 241:2'),
            (24,'0:3 3:3 15:1 20:1 40:1 76:1 80:3 100:1 121:1 141:1 157:3 170:2 201:2 225:2'),
            (12,'0:2 3:4 9:1 12:1 13:4 18:3 38:1 51:2 67:2 76:1 79:2 102:1 127:1 141:1 146:3 157:1 193:2 197:1'),
            (6,'0:3 3:3 13:2 18:2 54:2 68:1 76:2 79:1 102:1 121:1 141:3 144:2 157:1 170:1 241:1'),
        ],[
            (1, [], 10, '0:6 2:1 3:1 6:5 13:6 18:4 51:5 76:5 98:2 121:1 130:1 157:5 160:1 201:6 208:5 210:1 222:1'),
        ]),
        (16,[
            (42,'0:7 3:8 4:8 6:4 9:4 11:1 24:7 31:4 33:5 47:2 58:2 64:9 98:1 111:4 122:3 127:4 144:1 146:2 147:1 149:1 151:3 160:3 169:4 189:2 205:4 231:3'),
            (32,'0:18 2:11 3:14 4:25 9:16 15:8 24:16 35:1 36:5 42:1 43:5 56:4 58:1 63:2 64:21 76:13 77:8 79:7 98:3 111:10 121:5 122:11 127:1 144:1 146:14 151:10 160:6 169:11 189:14 193:1 205:18 236:16'),
            (24,'0:8 3:7 4:7 6:5 9:4 20:1 24:6 31:2 33:8 40:1 49:1 56:3 58:1 61:2 64:8 76:4 79:1 111:5 121:1 127:2 144:5 147:2 151:4 160:1 169:1 170:4 190:2 202:1'),
            (37,'0:33 2:8 3:20 4:48 9:25 15:8 19:4 24:24 33:15 36:19 39:3 47:3 56:11 64:36 76:24 77:4 79:8 93:4 103:7 111:12 122:21 128:1 133:4 144:6 146:24 149:19 160:13 169:12 189:24 205:29 236:21'),
            (31,'0:23 3:16 4:22 6:5 9:25 24:18 31:5 33:25 36:11 58:3 64:34 76:14 79:5 98:4 103:6 111:20 121:4 122:14 142:7 143:4 147:18 151:25 160:9 162:7 170:26 189:2 205:32 237:9'),
            (33,'3:28 4:42 9:26 11:6 24:33 31:7 33:27 34:4 36:17 49:5 63:28 64:27 76:5 77:12 79:11 88:6 98:8 111:18 122:22 127:11 133:6 144:5 146:14 151:36 160:11 162:15 169:13 189:15 205:32'),
            (26,'0:15 3:7 4:7 15:5 24:2 31:10 36:1 43:3 64:13 75:2 79:5 111:8 127:6 144:7 147:8 161:6 170:8 193:1 205:8 236:1'),
            (43,'0:31 3:24 4:15 6:12 9:2 31:6 33:21 40:7 42:3 43:5 56:4 58:11 62:2 63:3 64:17 74:3 76:14 79:4 93:3 98:15 111:18 121:5 128:6 146:12 147:19 151:5 169:21 205:9'),
            (21,'0:4 3:6 4:5 15:1 24:7 33:2 57:3 63:5 64:4 77:2 93:1 122:5 127:3 128:1 141:4 144:4 146:1 147:1 151:3 169:4 193:2 210:5 237:3'),
            (25,'0:3 3:3 4:1 15:2 24:2 35:1 62:1 63:2 64:1 76:4 77:2 79:3 111:2 112:1 122:3 128:2 141:3 144:3 146:2 151:2 169:6 193:1 205:4 237:4'),
            (39,'0:5 3:4 4:3 15:1 19:1 33:1 47:4 49:1 56:1 64:2 75:1 76:2 98:2 122:1 127:2 141:2 169:2 193:2 210:3 234:1'),
            (27,'0:4 4:4 15:2 24:2 34:1 47:2 64:3 76:1 121:1 127:2 144:2 160:2 193:1 210:2 233:4'),
            (38,'0:4 3:5 4:1 19:5 47:3 76:5 79:2 88:1 141:4 146:1 156:1 160:2 169:3 210:5'),
            (28,'0:6 3:6 4:5 19:3 33:3 42:1 49:2 60:1 64:6 79:1 98:2 102:1 128:5 144:4 160:1 169:1 193:4'),
            (12,'0:3 3:4 4:4 11:1 19:2 24:2 47:1 49:3 58:2 64:4 77:1 121:2 127:3 128:1 160:1'),
        ],[
            (1, [], 10, '0:8 3:9 4:9 9:1 19:4 24:2 43:3 58:3 64:9 77:1 79:1 98:3 121:5 127:5 144:9 189:6 210:4'),
        ]),
        (1,[
        ],[
            (1, [], 10, '0:2 2:1 3:5 4:3 9:1 10:5 12:1 13:5 33:2 36:3 48:1 54:2 59:3 63:1 71:3 76:2 77:2 79:3 80:5 81:6 122:5 128:1 133:1 140:2 149:1 169:3 205:3 224:1 239:1'),
        ]),
    ]),
    (10,[
        (35,[
            (28,'0:87 1:29 2:17 3:67 4:70 5:13 7:33 13:26 15:8 18:4 24:30 25:11 34:42 44:41 45:6 49:7 52:17 54:42 56:4 57:2 59:15 62:35 67:30 68:4 72:52 73:15 79:10 88:13 89:13 101:2 102:4 130:29 173:1 177:18 200:1 209:12 210:1'),
            (24,'0:38 1:3 2:22 3:20 4:48 5:10 7:6 8:8 15:2 20:9 25:8 34:8 41:2 43:16 44:16 45:4 49:2 54:13 59:10 61:11 67:19 68:13 73:11 78:3 81:2 83:14 88:10 104:16 121:4 130:11 171:6 180:2 190:17 228:5'),
            (43,'0:198 1:9 2:80 3:33 4:157 6:20 7:22 9:2 10:43 13:43 18:92 19:11 25:27 34:9 40:11 41:40 43:21 44:22 49:46 54:110 59:2 61:24 80:3 82:123 83:3 88:2 98:14 103:48 130:74 170:40 173:10 175:2 189:36 207:43 213:69 227:127 228:4 243:9'),
            (41,'0:34 1:7 2:10 3:29 4:36 5:5 8:12 12:4 13:12 18:18 37:3 40:2 43:6 45:25 49:5 59:10 61:11 62:1 67:18 72:7 73:3 82:7 88:13 89:7 104:17 120:12 130:17 136:1 165:5 170:1 171:8 177:24 208:9 220:2 227:11 228:3 252:2'),
            (26,'0:12 1:3 3:8 4:14 5:9 7:5 9:9 13:16 15:4 43:1 44:4 45:7 49:3 52:8 82:4 83:13 88:10 89:8 103:6 104:8 113:13 122:11 133:9 171:3 177:5 180:7 189:2 190:6 206:6 208:6 213:16 214:8 227:4 228:2 242:2'),
            (25,'0:9 2:1 3:2 4:10 5:1 15:5 40:3 43:1 44:5 45:4 59:1 62:4 82:3 83:2 86:2 104:4 121:4 130:1 171:1 178:6 190:1 192:1 197:1 208:1 213:8 227:2'),
            (29,'0:11 3:5 4:9 7:3 9:4 13:6 18:10 44:4 45:4 49:6 52:6 61:5 82:6 103:4 121:2 122:2 127:4 130:1 134:3 169:5 178:1 180:3 206:3 213:2 214:5 228:4 230:3'),
            (14,'0:8 3:3 4:10 12:4 13:2 18:6 19:5 40:6 45:3 47:4 49:3 52:2 54:2 79:2 83:9 88:1 98:1 121:1 136:2 137:4 156:2 169:3 177:3 189:2 208:6 213:4 214:1 217:3 242:1'),
            (36,'0:7 2:1 4:6 7:2 13:1 19:1 30:5 40:1 43:2 52:1 57:1 72:1 73:4 78:5 83:5 104:6 156:1 177:1 188:2 192:1 208:2 230:1'),
            (34,'0:2 2:1 3:1 4:4 30:3 40:1 60:1 73:2 78:1 81:2 83:3 98:1 104:3 133:2 136:1 169:1 178:1 189:2 208:1 226:2'),
            (38,'0:11 3:8 4:11 13:4 18:4 40:4 43:9 44:6 45:1 79:3 86:3 88:2 89:4 98:1 104:10 113:6 121:5 133:2 155:1 177:14 188:1 197:1 206:3 210:1 212:3 214:3 226:4 230:6 249:1'),
            (37,'0:2 2:1 3:2 4:2 13:1 18:1 30:1 43:1 45:1 54:1 61:1 83:1 89:1 104:2 133:1 136:1 177:1 188:1 206:1 226:1 227:1'),
        ],[
            (1, [], 10, '0:331 3:175 4:400 12:69 18:65 30:145 44:84 49:78 59:6 67:79 72:93 73:90 79:44 83:225 98:101 104:234 113:93 121:97 127:241 130:121 136:38 177:175 180:69 188:150 208:66 217:69 242:272'),
        ]),
        (41,[
            (43,'0:178 1:31 2:122 3:116 4:183 6:1 10:17 13:17 18:22 25:31 34:26 40:49 43:41 49:31 54:140 55:22 58:5 59:19 67:8 68:39 71:14 72:15 75:3 76:122 80:25 82:31 87:51 97:22 98:41 99:52 108:1 129:16 130:4 135:58 170:3 176:11 200:29 243:20'),
            (25,'0:65 1:16 2:43 3:62 4:92 5:28 8:20 12:1 13:8 14:6 24:5 25:21 31:2 32:20 45:33 54:22 59:15 62:6 67:38 68:11 72:10 76:41 83:4 88:16 89:8 104:28 118:19 128:4 130:37 135:23 144:8 177:20 180:27 192:16 208:28 233:9'),
            (37,'0:178 1:35 2:19 3:127 4:164 5:10 8:73 13:21 18:114 25:37 30:10 31:15 34:6 40:2 41:12 43:68 45:65 49:50 54:114 55:12 56:48 61:91 64:20 68:26 76:132 79:2 89:22 106:3 136:10 144:21 165:14 177:14 201:15 217:22 241:51'),
            (14,'0:13 1:7 2:5 3:2 4:14 8:1 12:3 13:2 18:2 33:1 34:1 49:3 51:1 54:3 59:6 61:2 64:1 67:12 80:2 82:6 83:7 88:3 98:6 130:7 144:1 164:1 170:2 171:2 180:1 209:7 242:3 243:2'),
            (26,'0:9 1:3 2:3 3:7 4:5 8:1 13:5 14:1 24:2 30:1 34:3 43:5 49:3 51:2 54:3 61:2 67:2 71:3 73:3 76:1 78:2 89:1 98:2 99:2 104:1 133:1 163:1 165:2 192:1 210:4'),
            (28,'0:11 1:4 3:8 4:10 12:3 13:5 14:1 18:4 24:4 29:1 47:1 49:4 54:1 59:9 67:5 73:7 100:2 116:1 118:4 128:3 129:1 130:6 144:1 159:2 165:4 177:1 210:11 235:6 241:1'),
            (36,'0:3 4:3 13:1 18:1 20:1 30:1 40:1 43:2 45:2 54:1 61:1 76:4 82:2 87:1 100:1 118:1 127:1 156:1 162:1 165:1 171:1 209:1 241:1'),
            (32,'0:7 2:4 3:6 4:12 12:5 18:5 43:3 45:4 49:4 54:1 59:4 60:1 67:4 76:1 82:5 98:2 100:2 104:3 118:3 127:2 130:4 133:2 171:2 172:1 180:3 209:1 210:3 235:1 241:2 258:2'),
            (24,'0:6 2:2 3:3 4:7 20:2 30:1 32:2 43:5 45:4 59:2 61:4 73:1 76:1 80:1 82:1 100:2 104:3 130:1 162:3 170:1 180:1 209:1 218:1 258:3'),
            (4,'0:8 3:4 4:4 13:6 18:6 33:3 43:6 61:2 73:3 76:2 83:5 89:2 98:4 118:1 128:2 133:1 162:1 164:3 165:1 170:3 179:2 210:3 228:5 242:3 243:1 256:3'),
            (15,'0:9 2:1 3:7 4:7 10:3 13:3 18:6 19:1 30:1 43:4 45:2 49:2 61:3 73:3 76:7 98:3 116:1 127:3 128:2 133:1 156:3 162:3 172:1 177:3 179:1 192:2 210:1'),
            (29,'0:4 2:1 3:2 4:2 13:2 18:2 33:1 43:2 45:1 49:1 61:1 71:1 76:1 82:2 98:2 127:1 130:1 165:2 170:2 210:1 228:2'),
        ],[
            (1, [], 10, '0:5 3:1 4:2 10:1 12:1 13:4 30:5 40:1 43:2 54:2 82:2 83:3 98:2 104:4 116:1 128:2 133:1 155:1 156:3 164:2 165:1 177:1 208:3 242:1 258:5'),
        ]),
        (17,[
            (43,'0:38 1:13 3:35 4:46 9:10 13:2 18:16 36:12 44:27 46:7 52:2 54:34 60:6 61:7 62:8 68:2 75:2 76:43 78:1 88:1 94:10 96:1 99:5 103:2 118:8 127:1 130:3 135:7 169:10 170:2 203:7 204:5 230:1 243:11'),
            (25,'0:157 1:44 3:137 4:157 5:32 12:4 13:43 14:7 15:95 24:4 36:19 40:16 44:108 54:112 62:94 71:24 76:86 83:14 86:22 88:18 89:43 96:25 113:24 121:21 122:15 128:6 130:19 144:5 146:19 169:44 177:45 208:40 221:22 230:19 232:45 241:25'),
            (31,'0:46 1:2 3:49 4:53 7:1 9:14 13:7 15:16 18:36 29:1 36:10 40:2 44:48 47:3 52:7 54:48 61:40 73:5 76:44 96:4 100:1 118:4 129:6 130:5 135:3 151:5 180:5 204:6 228:2 230:7 231:2 241:2'),
            (23,'0:22 3:10 4:32 9:4 13:4 14:10 15:15 19:11 23:4 41:3 52:4 54:3 60:15 73:8 76:3 83:1 88:14 98:4 99:1 104:2 116:11 127:12 137:3 144:22 147:3 169:23 177:6 204:4 209:5 212:6 232:19 241:7 249:9'),
            (34,'3:1 4:9 9:11 13:1 14:4 18:8 24:2 30:7 36:3 60:2 71:4 76:6 80:7 83:1 86:2 88:9 89:6 97:5 130:2 146:7 147:1 169:6 180:8 191:1 192:1 208:1 209:9 211:4 216:1'),
            (37,'0:2 4:7 5:1 9:3 14:1 15:1 18:2 30:4 36:1 60:3 76:4 80:4 86:3 88:1 96:3 129:2 146:2 169:3 180:3 191:1 203:2 211:2 220:1 243:1'),
            (38,'0:2 3:4 4:7 9:6 13:1 14:3 18:7 30:5 54:4 71:5 76:5 80:4 86:2 88:7 89:5 96:3 98:1 127:5 144:1 146:3 147:3 169:4 175:2 191:2 209:2 210:5 211:2'),
            (14,'0:1 3:2 4:6 9:2 12:1 14:1 15:1 18:3 30:2 60:1 80:4 88:4 99:2 127:2 130:1 146:1 147:1 159:1 178:2 180:4 209:3 211:2 217:1 221:1'),
            (42,'0:2 4:3 9:2 13:1 18:1 30:3 36:1 54:1 60:1 71:1 80:2 86:3 89:1 96:2 100:1 127:1 146:1 169:1 178:1 210:1 232:3'),
            (29,'0:1 3:1 4:1 13:1 14:1 15:1 18:1 52:1 71:1 76:1 88:1 130:1 146:1 159:1 180:1 209:1 210:1'),
            (36,'0:4 4:5 9:1 12:1 13:1 15:1 18:1 30:4 36:2 54:2 71:1 76:4 80:3 86:3 88:2 89:1 100:4 127:2 146:1 147:1 177:4 203:2 249:1'),
            (39,'0:1 3:2 4:2 9:1 13:1 14:1 15:1 18:1 30:1 44:1 71:1 76:1 88:2 89:1 104:1 127:1 147:1 169:2 177:1 203:1 210:1'),
            (16,'0:3 4:3 15:1 18:2 54:3 76:2 79:1 86:3 127:1 130:1 146:2 210:2 220:1'),
            (40,'0:1 5:2 30:3 54:2 71:3 83:1 104:1 130:3 180:1 203:2 210:1 243:3 245:1 251:1'),
            (1,'0:1 3:1 4:2 13:2 30:1 54:2 76:1 83:1 116:1 130:2 203:1 210:1 226:1'),
        ],[
            (1, [], 10, '4:4 5:5 13:1 15:4 54:2 65:2 71:1 84:1 86:2 96:2 102:5 104:3 113:1 127:1 147:4 176:2 180:1 210:3 216:2'),
        ]),
        (8,[
            (43,'0:76 1:44 3:54 4:92 7:8 9:4 11:21 25:32 26:12 31:5 32:9 49:56 52:8 58:12 59:35 61:14 67:16 71:3 73:4 76:9 82:32 86:6 102:8 108:4 118:10 121:32 130:13 133:14 135:18 169:2 176:8 189:14 202:78 213:2 214:66'),
            (14,'0:54 1:6 3:13 4:56 7:5 9:6 15:20 25:28 26:1 49:38 52:4 54:5 57:6 59:2 61:4 67:9 82:33 87:1 106:3 108:3 113:13 121:22 130:10 135:14 156:4 175:1 178:15 180:4 182:5 189:17 201:4 202:34 211:8 213:32 214:11'),
            (16,'0:14 1:2 3:3 4:12 7:4 9:4 24:4 32:5 43:7 49:8 52:5 61:1 67:6 72:6 76:6 86:9 87:1 88:2 89:1 102:6 103:2 108:4 113:6 118:2 121:3 130:1 156:2 169:1 178:2 189:7 193:3 202:7'),
            (39,'0:80 1:52 3:43 4:84 9:15 14:5 25:11 26:16 32:12 43:14 49:48 52:15 58:3 59:30 61:22 67:20 72:8 76:22 82:29 86:20 87:3 89:2 106:5 118:20 120:16 135:19 169:31 189:22 202:78 213:18 214:31 253:16'),
            (19,'0:23 1:5 3:18 4:35 7:6 11:13 15:1 25:6 26:9 28:4 43:15 49:18 51:1 54:15 59:4 67:1 72:15 73:6 76:13 86:10 87:2 98:6 101:3 102:1 113:12 118:12 121:5 130:8 133:1 156:1 189:3 202:18 228:1'),
            (12,'0:41 3:24 4:50 9:19 25:46 34:19 36:3 49:8 54:14 60:5 65:3 67:4 72:9 74:5 76:33 82:5 83:3 87:22 89:10 102:5 108:9 113:41 130:18 133:9 135:11 156:10 176:26 192:17 193:3 197:10 213:5'),
            (13,'0:31 1:18 4:47 7:4 9:10 11:8 25:19 32:27 43:5 49:26 51:1 58:9 59:16 65:2 67:6 68:5 74:1 76:6 82:17 87:25 97:5 108:6 113:3 133:11 149:1 189:7 193:7 202:41 213:10 220:19'),
            (11,'3:6 4:5 9:7 11:1 14:4 25:1 32:6 35:1 41:3 49:2 51:1 54:3 76:7 82:2 89:5 102:4 103:1 108:4 111:1 113:3 121:1 135:2 156:7 193:7 200:2 202:6 214:3 220:2'),
            (25,'0:30 1:5 3:16 4:19 7:4 25:2 35:4 53:6 54:18 57:4 67:3 72:9 76:13 82:10 88:5 97:13 102:7 103:2 113:13 118:3 121:4 135:21 156:11 182:2 202:12 214:3 220:1 251:5'),
            (40,'0:2 34:2 41:1 51:2 60:1 73:1 83:1 98:1 133:1 156:2 200:1 213:1 249:1'),
            (9,'0:12 4:9 30:2 32:2 34:6 48:3 49:6 51:3 54:3 57:1 72:1 73:10 96:3 102:9 118:2 133:12 192:4 200:10 201:1 204:1 213:1'),
            (4,'0:1 3:2 4:3 7:3 14:2 34:2 54:2 65:1 74:1 82:1 83:1 88:1 98:1 101:1 102:1 193:1 212:1'),
            (24,'0:2 1:2 3:3 7:1 14:2 48:1 49:3 51:1 54:2 65:3 82:1 83:1 84:1 89:1 102:1 111:1 113:2 133:1 156:3 161:1 200:1 212:1'),
            (2,'0:2 3:1 7:3 14:1 25:1 49:2 51:2 65:1 82:2 83:1 88:1 89:1 96:1 98:1 156:3 189:1 213:2'),
        ],[
            (1, [], 10, '0:1 1:3 3:2 4:2 14:2 32:1 34:3 73:1 83:1 84:1 113:3 121:2 156:1 189:1 193:2 212:1 213:1'),
        ]),
    ]),
    (11,[
        (41,[
            (43,'0:200 1:86 2:57 3:165 4:90 10:2 13:43 21:1 25:9 31:26 40:30 41:7 43:2 48:55 50:1 51:85 54:24 57:8 59:43 61:40 68:69 72:43 73:6 76:61 77:28 78:70 84:22 96:70 97:14 100:19 118:29 131:47 134:28 162:13 181:5 183:21 197:48 201:25 216:20'),
            (15,'0:100 1:61 2:8 3:35 4:78 8:23 45:15 46:2 49:3 57:10 59:11 60:2 68:10 72:4 75:10 76:21 78:11 79:19 84:22 88:22 96:15 97:10 100:15 118:22 119:9 131:16 156:11 163:9 182:4 185:27 192:40 197:54 210:13 217:8 218:48 235:12 239:33'),
            (21,'0:100 1:15 2:11 3:37 4:36 6:63 13:14 25:3 31:14 48:40 51:41 54:14 56:13 64:5 67:3 68:15 72:27 80:29 100:9 104:73 118:59 120:1 142:22 144:13 156:4 159:18 170:6 185:26 198:26 217:13 218:37 239:28'),
            (39,'0:17 1:4 2:5 3:13 5:1 6:5 13:5 24:8 32:1 48:8 49:1 56:2 68:1 76:10 78:8 88:7 96:3 100:1 118:5 120:2 141:8 165:10 171:1 182:4 198:5 210:3 217:2 218:1 221:4'),
            (35,'0:8 1:2 2:1 3:5 4:4 6:3 24:3 35:1 45:1 48:1 49:3 51:1 54:1 59:1 78:1 80:2 88:2 104:1 119:4 133:1 142:2 160:2 182:3 194:1 197:3 217:1 221:4 228:2 254:1'),
            (38,'0:24 1:5 3:8 4:2 6:13 13:5 24:10 25:3 35:3 48:10 51:13 54:1 57:3 76:13 78:1 84:3 88:8 97:3 102:1 108:2 118:16 141:1 142:5 144:8 156:2 160:1 182:6 197:11 216:4 217:5 218:3 239:9'),
            (40,'0:6 3:3 6:3 24:2 32:1 45:1 48:1 49:3 51:2 53:2 54:1 64:1 76:1 77:1 80:2 88:1 97:2 110:2 118:4 120:1 128:2 135:1 182:1 197:1 217:1 232:3'),
            (37,'0:9 1:4 3:5 4:8 6:3 13:5 29:1 35:2 48:1 49:3 54:1 57:2 60:1 76:2 79:1 96:1 97:1 101:3 125:2 128:1 160:2 182:2 192:1 197:1 199:2 216:1 232:6 238:1 247:1'),
            (23,'0:12 3:5 4:6 13:3 49:7 54:6 59:1 76:4 77:2 78:2 84:1 99:2 100:3 110:5 118:5 125:5 126:6 128:3 144:5 181:5 208:2 231:4 232:4 262:2'),
            (28,'0:3 3:3 5:1 6:1 29:1 35:1 40:1 49:2 54:3 62:1 75:4 80:3 89:1 96:1 97:1 110:1 118:2 142:2 144:1'),
            (25,'0:1 3:2 4:1 5:2 35:1 40:1 48:1 75:1 76:1 78:1 97:1 118:2 142:1 144:2 171:2 181:1 197:2 232:1 247:1'),
        ],[
            (1, [], 10, '0:130 3:64 4:51 5:70 29:55 34:31 40:21 48:47 49:98 51:28 59:20 61:42 64:102 80:98 83:50 84:32 96:86 100:44 118:114 133:94 134:50 142:35 171:70 181:81 197:67 209:40 210:30 216:42 228:56 247:54'),
        ]),
        (13,[
            (35,'0:2000 1:446 2:317 3:1231 4:594 7:327 13:848 15:829 18:24 21:55 24:357 34:328 44:464 52:837 59:275 68:874 72:309 73:41 75:96 77:181 80:34 84:215 86:163 88:568 110:129 111:160 133:398 151:772 181:110 185:114 188:335 192:329 197:1238 199:118 217:372 230:309 242:155 247:65'),
            (39,'0:48 1:9 2:14 3:24 4:22 13:15 15:9 20:4 21:2 32:5 34:5 36:14 43:16 52:18 59:10 68:7 76:11 77:1 84:8 88:8 96:21 108:3 151:25 162:2 183:5 188:3 192:9 198:3 202:17 217:9 218:12 232:9 238:8 239:9'),
            (43,'0:400 1:197 2:69 3:169 4:183 13:79 19:55 32:55 34:25 36:98 51:67 54:68 59:110 68:100 72:9 73:144 76:142 77:82 80:76 84:133 88:82 96:104 108:27 110:17 133:105 151:134 183:41 188:21 189:94 197:152 202:42 204:38 216:5 238:94'),
            (21,'0:200 3:41 4:113 13:15 15:98 25:4 36:6 53:10 54:71 65:3 68:43 72:15 73:55 80:19 82:6 84:73 86:2 97:86 104:8 110:4 113:102 133:2 134:95 144:10 151:87 185:72 189:22 192:24 197:90 204:2 218:49 221:36 233:41 237:29 239:87'),
            (37,'0:48 1:4 3:14 4:33 15:8 18:18 32:8 36:22 49:7 54:10 72:2 76:28 80:14 88:5 96:4 97:2 111:12 124:9 133:10 141:4 144:22 149:15 182:34 192:4 197:6 202:1 204:19 217:14 232:5 233:1 237:10'),
            (38,'0:36 3:17 7:9 13:4 15:5 18:7 32:2 34:3 51:4 54:10 59:6 80:8 87:3 88:22 96:6 111:19 113:20 133:10 142:13 144:3 151:13 181:4 188:11 204:4 208:3 217:10 228:3 231:23 237:7 239:12 242:1'),
            (25,'0:12 3:5 4:5 15:2 32:2 36:5 54:5 59:3 76:5 77:2 88:2 96:4 97:3 110:3 113:4 124:1 125:3 128:1 142:4 144:3 151:5 181:3 203:1 204:1 232:7 233:2 238:1 242:4'),
            (40,'0:7 19:1 20:1 24:1 34:3 36:5 49:4 51:3 54:1 96:3 110:1 124:1 133:2 144:1 151:2 181:3 209:2 217:3 228:2 231:1 232:1 235:2 238:2 242:2 250:3'),
            (26,'0:15 3:3 4:5 13:8 15:3 29:4 34:2 36:8 49:10 51:2 54:8 77:3 80:2 84:2 96:7 111:4 125:5 133:3 144:1 181:5 209:7 216:3 228:2 231:7 232:3 247:2 262:1'),
            (23,'0:8 3:1 4:4 13:3 19:5 20:1 36:1 49:3 54:3 59:4 68:4 111:2 113:1 125:1 128:2 133:4 134:1 151:4 209:4 216:1 228:2 235:4 238:1 247:1'),
            (29,'0:7 3:2 4:2 18:3 29:1 34:3 36:3 49:1 51:2 59:2 73:1 80:1 96:4 133:1 141:3 151:4 178:3 197:1 209:3 218:1 228:5 235:2 238:4'),
            (32,'0:4 4:1 18:3 34:1 54:2 59:2 75:1 83:1 84:2 96:1 133:1 134:1 141:1 146:2 151:2 199:1 201:2 203:1 216:3 238:2'),
        ],[
            (1, [], 10, '0:57 4:4 5:3 13:20 18:21 29:10 34:29 40:19 47:3 54:13 77:10 83:5 84:22 86:5 88:31 96:19 111:17 133:24 141:17 151:47 178:7 181:40 201:16 203:25 216:29 228:31 235:28 247:1'),
        ]),
        (5,[
            (43,'0:100 1:33 3:70 4:73 7:17 13:9 25:12 41:37 44:26 49:14 60:47 61:11 66:14 67:8 72:27 73:18 76:26 78:4 79:49 80:12 84:1 86:13 88:1 96:20 97:26 100:2 103:1 111:5 118:19 121:48 130:4 134:9 151:27 197:4 198:12 202:9 223:7'),
            (15,'0:400 1:161 3:262 4:315 7:31 15:18 34:7 41:63 43:39 45:154 60:79 61:143 68:100 72:78 76:68 78:134 79:106 84:17 86:46 88:85 96:98 97:7 103:116 118:215 133:37 142:51 156:85 197:124 198:16 202:7 211:43 217:73 218:19 220:3 223:16 239:6'),
            (35,'0:167 3:106 4:55 5:33 6:83 13:46 15:46 24:20 44:46 45:24 48:125 49:4 60:6 61:68 72:85 78:71 80:13 86:12 88:66 89:33 98:6 99:36 103:58 119:11 121:142 130:9 141:37 142:25 199:38 208:4 213:11 217:71 218:8 223:25 251:25'),
            (37,'0:60 1:13 3:16 4:30 6:4 13:24 24:6 25:4 36:30 42:12 45:1 48:17 49:18 60:5 61:1 72:5 76:12 86:9 88:20 96:22 97:9 102:6 121:47 133:1 144:4 149:6 202:19 217:34 223:8 239:30 251:9'),
            (39,'0:12 3:6 4:3 6:1 24:1 36:2 44:7 48:3 60:5 61:2 67:4 76:1 78:4 86:1 88:5 96:2 97:1 100:1 104:6 108:1 118:9 122:3 126:2 142:7 151:2 218:4 223:1 232:2 239:1'),
            (38,'0:9 3:4 4:3 6:4 41:1 48:4 67:3 73:3 76:1 78:3 80:3 84:1 88:3 98:3 104:4 111:1 113:2 118:6 121:1 142:4 144:1 151:2 197:2 200:1 218:2 239:2'),
            (34,'0:32 3:27 4:23 12:4 24:2 36:9 49:5 61:10 64:6 66:1 72:10 73:1 76:11 78:12 80:6 88:8 89:4 99:17 102:4 104:8 108:5 113:10 118:9 121:17 130:1 135:18 142:8 144:12 151:5 157:4 202:7 217:4'),
            (31,'0:12 3:6 4:9 13:1 36:6 44:3 48:3 61:3 67:3 73:4 78:4 79:4 96:8 100:1 104:2 106:1 118:3 121:7 123:1 133:3 135:3 154:4 159:2 199:2 218:1 223:3'),
            (40,'0:12 3:7 24:1 25:5 36:5 41:1 42:2 43:4 48:3 60:7 79:1 80:6 88:6 96:6 118:4 121:4 122:4 144:5 151:4 214:1 217:5 221:1 223:5 251:5'),
            (29,'0:3 3:2 4:2 15:1 25:1 36:1 43:1 60:2 80:2 88:1 96:1 118:1 121:1 144:1 151:1 154:1 218:1 222:1 232:1'),
            (27,'0:12 24:7 41:3 43:5 48:5 60:3 78:3 80:4 84:12 88:9 96:3 104:1 113:1 118:3 121:7 137:2 144:5 199:5 204:3 214:3 216:9 261:2'),
            (24,'0:5 24:4 41:2 48:1 60:1 67:2 78:2 84:5 88:3 121:4 133:1 137:1 144:3 157:1 199:2 203:2 216:3 261:1'),
        ],[
            (1, [], 10, '0:24 3:17 4:5 13:10 41:5 43:2 48:19 67:10 78:5 79:5 80:3 84:7 88:9 96:14 99:5 103:5 118:24 127:12 133:5 154:5 199:7 204:5 216:2 222:12'),
        ]),
        (2,[
            (43,'0:977 4:358 7:178 9:23 13:290 36:589 41:210 44:191 46:46 48:185 49:63 52:339 54:19 57:354 61:233 64:34 67:284 72:78 73:33 76:288 78:75 79:49 96:54 99:3 103:601 111:303 146:69 147:23 151:423 160:222 188:188 189:387 190:111 191:452 211:233 216:49'),
            (7,'0:1000 4:136 7:410 13:301 24:16 36:330 41:54 52:485 54:255 57:286 60:34 61:226 79:65 84:173 88:125 96:77 97:3 98:180 100:75 102:132 103:517 142:206 144:152 151:245 153:473 156:131 160:44 183:294 189:103 190:483 191:230 192:335 237:87 239:351'),
            (1,'0:95591 4:13260 7:55511 11:4409 13:48430 36:14562 46:10554 48:5244 52:41917 54:15631 57:4309 60:11590 65:14462 67:29192 70:4409 76:72211 79:24115 84:3975 126:7816 142:22111 144:2705 151:37208 156:44289 160:3674 163:3674 185:26587 190:24115 191:25084 192:9786 194:10521 217:46493 220:4309 221:37475 223:14329 239:10521'),
            (35,'0:100000 4:12023 7:78290 13:43103 41:19139 44:4847 48:2917 49:7176 52:45673 54:7892 60:19139 65:11149 67:25901 72:25381 78:6302 79:34185 84:7990 99:7025 100:9837 103:58639 111:34313 126:2571 151:43517 153:6460 156:35082 160:11563 177:8511 185:15461 190:41361 191:47490 192:15981 218:11149'),
            (37,'0:33 4:16 5:15 13:8 24:1 25:16 36:47 52:11 54:8 69:13 70:2 76:25 84:1 88:4 96:20 103:19 111:4 141:1 144:17 149:12 156:19 177:9 185:1 188:11 190:1 191:10 217:18 218:19 239:23 253:3'),
            (29,'0:36 4:12 13:10 25:2 36:28 52:7 53:2 57:9 60:7 65:6 67:14 76:29 96:15 98:9 103:6 108:9 111:6 142:8 144:12 151:24 183:1 185:1 190:1 191:5 194:1 212:1 214:1 218:12 223:1 237:1 239:13'),
            (39,'0:5 4:2 12:2 36:2 41:3 67:2 78:4 79:1 84:5 88:2 96:1 99:1 103:4 128:2 143:1 147:1 151:5 177:1 188:1 190:2 192:2 202:3 217:5'),
            (24,'0:30 4:3 24:2 36:13 41:14 54:25 64:3 65:2 75:5 77:1 78:8 79:5 84:15 88:2 100:7 103:23 111:10 142:3 144:13 156:17 185:6 190:7 194:6 202:10 217:23'),
            (28,'0:11 11:1 12:8 13:3 24:12 36:14 57:8 66:6 70:3 78:1 79:4 84:6 96:2 97:6 98:6 99:1 102:3 137:1 142:5 146:7 147:6 156:8 176:14 183:15 192:5 194:1 204:5 217:8'),
            (3,'0:9 12:6 24:1 54:8 61:4 77:1 78:9 84:15 97:1 99:6 103:11 147:5 156:10 176:5 180:1 183:3 185:3 189:3 190:11 194:5 197:2 204:4 231:2'),
            (27,'0:2 4:1 12:1 36:3 41:3 54:2 57:2 76:1 79:1 98:1 134:1 142:2 144:1 147:1 156:1 190:1 231:1'),
            (25,'0:1 3:1 4:1 7:1 12:5 36:4 54:1 57:3 70:5 77:2 96:1 103:6 146:3 156:3 176:4 181:6 189:3 190:1 204:1'),
            (30,'12:1 36:1 57:1 98:1 103:1 142:1 147:1 176:1 181:1'),
            (23,'7:1 9:1 12:2 36:1 57:1 67:1 70:2 77:1 84:1 98:1 99:1 103:3 127:1 147:1 156:2 176:1 181:3 217:2'),
            (9,'0:1 5:3 9:2 24:1 40:2 41:3 77:1 78:3 96:2 97:2 99:2 103:5 127:4 142:6 146:2 151:4 170:1 175:2 180:3 190:4'),
            (19,'5:1 36:1 54:1 57:1 65:1 97:1 103:1 142:1 147:1'),
            (15,'0:1 3:1 7:1 41:1 77:1 84:1 103:1 156:1 176:1'),
            (17,'0:2 3:2 6:2 24:2 41:1 48:1 54:1 59:1 64:2 84:2 149:1 170:1'),
            (42,'5:1 24:1 25:1 64:1 70:1 82:1 97:1 149:1 197:1'),
            (21,'3:1 6:1 9:1 24:1 48:1 64:1 84:1 137:1 170:1'),
            (31,'3:1 5:1 6:1 24:1 48:1 59:1 64:1 111:1 170:1'),
            (33,'3:2 5:2 6:1 24:2 46:1 49:1 59:2 64:1 84:2 88:2 96:1 127:1'),
            (4,'0:2 3:1 6:1 24:2 25:1 36:1 54:1 57:1 59:1 64:1 70:2 79:1 88:1 97:1'),
        ],[
            (1, [], 10, '0:1 3:1 6:1 24:1 46:1 48:1 49:1 59:1 70:1 88:1'),
        ]),
    ]),
    (12,[
        (35,[
            (23,'0:1961 1:703 2:265 3:1287 4:1829 6:713 10:159 11:39 13:171 15:194 21:36 24:31 32:381 33:141 43:390 45:850 49:23 54:72 58:39 59:686 61:409 68:997 73:274 78:95 79:460 99:500 103:256 104:282 121:281 170:100 181:8 185:31 188:312 189:713 208:303 209:136 210:173 225:12 228:485 230:232'),
            (43,'0:943 1:231 2:158 3:634 4:724 6:137 10:276 11:57 18:153 25:43 26:28 34:176 35:276 40:505 43:127 44:73 49:78 54:111 59:1 62:116 65:86 67:137 68:220 72:89 75:276 80:493 86:31 98:60 99:313 103:172 121:5 159:184 163:112 175:29 188:384 190:306 197:57 200:28 228:192'),
            (32,'0:178 3:77 4:126 5:22 8:123 15:9 18:64 29:21 30:20 34:38 35:48 38:38 43:24 45:103 54:1 64:2 67:49 68:39 71:3 72:27 75:70 79:1 80:94 89:22 100:57 104:47 130:2 142:4 157:23 159:33 188:59 189:14 190:107 192:19 198:22 208:17 223:10'),
            (37,'0:70 2:15 3:39 4:58 5:30 8:60 10:3 13:37 18:9 29:17 33:42 34:17 40:26 42:4 43:5 45:40 46:3 68:46 73:20 80:3 86:1 88:13 89:30 101:14 103:16 104:31 141:6 157:8 159:15 185:17 188:34 189:9 190:25 191:15 220:12 228:23'),
            (39,'0:28 2:1 3:17 4:12 5:8 13:7 15:2 30:5 32:3 33:14 34:4 35:5 40:21 44:24 67:6 68:4 75:9 79:4 88:4 89:6 99:9 100:10 104:6 122:2 142:12 159:6 162:19 167:6 180:2 185:5 190:5 208:6 209:8 220:14 230:3'),
            (28,'0:45 3:41 4:8 5:3 15:9 24:2 32:6 35:7 40:6 45:22 54:26 62:5 68:7 71:3 75:35 79:3 86:7 89:3 98:7 100:27 113:23 119:3 142:33 159:4 167:4 170:7 188:9 192:2 210:14 221:3 243:23'),
            (42,'0:8 3:9 4:5 5:4 21:2 32:2 40:4 45:12 54:3 75:5 86:1 91:1 99:4 111:1 121:6 133:2 142:6 162:2 180:4 188:2 190:1 197:2 208:1 210:5 221:4 228:1 230:1'),
            (34,'0:31 3:23 4:12 5:5 15:4 34:7 35:6 40:14 45:34 62:1 64:2 65:2 66:6 73:3 75:12 88:5 99:4 100:12 104:10 113:1 121:8 122:9 142:18 162:11 170:7 180:5 189:12 190:1 208:9 210:10 221:11'),
            (41,'0:31 3:21 4:23 5:17 12:1 21:10 33:25 35:10 40:23 43:4 45:34 65:4 68:13 73:13 79:14 89:10 98:17 99:4 104:1 119:3 127:7 142:15 159:14 162:23 170:8 180:7 185:10 197:5 208:14 220:10 228:7'),
            (26,'0:9 3:9 4:9 5:1 12:1 15:7 44:2 61:1 65:3 71:1 79:4 103:2 104:1 113:3 122:2 127:1 142:3 159:7 180:3 188:6 190:3 197:3 210:4 228:6 230:1 243:6'),
            (24,'0:2 3:2 4:3 5:1 20:1 32:1 40:2 43:1 44:2 59:1 68:2 100:1 121:1 143:1 162:1 190:1 197:1 228:1'),
            (27,'0:5 4:5 5:2 7:1 18:3 40:3 44:3 49:1 59:2 64:1 79:1 86:6 98:2 119:1 121:3 141:2 159:3 180:2 188:3 197:1 208:1 220:4 228:1 243:2'),
            (25,'0:4 3:4 4:4 5:1 7:1 13:1 15:2 40:1 44:1 68:1 89:1 103:2 113:1 121:2 157:3 188:4 197:1 206:1 230:3 243:3'),
            (38,'0:4 3:8 4:3 5:1 9:5 13:5 18:7 40:1 44:2 65:1 89:5 98:1 121:2 127:2 141:1 143:1 151:5 155:1 162:1 170:2 188:7 208:2 210:5 228:8 243:1'),
            (30,'0:7 3:9 13:7 18:3 30:3 34:1 38:2 49:1 51:3 67:2 89:2 99:6 121:1 127:3 134:2 141:2 157:5 179:2 188:4 210:3 228:7 243:2'),
            (8,'0:3 3:3 4:3 30:1 33:1 34:1 59:1 71:2 75:1 99:3 127:3 157:2 188:2'),
        ],[
            (1, [], 10, '0:1 4:5 9:3 11:1 18:3 29:1 33:1 64:4 75:1 77:2 79:1 99:2 134:2 143:4 160:2 162:2 206:5 234:3 243:5'),
        ]),
        (23,[
            (37,'0:4937 1:1308 3:3319 4:4084 6:1341 7:17 8:322 9:13 11:50 13:916 15:440 19:567 20:658 23:53 24:372 25:10 27:423 32:1961 33:67 45:2716 52:684 54:88 56:1122 60:1846 68:425 76:4342 79:218 81:63 101:1169 128:915 135:644 144:976 178:144 182:63 188:2434 189:415 204:559 225:232 241:110'),
            (39,'0:184 1:88 3:151 4:143 6:17 8:31 10:31 12:16 13:43 24:10 32:57 33:17 43:16 44:81 56:16 58:16 59:12 68:40 76:128 78:30 79:15 98:16 100:85 118:13 122:24 128:33 138:14 165:12 170:45 185:3 188:80 189:15 208:32 210:86 231:6 232:9 258:1'),
            (38,'0:957 1:43 3:419 4:817 6:376 7:129 8:75 11:43 13:11 15:54 21:376 32:495 41:215 44:355 53:32 54:86 57:161 59:387 67:65 70:43 73:258 76:559 98:505 102:22 118:22 121:11 138:108 144:602 188:215 189:75 194:22 204:32 205:129 210:237 231:54 239:22 241:11'),
            (41,'0:25 2:5 3:24 4:29 6:9 8:3 11:6 13:5 32:2 33:7 43:4 45:14 49:1 54:7 57:1 58:4 59:7 68:11 76:25 78:2 99:28 110:7 116:7 118:3 123:11 128:14 134:2 135:1 144:9 185:6 186:5 209:4 262:1'),
            (32,'0:54 3:39 4:38 7:21 11:6 15:24 24:6 44:47 49:8 54:21 58:3 59:11 68:22 70:3 76:17 77:6 78:2 99:24 100:6 121:21 122:4 123:8 125:4 138:15 144:5 188:9 189:10 204:11 205:6 209:4 210:18 225:4 230:3 232:12'),
            (42,'0:52 3:44 4:40 7:16 11:8 13:18 32:16 33:18 44:20 53:3 54:15 68:2 73:1 99:14 100:26 110:14 111:3 113:17 121:6 128:27 135:14 144:22 171:2 185:8 188:5 189:13 193:6 221:4 228:19 231:2 232:32 261:3'),
            (15,'0:10 3:11 4:12 11:1 14:1 15:7 43:2 44:10 59:2 61:6 68:2 76:10 94:2 100:3 118:2 128:2 144:2 188:8 189:1 204:1 210:3'),
            (40,'0:14 3:15 9:1 27:3 32:3 33:11 44:5 45:1 49:1 53:1 62:1 76:12 99:10 104:2 121:1 128:11 135:3 144:6 151:1 167:14 210:3 219:1 221:2 242:2'),
            (34,'0:4 3:2 4:2 6:2 13:2 27:1 31:1 49:1 68:1 73:2 76:1 104:1 111:2 113:1 121:2 128:1 135:1 144:2 170:2 189:2'),
            (43,'0:15 3:15 4:2 13:6 14:3 33:13 44:12 53:5 54:7 58:1 61:4 68:6 76:12 99:9 111:6 116:2 127:5 128:6 138:5 151:3 169:1 170:3 204:3 261:2'),
            (25,'0:4 3:4 4:2 13:2 15:2 27:1 33:1 53:2 62:2 68:1 76:3 104:1 113:1 128:1 135:1 144:2 154:1 188:2'),
            (33,'3:3 4:1 12:3 13:2 33:2 49:1 51:2 59:1 99:1 100:2 113:1 134:3 144:1 210:2'),
            (29,'0:6 3:4 4:4 6:2 13:4 15:3 33:2 49:4 58:1 59:1 68:1 70:2 73:2 76:1 100:3 121:1 127:1 144:2 171:1 193:2 210:2'),
            (21,'0:2 3:2 4:1 13:1 33:1 41:1 54:1 69:1 104:2 116:1 128:1 143:1 188:1 210:1'),
        ],[
            (1, [], 10, '0:19 3:20 4:16 9:1 13:8 15:10 33:3 49:14 54:4 59:12 76:18 79:12 99:6 111:4 116:6 122:1 128:8 134:1 188:3 192:1 210:12 221:2'),
        ]),
        (34,[
            (15,'0:73 1:18 3:69 4:72 8:7 9:5 10:15 11:22 13:22 15:9 18:24 30:4 34:41 40:23 41:2 44:9 57:24 59:2 66:1 68:22 71:20 75:8 76:49 89:6 97:23 99:26 118:4 135:30 142:6 144:51 146:3 162:23 180:21 189:1 190:7 202:70'),
            (37,'0:22 1:4 3:14 4:12 5:2 6:10 13:10 18:9 24:6 29:4 31:6 34:1 41:2 45:2 51:6 52:4 56:1 57:4 68:7 76:17 80:4 97:2 135:6 141:2 144:8 157:6 171:2 189:1 190:5 192:1 202:14'),
            (26,'0:28 1:11 3:6 4:19 6:16 12:19 13:5 29:11 31:9 34:14 35:3 44:1 73:6 75:19 76:1 80:42 82:4 86:5 89:8 97:20 98:6 99:11 122:1 142:21 157:25 162:17 170:6 171:12 190:13 202:17 203:11 208:3 220:3 228:1'),
            (28,'0:30 3:23 4:16 6:4 12:6 18:25 31:3 35:1 40:9 44:10 46:1 51:2 56:2 59:18 62:6 68:8 74:5 75:16 80:8 86:9 100:9 108:2 118:6 130:9 141:14 144:17 157:8 167:4 170:5 192:5 202:17 219:1'),
            (36,'0:7 4:5 12:1 18:4 40:5 44:3 57:1 58:1 59:3 68:2 75:2 76:3 80:1 82:2 87:4 100:4 121:3 141:3 144:2 146:1 151:1 157:1 162:2 170:1 202:1 208:1 241:1'),
            (43,'0:16 3:14 4:14 6:2 9:2 10:6 11:2 13:1 18:9 31:2 40:13 44:4 46:1 49:5 56:3 58:4 59:2 64:1 68:7 75:3 76:9 80:6 97:4 98:3 108:3 121:9 130:3 157:3 162:4 169:3 189:2 201:5'),
            (32,'0:2 3:6 4:1 5:1 12:3 18:1 44:1 45:3 59:1 76:3 80:1 97:3 104:1 118:1 122:4 130:1 141:5 144:1 171:4 192:1 202:1 210:4'),
            (25,'0:6 3:6 4:6 5:3 10:1 12:1 13:1 31:4 40:7 44:3 59:1 68:1 76:4 80:3 97:4 108:2 121:6 141:3 144:1 157:4 162:4 171:4 202:1 208:2 220:2 258:1'),
            (24,'0:6 3:6 4:4 12:3 20:1 31:3 34:5 40:4 44:5 59:1 73:2 76:1 80:2 100:6 104:1 141:5 144:1 151:2 162:3 169:1 170:1 171:3 202:1 210:4 218:1 228:2'),
            (38,'0:3 3:2 4:2 18:1 34:1 40:1 44:1 45:1 76:2 80:1 98:2 130:1 141:1 162:1 189:2 210:1 220:1 256:1'),
            (30,'0:7 3:5 12:1 13:7 18:4 40:5 49:5 68:3 72:1 80:1 86:3 98:4 121:4 133:1 141:1 157:3 165:7 171:1 202:1 210:2 227:1 228:1 258:1'),
            (39,'0:4 3:4 4:3 9:1 13:1 24:1 27:4 31:1 34:1 40:3 49:3 50:1 64:4 75:1 122:3 141:1 151:1 157:1 162:1 171:1 192:1 210:1 256:1'),
            (41,'0:6 3:5 4:6 12:1 18:4 31:1 34:2 40:5 49:1 59:2 64:2 68:2 75:2 80:5 98:3 133:1 141:1 156:3 157:2 162:2 171:1 192:1 256:2'),
            (33,'3:2 4:2 9:2 18:1 75:1 76:1 80:2 98:1 121:1 151:2 189:1 202:1'),
            (42,'3:4 4:5 5:1 6:1 9:3 11:1 18:2 40:1 58:1 75:4 80:4 98:2 121:3 151:5 189:3 202:1 205:1 210:1'),
            (27,'0:2 4:4 6:2 9:2 18:1 24:2 49:2 59:2 64:2 68:2 80:2 86:2 98:1 121:3 151:2 189:2 205:2'),
        ],[
            (1, [], 10, '0:12 3:10 4:7 18:5 27:1 40:7 49:1 59:1 64:2 75:10 80:10 98:5 121:7 141:5 157:11 162:2 170:5 189:3 202:2 205:2 210:1'),
        ]),
        (32,[
            (43,'0:84 1:26 2:7 3:64 4:78 6:36 10:18 11:16 18:12 30:10 34:32 43:24 44:18 53:4 54:2 58:16 59:11 67:3 68:37 71:22 76:37 79:5 80:31 96:16 98:13 99:32 121:12 130:13 146:7 159:14 160:14 188:26 190:10 201:22 202:8 203:26'),
            (26,'0:65 3:36 4:51 5:30 8:64 9:2 11:3 15:6 30:30 34:40 35:2 43:10 45:1 54:7 64:2 67:6 71:47 76:28 80:44 89:14 96:35 99:29 123:22 142:19 144:44 159:24 180:21 188:26 190:41 191:1 201:12 202:2 203:22 221:1 222:16 241:9'),
            (15,'0:51 2:1 3:35 4:46 5:2 8:19 9:5 11:2 15:2 18:33 20:2 21:5 30:5 35:2 43:7 44:1 45:16 58:9 59:29 68:26 71:6 76:27 100:15 118:9 130:14 141:12 144:28 155:9 190:10 192:10 202:25 203:14 223:2 237:6 241:8'),
            (37,'0:6 3:5 4:1 5:2 6:4 18:3 29:2 54:2 56:1 74:2 76:5 80:7 96:3 122:4 129:1 141:4 155:2 158:1 159:4 165:4 169:1 188:1 201:2 203:3 224:1 241:2'),
            (14,'0:10 3:23 4:11 5:3 6:1 12:17 18:7 29:3 45:2 54:1 59:25 64:9 67:4 80:4 89:2 96:20 100:1 121:20 127:5 129:7 141:17 143:5 144:4 158:10 159:5 171:5 201:2 203:4 208:3 210:14 237:6'),
            (40,'0:10 2:1 3:9 6:1 12:2 18:6 38:3 43:7 44:3 53:7 54:1 59:3 71:1 75:9 80:2 89:2 100:4 104:2 118:2 121:1 122:1 130:1 159:7 169:1 202:2 203:2 210:2 237:2 241:3 256:1'),
            (28,'0:18 3:15 4:11 6:9 12:6 18:9 29:2 35:7 44:9 54:4 59:7 64:4 74:5 75:9 80:8 100:8 102:7 118:6 130:2 138:12 144:3 159:11 169:7 188:6 193:1 201:6 203:3 208:2 209:5'),
            (25,'0:1 2:1 3:3 4:4 5:1 6:1 12:2 43:3 44:1 45:1 58:3 59:1 76:2 80:1 96:2 118:1 121:2 159:1 201:1 253:1'),
            (24,'0:4 3:4 4:7 12:3 20:2 29:1 30:1 34:2 43:2 44:5 45:1 54:1 58:2 59:2 74:1 75:1 76:2 100:6 121:2 133:4 138:1 163:2 201:2 209:4 210:2 235:2'),
            (39,'0:4 3:5 4:6 9:1 12:1 18:3 29:1 43:3 44:6 58:1 76:4 98:2 99:2 118:3 127:2 138:1 163:2 171:1 192:3 201:3 208:2 229:1 241:1'),
            (38,'0:2 3:2 4:1 43:1 45:3 54:2 75:1 76:1 96:1 104:1 121:3 138:2 163:1 210:2 229:1 256:1'),
            (22,'3:2 4:3 18:1 43:1 45:2 58:1 80:1 96:1 99:1 121:2 133:1 134:1 159:1 163:1 192:1 201:2 208:1 229:2 230:1'),
        ],[
            (1, [], 10, '0:5 3:2 4:4 5:5 6:1 9:1 11:3 12:5 45:2 80:3 121:4 123:1 130:1 138:1 159:3 163:2 208:2 256:1'),
        ]),
        (24,[
            (43,'0:346 1:129 3:257 4:261 9:4 28:54 32:45 33:62 34:164 40:161 44:115 52:36 53:103 64:46 68:73 71:19 73:12 75:12 76:224 80:96 95:50 100:125 101:42 133:4 135:102 146:143 159:12 162:129 190:43 191:88 201:139 202:100 211:14'),
            (25,'0:510 3:723 4:501 5:263 15:361 32:263 33:167 40:406 44:205 45:195 54:142 59:44 62:169 68:291 71:43 75:288 76:377 79:27 80:164 86:2 89:354 94:135 95:226 102:14 121:73 130:2 135:86 142:145 144:410 159:190 162:275 185:263 190:275 201:340 202:84'),
            (5,'0:286 3:286 4:350 8:89 9:114 24:18 29:29 30:85 32:80 33:4 34:109 40:82 43:101 44:68 45:111 73:9 76:213 80:192 86:1 89:50 94:64 100:318 122:28 133:10 135:4 144:29 159:78 201:50 202:165 210:14 211:25 218:104 228:49'),
            (42,'0:59 3:52 4:106 5:129 8:31 9:12 28:4 30:23 32:140 40:133 45:29 52:25 54:12 58:6 61:5 64:23 73:10 74:38 75:71 89:44 94:37 100:29 142:25 144:148 162:75 180:12 185:125 190:107 191:15 201:32 211:42 218:16'),
            (40,'0:17 3:18 8:1 9:1 10:4 11:5 15:11 28:14 33:4 34:21 40:23 50:26 61:12 68:2 71:6 76:15 89:5 100:11 144:31 162:15 165:1 170:4 185:9 187:13 190:6 191:2 211:2 218:10'),
            (27,'0:40 4:42 5:5 8:8 9:3 15:31 28:2 34:17 45:13 54:2 56:26 59:7 64:6 65:3 73:9 74:1 76:11 79:7 80:13 100:10 141:3 142:3 144:9 159:27 162:27 180:5 190:5 201:40 211:10 218:8'),
            (30,'0:2 3:10 5:2 9:5 11:1 15:1 20:4 29:1 34:3 40:3 52:1 58:2 59:1 70:4 76:2 81:1 94:1 103:2 141:1 144:9 170:9 185:8 201:7 222:4'),
            (26,'0:7 3:18 4:11 5:6 8:6 9:7 11:4 15:5 24:5 28:2 30:4 33:2 34:13 58:3 64:3 70:11 71:5 76:4 79:1 103:6 127:4 142:2 144:20 170:13 185:17 190:6 201:14'),
            (41,'0:4 3:3 4:5 11:1 20:3 33:2 40:5 46:1 56:2 59:4 64:2 68:1 74:1 76:1 102:2 144:1 155:1 157:1 162:1 185:1 234:1'),
            (36,'0:4 4:5 11:1 20:4 40:5 48:1 57:2 59:5 64:2 68:2 74:1 86:3 102:1 144:1 155:2 157:1 234:2'),
            (31,'0:4 3:5 4:6 11:2 20:4 33:1 34:1 40:6 45:1 59:4 64:3 74:2 77:1 102:2 151:1 155:3 157:1 162:1 190:1'),
            (14,'0:2 3:1 20:2 40:1 56:1 59:2 68:2 141:1 144:2 169:2 201:1'),
            (22,'3:1 4:1 24:1 34:1 40:2 42:1 43:1 56:3 68:1 74:1 93:3 144:4 162:3 169:3 182:1 185:3 201:1 210:1 225:2'),
        ],[
            (1, [], 10, '0:4 3:2 4:4 5:1 9:1 11:3 14:2 20:1 23:1 30:3 39:3 56:2 59:3 64:3 68:1 144:1 187:1 210:1'),
        ]),
        (3,[
            (26,'0:31 2:3 3:25 4:27 5:9 11:7 13:20 14:1 29:10 30:6 33:20 53:6 61:11 65:3 76:27 89:15 94:2 96:17 98:8 99:13 113:7 144:1 158:1 159:21 162:19 188:16 201:1 202:4 203:21 208:2 220:15 227:3 243:24'),
            (43,'0:15 3:13 4:12 12:1 13:6 14:1 18:9 28:1 29:4 33:3 44:3 53:6 57:4 62:8 68:2 75:2 76:12 96:3 98:5 116:2 146:1 158:1 159:6 162:4 188:4 202:9 203:1 243:7'),
            (37,'0:16 3:15 4:10 10:1 13:10 14:4 18:14 27:2 29:2 30:2 53:8 56:3 62:7 76:16 89:1 96:4 121:1 144:2 155:3 158:4 159:4 180:1 188:6 193:2 202:11 203:1 205:1 220:2 227:1 228:1 243:6'),
            (39,'0:19 3:12 4:14 5:4 10:5 13:10 18:7 29:3 30:2 33:7 44:4 62:2 75:1 76:9 89:5 96:1 99:12 118:4 122:1 159:10 162:12 170:5 188:7 202:10 208:12 220:12 230:2 242:5'),
            (28,'0:6 3:6 4:3 11:1 13:5 14:1 18:6 53:3 59:3 68:2 75:5 86:1 89:2 98:2 118:2 144:3 159:5 192:1 202:7 208:1'),
            (38,'0:8 3:12 4:10 5:1 11:1 12:4 13:2 18:5 21:1 32:2 45:8 59:4 74:2 76:9 89:5 96:7 104:1 121:7 144:4 155:3 162:3 188:7 201:1 202:1 210:10 241:1 256:2'),
            (25,'0:10 3:9 4:10 5:4 11:2 13:6 21:5 33:4 45:7 59:3 62:3 68:7 76:8 89:6 96:5 97:1 121:6 144:3 159:5 162:7 189:4 202:6 208:6 256:1 258:1'),
            (42,'0:6 3:5 4:4 13:1 18:2 30:1 33:1 45:4 51:2 98:1 99:3 121:2 158:1 188:4 201:1 208:1 210:4 228:6 243:1'),
            (36,'0:6 4:6 18:2 30:2 59:3 65:1 73:2 76:3 99:4 121:2 157:4 162:1 188:2 203:2 208:2 210:2 234:4 243:2'),
            (41,'0:8 3:6 4:4 13:2 18:3 30:4 33:1 34:1 51:4 59:1 68:3 76:7 89:2 98:7 118:1 159:5 162:3 186:2 197:1 201:4 207:4 210:1 234:1 243:6'),
            (27,'0:6 4:5 13:1 18:4 51:1 59:3 61:1 65:1 68:2 76:3 86:3 98:2 121:2 144:3 159:3 188:2 202:2 203:2 205:1 234:1 243:1'),
            (6,'0:9 3:10 4:10 11:1 18:4 30:2 49:1 58:1 68:1 76:9 98:6 118:1 121:3 157:7 188:8 241:1 243:9'),
        ],[
            (1, [], 10, '0:8 3:6 4:4 13:4 51:4 59:2 64:2 76:6 80:1 98:8 113:8 162:2 202:8 205:2 210:7 241:1'),
        ]),
    ]),
    (13,[
        (37,[
            (43,'0:352 1:273 2:29 3:337 4:352 6:33 9:5 10:4 11:14 13:39 14:28 18:59 30:26 40:23 41:37 43:20 48:48 49:21 52:22 54:7 56:54 57:8 60:12 61:146 62:153 69:8 76:367 79:10 80:277 81:39 101:68 121:13 130:8 137:2 160:2 188:292 202:4 211:2 213:10 223:13'),
            (23,'0:397 1:243 3:294 4:233 8:106 11:3 13:165 24:20 25:57 31:35 41:50 45:73 52:102 54:65 57:89 60:201 61:29 62:65 68:1 69:3 72:39 76:279 79:121 101:66 106:14 120:27 121:93 122:2 155:72 156:12 188:65 189:76 217:3 220:14 223:62 241:41'),
            (35,'0:62 1:13 3:19 4:37 5:38 8:75 13:52 18:4 24:21 30:33 34:46 48:1 54:24 57:5 61:2 62:13 65:6 68:20 72:39 79:17 80:31 89:38 103:20 104:5 121:5 130:2 141:11 155:23 156:18 157:2 159:11 185:11 190:60 197:10 218:15 220:3 221:2 223:15'),
            (25,'0:25 1:26 2:5 3:34 4:12 5:6 8:4 11:7 13:19 14:22 35:17 40:10 41:3 54:6 57:6 62:13 64:13 76:37 80:23 89:35 96:28 122:12 130:6 135:8 141:2 155:11 156:12 157:2 159:4 185:7 190:11 191:9 192:13 201:10 202:18 223:10'),
            (5,'0:28 1:9 3:39 4:13 5:10 8:2 9:8 13:32 14:14 18:2 24:5 30:21 34:6 36:4 49:1 60:24 61:6 64:1 73:14 76:38 79:4 80:22 86:2 89:32 96:26 101:8 122:22 130:16 135:6 141:15 155:19 159:10 202:24 217:5 223:1'),
            (40,'0:15 1:4 2:3 8:22 11:12 14:9 18:17 24:6 30:7 31:3 34:2 41:10 45:4 49:1 51:15 61:11 64:9 65:2 76:24 79:8 80:2 89:21 96:9 155:17 185:9 190:12 191:24 192:5 235:2 239:3 241:5'),
            (15,'0:18 1:9 3:1 4:19 8:9 9:2 11:4 13:13 30:9 34:6 49:1 57:1 60:9 65:8 70:2 76:12 79:5 96:6 101:3 102:6 130:1 135:2 141:1 155:5 180:4 190:8 191:14 192:4 201:6 222:2 235:6'),
            (17,'0:3 6:4 9:1 13:3 14:1 18:1 24:3 29:2 34:1 51:2 52:1 54:2 56:3 61:1 64:1 69:1 70:1 76:2 80:1 96:1 122:1 159:2 185:1 190:2'),
            (19,'0:11 1:5 3:9 6:4 11:4 13:7 18:1 24:1 25:4 26:1 31:4 49:7 51:3 52:6 54:6 56:1 64:3 72:5 76:8 81:4 96:2 102:2 120:5 141:6 155:3 191:5 198:2 201:9 235:2'),
            (28,'3:2 9:3 13:1 25:1 26:1 34:3 46:1 48:2 51:3 60:1 64:1 74:2 97:1 192:1 201:2'),
        ],[
            (1, [], 10, '0:5 1:5 5:18 11:14 13:23 14:23 34:5 41:9 46:37 49:5 51:14 58:14 65:23 76:32 87:5 96:23 97:5 104:9 120:51 141:46 156:9 157:5 161:5 171:37 177:9 190:55 198:28 201:32 211:5'),
        ]),
        (43,[
            (35,'0:91 1:38 2:10 3:39 4:62 7:29 12:9 13:28 31:14 40:4 41:20 43:8 54:5 57:52 61:30 62:3 66:18 67:14 70:9 72:19 75:20 78:52 79:9 98:52 103:10 121:37 138:1 151:4 154:18 159:29 163:32 167:1 189:1 190:7 191:2 197:5 200:18 223:9'),
            (41,'0:74 1:23 2:33 3:49 4:68 6:17 11:14 12:2 14:10 31:25 38:1 40:2 41:31 43:24 53:5 54:5 57:51 61:23 62:11 67:20 69:15 70:11 71:7 76:45 78:52 80:10 98:49 99:28 118:19 130:2 146:6 154:4 159:35 162:8 163:17 197:7 201:6'),
            (23,'0:78 1:30 3:40 4:60 9:2 11:6 13:33 14:14 31:30 32:5 36:46 41:21 44:29 52:3 53:6 54:22 57:43 59:1 60:28 62:11 67:8 70:7 76:61 78:16 79:7 98:37 103:16 108:17 118:12 121:23 147:15 151:10 154:15 188:13 189:6 200:15 223:23'),
            (39,'0:6 1:5 3:3 4:7 7:2 9:2 13:5 14:10 25:1 26:3 44:2 46:2 52:5 61:3 67:3 70:5 75:10 78:3 79:4 81:1 86:3 99:1 100:3 103:5 118:12 127:3 129:3 135:3 159:8 190:10 191:2 202:10'),
            (24,'0:36 1:12 3:9 4:23 32:2 34:14 36:4 54:7 57:6 61:9 65:22 75:13 79:6 80:12 86:1 100:13 102:1 103:8 111:1 121:8 130:6 135:3 138:11 146:17 159:7 160:2 163:1 190:18 191:2 202:23 223:1'),
            (34,'0:27 1:4 4:15 9:1 11:2 13:9 34:10 36:10 41:2 51:7 65:12 69:1 72:3 75:15 80:1 86:6 99:10 103:4 108:6 111:6 118:3 121:14 130:6 137:7 146:18 147:2 157:6 163:2 167:2 190:10 191:8 202:20'),
            (33,'1:7 3:11 4:10 9:11 13:14 14:13 18:2 53:5 54:6 57:3 61:9 67:1 71:8 75:6 79:7 96:15 103:1 118:6 121:9 127:2 130:3 137:2 146:3 154:11 159:4 190:8 191:3 197:3 202:9 223:9 243:1'),
            (25,'0:14 1:1 3:1 4:8 13:4 14:6 28:13 35:6 36:11 44:2 57:1 70:2 75:8 79:6 86:2 96:6 116:1 121:12 129:7 135:1 146:7 159:8 176:5 188:2 190:8 191:4 202:5 205:4 223:10'),
            (30,'0:10 29:3 30:1 34:4 49:1 54:6 59:1 60:2 61:1 69:4 70:6 81:9 86:9 98:7 99:3 116:1 121:1 127:7 129:3 147:1 159:2 163:1 176:1'),
            (42,'0:5 3:3 4:4 7:1 18:2 29:1 31:1 41:1 54:1 57:2 61:1 70:1 75:4 81:3 98:2 99:1 121:1 127:3 147:2 158:2 162:1 188:1'),
            (27,'0:4 4:4 18:1 31:2 34:1 57:1 61:1 65:1 71:1 75:2 98:2 99:1 127:2 137:2 147:2 158:2 163:1 190:1 191:1 205:1 236:2'),
        ],[
            (1, [], 10, '0:337 3:324 4:220 11:63 30:67 31:67 34:148 36:4 59:54 61:153 70:180 71:22 75:198 81:94 98:76 99:144 103:180 118:63 121:54 127:166 137:229 146:234 157:99 170:180 188:103 205:76 236:72'),
        ]),
        (32,[
            (35,'0:313 1:96 2:28 3:173 4:183 8:81 12:87 44:89 45:33 48:7 53:8 57:149 59:90 60:196 67:150 71:14 72:55 75:61 78:174 79:76 82:48 89:11 98:197 103:43 104:64 113:42 119:73 121:57 122:104 126:52 134:7 142:164 156:31 159:73 163:47 190:30 193:76 223:34'),
            (41,'0:693 1:260 2:210 3:614 4:416 8:208 12:192 14:115 45:211 54:305 56:10 57:376 58:165 59:144 60:488 67:136 71:192 76:479 78:261 79:115 89:143 96:37 98:349 99:163 102:59 104:105 118:261 120:241 126:63 142:441 144:11 155:150 159:156 197:10 201:21 241:191 261:27'),
            (40,'0:113 3:50 9:35 14:51 15:62 36:99 44:69 48:22 52:31 54:69 57:25 59:4 60:52 67:12 76:106 78:80 79:8 89:87 98:36 99:46 103:13 108:44 118:65 122:73 137:4 153:2 155:1 156:102 159:4 190:9 191:62 202:39 208:11 223:82 241:43'),
            (39,'0:97 1:19 2:1 3:72 4:104 9:4 12:82 14:18 35:12 44:113 49:38 52:28 59:18 60:67 67:29 74:73 76:16 78:69 79:17 99:64 103:99 108:18 118:103 122:66 126:109 142:68 153:30 169:6 171:19 177:15 191:103 193:12 201:17 208:6'),
            (19,'0:87 3:47 4:41 14:13 36:36 44:4 54:41 57:29 59:7 67:18 71:6 72:5 76:52 78:22 79:19 80:30 81:13 98:26 99:58 102:12 103:4 113:60 118:10 122:29 126:3 133:3 137:18 142:40 144:12 156:24 190:13 191:11 222:19'),
            (28,'0:14 3:14 4:17 9:9 12:7 14:7 15:5 35:28 36:4 44:14 48:9 51:2 54:15 57:3 60:9 74:22 98:3 99:1 108:19 111:8 113:2 118:1 126:11 142:7 156:10 159:1 164:2 192:14 200:10 221:7 239:12 241:10'),
            (34,'0:5 9:2 12:1 15:2 36:1 58:2 76:4 82:3 83:5 104:2 111:5 113:2 121:2 122:3 134:1 142:3 156:6 171:1 190:6 200:6 220:3 239:3 241:6'),
            (42,'0:7 9:8 43:5 44:4 48:3 60:1 70:1 74:7 82:1 83:12 107:2 111:13 113:3 121:4 122:8 126:2 155:4 176:2 188:1 190:12 197:3 200:6 220:1 221:2 222:1 230:2 239:2 241:9'),
            (25,'0:11 4:11 14:5 43:1 44:7 57:1 58:2 69:1 70:3 76:4 79:6 82:1 103:10 107:5 111:2 113:2 121:9 122:5 126:9 137:6 154:5 159:2 176:4 188:1 190:9 197:5 220:2 221:7 239:1 241:3'),
            (11,'3:1 4:5 9:7 34:1 49:1 60:4 70:2 76:2 79:2 81:3 98:4 103:3 121:5 147:2 155:2 159:1 163:2 176:2 188:1 190:2 200:2 249:1 257:3'),
        ],[
            (1, [], 10, '0:30 4:1 34:5 44:6 48:24 54:1 60:11 67:12 68:4 83:15 84:3 98:5 111:25 118:20 122:5 134:30 188:4 190:17 197:8 200:10 216:7 220:1 234:6 239:18 257:6'),
        ]),
        (23,[
            (41,'0:78 1:37 2:12 3:61 4:40 8:14 10:16 11:3 12:1 13:32 14:19 31:39 32:2 41:24 43:25 54:36 57:39 61:43 62:31 67:8 70:22 76:69 78:21 79:6 84:6 98:39 99:19 104:6 119:10 144:12 153:1 154:2 155:20 167:16 185:6'),
            (35,'0:92 1:49 3:58 4:62 7:31 12:8 13:30 25:11 32:9 41:19 44:29 54:4 57:42 61:50 62:19 69:8 72:31 79:41 88:8 98:10 100:1 103:30 121:25 122:16 153:22 167:19 169:5 170:2 188:2 189:25 212:11 220:3 223:11 228:29'),
            (34,'0:87 1:43 3:63 4:53 7:11 12:1 13:35 14:12 24:2 25:13 31:34 36:14 41:30 52:27 57:37 61:44 62:26 66:13 70:7 76:79 78:21 98:9 99:14 102:5 103:6 104:9 113:3 118:13 121:7 128:2 144:37 147:6 156:11 170:7 189:29'),
            (28,'0:11 3:4 4:5 13:3 14:4 15:2 31:3 32:3 44:5 54:8 56:3 57:1 61:1 62:5 73:5 79:7 88:1 94:4 98:8 99:1 113:1 118:2 126:7 135:6 153:3 154:2 155:3 170:1 183:1 208:1 223:10'),
            (40,'0:47 3:8 14:13 28:13 36:20 43:4 44:17 53:18 54:9 56:11 57:17 61:12 67:6 76:9 79:43 82:18 88:3 98:37 99:2 103:4 106:4 113:17 118:10 122:33 127:9 135:26 153:4 155:23 177:3 188:3 204:2 214:3 223:42'),
            (29,'0:14 1:3 3:5 4:9 13:8 14:1 32:6 43:1 44:3 53:3 56:3 57:7 61:6 67:2 70:1 76:9 98:7 100:2 103:3 121:2 122:3 126:9 135:2 144:3 153:2 154:3 155:1 185:1 222:1 230:1'),
            (38,'0:5 3:5 4:8 12:3 14:4 28:2 41:10 54:3 69:1 73:1 79:10 84:3 98:1 104:2 113:6 116:2 121:2 122:2 127:2 147:2 155:2 177:1 188:8 200:1 204:2 216:4 253:7 258:2'),
            (39,'0:3 1:1 3:4 4:6 12:5 13:3 41:1 43:2 56:1 61:4 78:1 79:3 83:2 100:3 103:2 104:1 116:5 122:2 128:4 154:1 185:2 188:5 216:1 247:2 258:2'),
            (31,'0:8 3:5 4:4 12:1 13:2 36:2 41:6 54:4 61:2 69:1 73:2 79:7 99:2 100:2 103:1 104:1 110:1 113:5 121:2 122:1 155:4 188:5 222:2 247:1 258:2 261:1'),
            (36,'0:7 4:5 13:5 14:7 25:2 41:8 43:2 54:3 57:12 60:7 67:7 70:2 79:4 84:8 99:7 103:6 116:5 122:10 127:1 128:3 144:5 154:4 204:3 232:6'),
            (11,'3:2 4:4 12:2 13:1 14:3 28:1 41:2 43:1 54:1 56:2 60:3 70:1 79:2 98:1 103:2 116:3 121:1 122:1 127:1 128:1 144:1 154:1 188:2 232:2'),
        ],[
            (1, [], 10, '0:18 13:4 43:10 48:6 54:4 62:7 79:3 84:18 88:11 91:4 98:5 103:4 107:5 113:1 118:4 122:8 127:2 128:6 144:11 185:14 204:2 214:3 216:11 232:4'),
        ]),
        (11,[
            (34,'1:2 3:8 5:11 8:7 11:9 12:9 13:32 14:19 30:7 31:26 35:11 40:24 41:8 61:12 62:3 65:8 73:4 74:1 75:13 76:13 86:2 89:44 98:4 99:12 100:9 103:11 113:2 129:3 142:4 144:16 156:9 157:12 162:4 170:1 190:21 191:13'),
            (35,'3:26 5:18 8:21 11:14 12:28 13:36 15:3 30:5 35:16 41:5 43:23 45:2 57:19 61:22 65:1 67:1 70:8 71:15 75:4 79:22 89:52 98:12 99:9 100:13 103:6 113:17 122:19 130:7 155:22 159:14 162:12 190:1 191:15 221:3'),
            (27,'5:16 12:8 13:36 14:37 15:11 31:27 35:8 40:26 57:6 61:12 65:8 73:18 75:19 76:7 79:10 89:57 94:3 98:22 100:8 113:8 121:2 130:3 135:16 142:3 144:14 155:14 159:23 162:16 188:3 190:35 201:13'),
            (12,'3:16 5:9 11:6 13:7 14:2 30:8 40:7 43:4 61:10 62:1 67:2 70:9 75:5 79:3 89:7 94:2 102:2 103:5 121:2 122:6 135:7 146:4 155:6 170:9 191:2 223:2 243:4'),
            (42,'3:3 5:2 11:2 12:2 13:3 29:2 32:1 40:3 62:1 67:1 70:1 75:2 86:1 89:5 98:1 99:2 102:1 122:3 135:3 144:3 155:1 162:2 191:2 200:1 201:1'),
            (39,'3:4 13:4 14:4 29:2 31:4 40:4 61:2 70:4 76:2 79:4 89:2 94:2 98:2 103:4 135:4 155:4 157:2 170:2 179:4 190:2 208:1 209:1 223:2'),
            (40,'3:2 11:3 34:1 40:2 65:1 71:1 75:1 79:1 89:3 98:1 99:1 103:1 121:1 122:1 135:1 144:2 157:1 208:1'),
            (30,'3:4 11:4 13:5 14:4 29:4 30:1 35:1 43:1 61:1 70:8 79:2 99:1 102:2 103:5 121:2 130:4 135:3 144:1 157:2 170:4 201:3 203:1 208:2'),
            (33,'3:3 4:4 5:1 11:3 13:1 40:2 41:2 57:1 61:1 71:1 75:3 98:1 99:2 122:4 144:3 155:1'),
            (24,'3:10 4:5 5:1 9:1 11:5 61:7 70:5 71:3 75:2 79:3 93:2 100:1 102:4 103:1 122:8 127:1 135:2 136:5 144:7 153:3 170:2 179:3 201:2'),
            (28,'3:1 4:3 8:1 11:2 13:7 14:8 15:1 30:2 31:3 35:2 70:5 75:5 79:3 98:6 99:2 102:1 115:2 129:3 136:3 142:2 155:3 157:3 170:4 193:4 205:9'),
            (14,'3:2 5:1 8:1 11:1 13:3 14:3 35:2 41:3 70:6 79:3 98:3 99:2 122:4 127:1 129:1 155:5 157:1 170:1 179:1 180:3 205:2 208:2'),
        ],[
            (1, [], 10, '3:2 4:18 9:5 11:2 12:3 13:15 14:8 30:8 43:10 58:8 75:15 79:3 99:5 102:10 103:3 122:10 136:3 155:5 157:5 162:8 201:1 207:16'),
        ]),
    ]),
    (14,[
        (37,[
            (43,'0:370 1:257 2:26 3:347 4:336 7:43 9:26 10:19 11:4 13:48 18:62 22:14 23:31 30:49 34:7 40:10 42:18 43:34 48:19 49:30 52:26 54:37 56:24 57:9 58:1 61:107 62:214 68:11 73:20 74:15 76:353 80:273 81:14 101:36 133:11 160:10 188:273 189:17 234:10'),
            (41,'0:89 1:10 2:13 3:63 4:56 5:5 8:37 11:7 13:26 18:39 24:43 29:3 30:8 32:16 34:12 42:23 43:20 45:57 54:32 56:37 61:36 62:9 68:1 72:19 76:80 89:11 102:4 135:2 141:9 155:1 159:8 165:1 185:11 192:12 201:5 241:4'),
            (25,'0:192 1:54 2:19 3:132 4:112 5:8 7:18 13:66 15:75 23:19 24:27 32:2 35:15 42:39 43:14 45:86 53:30 54:5 57:8 62:82 72:23 76:110 80:29 86:50 96:8 102:7 121:35 153:25 155:15 169:53 191:8 192:87 193:8 202:81 205:1 220:6 223:19 230:42'),
            (34,'0:13 3:8 4:10 7:7 9:7 13:8 15:2 18:8 20:1 24:8 30:6 45:2 49:6 52:10 56:3 60:11 68:1 73:5 74:1 76:12 81:6 86:3 102:1 121:2 133:4 144:4 156:2 182:2 185:1 189:4 202:2 211:1'),
            (35,'0:56 2:6 3:29 4:36 7:18 9:2 11:2 13:21 15:8 18:20 24:24 34:20 40:10 43:17 45:29 49:25 52:10 56:3 58:2 60:25 61:1 73:18 74:3 101:1 102:1 104:7 121:5 133:4 169:14 188:12 190:10 192:7 212:10 223:14 230:15 235:4'),
            (36,'0:97 2:8 4:33 7:26 9:3 13:52 15:18 18:12 19:5 24:31 29:10 30:15 34:31 36:11 43:41 52:67 60:31 73:38 74:3 76:49 86:7 101:22 102:11 144:28 155:36 159:2 185:3 192:31 202:12 203:11 230:10 235:11 249:45'),
            (26,'0:41 1:5 2:5 3:38 4:31 5:2 9:2 13:29 14:15 15:23 24:25 29:17 34:3 43:14 45:24 49:3 52:24 54:5 60:19 61:10 72:3 73:14 76:31 96:4 123:6 133:15 144:2 153:4 188:4 191:7 193:19 202:26 212:7 223:5'),
            (16,'0:80 2:14 3:93 4:49 9:20 15:2 18:66 24:26 33:14 34:1 49:6 52:21 56:7 61:54 74:20 76:77 79:8 101:3 102:4 121:3 128:32 133:20 141:27 144:63 155:11 159:6 160:8 169:30 188:34 223:3 235:7'),
            (42,'0:28 3:23 4:15 9:8 13:13 18:20 23:12 29:4 36:8 43:7 45:23 52:15 56:11 61:10 74:8 101:1 106:2 121:5 124:6 128:6 133:7 155:9 169:3 172:3 185:1 192:3 202:12 212:5 225:6 230:2 258:15'),
            (39,'0:34 3:33 4:16 9:2 10:15 13:20 15:26 18:5 23:5 34:2 42:2 49:1 52:4 56:3 60:9 61:4 76:33 122:3 128:2 136:5 155:12 159:8 169:17 185:2 192:9 193:2 202:21 212:3'),
            (6,'0:39 3:34 4:37 11:9 13:9 18:15 23:11 28:8 34:21 42:11 43:9 45:34 49:7 73:14 76:20 80:5 101:10 102:2 104:1 121:12 133:5 137:23 159:7 169:11 185:3 188:4 192:20 212:14'),
            (31,'0:18 3:17 4:11 7:1 11:6 13:9 15:5 18:10 22:8 34:6 36:6 45:15 49:4 51:13 61:10 73:5 74:4 76:14 106:1 121:3 133:6 137:6 155:5 192:2 193:2 202:8'),
            (40,'0:5 2:2 3:2 10:1 20:2 23:4 30:1 38:1 39:1 42:4 60:6 76:2 114:1 169:2 172:4 197:1 202:1 204:2 205:2 212:4 243:2'),
            (20,'0:7 2:3 3:4 13:3 18:1 19:1 23:6 30:3 36:1 39:1 43:4 45:2 60:7 73:2 74:1 76:2 133:1 137:1 169:2 172:6 201:3 205:2 212:3'),
            (32,'0:4 2:2 3:3 4:3 10:3 11:1 18:2 23:2 38:2 42:3 51:2 56:1 60:4 76:5 84:1 193:1 201:1 204:1'),
            (4,'0:1 3:1 4:1 13:2 23:1 39:1 42:1 51:1 60:2 76:1 94:1 182:1 201:1 203:1 212:1'),
            (28,'0:2 4:1 10:1 13:1 23:1 29:1 30:1 42:2 51:1 56:1 60:1 111:1 204:1 212:2'),
            (12,'0:1 3:1 4:3 13:3 20:1 30:1 39:2 42:1 56:1 58:2 60:1 76:3 86:1 104:2 121:1 197:1'),
            (24,'0:1 3:2 4:3 10:3 20:1 39:2 56:1 58:2 76:2 104:1 121:2 133:1 197:1 201:2 212:1'),
            (27,'0:2 4:1 7:2 10:2 18:2 51:1 60:2 76:2 188:1 204:1 205:1'),
        ],[
            (1, [], 10, '0:11 3:5 4:7 7:11 10:16 19:3 29:5 39:5 49:7 51:9 76:4 102:13 114:5 121:3 157:4 185:5 188:2 201:7 204:2 205:9 220:12'),
        ]),
        (26,[
            (35,'0:946 1:186 2:140 3:818 4:432 7:113 11:44 12:10 13:178 15:38 32:41 35:277 42:105 43:419 44:356 51:20 53:105 54:218 58:54 61:279 71:113 72:241 73:182 75:455 78:240 80:87 98:117 99:226 103:137 104:295 113:318 133:26 138:113 162:68 167:225 183:28 189:38 192:200 210:149'),
            (41,'0:4512 1:2378 2:1189 3:4423 4:2591 11:488 13:990 24:715 29:7 31:415 32:545 34:467 42:1274 43:702 45:702 49:158 54:1838 61:1987 71:1267 75:11 76:3721 78:148 80:1405 89:488 98:577 99:1330 138:640 142:5 144:567 162:493 163:84 170:82 183:488 192:1526 200:56 201:772 208:577 210:419'),
            (39,'0:971 1:211 2:92 3:534 4:550 5:6 13:450 14:23 15:255 23:10 24:326 29:123 32:292 36:255 43:278 44:457 52:331 60:302 67:47 71:82 75:32 76:585 86:188 88:29 89:2 98:192 116:27 154:89 170:42 191:274 192:354 202:294 208:4 210:53 223:117 230:137'),
            (32,'0:4022 1:434 2:490 3:4014 4:2860 7:545 9:536 14:441 15:391 23:145 24:22 34:470 43:49 44:929 54:2140 58:744 71:345 72:920 75:1560 76:2175 78:722 80:2625 81:234 99:1964 103:986 108:986 111:72 113:3147 122:68 134:978 138:2067 188:744 192:1373 200:819'),
            (36,'0:25 1:4 4:16 7:8 9:3 11:2 13:14 15:1 24:5 32:8 33:3 42:14 44:8 54:4 61:9 73:8 75:5 76:6 78:1 86:22 94:1 99:5 103:14 113:9 116:4 144:5 170:9 181:5 192:9 202:3 228:4 232:6 242:2'),
            (27,'0:56 1:12 4:30 9:3 13:30 14:1 15:7 23:3 24:17 25:2 32:2 33:9 42:20 44:12 54:17 61:41 73:5 75:1 76:49 78:1 86:53 88:2 94:4 98:6 108:2 113:19 135:11 144:18 162:6 166:10 183:2 189:25 228:5 261:8'),
            (38,'0:6 3:8 4:4 9:1 11:1 13:4 24:1 32:2 41:3 43:1 75:3 80:1 98:1 103:4 113:5 133:2 146:3 170:4 189:3 202:1 210:2 225:4 228:1 259:1'),
            (12,'0:13 3:15 4:5 11:2 13:9 24:3 25:3 30:4 42:7 58:2 61:9 66:1 72:1 75:6 76:1 103:5 113:6 133:2 135:1 146:4 170:8 192:3 225:1 230:3 242:2 258:2 261:4'),
            (43,'0:28 3:27 4:19 7:3 9:2 13:7 30:6 33:3 42:4 44:15 61:20 75:4 76:2 80:8 98:1 103:9 115:1 133:2 157:8 170:11 189:19 202:4 205:3 225:7 232:17 261:16 262:4'),
            (23,'0:9 3:9 4:4 13:4 15:2 24:3 33:2 43:1 44:1 61:1 103:3 113:4 135:4 138:1 144:4 170:4 189:5 210:4 225:4 228:4 258:1 261:1'),
            (34,'0:11 3:16 4:6 9:3 11:2 13:1 30:4 34:1 58:2 75:10 80:9 89:3 97:4 98:2 103:8 113:9 133:1 135:3 142:7 144:3 170:7 192:5 202:7 220:1 228:5 243:2 262:2'),
            (42,'0:7 3:9 4:7 9:1 11:1 30:1 33:1 54:2 61:1 80:5 98:5 113:3 135:2 138:2 144:4 158:1 185:2 192:1 193:2 202:5 230:9 261:4'),
            (25,'0:7 3:6 4:3 15:3 35:1 71:1 75:3 76:2 79:1 103:4 113:3 135:1 138:3 144:1 157:3 162:1 170:4 192:2 202:3 203:1 223:1 243:5'),
            (33,'3:2 4:1 11:1 13:1 30:1 34:1 71:1 98:1 103:1 132:1 133:1 144:1 170:1 202:1 210:1 225:1'),
            (40,'0:7 3:7 15:2 24:3 29:2 30:1 33:1 34:1 71:3 76:2 81:4 89:5 98:2 127:5 143:1 144:2 157:1 170:2 193:5 202:2 225:2'),
            (31,'0:3 3:3 4:1 13:3 15:1 30:2 58:1 61:1 75:2 103:2 138:1 157:1 170:2 201:1 225:1'),
            (29,'0:6 3:5 4:2 13:1 29:4 42:1 43:5 70:1 71:2 75:2 80:3 89:1 94:2 98:4 144:2 162:1 170:3 193:1 209:1 210:5'),
            (21,'0:3 3:3 4:1 13:2 24:1 30:2 43:3 54:2 70:2 71:1 94:1 98:1 143:1 210:3'),
        ],[
            (1, [], 10, '0:8 3:12 4:6 5:4 13:2 29:12 42:6 43:5 54:6 75:6 76:6 79:4 80:6 98:8 127:1 181:4 188:1 192:1 210:11'),
        ]),
        (41,[
            (35,'0:27 2:12 3:33 4:23 5:1 6:2 12:8 13:4 18:11 32:3 40:6 42:5 43:23 45:16 46:3 49:4 51:2 54:5 59:16 62:13 68:1 72:1 73:1 74:9 75:13 98:3 100:11 104:10 119:9 162:1 167:6 192:6 208:2 210:1 228:2'),
            (15,'0:91 1:2 2:24 3:69 4:81 10:3 11:2 18:38 21:13 30:5 40:35 42:1 43:45 45:18 59:59 62:42 67:5 68:12 71:19 73:23 76:41 98:16 100:19 102:5 108:8 116:9 118:9 130:3 138:14 144:31 148:7 162:1 176:11 192:27 237:23'),
            (23,'0:26 1:4 2:12 3:35 4:19 6:1 10:1 12:10 13:7 19:1 24:17 32:8 42:2 43:22 45:9 49:3 51:14 54:3 59:19 62:13 68:1 73:1 74:10 76:14 98:1 100:12 118:8 119:2 128:6 144:7 210:3'),
            (43,'0:8 3:6 4:5 10:3 12:1 13:1 18:7 32:1 40:4 43:3 46:1 53:2 56:1 57:1 58:2 59:2 62:1 75:5 76:3 80:4 87:2 100:2 118:2 130:3 157:1 159:4 162:2 201:4'),
            (28,'0:24 3:29 4:5 5:9 12:2 13:3 18:20 24:2 32:4 40:17 54:7 56:4 59:11 62:5 71:14 74:4 75:16 80:9 89:8 100:5 118:11 130:3 141:17 144:17 159:19 165:7 170:7 201:8 208:2 210:4 233:1 237:6'),
            (25,'0:9 2:4 3:17 4:17 5:10 11:1 12:4 13:2 32:2 33:1 40:7 43:15 45:16 53:3 58:11 62:6 71:6 76:11 89:2 97:1 102:3 104:11 118:14 123:3 141:2 146:2 157:2 162:7 171:2 208:7 258:3'),
            (34,'0:18 2:2 3:11 5:3 12:4 13:13 18:8 24:12 30:8 45:2 49:4 58:4 61:2 71:2 76:18 80:4 82:3 89:2 100:2 118:1 120:5 130:8 133:5 141:11 156:5 157:3 162:10 165:10 209:10 210:10 241:2'),
            (36,'0:9 4:4 12:1 13:1 18:4 29:1 30:2 34:1 40:2 54:5 73:2 75:3 76:4 80:2 89:1 100:5 118:1 127:3 138:5 155:2 159:5 162:5 209:5 235:2 241:4 249:3'),
            (12,'0:5 2:1 3:6 4:2 5:1 13:5 18:2 20:1 51:4 56:1 58:1 61:1 71:1 76:2 80:1 89:1 104:3 123:3 127:5 133:2 155:4 159:2 162:1 258:4'),
            (32,'0:1 3:1 4:2 12:1 30:1 45:1 58:1 59:1 76:1 98:2 123:1 127:1 133:1 209:1 235:1'),
            (27,'0:3 4:2 5:2 10:1 12:1 13:4 18:1 32:1 33:4 40:1 43:1 73:1 89:3 98:1 100:1 104:1 130:1 133:3 159:5 162:6 209:5 228:1 258:3'),
            (20,'0:10 3:10 13:9 20:2 30:4 32:2 33:2 40:6 43:4 75:2 80:1 98:1 100:6 102:1 155:2 158:4 170:10 210:4 228:8'),
            (42,'0:2 3:2 4:1 10:1 30:1 33:1 38:1 98:1 100:1 138:1 165:1 210:1 228:2 241:1'),
        ],[
            (1, [], 10, '0:7 3:5 4:2 13:2 30:1 33:5 34:1 38:5 51:2 76:6 80:5 98:5 100:1 104:1 138:2 157:6 162:2 164:3 209:2 222:1'),
        ]),
        (23,[
            (35,'0:88 1:6 2:17 3:70 4:79 7:30 9:12 15:1 19:22 24:19 32:15 42:11 43:35 44:55 59:45 62:34 72:33 73:30 74:12 79:21 98:9 100:7 102:3 104:34 113:20 119:9 121:10 138:5 151:3 160:7 169:19 178:2 192:27 225:5 228:20'),
            (39,'0:9 1:3 2:2 3:10 4:7 9:1 12:2 13:3 19:2 24:4 32:1 42:2 43:4 44:5 52:3 59:4 62:5 74:2 76:8 100:3 116:1 118:3 128:2 155:1 169:2 188:1 192:2 209:2 210:1 237:2'),
            (24,'0:81 2:9 3:55 4:71 7:9 9:14 14:3 21:17 24:27 32:16 42:29 43:9 44:31 54:11 59:69 62:26 68:34 73:35 76:31 100:16 102:29 108:11 113:32 121:26 128:24 133:16 144:7 147:19 151:2 169:18 186:2 237:34'),
            (19,'0:19 2:1 3:13 4:13 13:5 19:5 24:4 36:2 42:4 43:4 44:3 53:3 54:4 59:12 72:6 73:5 76:8 98:7 99:2 102:2 113:6 121:8 128:10 144:6 147:1 148:1 151:1 188:1 205:1 237:4'),
            (31,'0:11 3:17 4:17 7:11 9:25 32:18 44:13 58:5 59:4 62:18 74:11 76:25 98:6 104:4 108:12 110:6 111:7 113:6 118:12 147:3 149:14 161:2 176:13 188:4 189:1 192:3 193:4 204:1 234:1 241:19 244:5 245:1'),
            (42,'0:4 3:4 9:2 13:4 14:2 19:2 23:2 42:4 43:2 57:1 62:3 68:2 72:2 82:2 111:4 116:4 118:2 144:2 149:2 169:4 176:2 192:1 210:4 231:4 241:1'),
            (32,'0:12 2:5 3:18 4:10 9:10 14:2 23:12 42:4 43:10 59:6 60:9 68:4 72:8 74:4 76:8 104:1 111:10 116:6 118:10 121:3 144:11 149:2 161:2 169:6 176:8 192:2 204:6 210:3 234:2 241:6'),
            (29,'0:2 3:5 4:3 9:4 13:4 19:1 23:1 32:1 42:2 43:1 57:1 59:2 62:4 68:1 72:2 76:4 88:1 94:3 103:1 108:1 113:1 118:1 144:3 149:2 161:1 167:2 169:1 210:2'),
            (20,'0:2 3:11 9:9 13:14 14:3 19:1 24:12 43:4 62:8 68:2 72:4 74:1 76:8 87:1 88:6 103:2 116:12 118:2 128:1 134:1 149:3 176:9 188:2 189:4 204:3 210:3 242:1'),
            (36,'0:1 4:1 9:1 12:2 32:1 42:3 73:1 84:2 103:4 116:3 149:1 192:3 204:3 210:1 242:4 244:2'),
            (28,'0:2 3:4 4:2 9:3 12:1 13:1 19:2 24:2 42:3 62:6 73:1 84:2 108:1 111:1 116:4 149:2 166:1 176:3 189:2 220:4 242:5'),
            (25,'0:1 13:2 42:2 76:2 103:1 116:1 121:1 150:1 192:2 204:2 244:2'),
            (34,'0:1 3:3 4:2 9:4 13:3 19:1 60:5 73:2 76:3 88:1 104:4 116:4 133:1 149:1 189:5 241:1 242:1 244:2'),
        ],[
            (1, [], 10, '0:30 3:41 4:5 9:30 13:55 22:2 32:28 42:30 48:30 60:22 73:3 76:57 91:4 98:19 103:19 110:16 116:28 147:2 176:36 188:2 192:22 210:38 242:3 244:19'),
        ]),
        (17,[
            (34,'0:20 3:14 4:17 9:4 13:1 18:15 36:1 38:7 40:11 44:12 56:2 58:1 59:6 62:4 68:3 71:1 74:2 75:4 76:14 80:4 86:8 100:4 102:4 118:1 121:7 133:1 144:5 146:2 151:2 157:3 163:1 169:7 192:6 193:1'),
            (35,'0:6 3:2 4:5 18:5 38:1 40:4 44:3 56:1 59:1 68:2 75:1 80:2 86:2 102:1 121:1 130:1 159:3 160:1 163:2 192:1 209:1 230:3'),
            (43,'0:24 3:15 4:17 9:6 13:7 18:17 38:13 40:8 44:9 58:5 59:7 62:1 68:6 71:3 74:1 75:10 76:10 79:1 80:4 86:7 100:7 102:6 118:6 121:7 130:3 146:10 159:12 162:8 163:1 169:7 178:3 203:8'),
            (36,'0:75 4:69 5:6 9:18 15:17 18:45 40:32 44:35 54:16 59:30 68:13 75:31 80:36 86:68 89:8 100:15 102:6 118:25 121:13 126:14 127:18 144:2 146:27 159:36 163:18 180:7 192:20 193:10 203:32 210:3 223:23 230:33 253:11'),
            (38,'0:130 3:70 4:124 5:9 9:62 13:5 18:61 38:49 40:84 44:79 59:92 71:3 74:70 75:73 76:26 86:111 96:31 98:36 104:63 113:27 118:39 121:73 130:6 144:13 146:81 163:19 169:65 177:5 190:19 210:41 223:27 241:22'),
            (39,'0:97 2:12 3:87 4:59 9:3 13:40 15:18 18:36 34:14 35:1 38:28 40:51 44:47 58:3 59:10 62:9 64:2 68:7 71:4 75:20 76:3 100:46 118:3 122:16 159:41 163:13 169:41 190:13 192:21 223:13 232:52'),
            (32,'0:7 3:7 4:6 9:1 18:2 36:1 38:2 59:2 71:1 75:1 76:5 80:5 100:4 102:1 113:4 121:1 130:2 133:1 144:3 159:1 192:5 193:1 203:1 261:1'),
            (27,'0:12 4:10 13:2 18:1 40:8 53:2 59:4 62:1 68:1 73:2 75:2 76:3 80:1 86:10 100:7 113:3 121:4 144:4 159:5 162:2 192:4 228:2 232:1 243:5 261:4'),
            (12,'0:4 3:4 4:3 18:3 40:3 59:2 62:1 71:1 80:1 102:1 121:1 146:3 157:1 170:1 192:1 223:1 230:2'),
            (42,'0:7 3:10 4:8 5:2 9:1 13:2 18:3 29:1 40:9 44:2 68:2 80:1 100:5 113:1 121:5 144:4 158:2 169:2 185:3 192:1 193:3 225:2 230:5'),
            (25,'0:3 3:3 4:2 13:1 15:1 40:2 59:1 68:1 75:1 103:2 113:1 121:1 144:1 157:1 170:1 192:1 225:1 243:1'),
            (24,'0:4 3:1 4:4 30:1 34:2 40:3 59:1 73:3 76:1 80:3 100:4 113:1 144:1 157:1 162:3'),
            (15,'0:1 3:3 4:2 13:1 30:2 40:1 75:1 76:1 98:3 113:1 133:2 179:1 193:2 210:1 225:1 243:2'),
            (30,'0:2 3:2 13:1 18:1 40:2 80:1 102:1 121:1 157:2 169:1 170:1 225:2'),
            (20,'0:3 3:3 13:3 18:1 24:1 40:2 75:3 98:1 121:2 127:1 157:3 169:2 170:1'),
            (22,'3:2 4:2 18:1 38:2 75:2 80:2 98:1 121:1 151:2 193:2'),
            (5,'0:3 3:2 4:3 5:3 6:1 9:1 12:2 38:1 71:1 80:2 121:3 144:1 157:2 205:1'),
        ],[
            (1, [], 10, '0:5 4:2 9:4 12:2 17:4 30:1 38:1 50:3 56:1 59:5 98:1 144:4 162:5 192:1 205:4 222:3'),
        ]),
        (9,[
            (43,'0:29 2:2 4:17 11:7 13:12 18:11 32:4 40:7 42:11 43:7 44:7 46:9 49:12 59:11 67:6 72:10 73:6 75:14 81:7 103:4 108:8 109:13 119:2 121:17 130:4 138:7 151:5 157:2 170:8 189:1 190:9 202:28'),
            (32,'0:16 2:2 4:5 18:10 34:2 43:5 44:1 49:4 59:4 64:1 67:10 75:5 80:9 108:1 109:5 121:2 141:11 156:5 157:4 189:1 190:8 192:2 202:13 208:1 241:2'),
            (39,'0:19 4:2 5:2 13:9 18:8 24:2 31:3 32:7 33:5 40:3 43:8 44:5 46:5 49:11 55:2 59:1 62:2 66:9 71:3 72:6 75:5 81:5 88:5 103:1 108:5 109:5 141:13 155:3 170:6 190:14 202:19'),
            (36,'0:16 5:10 11:4 13:7 15:2 18:2 21:2 32:21 33:1 43:5 44:2 49:7 67:2 73:21 75:7 77:2 88:6 103:7 110:7 119:2 141:23 146:1 156:20 170:8 175:3 180:12 185:3 197:2 202:28 243:18'),
            (38,'0:12 4:3 5:5 11:3 32:8 34:2 43:3 44:1 67:3 73:9 75:4 81:7 88:5 103:4 104:1 108:9 113:6 121:3 141:17 156:13 170:7 175:1 189:8 197:3 202:11 228:1 230:2 243:12'),
            (28,'0:4 4:1 11:3 33:4 49:4 59:2 67:3 72:4 80:2 81:3 109:7 119:3 130:1 141:6 156:2 170:1 178:1 202:7'),
            (34,'0:5 4:4 11:5 13:1 21:1 44:1 49:4 66:1 72:1 73:2 75:5 76:1 103:1 109:8 113:1 121:8 131:1 133:4 141:5 156:1 157:2 180:5 202:9 243:8'),
            (20,'0:4 11:2 13:6 32:1 33:3 43:6 49:3 67:4 73:1 76:1 100:1 104:1 107:1 109:2 124:1 155:3 180:2 190:2 197:2 202:4'),
            (35,'0:3 4:3 10:4 11:5 13:3 33:3 42:7 49:3 62:2 72:1 73:5 89:5 104:5 109:2 124:4 138:1 188:3 197:5 206:1 223:1 225:1'),
            (42,'4:1 5:1 32:2 42:1 73:1 81:1 89:1 106:1 138:1 146:1 155:1 188:2 197:2 225:1'),
            (24,'0:1 4:2 10:1 11:1 32:1 42:2 73:1 76:1 81:1 103:1 104:1 124:1 190:1 197:1 202:1'),
            (18,'0:1 4:1 11:1 18:2 42:1 76:2 89:1 138:1 155:1 159:1 188:1 197:1 202:1 241:1 243:1'),
            (27,'0:5 4:2 10:1 33:4 42:2 49:2 53:1 73:4 76:2 79:1 89:1 106:1 107:5 113:2 138:4 159:1 188:1 190:4 202:4 243:4 252:1'),
            (29,'0:1 11:3 13:1 33:4 42:1 49:3 66:1 73:1 76:1 89:3 96:1 106:1 107:2 138:3 144:1 190:1 197:2 208:2 241:2'),
            (4,'0:3 4:3 21:1 32:2 42:3 73:3 79:1 104:1 106:1 190:2 192:1 202:3 242:2'),
        ],[
            (1, [], 10, '0:1 49:1 66:1 106:1 113:1 138:1 146:1 155:1 157:1 188:1'),
        ]),
    ]),
    (16,[
        (35,[
            (43,'0:317 1:175 3:312 4:264 7:88 9:1 10:135 12:82 13:136 18:52 22:50 25:4 28:83 34:109 38:1 40:10 41:59 43:40 44:64 49:26 54:136 59:201 60:103 61:82 68:45 71:53 72:131 73:26 80:65 103:37 121:64 137:27 188:8 189:26 190:28 197:83 206:33 227:13 230:51'),
            (41,'0:152 1:77 3:171 4:109 5:28 8:29 10:7 12:20 13:83 18:20 20:8 28:21 30:13 32:21 34:12 38:37 43:57 45:103 53:13 54:52 59:135 60:46 61:64 71:42 72:30 79:7 89:27 104:46 120:49 197:22 208:3 217:26 220:3 221:55 222:8 227:6 228:11'),
            (23,'0:317 1:43 3:295 4:306 7:70 9:83 10:45 13:94 15:102 22:38 25:84 28:62 41:51 45:211 49:5 52:37 53:12 59:223 60:87 62:96 72:91 78:30 81:21 104:70 113:97 121:81 122:56 123:22 127:51 188:70 192:58 212:13 214:45 217:83 221:4 227:38 230:105 257:22'),
            (28,'0:23 3:31 4:8 5:24 7:11 9:1 13:11 15:7 18:16 25:1 30:3 34:7 35:10 40:14 41:2 45:15 49:7 52:7 60:4 68:4 71:40 72:1 80:23 86:6 89:25 113:5 130:6 141:8 159:18 185:14 188:16 189:1 191:11 199:12 210:2 214:3'),
            (24,'0:26 3:25 4:29 5:22 15:1 21:4 28:4 30:9 34:9 35:11 38:10 40:11 43:18 44:25 45:8 59:4 61:7 65:1 68:13 71:10 80:15 89:1 103:4 104:14 121:6 122:8 142:8 159:6 180:18 185:4 190:23 197:18 210:1 211:21 230:2'),
            (29,'0:14 1:2 3:14 4:9 5:13 7:12 9:3 10:2 13:19 15:2 18:14 29:5 43:9 45:2 49:3 52:6 59:9 65:1 71:18 86:3 89:12 121:5 122:3 141:2 157:10 159:6 180:4 185:1 190:10 197:15 208:3 220:5 221:6 243:7'),
            (39,'0:8 1:1 3:4 4:2 13:5 18:1 27:1 30:4 38:6 41:1 49:2 59:1 71:2 78:3 83:3 104:4 122:2 159:1 177:1 188:4 190:2 208:2 211:1 214:1 220:2 227:1'),
            (37,'0:5 3:4 4:6 5:4 13:1 18:3 30:5 35:1 38:1 41:3 45:2 65:5 80:5 89:1 104:2 137:4 159:2 175:1 180:1 188:3 190:1 192:3 197:4 206:3 227:3 229:1'),
            (36,'0:7 4:1 5:3 13:4 22:3 30:9 54:1 59:3 65:4 71:6 78:1 80:3 83:4 89:2 110:2 111:1 121:1 137:6 142:4 159:1 180:1 188:3 192:1 197:3 208:7 242:2 249:1'),
            (34,'0:9 3:8 4:6 5:3 13:1 30:2 40:4 41:1 49:1 59:4 60:1 71:6 80:5 83:4 89:1 98:5 104:4 109:1 113:7 121:2 137:2 142:5 157:1 180:2 189:5 192:2 217:3 220:3 227:1 242:4 243:3'),
            (21,'0:8 3:9 4:3 12:2 13:3 18:4 30:1 38:1 54:2 71:7 83:1 89:1 98:4 104:1 113:5 127:1 137:4 142:4 159:4 176:1 180:1 188:4 192:2 197:2 208:1 220:1 243:7'),
            (33,'3:2 4:2 5:2 59:1 113:1 121:1 133:1 159:1 188:1 197:1 220:1 227:1 242:2'),
            (12,'0:6 3:6 18:1 28:4 35:2 47:1 54:1 59:3 71:4 78:2 80:1 89:3 111:1 113:2 121:1 127:4 142:2 158:2 159:1 180:2 227:1 229:1 242:2'),
            (38,'0:6 3:4 4:4 7:1 29:2 34:1 35:1 40:3 44:4 54:1 71:2 89:1 98:3 104:3 121:2 142:1 188:5 208:2 220:4 242:2'),
        ],[
            (1, [], 10, '0:30 3:19 4:19 7:11 18:10 21:2 59:6 71:5 98:18 113:6 121:6 124:6 127:2 137:6 142:11 158:6 159:18 180:11 188:13 208:11 227:17 230:8 242:30'),
        ]),
        (31,[
            (25,'0:8069 1:4560 3:7310 4:5885 5:135 8:668 10:1850 12:1796 13:3685 28:1355 36:1814 45:1775 53:1784 54:1755 59:4363 62:1795 65:207 71:2511 76:5486 89:481 96:1260 106:2690 113:968 118:362 120:908 121:3203 135:2958 152:16 155:277 158:403 159:151 180:95 192:2003 197:309 201:431 202:4016 241:2690'),
            (43,'0:301 1:133 3:322 4:178 6:27 9:99 10:158 13:164 18:63 19:22 20:49 28:8 30:8 36:50 38:15 41:75 48:26 49:75 51:49 54:173 59:135 61:151 71:196 74:12 76:190 81:79 99:69 101:17 106:39 121:88 123:37 133:2 188:43 197:71 201:47 204:39 212:2'),
            (34,'0:1550 1:686 3:1463 4:857 8:514 9:329 12:121 13:825 18:457 20:320 22:198 41:392 45:531 49:748 51:831 52:312 59:642 61:784 71:898 76:610 81:450 87:22 99:253 108:86 120:13 121:525 133:79 156:34 192:215 201:318 202:327 204:57 217:371 241:194'),
            (36,'0:283 1:176 4:235 8:6 9:60 12:57 13:110 18:120 20:5 22:28 32:27 38:56 45:172 48:51 54:101 59:142 61:207 71:86 76:258 81:117 99:71 121:72 128:5 135:51 138:26 142:19 165:64 188:91 192:2 197:55 198:11 202:54 204:6 241:1 249:394'),
            (41,'0:197 1:27 3:91 4:84 8:109 13:115 18:24 20:8 30:74 37:3 38:3 45:57 51:84 59:84 61:85 71:82 76:50 98:33 106:108 123:67 133:2 137:56 155:25 158:8 159:9 165:28 171:3 217:1 241:28 258:65'),
            (15,'0:114 3:108 4:193 9:86 13:7 15:8 18:97 30:43 36:31 44:33 45:72 59:71 61:91 71:7 76:86 79:3 81:86 98:18 99:19 106:59 113:53 133:44 137:32 177:7 185:42 188:33 190:30 192:17 202:23 204:3 212:61 223:7 258:40'),
            (38,'0:29 3:40 4:10 6:5 9:31 13:41 15:6 22:16 26:5 29:10 40:2 45:5 48:27 52:44 59:16 70:3 71:7 74:3 76:28 81:15 89:2 96:4 98:15 106:14 113:19 121:26 126:3 129:3 137:11 202:26 203:5 212:12 230:7'),
            (39,'0:13 3:7 4:2 9:2 13:12 15:1 18:1 22:2 30:1 36:8 44:2 49:5 52:12 59:1 71:3 74:1 81:1 100:8 106:2 122:7 123:5 128:3 159:7 188:1 203:3 204:1 217:2 230:7 258:1'),
            (37,'0:8 3:2 4:2 9:1 13:6 15:1 22:2 36:5 45:1 49:2 51:2 54:5 76:2 81:1 101:3 106:3 121:5 122:1 123:2 141:1 158:2 159:4 185:1 203:2 205:2 212:2 225:4 230:1'),
            (23,'0:7 3:23 4:28 9:2 12:21 13:2 22:2 26:9 44:9 49:1 51:1 59:27 61:6 73:1 81:12 98:16 104:2 110:1 113:19 121:3 123:8 133:23 135:5 171:1 193:1 204:4 212:7 241:7 258:2'),
            (21,'0:15 3:16 9:2 12:2 13:14 20:1 36:2 40:4 44:2 51:14 54:2 71:16 81:2 98:4 100:4 104:2 106:1 121:9 122:2 142:4 157:1 159:15 171:1 197:3 202:8 203:1 261:6'),
            (28,'0:10 3:8 4:1 5:8 13:10 29:10 36:6 40:2 51:5 54:3 59:11 61:2 65:2 71:16 78:5 81:3 86:2 89:5 96:8 100:2 123:8 130:4 142:7 159:7 203:8'),
            (24,'0:1 3:3 4:5 5:6 29:2 34:1 44:2 59:5 65:4 78:2 81:3 111:1 121:2 122:1 133:4 135:2 142:1 158:1 159:1 171:2 197:2 202:1 203:4 228:1 230:2'),
            (33,'3:2 4:1 5:1 9:2 13:2 36:1 49:2 51:2 59:1 71:1 96:2 121:2 158:1 197:1 203:1 230:1 242:1 258:1'),
            (29,'0:1 3:1 5:1 13:1 34:1 36:1 59:1 81:1 89:1 96:1 121:1 142:1 158:1 171:1 205:1 228:1 230:1'),
        ],[
            (1, [], 10, '0:4 3:5 4:3 5:3 29:2 34:2 36:2 54:4 59:3 96:1 98:3 121:3 137:1 142:4 158:4 159:1 197:2 202:1 203:2 242:7 258:7'),
        ]),
        (38,[
            (41,'0:37 1:2 2:20 3:25 4:41 8:5 13:4 14:11 18:1 23:6 25:27 28:3 30:16 41:7 42:4 43:14 47:1 57:21 59:20 65:2 76:24 78:2 80:15 84:3 96:9 115:5 116:3 127:11 137:5 153:1 172:1 177:6 210:12 220:22 241:1 243:5 249:1'),
            (24,'0:82 1:38 2:7 3:41 4:92 11:2 14:16 15:2 21:10 23:6 25:28 27:1 30:9 35:3 41:27 43:33 45:19 54:8 56:52 59:38 76:55 80:57 84:1 94:4 103:2 106:6 111:3 113:12 115:15 202:31 210:50 212:41 223:3 230:1 239:17'),
            (25,'0:27 1:8 2:2 3:19 4:35 7:7 13:13 14:21 23:8 25:19 38:9 41:6 43:17 48:5 57:9 59:26 65:1 76:22 80:7 94:1 96:12 113:13 115:11 116:8 121:4 166:4 176:1 191:8 197:4 204:12 214:8 220:17 241:18 243:7 264:1'),
            (39,'0:10 1:3 3:7 4:5 7:1 13:9 14:5 18:5 23:5 25:2 30:6 41:3 43:2 48:1 52:7 59:5 76:8 81:5 84:1 127:5 155:4 191:3 204:5 210:4 211:1 214:1 220:5 241:1 251:2'),
            (36,'0:9 1:4 4:10 7:1 14:3 19:1 23:1 25:5 27:1 29:2 30:5 41:1 43:3 45:1 57:7 59:4 76:6 80:5 81:3 84:1 127:1 134:2 176:1 204:3 210:7 212:5 214:1 241:3 249:1'),
            (34,'0:19 3:24 4:21 9:6 14:5 18:3 25:7 27:9 30:3 56:5 65:1 76:18 80:8 81:8 98:2 111:9 113:21 133:11 137:12 146:3 169:6 172:3 189:15 191:1 194:2 200:4 220:9 243:12 264:3'),
            (42,'0:10 3:6 4:4 13:4 14:2 23:5 30:5 42:3 43:1 56:2 80:4 81:1 98:1 106:2 111:4 113:3 116:1 121:3 127:6 133:2 153:2 155:1 172:6 176:2 188:2 204:2 212:4 220:6 223:1 243:3'),
            (4,'0:13 3:3 4:8 13:7 14:2 15:1 19:4 23:6 34:8 51:5 56:2 76:7 80:3 81:2 106:3 118:1 122:1 127:6 137:7 188:7 197:1 204:1 210:7 212:4 214:2 223:2 243:3 249:5'),
            (43,'0:7 3:3 4:4 10:2 13:4 14:1 19:1 23:3 30:2 34:4 42:1 48:1 51:1 56:1 76:4 106:4 127:4 137:3 146:2 169:3 188:3 200:3 212:4 264:1'),
            (23,'0:8 3:7 4:1 13:4 27:3 43:3 45:4 51:4 76:4 106:1 111:3 113:8 137:4 155:3 172:1 176:2 188:1 212:1 220:3'),
            (14,'0:8 3:6 4:12 5:2 14:2 18:2 25:1 28:4 29:1 30:5 34:4 59:5 65:4 80:10 96:1 127:7 137:4 188:1 190:2 191:4 197:3 202:2 220:8 243:2'),
            (40,'0:7 3:5 14:2 18:2 23:6 30:4 42:7 45:2 71:1 76:8 86:2 89:2 96:1 113:3 133:1 137:1 155:2 169:3 172:1 176:3 191:2 210:5 243:7'),
            (26,'0:4 3:2 4:1 13:4 14:1 23:4 30:2 34:1 42:3 43:1 45:1 54:1 65:1 76:4 89:1 96:1 113:1 126:1 176:1 191:3 210:3'),
            (6,'0:5 4:5 13:1 14:1 18:2 30:4 43:4 59:6 80:5 86:5 89:1 102:2 104:1 106:1 133:1 137:1 155:1 220:6'),
            (27,'0:4 4:5 7:1 9:1 13:2 14:1 18:7 38:2 56:2 59:3 74:3 76:4 80:5 86:5 127:1 137:2 155:2 169:2 197:2 201:3 210:3'),
        ],[
            (1, [], 10, '0:7 3:9 4:4 11:1 13:5 23:4 29:5 30:5 39:2 40:3 43:4 59:3 65:1 74:3 102:6 146:5 169:6 197:3 201:2 205:1 210:7 222:4 225:1'),
        ]),
        (12,[
            (41,'0:7 1:4 3:6 4:7 13:2 14:2 21:1 49:1 59:5 60:6 72:6 80:6 83:1 91:2 106:2 116:2 127:1 128:2 137:1 159:2 165:1 185:2 232:3 243:1'),
            (34,'0:29 1:16 3:30 4:45 13:2 14:6 15:5 21:5 25:11 27:3 36:8 38:2 49:9 56:10 59:27 60:32 72:28 80:27 83:3 84:1 104:7 113:2 116:19 128:3 140:13 146:1 185:11 217:7 232:12 243:17'),
            (43,'0:38 1:10 2:11 3:31 4:30 13:9 14:2 21:9 27:16 30:6 43:12 53:9 54:3 59:30 60:29 72:18 80:11 84:10 91:2 106:11 116:10 127:8 135:1 137:9 140:8 146:2 159:9 191:6 212:5 214:7 232:18 238:1 243:14'),
            (29,'0:20 1:8 3:12 4:21 13:3 14:4 15:2 20:2 27:2 36:3 42:2 43:4 49:1 56:5 59:13 60:11 72:8 80:10 94:4 106:6 113:5 121:3 127:5 155:1 159:8 166:1 185:4 212:4 214:2 232:10 241:5 243:6 249:1'),
            (24,'0:15 2:8 3:9 4:28 14:7 15:2 21:3 30:2 43:8 54:2 59:14 60:17 71:2 80:20 84:2 104:3 106:21 115:1 116:13 128:5 137:6 140:8 146:1 159:4 185:13 212:11 232:16 237:1'),
            (28,'0:6 1:4 3:8 4:7 5:1 13:2 14:1 27:3 30:2 54:2 59:6 60:7 72:9 79:1 80:5 84:1 106:1 116:4 128:3 137:1 140:2 192:1 217:1 243:2 251:1'),
            (42,'0:26 3:19 4:17 13:17 14:12 21:13 27:10 30:7 38:11 54:12 57:4 60:11 80:23 84:13 106:25 115:1 116:21 121:1 122:1 124:4 127:27 140:11 155:19 177:19 185:9 192:4 212:4 227:44 243:8'),
            (36,'0:29 4:28 13:8 15:17 27:4 36:11 38:1 57:10 59:19 60:10 72:28 76:1 79:10 104:8 105:1 112:6 113:9 116:6 122:4 127:1 128:4 137:2 159:21 185:7 214:8 241:5 243:14 249:25'),
            (39,'0:9 2:1 3:8 4:5 13:5 14:1 15:3 30:1 38:3 49:1 56:1 59:5 60:2 72:5 79:4 91:4 104:3 116:1 127:4 155:1 159:5 166:2 192:2 212:1 214:3 217:1'),
            (25,'0:5 3:2 4:4 13:1 28:1 36:2 54:2 59:2 65:1 72:1 76:3 84:1 106:4 112:1 113:4 122:2 137:4 159:2 192:2 241:2 243:3'),
            (27,'0:3 4:3 15:1 49:2 59:1 60:1 80:1 104:1 106:1 113:1 121:1 127:1 137:1 192:2 212:1 243:2 257:2'),
            (23,'0:2 3:4 4:3 11:1 12:1 13:1 19:2 27:1 49:2 54:1 60:1 72:1 76:1 104:1 114:2 127:3 137:1 185:2 223:1 241:3'),
            (33,'3:3 4:3 5:2 12:1 30:3 59:1 60:1 72:2 80:1 104:1 127:1 137:2 185:2 197:1 241:1 243:1'),
        ],[
            (1, [], 10, '0:8 3:8 4:6 28:6 30:6 40:1 58:2 59:4 60:3 70:2 72:2 76:4 80:6 90:2 127:4 137:3 157:2 180:2 241:1 243:1'),
        ]),
    ]),
    (17,[
        (13,[
            (43,'0:1271 1:752 2:322 3:398 4:1701 6:413 11:637 12:92 13:299 21:142 25:375 32:785 40:396 43:348 49:878 59:224 66:131 68:316 72:625 73:24 75:299 76:513 80:335 81:729 82:155 83:13 87:692 108:563 110:168 134:91 145:49 162:84 163:16 189:1039 197:638 202:232 234:229 242:37'),
            (37,'0:1152 1:811 2:159 3:1138 4:1729 5:40 8:303 9:42 11:766 15:40 18:144 24:210 25:719 32:809 34:36 40:424 43:110 45:148 49:882 68:529 72:357 73:49 76:1042 80:190 81:848 107:36 141:271 169:73 177:198 189:731 192:232 197:848 202:48 204:158 205:61 220:23 233:559 241:96'),
            (28,'0:147 1:14 3:57 4:72 8:44 11:53 13:13 18:15 24:87 32:60 33:41 34:3 40:27 45:32 49:83 51:6 59:72 65:13 66:7 67:73 72:107 80:7 81:53 88:42 108:84 113:68 142:115 144:3 185:4 189:59 192:6 202:20 210:41 233:59 237:27 239:6'),
            (39,'0:89 2:39 3:28 4:15 8:7 9:11 13:27 15:6 20:12 24:26 25:21 32:1 33:42 43:18 44:2 49:48 58:4 59:46 66:27 67:31 72:37 81:4 82:16 83:9 87:2 108:35 142:58 151:11 162:10 180:3 189:37 202:29 210:25 231:6 233:19 237:9'),
            (26,'0:5455 1:1685 2:1213 3:3883 4:2711 8:1359 11:4545 13:1596 15:1264 25:3038 33:4758 45:528 49:3984 51:24 54:934 66:1572 72:1961 76:3506 81:4545 82:2281 83:2477 91:314 104:1246 108:2453 113:765 142:5693 144:1824 189:3426 192:1071 197:4307 208:1145 210:1210 217:237 221:507 231:2216 242:294'),
            (24,'0:46 3:26 4:43 11:11 12:3 20:15 21:6 25:1 32:6 33:8 40:22 43:15 45:15 49:11 59:33 67:2 68:32 73:7 80:5 81:6 104:16 108:13 109:9 113:25 133:5 141:17 151:9 169:7 171:5 180:3 202:13 228:16 233:5 237:29'),
            (41,'0:53 2:13 3:14 4:39 8:5 11:7 18:7 19:17 24:12 32:16 33:7 40:30 45:26 49:21 54:12 59:34 67:2 72:32 73:1 87:20 104:5 108:19 133:4 141:21 171:7 197:2 208:3 210:4 220:20 228:5 237:21 256:2'),
            (32,'0:7 3:4 4:7 5:4 9:4 15:1 19:2 21:3 43:1 49:1 59:7 67:4 72:8 76:3 81:7 82:3 87:1 104:3 109:2 113:6 123:3 141:8 151:8 171:1 189:6 202:3 208:5 210:1 237:7 241:1'),
            (19,'0:77 3:24 4:31 5:23 7:3 13:62 15:18 18:27 25:10 26:23 33:27 40:32 43:39 49:58 59:5 66:42 72:42 86:2 87:34 113:29 133:1 141:7 151:14 167:20 169:7 189:68 197:8 205:29 228:15 233:11 237:26 243:1'),
            (42,'0:3 3:2 4:4 9:4 11:1 28:1 32:4 40:3 43:1 58:3 68:4 82:3 83:1 87:1 108:2 111:4 113:4 149:4 189:4 197:1 228:4 237:1 241:4 243:3'),
            (30,'0:10 11:2 13:5 15:2 32:6 40:2 43:1 49:8 58:2 59:4 66:5 72:2 82:7 87:1 104:6 108:4 113:4 141:7 162:1 189:3 197:2 210:4 220:4 237:3 241:3'),
            (27,'0:18 4:26 9:12 13:4 15:4 24:6 32:12 40:14 49:6 58:4 59:18 68:11 75:6 81:7 82:4 86:8 91:2 108:14 110:4 113:12 149:12 189:3 192:5 210:3 220:13 234:2 237:16 243:1'),
            (33,'3:8 4:9 7:1 9:2 11:7 15:2 19:2 21:4 24:2 32:2 40:2 43:3 49:4 59:1 68:5 75:4 77:1 87:1 149:5 189:1 197:3 206:1 210:2 230:1 241:8'),
            (21,'0:2 3:2 4:2 11:1 15:1 19:1 28:1 32:1 40:2 58:2 66:1 74:1 87:1 147:1 149:1 157:1 210:1 220:1 241:2'),
            (12,'3:6 11:6 13:1 26:1 32:5 40:5 43:1 49:5 66:1 75:1 76:3 77:1 88:5 111:5 113:1 228:1 241:3 242:1'),
            (23,'0:4 3:3 4:4 7:1 11:1 15:2 26:2 32:3 43:1 49:2 59:2 67:1 68:1 76:2 77:1 87:1 111:1 143:3 189:2 205:1 210:3 219:1 241:1'),
        ],[
            (1, [], 10, '3:8 4:2 5:8 32:1 34:7 40:1 43:1 46:2 59:4 67:1 75:7 77:2 88:4 141:6 157:6 170:1 188:3 197:2 202:4 210:1 241:4'),
        ]),
    ]),
    (18,[
        (17,[
            (34,'0:165 1:130 3:192 4:112 9:35 10:12 13:88 18:3 24:8 34:50 40:16 41:15 44:15 57:95 59:9 62:26 64:28 68:15 73:51 76:106 78:35 80:22 82:8 104:27 110:31 122:17 135:4 151:35 157:8 165:45 171:10 174:7 180:18 190:8 192:8 203:40 204:50 208:51 209:16'),
            (43,'0:366 1:243 2:9 3:327 4:211 9:21 12:13 13:189 20:73 23:35 34:26 52:3 53:156 54:30 56:36 57:43 58:34 59:62 62:8 68:128 71:23 73:126 76:83 78:86 79:116 86:73 99:20 110:30 118:34 121:16 127:131 135:5 158:35 159:113 190:36 203:94 204:61 205:96 232:27'),
            (35,'0:843 1:501 3:761 4:650 5:157 13:350 15:183 18:47 24:29 38:250 45:181 48:157 54:88 59:251 62:107 68:242 73:480 79:385 80:83 82:42 86:63 104:20 110:64 121:104 122:165 127:66 159:161 165:37 171:157 177:27 190:239 192:201 208:342 209:235 227:32 230:176 249:64 257:71'),
            (37,'0:340 1:277 3:395 4:244 9:60 10:10 13:156 18:79 27:44 34:33 45:32 48:55 52:20 57:194 58:55 61:14 62:55 68:50 73:62 76:283 79:85 80:112 83:5 122:11 128:22 135:41 158:26 165:126 171:5 203:149 204:139 205:20 218:5 241:5'),
            (23,'0:271 1:219 3:391 4:227 9:61 12:68 13:173 15:33 24:8 44:71 52:33 54:97 56:9 57:62 58:63 59:82 62:39 68:23 73:101 76:208 78:33 79:77 82:9 110:139 118:56 122:92 128:55 135:32 147:37 151:73 171:28 177:4 192:19 208:138 209:167 241:9'),
            (28,'0:13 1:9 3:17 4:7 5:3 9:2 13:11 15:4 34:2 38:1 40:1 57:8 59:2 64:1 68:1 73:5 75:9 79:1 80:4 86:1 89:5 96:1 118:3 130:1 159:9 165:4 177:1 192:2 203:11 209:5 239:1'),
            (26,'0:46 1:24 3:37 4:33 5:1 12:12 13:27 30:12 34:8 53:6 54:5 73:6 75:12 76:30 79:9 80:8 82:3 96:14 110:22 122:16 127:25 135:12 144:11 159:13 162:12 174:14 190:23 203:21 208:15 241:3 243:2 249:8'),
            (25,'0:7 1:3 3:7 4:6 5:3 13:4 21:2 38:3 40:4 57:2 58:1 59:2 64:1 68:2 71:2 75:1 76:4 80:1 82:1 86:2 96:2 118:1 121:4 144:3 159:4 174:2 190:3 203:1 208:2 241:1'),
            (3,'0:18 3:8 4:19 5:6 13:5 18:18 20:1 30:1 34:4 57:1 73:16 75:3 78:3 79:4 80:2 86:3 147:6 158:2 159:15 160:4 165:5 190:12 192:2 203:4 209:20 217:5 239:1 249:13'),
            (12,'0:10 3:6 4:14 5:1 9:7 13:3 18:15 20:2 40:2 47:6 57:2 59:2 64:2 73:11 78:3 79:3 86:2 121:1 127:16 134:4 158:3 159:9 160:1 165:4 190:9 217:4 229:1 249:10'),
            (15,'0:6 3:13 4:13 8:1 9:9 10:1 13:2 18:7 30:2 34:1 38:1 40:6 45:3 47:2 58:1 59:9 68:5 73:7 75:2 76:1 96:1 100:8 118:5 127:8 134:3 143:4 144:3 163:1 174:2 190:2'),
            (29,'0:8 3:10 4:9 9:4 10:3 13:3 18:5 29:1 34:2 44:2 59:3 64:1 73:8 76:2 96:2 100:5 118:2 121:1 127:12 158:2 159:4 160:2 162:1 175:3 190:2'),
            (38,'0:1 3:3 4:3 12:3 13:1 18:1 24:1 30:1 34:2 38:1 41:2 47:1 54:1 56:1 57:1 59:1 86:1 96:2 127:2 134:1 143:2 203:1'),
            (24,'0:1 3:2 4:4 9:1 12:3 30:3 34:2 40:4 58:1 59:3 64:1 68:1 80:2 86:1 100:5 127:1 133:3 143:2 171:1 247:1'),
            (21,'0:2 3:7 4:3 12:5 13:4 18:4 38:1 40:1 57:1 68:2 80:1 99:3 116:2 122:1 127:1 134:5 136:2 143:2 158:3 165:3 171:1 192:2 203:4'),
            (39,'3:3 4:3 9:3 18:1 40:3 47:3 59:3 96:1 99:1 118:2 227:3'),
            (33,'3:2 4:1 9:1 12:1 13:1 18:1 38:1 40:1 54:1 59:1 96:1 121:1 134:1 144:1 158:1 227:1'),
            (32,'0:2 3:2 4:1 34:1 38:1 47:1 54:1 59:1 80:1 99:1 121:1 158:1 203:1 227:1 229:1'),
            (41,'0:1 3:1 4:1 18:1 40:1 57:1 73:1 159:1 242:1'),
            (31,'3:1 4:1 9:1 40:1 47:1 59:1 73:1 96:1 121:1'),
            (42,'3:1 4:1 9:1 40:1 57:1 73:1 80:1 96:1 116:1'),
            (1,'0:2 3:2 4:2 34:1 40:2 59:2 73:2 79:2 116:1 159:1'),
        ],[
            (1, [], 10, '3:2 5:2 15:2 27:2 40:2 47:2 51:1 54:1 68:1 96:2 99:2 104:1 111:1 229:1'),
        ]),
    ]),
    (19,[
        (37,[
            (43,'0:164 1:138 3:188 4:159 6:1 9:36 10:15 13:38 18:22 20:5 22:5 25:9 32:15 34:20 40:11 41:11 43:3 46:7 47:4 48:36 51:22 57:11 58:23 60:42 61:12 62:90 68:17 76:169 80:111 81:10 101:15 107:2 111:3 160:4 176:19 188:111 189:11 194:14 202:29 234:11'),
            (41,'0:140 1:51 2:33 3:124 4:110 5:43 8:51 11:17 13:52 24:17 32:46 34:70 38:14 41:51 45:23 47:9 48:41 51:43 57:40 58:51 60:39 61:38 65:13 68:70 76:77 80:1 104:53 107:36 141:32 144:11 156:32 177:47 192:3 197:19 201:6 220:40 237:12 241:59'),
            (23,'0:61 1:3 2:22 3:83 4:63 7:7 9:39 15:32 21:4 25:19 32:33 41:18 45:32 57:11 58:22 60:35 61:8 62:13 68:12 76:63 81:17 104:5 111:37 121:6 144:6 149:37 177:37 188:21 192:10 194:8 204:6 220:17 237:9 239:3 241:10'),
            (26,'0:5 1:3 3:8 4:12 5:7 9:24 15:9 24:7 26:2 34:4 35:19 46:14 48:14 52:1 58:9 61:5 64:3 65:15 80:4 86:13 89:18 107:3 111:5 159:4 177:3 180:2 190:13 192:8 197:12 202:19 211:1 220:13 221:4 239:5 241:9'),
            (34,'0:9 3:5 4:7 5:5 7:1 9:1 15:1 18:7 34:7 40:3 45:2 46:4 62:3 65:4 68:5 74:1 76:3 80:4 86:4 89:1 104:2 130:2 141:6 149:6 156:2 157:1 169:2 180:3 190:6 192:3 194:1 202:7 241:5'),
            (35,'0:12 3:15 4:11 5:8 7:1 9:4 10:3 13:1 15:4 18:5 28:1 32:3 34:12 38:4 40:6 45:6 48:7 58:5 62:8 65:2 68:9 74:6 80:11 86:4 103:5 141:5 155:5 159:3 177:13 188:2 190:5 197:5 220:4 230:4 235:3'),
            (39,'0:10 1:3 3:2 4:12 5:8 7:1 9:2 18:1 21:3 32:1 34:11 35:1 38:7 40:2 41:1 43:4 46:1 48:4 58:2 62:3 68:7 74:7 86:7 89:1 96:5 155:4 159:8 169:7 190:11 202:6 211:5 237:5 241:14'),
            (36,'0:5 4:8 5:2 9:8 15:3 21:1 34:7 40:3 43:1 46:4 48:1 53:1 54:1 57:8 58:3 65:7 68:2 74:4 86:5 89:3 96:5 111:3 121:3 155:1 158:5 159:4 176:2 197:4 202:5 203:2 230:2 237:3 241:8'),
            (28,'0:12 3:18 4:10 5:5 9:7 15:5 34:17 35:2 38:3 40:8 42:1 45:7 46:3 48:1 53:10 62:11 65:5 68:2 74:12 80:9 96:8 107:6 130:1 155:12 169:3 192:11 202:2 220:5 237:2 239:3'),
            (42,'0:5 3:12 4:9 9:10 18:2 20:3 28:2 40:5 45:6 58:8 62:1 65:2 68:1 107:2 111:6 121:10 130:1 144:3 155:1 158:5 176:4 178:2 190:2 197:9 220:5 237:1 243:5 258:7'),
            (16,'0:5 3:2 4:7 5:1 9:1 18:1 20:1 32:1 34:4 40:6 46:2 58:2 76:2 96:1 103:2 104:1 159:5 190:5 197:1 220:5 237:5'),
            (31,'0:6 3:1 4:12 5:1 9:5 15:4 28:2 34:7 40:1 45:2 58:2 65:8 76:4 86:1 96:2 103:1 104:2 121:1 137:2 159:10 161:2 190:8 197:4 202:6 203:1 241:10'),
            (29,'0:5 3:8 4:13 5:3 9:6 15:3 27:2 34:9 43:5 45:2 46:5 56:7 58:2 62:5 65:2 80:6 86:1 94:3 103:3 111:1 159:8 161:5 172:2 197:10 220:13 243:2'),
        ],[
            (1, [], 10, '0:18 3:4 4:17 9:2 21:2 27:3 34:18 38:1 46:14 56:3 58:1 65:16 74:1 80:5 104:5 106:7 111:2 137:17 159:6 176:3 192:13 197:2 202:11 203:6 220:3 243:1'),
        ]),
        (24,[
            (41,'0:641 1:527 3:647 4:855 12:359 32:288 34:184 38:53 41:328 45:182 46:199 48:91 54:145 58:320 59:211 61:220 62:122 68:208 74:39 75:44 76:351 77:10 78:19 79:82 80:117 101:120 108:353 138:32 142:60 160:109 162:42 163:173 197:114 201:14 210:476 237:138 239:144'),
            (43,'0:280 2:74 3:182 4:245 7:32 9:120 21:42 32:166 34:84 36:68 41:150 44:117 46:116 48:45 54:155 58:58 59:68 60:29 62:43 68:157 71:65 74:15 76:107 77:45 108:218 111:140 121:34 127:10 134:21 147:47 163:119 194:41 197:9 200:88 202:6 223:15'),
            (39,'0:89 1:92 3:96 4:143 9:34 12:77 15:23 32:61 34:24 41:23 44:23 46:23 48:46 58:62 59:61 62:58 67:8 68:35 74:28 75:11 76:32 78:28 79:43 83:28 89:20 108:85 142:28 159:16 162:58 190:19 210:142 223:8 237:18 239:65'),
            (42,'0:52 3:47 4:41 9:48 32:19 41:45 44:13 46:13 54:48 58:43 61:7 65:18 67:5 68:36 75:41 77:11 83:3 86:8 108:41 111:59 113:48 121:33 130:3 133:4 144:15 147:4 156:7 162:4 190:5 197:8 210:37 237:20 239:24'),
            (32,'0:20 3:19 4:22 9:2 12:8 15:18 34:1 44:5 54:7 58:4 59:7 60:5 66:1 68:7 71:1 74:2 76:11 79:11 81:4 108:9 109:1 110:1 113:7 121:3 123:1 137:3 142:6 156:7 159:11 163:11 210:18 239:10'),
            (35,'0:9 3:7 4:11 9:3 15:4 32:6 41:4 44:2 46:4 58:1 59:4 68:3 77:1 79:3 104:3 109:5 113:2 142:1 143:2 159:2 162:5 183:2 194:5 210:5 228:3'),
            (29,'0:14 3:11 4:17 9:6 15:10 32:9 58:3 59:10 61:5 65:3 74:2 75:1 76:9 77:1 89:2 103:2 108:8 111:1 122:1 135:3 142:1 144:11 159:8 162:4 170:2 190:2 194:6 210:9 237:3 239:5'),
            (26,'0:12 3:9 4:15 11:4 12:4 15:6 32:6 34:3 41:13 54:5 58:6 61:3 65:6 76:9 77:5 79:4 108:9 111:4 113:5 142:1 144:8 147:1 159:5 162:5 210:11 217:1 239:1'),
            (36,'0:10 4:9 9:2 21:7 30:1 32:3 40:6 41:4 54:3 59:8 62:5 68:6 73:6 79:1 86:2 87:4 104:2 111:3 121:1 144:5 147:2 149:2 156:1 159:1 162:1 210:1 237:4'),
            (23,'0:4 3:5 4:6 9:2 15:1 21:1 32:3 59:6 62:3 68:3 104:3 107:1 113:1 133:2 144:3 147:2 194:2 237:1'),
            (34,'0:10 3:4 4:12 12:5 24:1 30:1 34:11 35:2 40:8 41:7 46:3 59:2 62:5 65:1 68:9 74:1 104:4 108:11 121:1 143:1 144:3 147:3 156:2 157:2 162:10 167:3 202:2 239:5'),
            (25,'0:12 3:1 4:11 21:7 32:4 35:1 40:9 41:3 46:2 54:1 59:5 65:2 68:6 71:1 79:6 86:5 107:5 144:4 159:6 162:4 190:1 194:1 202:2 223:1'),
            (27,'0:2 4:5 9:3 32:2 34:3 41:2 59:2 61:3 65:1 68:1 104:2 107:2 144:1 147:3 159:1 162:3 210:2 217:3 234:1'),
            (28,'0:4 3:9 4:5 9:1 11:4 24:3 28:2 30:1 34:8 40:6 41:1 46:4 54:3 59:1 67:1 68:2 74:3 100:4 141:1 155:1 157:3 210:3 223:3 239:5'),
            (30,'0:1 3:5 9:3 11:1 20:1 30:1 34:3 54:2 59:1 61:1 67:2 68:1 74:1 89:1 103:2 111:1 141:2 147:1 157:3 210:4 223:1 239:4'),
            (33,'3:2 4:3 9:2 12:1 20:2 24:1 34:1 40:1 48:1 59:2 68:1 71:1 77:2 155:2 190:1 210:2 234:1'),
        ],[
            (1, [], 10, '0:15 3:15 4:6 24:6 28:9 32:1 34:14 40:8 41:5 54:8 58:7 68:8 69:6 74:1 79:1 81:1 89:1 141:2 147:13 155:2 210:7'),
        ]),
        (39,[
            (41,'0:71 1:45 3:44 4:60 8:7 12:29 13:25 32:42 34:13 38:25 41:9 46:26 48:29 58:29 59:36 60:1 61:17 62:7 68:22 72:5 75:10 76:31 79:9 82:26 83:3 98:24 99:2 108:30 142:14 163:10 177:10 192:14 200:31 210:12 220:3 237:10 241:30'),
            (23,'0:147 1:134 3:129 4:121 7:15 9:36 12:17 13:71 19:4 21:1 24:26 32:61 42:14 52:30 58:32 59:50 60:79 62:68 68:9 69:8 72:9 76:106 78:13 79:31 82:49 104:13 108:22 147:13 149:53 188:87 210:37 220:49 221:3 237:7 241:66'),
            (28,'0:27 3:12 4:13 7:16 9:2 12:6 13:12 18:23 32:4 34:7 35:2 36:2 41:7 46:16 52:5 59:7 62:6 71:2 75:21 86:5 89:9 96:3 97:4 108:6 118:1 142:9 159:20 167:1 177:3 191:13 192:8 202:12 214:6 220:1 241:7'),
            (35,'0:7 3:1 4:1 5:1 7:2 13:4 18:3 25:1 32:3 34:2 38:4 46:4 58:1 59:1 71:2 75:4 82:3 83:2 98:1 99:1 103:1 142:2 157:2 159:2 177:1 188:1 190:4 198:1 210:1 220:2'),
            (31,'0:16 1:2 3:4 4:5 9:13 12:1 13:10 18:16 32:2 34:1 35:9 36:4 38:3 40:5 59:1 66:7 69:4 75:18 82:8 83:1 89:9 96:4 97:8 142:3 147:1 149:2 157:1 158:6 159:19 162:12 190:17 202:18 241:18 242:1'),
            (34,'0:8 4:6 9:7 14:3 18:1 25:6 27:9 34:6 35:6 38:6 40:1 46:15 58:10 60:4 68:1 76:6 82:10 83:1 84:2 108:2 118:5 142:4 149:3 162:1 190:6 192:1 202:6 220:10 241:3'),
            (26,'0:3 3:2 4:6 13:1 14:4 32:3 76:4 94:1 96:4 107:2 116:3 127:7 158:1 159:3 162:1 177:1 188:2 190:3 221:1 227:2 241:5 242:1'),
            (29,'0:3 3:1 4:3 13:1 14:2 18:2 32:2 42:1 43:1 46:2 56:2 59:3 62:1 74:1 75:1 82:1 94:1 96:2 127:3 158:1 159:2 208:1 220:2 227:1 237:1 241:1'),
            (32,'0:3 3:3 4:2 12:1 14:1 18:5 38:2 43:3 46:1 59:2 68:1 74:2 78:2 79:1 84:1 158:2 159:2 177:3 202:2 203:1 220:1 241:1'),
            (25,'0:3 4:2 21:1 32:1 40:2 41:1 46:1 62:1 76:1 86:2 91:1 107:1 159:2 177:1 188:1 220:2 242:2'),
            (43,'0:7 3:5 4:7 12:1 13:1 18:7 32:1 40:5 41:2 43:1 46:2 48:1 56:1 60:3 68:1 76:4 86:2 98:1 147:1 159:4 169:1 188:6 211:1 223:1 242:4'),
        ],[
            (1, [], 10, '0:14 3:2 5:1 9:5 18:7 34:13 40:6 41:1 60:6 69:6 79:1 84:6 86:12 104:6 107:6 141:8 155:6 158:14 177:20 210:8 220:12 230:2 241:16 242:3'),
        ]),
        (42,[
            (35,'0:94 1:84 3:159 4:31 6:8 9:68 12:37 13:74 32:42 38:14 43:3 44:30 48:31 58:106 62:43 66:41 68:14 72:7 75:83 78:3 80:52 82:23 83:11 98:25 110:19 111:73 119:45 121:29 133:1 142:22 156:55 176:94 197:28 210:107 220:16 242:40'),
            (28,'0:66 1:26 3:70 4:22 6:26 9:34 10:10 13:13 32:31 41:4 44:20 46:5 48:4 51:13 61:25 62:23 65:4 68:18 72:11 74:11 75:56 80:25 108:30 111:44 116:14 118:29 142:10 147:2 156:18 176:65 192:15 193:7 210:26 241:24'),
            (23,'0:239 1:83 2:83 3:257 4:34 6:27 9:97 10:45 11:4 12:61 13:158 32:85 41:97 43:47 48:83 51:74 58:161 62:60 66:39 68:97 82:35 83:81 108:108 111:209 118:79 121:71 127:48 144:14 156:93 176:137 189:24 210:181 220:11 231:191 241:100'),
            (36,'0:148 1:13 6:8 9:18 11:32 12:3 13:51 18:45 29:37 40:31 41:21 46:84 51:1 57:19 58:52 61:21 65:63 75:135 80:18 82:116 96:52 110:62 111:28 121:105 142:109 158:65 162:13 176:83 200:34 201:12 202:47 203:3 210:44 241:47'),
            (21,'0:8 3:10 4:9 9:6 12:4 13:7 18:1 30:1 32:2 38:7 46:5 58:10 65:2 71:3 83:2 97:1 98:8 108:8 113:5 118:2 121:6 130:2 133:1 142:2 158:6 162:4 176:4 197:6 220:9 241:2 243:3'),
            (4,'0:17 3:17 4:3 5:2 8:2 9:1 13:3 18:3 32:1 40:7 51:4 58:3 61:5 75:17 80:11 97:3 98:2 111:9 121:4 124:12 130:6 142:4 176:7 189:3 190:3 210:5 220:3 241:3 242:3'),
            (17,'0:21 2:2 3:8 5:6 10:3 13:15 29:22 38:12 40:4 41:2 58:8 62:1 75:9 78:1 80:9 82:13 97:9 111:15 113:6 116:1 127:2 130:11 148:3 158:21 162:6 176:7 190:9 200:4 220:14 228:3 258:4'),
            (15,'0:5 4:5 5:1 9:1 14:1 29:7 44:1 46:4 47:1 58:6 65:5 75:4 82:1 83:1 108:11 124:5 130:4 142:7 148:4 156:3 172:1 189:5 197:7 202:5 220:1 228:2 243:5'),
            (9,'0:2 11:1 29:1 32:1 58:1 66:1 80:3 108:3 125:1 130:2 142:1 156:1 158:1 189:1 197:1 202:2 228:2'),
        ],[
            (1, [], 10, '0:18 6:18 29:28 46:8 47:8 58:7 65:18 75:11 80:18 82:20 83:14 108:16 111:20 116:3 121:5 130:2 142:16 148:18 153:2 156:9 158:14 162:18 189:11 197:18 220:7 237:2'),
        ]),
        (35,[
            (41,'0:79 1:10 2:25 3:48 4:42 6:29 12:21 13:58 32:3 34:62 41:11 43:48 46:1 49:1 58:3 59:31 66:9 68:5 75:6 77:16 82:3 98:20 104:21 110:49 134:2 156:36 157:26 161:18 163:2 176:46 194:28 197:3 200:4 210:11 220:32'),
            (17,'0:57 3:65 4:35 7:35 9:43 13:38 15:6 34:19 41:8 48:17 58:18 59:10 62:7 68:12 75:31 80:10 103:32 110:35 111:27 113:34 121:41 134:9 147:17 149:17 159:15 176:65 193:7 194:13 210:12 220:35 221:6 225:3 242:10 243:25'),
            (15,'0:26 2:6 3:19 4:14 7:5 9:9 11:1 13:12 15:12 28:3 34:14 40:3 43:7 49:5 59:4 62:5 66:10 72:21 75:1 81:8 82:12 103:7 109:2 110:3 111:10 113:3 156:21 188:16 189:15 194:4 197:10 242:2 243:8'),
            (43,'0:15 2:5 3:9 4:7 6:9 9:14 12:1 31:1 32:17 41:3 48:2 54:11 57:3 59:2 72:15 75:5 80:10 81:15 82:12 103:6 109:1 111:23 121:7 131:3 134:1 149:9 157:15 189:14 194:9 197:1 206:6'),
            (21,'0:14 3:11 6:9 11:3 12:7 13:12 15:3 32:12 51:11 66:1 67:8 72:2 80:7 81:5 82:4 104:12 109:9 113:3 119:3 120:3 121:1 142:12 149:3 156:18 157:1 192:5 193:5 197:4 210:9 220:4 221:2'),
            (28,'0:10 3:10 4:2 6:5 9:5 15:3 24:3 32:5 35:4 44:1 49:9 59:10 62:1 66:4 75:7 79:10 80:1 81:1 88:5 111:8 113:3 130:2 156:2 170:1 193:4 208:5 220:3 242:2'),
            (8,'0:8 3:5 4:2 6:1 12:2 26:2 32:3 43:1 49:8 59:8 62:2 67:1 82:4 104:8 113:1 120:6 142:8 153:1 170:2 197:2 208:1 210:2 220:5 230:1'),
            (36,'0:9 2:1 6:7 32:6 46:4 49:9 58:1 59:8 63:6 64:1 75:5 77:3 79:8 81:5 82:8 104:5 111:10 121:7 131:3 142:5 145:1 170:7 208:7 221:1 230:1 242:2'),
            (6,'0:4 3:2 9:2 32:4 44:1 49:3 58:1 59:3 75:1 77:2 79:2 80:1 81:1 82:4 104:4 111:2 120:1 121:1 142:4 156:2 170:2 220:5'),
            (3,'0:1 2:4 3:2 4:2 11:2 58:1 59:1 62:3 63:1 75:1 79:1 81:2 82:2 104:2 111:2 197:3 210:2 220:2 242:1'),
        ],[
            (1, [], 10, '0:2 2:15 3:4 6:14 9:8 15:3 40:3 43:3 59:5 63:8 67:5 77:3 79:10 81:10 104:2 109:10 111:3 131:13 142:15 156:3 169:2 170:6 171:5 194:5 206:4 242:3'),
        ]),
        (32,[
            (41,'0:62 1:29 2:18 3:29 4:85 6:20 11:11 12:26 34:34 48:15 58:8 59:11 60:8 68:36 76:38 79:17 84:2 108:71 118:19 127:9 137:29 142:13 159:38 161:29 163:15 176:15 192:9 200:26 210:18 234:4 241:60'),
            (31,'0:6 3:1 4:15 7:5 9:9 12:5 34:4 36:6 59:3 69:3 76:12 98:4 108:14 111:1 113:2 118:13 147:3 149:1 157:2 159:12 161:8 176:5 188:3 189:1 202:1 204:2 205:3 241:17'),
            (28,'0:4 3:5 4:3 9:1 14:2 15:4 35:1 42:2 46:2 59:3 60:2 68:1 72:4 74:1 79:1 80:4 108:1 111:2 116:2 149:2 176:4 200:2 205:1 210:2 220:1'),
            (29,'0:28 1:6 3:9 4:28 11:4 14:4 34:6 36:5 43:7 44:8 46:13 48:8 58:6 59:13 60:7 76:10 80:5 82:5 108:22 111:8 121:23 127:18 161:1 163:12 200:2 210:3 214:3 220:5 221:18 241:10 264:1'),
            (30,'0:6 3:2 9:9 38:1 43:3 46:5 59:2 60:5 68:2 74:1 76:9 80:4 83:4 84:10 104:2 108:9 111:5 116:9 121:7 137:3 157:1 159:1 176:12 189:1 192:2 202:4 204:5 210:1 220:4 241:8'),
            (43,'0:8 3:5 4:10 9:5 14:5 43:5 46:4 57:2 58:1 59:3 60:7 68:6 76:12 79:1 80:13 83:2 84:5 90:9 108:6 111:2 116:9 127:6 137:3 149:5 158:1 163:1 176:5 189:7 204:5'),
            (23,'0:4 3:1 4:2 9:2 24:1 36:1 59:1 76:2 82:1 83:1 84:1 108:2 111:3 116:2 122:4 127:3 149:1 156:2 176:2 192:3 204:1 210:1 220:2 221:1 237:1 241:5'),
            (40,'0:7 3:2 24:1 34:4 38:1 46:3 75:3 80:4 83:1 90:1 108:1 110:4 122:1 127:3 137:3 156:3 157:1 163:2 176:4 192:1 202:3 220:4 244:2'),
            (33,'4:2 9:2 14:1 24:1 35:3 46:1 57:1 71:1 84:1 108:2 126:1 149:1 176:1 192:1 197:1 210:1 220:1 221:1 241:2'),
            (25,'0:9 3:2 4:7 24:5 35:8 36:3 46:2 57:5 58:2 71:2 80:2 108:3 111:1 116:1 126:5 137:1 142:1 156:4 158:2 176:2 201:2 220:5 221:3 241:5'),
        ],[
            (1, [], 10, '0:92 3:92 4:9 12:8 18:17 24:53 34:76 59:9 60:45 71:27 74:20 80:30 81:2 84:8 90:8 108:8 111:15 137:32 142:68 147:68 156:23 158:9 176:91 210:55 221:45'),
        ]),
        (13,[
            (41,'0:142 1:71 3:86 4:77 11:53 12:5 13:123 18:2 19:13 32:58 34:56 40:67 48:31 58:10 59:28 68:49 76:116 108:84 110:31 128:36 134:27 144:23 158:30 159:45 161:48 167:31 176:31 210:97 220:31 234:5 241:49 244:62'),
            (26,'0:42 1:4 3:29 4:37 9:18 13:22 15:19 27:5 32:18 34:8 36:19 46:7 48:18 58:6 65:9 76:51 108:9 110:22 111:1 113:9 116:2 147:7 157:13 161:3 170:5 176:18 188:5 189:22 202:5 210:27 241:5 243:18'),
            (36,'0:67 4:62 9:33 13:38 18:9 19:40 24:1 27:2 28:5 32:39 36:1 40:66 58:2 59:43 68:43 76:57 82:8 86:8 87:44 104:6 110:38 113:13 144:37 149:33 159:17 161:27 170:2 176:27 205:2 210:18 237:12 241:13'),
            (34,'0:12 3:10 4:12 7:2 9:8 13:7 19:5 26:1 34:7 36:5 58:5 76:12 104:2 108:10 111:1 113:8 128:5 143:1 149:8 157:3 161:1 167:4 169:1 189:9 220:8 241:2 243:10 245:2'),
            (30,'0:11 3:12 7:2 9:5 13:12 19:1 28:2 32:7 34:2 42:4 58:2 66:1 76:10 96:5 110:4 111:4 113:6 127:4 143:1 159:9 176:14 210:3 220:5 234:1 241:2 245:1'),
            (28,'0:12 3:15 4:32 9:22 11:2 13:4 19:7 24:2 32:1 48:24 59:15 68:7 71:6 75:18 93:24 107:3 113:4 128:14 158:9 176:4 188:9 192:6 205:18 220:2 225:4 234:7 237:14 241:8 243:4'),
            (23,'0:2 3:4 4:10 9:7 11:1 21:2 27:1 28:2 32:1 48:8 58:4 59:4 68:2 76:6 91:4 93:1 113:1 128:3 147:1 205:6 220:2 234:2 237:4 241:3'),
            (43,'0:2 3:2 4:3 9:1 18:2 32:1 40:2 46:1 58:1 59:1 65:1 75:2 96:1 158:2 188:1 205:1 243:1'),
            (27,'0:5 4:5 9:1 13:1 15:1 18:2 34:3 38:1 40:3 48:1 58:1 59:2 71:1 75:1 86:1 107:3 158:5 162:2 176:1 205:2 220:4 237:3 243:2'),
            (33,'3:2 4:2 5:1 11:1 18:1 34:1 40:1 48:1 157:1 192:1 197:1 220:2 241:2'),
            (17,'0:1 3:2 4:2 5:1 18:1 34:1 40:2 48:1 58:1 157:1 220:2 241:2'),
        ],[
            (1, [], 10, '0:2 3:3 4:3 11:3 28:3 32:5 43:3 49:4 67:2 75:1 107:2 141:2 147:1 188:1 192:1 197:3 202:2 220:2 237:2 241:2'),
        ]),
    ]),
    (26,[
        (35,[
            (41,'0:170 1:8 2:65 3:187 4:119 6:13 10:17 12:30 13:38 18:106 32:11 38:2 40:58 43:89 45:33 47:1 48:20 51:32 54:19 59:112 62:60 67:13 68:108 73:10 75:4 79:29 98:13 99:14 104:59 119:10 141:30 155:2 156:55 160:17 171:16 192:2 208:3 228:23 229:12'),
            (43,'0:353 1:61 2:44 3:325 4:284 7:45 12:47 13:44 18:184 22:6 28:2 38:37 40:105 43:151 44:150 49:43 53:7 54:52 57:21 59:179 62:111 64:45 68:102 72:69 73:36 79:43 81:19 103:75 111:72 121:111 147:25 149:47 159:30 169:57 188:85 194:39 206:19 228:63 234:30'),
            (24,'0:94 1:1 2:9 3:56 4:60 5:6 15:17 20:25 24:25 30:1 40:37 43:7 44:29 45:18 54:8 56:9 57:3 59:51 62:37 68:50 73:23 74:3 79:1 80:2 86:3 89:3 100:3 104:21 113:17 121:29 141:37 155:15 159:10 169:4 178:24 217:6 230:18 235:41'),
            (39,'0:102 2:61 3:172 4:63 5:4 7:22 9:89 12:5 13:131 15:55 18:76 38:20 40:2 43:5 49:9 52:19 59:69 62:67 68:16 72:14 79:1 89:91 104:65 122:8 141:7 151:98 155:32 171:6 188:106 208:28 214:21 220:28 227:89 230:28 235:6'),
            (37,'0:100 2:4 3:65 4:33 7:35 13:64 15:31 18:42 19:1 38:30 40:2 43:2 45:5 49:42 53:34 57:18 62:11 68:24 80:19 104:24 111:3 121:23 156:49 173:4 176:22 192:23 206:18 214:7 220:18 227:1 228:16 230:35 243:7'),
            (28,'0:153 3:174 4:29 7:6 9:47 13:129 15:49 18:34 24:67 40:51 42:5 49:28 53:107 54:10 59:71 67:26 68:63 72:59 75:37 79:51 86:20 89:16 99:38 111:12 113:85 119:32 130:11 141:30 143:20 151:15 156:51 193:11 208:6 210:52 220:15'),
            (23,'0:90 3:74 4:58 7:18 9:8 11:3 13:42 15:28 43:10 44:14 53:10 59:31 62:12 66:7 67:17 68:41 99:4 104:41 110:26 113:33 121:39 127:37 147:10 151:10 156:32 160:12 178:9 188:6 189:17 192:13 227:3 228:32 235:9 242:13'),
            (42,'0:12 3:19 4:8 5:12 13:9 18:12 38:6 40:5 44:9 68:7 75:2 80:6 86:4 89:3 121:12 127:6 141:7 151:6 156:8 162:1 176:4 180:9 188:2 190:1 192:7 197:6 210:1 220:4 228:5 230:5'),
            (34,'0:24 3:13 4:12 13:6 18:13 34:3 40:13 44:6 46:5 49:8 59:10 62:4 64:5 66:6 68:7 75:3 82:1 104:11 121:8 130:5 141:6 156:4 163:10 190:3 208:7 220:3 243:1'),
            (12,'0:9 3:8 4:7 5:2 18:10 38:2 40:5 59:2 67:2 71:3 72:1 74:2 79:5 121:2 127:2 141:3 155:1 159:10 163:4 180:1 190:4 197:3 214:2 230:2 243:7'),
            (32,'0:11 3:6 4:9 7:4 9:1 18:8 43:1 44:8 59:3 68:5 79:3 80:1 99:2 104:2 121:4 130:3 141:3 159:4 163:2 188:7 197:1 206:3 208:3 210:1 219:1 230:6'),
            (27,'0:5 4:5 5:2 7:1 18:3 40:3 44:3 49:1 59:2 64:1 79:1 86:6 98:2 119:1 121:3 141:2 159:3 180:2 188:3 197:1 208:1 220:4 228:1 243:2'),
            (25,'0:4 3:4 4:4 5:1 7:1 13:1 15:2 40:1 44:1 68:1 89:1 103:2 113:1 121:2 157:3 188:4 197:1 206:1 230:3 243:3'),
            (38,'0:4 3:8 4:3 5:1 9:5 13:5 18:7 40:1 44:2 65:1 89:5 98:1 121:2 127:2 141:1 143:1 151:5 155:1 162:1 170:2 188:7 208:2 210:5 228:8 243:1'),
            (30,'0:7 3:9 13:7 18:3 30:3 34:1 38:2 49:1 51:3 67:2 89:2 99:6 121:1 127:3 134:2 141:2 157:5 179:2 188:4 210:3 228:7 243:2'),
            (8,'0:3 3:3 4:3 30:1 33:1 34:1 59:1 71:2 75:1 99:3 127:3 157:2 188:2'),
        ],[
            (1, [], 10, '0:1 4:5 9:3 11:1 18:3 29:1 33:1 64:4 75:1 77:2 79:1 99:2 134:2 143:4 160:2 162:2 206:5 234:3 243:5'),
        ]),
        (41,[
            (15,'0:393 1:43 2:37 3:263 4:303 11:7 13:63 18:199 20:20 21:51 30:51 38:70 40:64 43:118 45:126 56:81 59:211 62:144 67:8 68:149 73:47 74:7 76:189 98:47 100:32 108:9 127:6 128:73 138:27 144:47 155:19 156:78 162:10 176:88 192:3 197:7 237:127'),
            (37,'0:400 1:39 3:230 4:187 6:170 10:36 13:166 18:161 20:107 24:89 25:4 29:7 32:86 38:86 40:16 43:20 45:63 49:120 51:5 53:39 54:169 56:170 62:107 68:127 76:273 80:75 128:22 141:47 144:4 155:79 156:45 159:7 192:17 241:56'),
            (24,'0:285 1:52 2:140 3:368 4:233 12:115 20:32 24:47 25:16 32:125 40:136 43:91 45:30 48:82 51:50 54:81 57:11 59:211 62:92 68:19 69:6 74:50 76:189 80:143 100:253 116:22 120:29 133:11 141:110 144:65 156:8 162:11 171:36 210:32 218:21 237:21'),
            (39,'0:99 1:30 2:8 3:127 4:148 10:44 12:101 13:52 18:73 19:22 32:3 40:87 43:83 46:30 47:12 48:36 49:20 58:10 59:104 62:51 67:2 68:27 72:6 76:65 87:19 96:2 98:73 118:63 155:13 158:3 159:5 167:7 171:43 193:36 208:54 237:54'),
            (28,'0:135 3:114 4:102 6:51 12:65 13:14 18:35 19:73 24:29 32:27 40:9 42:17 49:33 53:63 54:11 59:126 62:42 72:8 73:26 74:65 75:37 79:5 80:59 87:13 98:33 108:30 118:65 128:81 130:24 138:19 144:99 156:32 159:37 208:17 237:22'),
            (34,'0:13 1:1 3:14 4:18 6:6 12:11 13:4 18:7 19:6 25:3 40:7 45:2 49:3 51:4 58:11 59:9 62:4 68:1 76:12 80:6 87:4 98:1 108:6 118:10 128:5 130:2 133:1 141:2 144:12 156:6 210:2'),
            (43,'0:14 2:2 3:14 4:4 6:5 12:6 13:13 21:5 32:5 33:1 43:6 53:16 57:1 59:2 79:3 80:1 87:1 96:1 98:6 99:5 105:3 116:3 118:4 127:9 159:14 197:1 201:3 231:14'),
            (12,'0:14 3:20 4:1 5:5 12:5 13:18 18:2 21:4 24:7 26:2 32:3 38:1 53:15 54:5 59:2 69:2 76:14 80:2 89:1 110:4 118:10 123:4 127:22 128:1 155:11 158:5 159:8 171:2 229:3 237:4'),
            (23,'0:7 3:6 4:5 6:3 12:2 19:2 32:4 33:2 45:3 48:1 54:4 58:1 59:4 69:1 76:5 98:2 99:5 118:1 128:3 138:3 144:4 208:3 220:1 241:1'),
            (32,'0:14 3:12 4:2 6:8 11:3 12:3 18:12 29:1 45:2 53:1 54:12 58:1 59:1 75:15 76:2 80:15 89:5 98:5 99:2 102:1 118:6 141:12 159:17 160:1 201:4 208:5 241:2 256:3'),
            (40,'0:3 3:4 5:1 12:1 33:5 40:4 53:3 57:1 76:1 80:3 89:2 96:2 98:1 99:1 144:1 159:4 162:1 228:3 241:1'),
            (33,'3:2 4:2 5:1 11:1 12:1 13:3 33:1 40:1 54:1 96:1 98:1 118:2 127:1 141:1 159:3 162:1 208:1 228:1'),
            (25,'0:4 3:4 4:1 5:1 13:4 33:4 40:4 57:1 59:1 69:1 89:2 94:1 96:1 102:1 141:1 144:1 159:4 162:1 171:1 220:1 229:3'),
        ],[
            (1, [], 10, '0:400 3:356 4:144 13:320 18:162 30:23 33:208 34:7 40:124 54:210 57:44 59:80 69:87 89:25 98:44 99:151 104:43 127:132 141:144 144:80 155:48 159:249 162:44 170:21 210:144 228:313'),
        ]),
        (39,[
            (43,'0:162 1:64 2:7 3:164 4:113 7:10 9:9 12:27 13:63 14:3 18:105 20:2 21:15 23:13 33:6 36:5 40:18 43:95 44:58 52:68 56:18 59:64 62:113 64:9 68:53 69:19 74:5 76:88 79:48 81:2 87:19 147:13 151:38 158:20 169:19 188:31 202:48'),
            (15,'0:966 1:176 3:638 4:785 9:34 13:125 18:457 19:59 20:253 30:50 40:337 42:125 43:101 44:518 49:7 56:362 59:346 62:362 68:281 72:62 76:646 84:28 100:55 118:5 128:166 141:62 147:34 155:215 177:215 188:10 192:66 202:94 210:41 212:10 237:323'),
            (34,'0:69 1:7 3:50 5:9 9:10 12:8 13:50 14:4 15:19 18:16 19:11 24:34 29:2 36:14 44:34 47:10 49:5 52:40 59:10 62:50 68:31 76:62 78:2 87:32 89:10 104:4 116:11 122:34 141:50 151:31 169:50 202:13 204:18 210:5 241:5'),
            (25,'0:48 1:29 3:28 4:18 5:2 12:10 13:23 24:11 26:2 32:6 36:1 40:3 42:3 44:7 59:28 62:20 68:15 76:3 86:1 89:10 96:6 104:10 122:25 128:5 141:19 151:5 159:19 169:32 204:21 208:10 223:5 225:5 230:22 237:30'),
            (31,'0:28 1:7 2:3 3:54 4:3 9:32 13:38 15:5 18:22 24:2 29:2 36:2 44:2 49:11 52:57 59:3 61:7 74:19 76:35 79:4 81:13 100:24 122:21 128:14 151:31 155:3 159:1 202:33 203:1 212:1 217:1 249:3 258:4'),
            (23,'0:25 1:6 3:20 9:11 13:24 19:12 24:16 25:3 42:5 43:7 49:18 52:20 60:5 68:13 69:6 76:9 79:10 84:6 114:5 122:13 127:7 151:5 155:2 169:16 209:16 210:7 212:9 235:2'),
            (37,'0:8 3:2 4:1 6:1 13:4 14:1 18:4 23:3 27:1 29:2 40:4 52:2 56:2 68:3 76:2 79:1 89:1 96:1 122:3 141:4 155:1 159:6 169:5 203:4 230:4 235:4 249:1'),
            (27,'0:4 12:2 13:2 18:4 27:1 59:2 68:1 75:1 78:1 86:3 89:2 100:1 122:2 127:2 141:4 151:2 159:4 169:4 209:3 210:1 235:2 258:2'),
            (32,'0:6 3:4 4:4 12:1 18:3 30:4 43:1 59:4 72:1 74:1 75:1 79:1 87:1 100:4 127:4 141:2 151:1 157:2 169:3 209:2 210:1 223:1 230:1 235:2 241:3'),
            (29,'0:4 3:4 13:3 18:1 27:1 29:1 33:2 46:1 52:1 100:2 127:3 141:1 155:1 157:1 170:3 210:1 223:1 225:1 230:1'),
            (28,'0:3 3:3 4:1 12:1 13:3 24:2 30:2 32:2 40:4 59:1 68:1 79:1 87:1 89:1 100:2 151:1 157:1 169:1 170:1 188:1 225:2'),
            (38,'0:4 3:7 9:1 12:2 13:4 20:2 27:3 30:3 32:1 40:3 46:1 52:1 79:2 89:3 104:2 122:1 141:3 151:3 170:3 188:3 210:4 230:5'),
            (20,'0:4 3:3 13:4 30:1 32:1 33:2 40:4 87:1 100:4 157:1 158:2 169:1 170:3 230:4'),
            (42,'0:7 3:7 13:3 20:3 24:2 30:3 38:3 52:7 60:1 68:2 100:2 122:1 141:4 158:4 202:3 223:2 225:3 242:4'),
        ],[
            (1, [], 10, '0:11 3:19 4:8 12:9 13:10 30:9 33:10 38:20 59:7 68:10 79:10 84:1 88:3 89:9 104:20 122:1 151:1 157:10 185:3 188:10 217:1'),
        ]),
        (24,[
            (36,'0:365 1:44 4:307 9:35 20:106 24:58 36:32 38:33 40:177 43:57 44:17 45:53 48:35 54:93 57:23 59:283 62:57 68:153 73:141 74:35 76:71 80:24 86:25 87:180 101:119 102:13 110:15 111:46 113:84 121:166 137:22 144:41 146:102 159:24 203:16 237:163'),
            (25,'0:392 1:85 3:165 4:288 11:8 21:25 24:29 32:3 40:142 42:8 45:79 53:105 56:5 58:1 59:273 62:14 68:219 71:47 74:7 76:127 86:75 102:106 107:124 108:31 113:40 121:247 128:165 144:63 146:97 151:8 156:28 169:7 202:38 237:160'),
            (43,'0:121 2:43 3:95 4:145 9:79 20:80 30:19 33:6 36:3 40:37 42:26 49:30 56:25 59:115 60:25 68:25 73:80 74:26 80:38 101:92 111:28 121:53 128:9 133:46 146:7 147:52 151:33 158:17 160:6 169:55 202:83 212:47 228:21 234:55'),
            (34,'0:61 3:59 4:59 9:25 11:10 12:5 20:32 24:36 34:21 59:49 61:46 65:28 68:8 73:13 76:30 81:23 84:1 101:32 113:30 121:17 128:14 133:21 141:40 144:49 147:16 156:5 169:41 202:11 217:17 233:12'),
            (32,'0:60 3:65 4:68 9:40 20:35 24:12 34:4 38:29 49:19 54:29 56:21 59:45 64:2 68:24 74:29 76:31 80:44 81:11 101:53 113:55 121:7 133:27 141:3 144:7 155:17 158:1 159:2 160:2 169:3 202:16 217:13 235:35'),
            (23,'0:26 3:14 4:21 9:4 20:14 32:11 49:1 51:1 54:2 59:21 61:4 69:3 73:16 101:5 102:2 104:4 111:4 121:5 128:19 133:3 136:3 144:18 147:1 151:1 155:8 169:5 210:6 212:6 228:4 235:10'),
            (28,'0:19 3:2 4:14 9:1 30:3 32:7 33:5 34:5 40:16 51:2 59:14 61:1 65:6 73:12 74:1 86:5 101:18 102:1 111:1 142:2 146:14 151:1 159:1 169:4 210:2 235:6'),
            (37,'0:13 3:4 4:16 5:2 11:2 20:10 28:1 34:5 40:10 43:3 49:2 58:3 65:8 80:7 101:4 121:1 133:3 144:6 159:8 190:12 202:6 228:8 234:1 235:2'),
            (29,'0:13 3:7 4:16 9:5 20:11 33:1 44:4 59:8 65:2 73:6 81:3 100:7 121:6 127:10 141:2 144:4 151:1 159:9 162:2 180:2 190:5 197:4 210:3 228:10 235:7'),
            (31,'0:5 3:2 4:7 9:2 20:4 32:1 40:4 44:1 59:4 65:1 73:3 100:3 121:2 133:1 147:2 159:3 185:1 190:2 202:3 228:3 235:3'),
            (42,'0:3 3:3 4:5 5:4 20:2 30:2 40:4 43:3 56:4 68:5 80:7 84:2 100:1 116:3 155:2 162:2 178:1 197:2 210:1 228:2'),
            (38,'0:14 3:5 4:12 12:2 20:4 34:10 40:5 43:5 54:4 56:9 59:2 65:11 76:1 79:2 91:2 104:10 136:2 141:4 144:5 146:7 147:2 155:2 202:5 210:6 217:2'),
            (14,'0:11 3:4 4:11 5:1 20:8 40:12 49:8 54:1 56:8 59:3 65:3 68:9 80:6 84:1 91:1 94:1 100:1 121:2 144:1 159:3 234:4'),
        ],[
            (1, [], 10, '0:7 4:7 20:2 30:5 43:7 59:3 60:4 73:4 76:3 79:1 80:4 86:3 100:2 104:3 144:2 162:4 210:3'),
        ]),
        (34,[
            (37,'0:97 1:27 3:65 4:62 7:17 9:3 13:30 18:49 19:2 25:13 36:12 40:26 49:15 51:30 57:15 62:21 68:19 72:3 76:78 80:24 87:6 101:1 111:7 121:22 128:9 137:6 144:19 149:3 156:35 157:1 169:7 189:28 192:16 193:3 204:15 241:27'),
            (43,'0:40 1:1 3:24 4:43 7:12 9:18 12:2 13:10 18:25 19:6 36:6 40:24 44:18 57:4 59:25 62:17 68:3 72:25 76:29 87:18 98:2 103:7 108:3 110:10 111:7 118:4 121:25 143:12 146:4 147:9 151:17 169:17 189:14 194:2 243:7'),
            (32,'0:84 1:6 3:36 4:54 9:2 12:15 18:57 36:49 57:11 59:40 72:25 76:54 82:5 83:5 87:4 98:20 99:5 104:6 111:6 113:8 121:30 130:3 141:40 144:24 147:16 151:16 156:30 169:33 192:16 204:43 220:7 241:60'),
            (19,'0:52 3:46 4:36 5:8 7:6 13:24 18:26 19:6 25:1 26:8 40:18 51:9 57:3 59:28 66:7 72:19 73:9 76:25 87:2 97:2 98:6 99:4 121:29 128:36 144:36 151:6 156:18 162:7 167:8 189:6'),
            (42,'0:6 4:3 9:9 13:1 18:4 40:6 51:1 62:2 65:1 72:1 82:8 86:1 87:4 108:1 111:10 113:3 118:2 121:5 149:7 156:5 169:2 192:3 193:9 202:3 220:12 228:1 233:1 241:10 242:3'),
            (28,'0:15 3:1 4:3 9:9 13:10 15:10 24:4 34:11 40:5 59:4 62:14 74:5 86:9 87:10 88:3 108:4 111:6 113:3 143:2 147:2 149:6 156:10 167:11 170:3 192:6 204:1 210:2 220:19 241:10 245:4'),
            (29,'0:9 4:9 9:7 13:2 15:5 18:3 34:3 58:1 59:5 62:12 76:7 82:4 87:4 108:8 113:1 121:4 141:4 144:5 149:7 157:3 161:6 162:2 167:2 210:3 220:8 241:9'),
            (25,'0:12 3:1 4:5 12:3 13:2 21:4 40:14 59:1 76:1 82:8 83:2 87:4 104:2 110:2 111:7 113:1 116:3 121:8 141:1 144:1 149:3 156:8 189:3 192:11 220:11 241:6 242:6'),
            (17,'0:2 3:2 4:2 9:3 18:2 34:2 40:1 41:1 59:1 61:1 69:1 82:3 104:1 111:2 121:1 147:2 149:3 192:4 194:1 210:2 220:3 241:3'),
            (31,'0:2 4:5 9:6 13:1 18:1 34:3 49:4 66:1 76:1 81:6 83:2 87:6 104:4 108:2 113:1 118:3 141:2 149:3 189:6 192:2 194:5 202:2 241:1'),
            (36,'4:1 9:4 11:1 12:1 18:1 25:3 34:2 57:2 72:5 81:3 84:2 87:4 88:4 91:2 121:1 141:2 147:3 156:3 170:1 192:1 210:6'),
        ],[
            (1, [], 10, '0:13 3:13 4:13 9:23 34:26 40:10 49:3 60:13 72:16 76:7 81:13 84:23 104:13 108:23 116:10 128:3 156:23 169:23 189:13 210:10 220:13 241:23'),
        ]),
        (23,[
            (37,'0:951 3:418 4:244 9:49 10:127 13:693 19:582 24:162 27:60 36:533 42:214 47:7 48:49 49:305 53:353 57:186 62:23 76:624 94:42 101:6 107:85 111:63 121:376 128:134 137:71 144:172 155:339 176:404 189:57 204:165 205:33 206:114 212:50 220:326'),
            (43,'0:244 1:11 2:81 3:273 4:244 9:93 12:55 13:156 14:8 19:127 36:118 42:100 43:78 44:75 54:86 57:10 59:169 62:165 68:57 72:3 76:220 79:11 94:79 98:103 107:24 110:57 121:103 147:77 151:156 176:4 188:130 204:36 214:66'),
            (25,'0:60 1:7 3:42 4:28 13:21 15:16 24:15 42:1 43:12 44:9 53:15 54:8 59:30 62:15 68:10 76:14 102:6 110:11 111:4 113:15 121:22 128:24 144:12 155:17 176:2 188:5 204:6 214:7 220:18 230:11 237:18'),
            (36,'0:5 4:6 9:4 13:1 19:5 49:3 54:2 59:5 73:6 76:1 84:1 87:1 99:4 121:4 127:4 128:1 147:3 151:3 188:1 192:1 210:4 212:1 223:1 235:4 249:2'),
            (38,'0:9 3:11 4:10 9:2 12:4 13:5 19:3 32:6 42:3 51:1 54:1 59:10 73:4 76:4 98:11 113:4 118:1 127:8 133:2 147:6 151:3 155:2 176:3 210:3 220:1 223:1 235:4'),
            (29,'0:36 3:19 4:33 9:12 13:15 19:18 33:3 36:10 49:23 51:15 59:21 68:11 72:4 73:29 76:4 98:30 113:9 121:18 127:26 144:4 151:12 193:12 210:3 212:1 235:18 241:11'),
            (28,'0:7 3:10 4:12 12:8 13:2 19:5 24:3 42:1 49:7 54:3 59:4 68:4 72:4 84:2 98:5 110:1 116:3 118:5 128:8 137:5 147:5 151:1 192:8 204:4 210:2 235:4 242:5 261:1'),
            (31,'0:3 3:2 4:6 9:1 12:2 19:3 49:3 59:2 98:2 104:1 121:3 128:3 133:1 147:3 188:1 192:3 204:3 212:2 217:1 235:2 241:1 258:1'),
            (32,'0:11 3:8 4:14 12:1 14:2 19:5 49:4 59:8 68:6 72:3 83:1 84:1 98:3 104:3 106:5 121:10 127:15 144:7 147:4 151:1 192:7 217:2 227:3 235:3 241:2'),
            (42,'0:4 3:6 4:5 12:2 13:2 19:2 72:4 83:1 84:1 98:4 110:2 116:4 121:2 127:8 150:1 151:2 155:1 176:2 188:3 192:3 227:1 242:6'),
            (20,'0:4 3:4 13:5 43:1 49:2 54:3 68:2 73:1 76:2 88:1 91:3 98:2 116:1 121:1 127:4 155:2 179:1 192:1 210:1'),
            (30,'0:5 3:4 13:7 14:2 19:3 49:5 51:3 68:3 73:3 83:1 88:2 98:3 104:1 116:2 121:2 127:7 188:1 192:3 214:1'),
            (15,'0:2 3:2 4:2 59:1 68:1 72:1 91:2 127:2 144:1 155:1 192:1 242:1'),
        ],[
            (1, [], 10, '0:2 3:4 4:4 12:2 24:3 27:1 33:3 59:2 68:2 79:2 121:1 127:3 136:1 147:2 151:2 188:1 192:1 210:1'),
        ]),
        (15,[
            (37,'0:42 3:37 4:35 13:4 18:46 35:2 36:10 38:6 40:11 43:3 45:19 49:2 57:8 62:18 65:1 68:6 76:39 96:2 130:2 137:4 140:6 141:7 146:11 155:13 176:8 178:4 188:19 190:3 192:1 193:6 197:3 220:2 243:15'),
            (28,'0:44 3:24 4:23 5:4 13:17 18:39 38:19 40:1 49:3 59:30 62:9 67:1 68:25 71:1 72:1 73:5 74:4 75:11 86:16 96:4 110:1 113:9 130:24 141:4 146:23 155:13 188:9 192:9 202:9 203:2 223:1 237:8'),
            (43,'0:16 3:10 4:17 9:2 13:1 18:15 36:4 38:1 40:4 43:5 44:7 59:5 62:9 65:3 68:3 76:12 83:1 107:3 116:1 118:2 137:1 146:8 147:1 152:1 188:8 190:5 243:1'),
            (38,'0:36 3:31 4:24 5:3 9:6 13:16 14:3 18:33 38:4 40:19 43:2 57:6 59:11 76:34 86:8 89:12 96:12 113:15 127:10 141:7 144:9 155:24 162:1 163:3 176:12 188:13 190:3 220:14 237:2 241:17 243:4'),
            (29,'0:53 3:88 4:47 9:35 11:12 18:62 43:3 59:33 62:60 68:5 71:28 76:67 96:37 99:1 113:30 118:8 127:2 130:6 141:53 144:51 155:19 162:1 180:47 190:6 197:2 205:6 237:11 243:39'),
            (42,'0:6 3:5 4:2 5:1 13:5 18:5 30:2 38:5 40:1 57:1 68:2 83:2 96:1 130:1 155:5 176:1 180:1 188:2 192:2 203:1 227:4 242:1 258:1'),
            (36,'0:8 4:6 18:8 40:3 59:2 62:1 65:3 68:2 76:3 79:2 83:2 86:1 87:2 137:3 141:2 146:6 155:2 188:2 192:3 203:4'),
            (4,'0:7 3:6 4:7 18:7 40:4 59:1 68:3 72:2 76:2 79:3 137:3 188:2 190:1 192:3 202:2 237:1 241:1 243:2'),
            (32,'0:4 3:10 4:9 5:7 49:2 59:2 68:4 71:1 72:1 76:1 96:5 113:12 137:9 141:3 144:2 146:2 147:8 148:1 155:2 163:1 188:1 192:8 214:3 217:2'),
            (20,'0:2 3:1 5:3 13:5 30:4 40:5 68:3 76:1 86:3 96:2 116:1 155:5 176:2 178:1 180:2 217:1'),
            (12,'0:5 4:5 5:1 18:2 38:3 49:4 65:5 76:1 86:1 110:3 113:3 118:1 136:1 141:1 146:6 155:1 180:1 190:2 192:3'),
        ],[
            (1, [], 10, '0:6 3:7 4:24 5:6 10:12 30:17 38:12 49:7 68:15 76:9 86:6 96:18 116:7 136:12 143:10 144:2 148:11 154:1 188:15 192:9 202:1 203:11'),
        ]),
        (4,[
            (42,'0:5 3:8 4:3 5:1 9:2 13:1 18:4 40:1 53:1 54:2 62:4 68:1 75:5 80:7 96:3 121:4 141:2 142:2 171:2 188:2 193:1 202:2 228:2'),
            (37,'0:11 3:13 4:9 9:2 11:2 18:7 27:1 33:2 34:3 36:1 40:5 54:4 62:7 64:1 69:1 76:12 80:14 96:4 101:3 121:3 130:1 141:5 188:6 193:3 205:2'),
            (43,'0:5 3:6 4:4 9:1 18:3 32:1 35:1 40:3 43:2 53:2 59:2 62:2 64:2 74:1 76:3 80:4 96:1 99:2 121:1 188:2 202:1'),
            (25,'0:26 3:55 4:26 5:26 12:8 32:5 33:14 36:5 40:24 53:8 54:15 59:8 62:13 64:8 67:2 68:8 74:8 75:7 76:19 80:52 86:1 96:34 121:41 130:5 141:26 170:3 193:26 202:13 205:5'),
            (32,'0:10 3:15 4:7 9:5 18:10 54:7 59:6 60:3 64:5 74:2 75:3 76:5 79:1 80:9 89:1 99:5 121:5 134:3 141:6 193:2 197:2 202:7 210:3'),
            (28,'0:7 3:5 4:2 13:2 18:3 33:1 34:3 40:4 51:2 54:1 61:3 72:1 75:4 80:5 86:2 98:1 99:3 141:3 170:2 188:2 220:1'),
            (19,'0:5 3:5 4:2 13:2 18:1 33:2 51:2 54:1 59:1 64:1 76:4 80:2 99:3 104:1 121:2 127:3 128:1 141:1 188:1 202:1'),
            (30,'0:2 3:3 9:2 32:1 34:3 51:1 54:2 59:1 61:3 73:1 74:1 80:2 89:1 96:2 104:2 141:2 210:1 220:1 234:1 241:1'),
            (33,'3:13 4:15 9:15 24:12 32:1 34:2 57:1 59:11 61:2 64:7 68:4 75:2 77:2 80:4 86:1 96:3 121:12 188:3 197:10 210:3 220:2 234:1'),
            (29,'0:1 3:2 4:2 9:2 27:1 32:2 34:1 58:1 59:1 61:1 64:1 74:1 75:1 89:1 96:2 127:1 190:1 210:1 234:1 241:1'),
            (38,'0:6 3:4 4:4 24:5 27:1 32:1 34:4 40:6 54:2 65:1 69:2 73:1 79:2 80:3 87:1 121:1 188:4 220:2 241:1'),
            (36,'0:1 4:1 9:1 13:1 24:1 32:1 34:1 58:1 59:1 61:2 68:2 77:1 83:1 87:1 110:1'),
            (31,'0:2 3:2 4:2 24:2 34:2 40:1 41:1 61:1 64:2 188:2'),
            (17,'0:3 3:3 4:3 27:2 34:2 40:3 58:3 64:1 68:2 79:1 80:1 98:1 121:1'),
            (21,'0:1 3:1 24:1 32:1 54:1 60:1 68:1 80:1 141:1'),
            (27,'0:1 4:1 32:1 43:1 59:1 60:1 68:1 107:1 234:1'),
            (6,'0:2 3:2 4:1 25:2 32:2 43:1 54:1 58:1 68:2 79:2 141:1'),
        ],[
            (1, [], 10, '3:2 4:1 5:1 11:1 32:2 40:2 58:1 60:2 67:1 72:1 80:2 111:1 197:2 202:2'),
        ]),
    ]),
    (27,[
        (37,[
            (43,'0:182 1:134 3:190 4:168 7:10 9:2 10:9 11:16 13:32 19:33 20:9 23:5 29:15 33:8 40:28 43:12 48:18 52:19 54:13 56:10 60:20 61:66 62:64 68:18 76:176 80:124 81:18 101:18 128:2 137:12 146:11 157:13 160:6 188:135 202:10 223:4 230:3'),
            (15,'0:273 1:35 3:369 4:364 8:31 11:127 15:128 19:137 28:56 29:43 30:58 40:147 43:59 45:118 46:20 57:31 60:109 61:54 62:16 68:19 70:24 76:168 79:72 89:13 102:13 103:32 144:37 146:53 155:16 156:20 180:24 185:127 188:80 193:11 202:42 220:31 221:41 230:117 241:99'),
            (35,'0:811 2:139 3:740 4:559 6:260 11:189 13:229 15:226 19:322 24:217 26:43 29:32 32:64 40:305 43:89 45:348 49:182 52:175 54:154 56:136 57:118 60:120 61:169 70:93 79:94 80:191 89:54 104:191 120:217 141:119 157:300 182:189 188:38 207:7 213:58 220:118 221:229 230:503'),
            (34,'0:153 1:48 3:185 4:97 6:15 11:47 13:21 15:26 19:25 24:50 25:23 29:25 31:17 40:88 49:46 52:69 57:15 60:34 70:28 76:122 102:28 121:23 122:37 130:12 135:5 141:5 144:73 146:2 157:6 169:3 171:18 182:7 185:40 201:20 202:42 221:50 241:105'),
            (12,'0:159 1:16 2:13 3:200 4:70 11:41 13:77 15:69 19:70 24:12 25:5 27:27 33:32 38:53 40:30 43:31 49:21 52:17 53:19 54:94 60:91 64:2 70:41 76:43 79:10 80:10 146:36 153:12 155:46 157:56 185:29 198:12 230:114 241:52'),
            (42,'0:167 1:42 3:142 4:98 5:33 6:58 13:61 20:24 24:42 29:75 33:42 40:6 43:66 45:76 53:57 54:33 56:52 61:62 68:69 70:33 96:33 101:27 122:18 128:21 135:7 144:7 165:13 188:45 201:8 202:39 203:5 220:5 230:93 241:56'),
            (25,'0:58 3:32 4:13 5:2 6:28 10:3 13:37 15:29 23:10 25:5 33:18 42:1 53:44 56:12 68:18 76:36 79:16 80:3 96:2 104:13 115:2 121:11 137:2 154:6 155:13 157:36 169:4 201:11 202:6 204:9 207:6 220:6'),
            (40,'0:12 3:3 6:7 19:4 33:8 43:1 51:1 52:10 76:8 79:4 80:3 101:4 104:2 106:2 136:4 144:4 157:7 165:1 203:2 207:3 220:4 241:1 249:2'),
            (26,'0:34 3:44 4:30 6:4 11:14 13:35 15:35 24:1 27:5 29:7 43:6 48:2 49:2 54:18 60:23 70:14 76:30 96:2 104:4 122:5 134:2 144:13 153:1 157:22 182:8 188:7 201:17 207:4 222:4'),
            (41,'0:7 3:4 4:7 6:4 11:1 13:4 19:4 20:3 32:1 45:1 49:1 54:1 56:4 68:2 74:1 76:5 79:1 102:1 128:1 137:2 141:1 144:2 157:4 182:1 201:3'),
            (36,'0:10 4:7 6:6 13:6 15:2 20:4 33:2 34:1 49:1 52:3 57:3 68:4 76:6 79:1 87:1 102:4 136:1 144:3 155:1 157:5 188:4 203:3 249:3'),
            (39,'0:7 3:7 4:3 6:2 9:2 13:8 15:4 20:3 24:2 48:1 49:3 56:2 60:1 69:2 76:4 122:2 128:1 157:4 169:6 188:1 201:5 222:1 225:2 239:1'),
            (32,'0:15 3:11 4:10 6:7 9:3 15:1 19:1 20:5 24:1 34:6 45:12 49:2 68:4 74:3 76:5 80:4 101:10 121:6 133:3 137:2 141:2 144:2 157:2 169:8 188:10 201:5 205:7 225:6'),
            (28,'0:8 3:10 4:3 9:2 13:4 19:3 33:7 40:8 45:4 49:2 54:1 61:2 69:1 74:1 101:4 102:3 144:2 157:2 169:6 182:2 188:1 220:2 225:6'),
            (30,'0:3 3:4 9:1 13:2 20:1 25:1 26:1 40:1 49:1 51:4 76:3 101:1 121:3 128:1 133:1 144:2 157:1 201:1 220:1'),
            (5,'0:4 3:5 4:5 9:1 13:3 24:1 27:2 33:3 40:3 48:1 49:1 76:3 101:2 121:2 144:2 157:1 201:1 220:1 229:1'),
            (33,'3:8 4:7 6:1 9:1 11:8 13:4 20:2 24:2 40:6 48:2 76:7 96:1 101:2 111:2 121:7 144:5 157:2 169:2 185:5 188:1 205:1 220:2'),
            (23,'0:1 3:4 4:2 6:3 9:3 11:3 20:6 27:1 45:1 54:3 58:4 69:5 76:2 121:1 133:1 144:6 171:2 182:5 188:4 205:3'),
            (24,'0:3 3:3 4:2 20:2 26:1 33:1 40:3 58:1 69:1 76:2 80:2 155:1 157:2 160:1 169:1'),
        ],[
            (1, [], 10, '0:8 3:6 4:5 5:2 6:4 13:8 18:3 27:2 40:3 58:2 69:2 76:8 96:2 121:7 141:3 144:2 157:8 169:5 188:7 190:1 205:3'),
        ]),
        (43,[
            (39,'0:151 1:74 2:1 3:200 4:115 12:49 13:59 19:47 21:11 30:4 31:5 32:32 43:61 44:32 46:64 52:3 58:22 59:94 60:31 61:3 64:7 66:2 70:26 76:1 77:22 78:15 99:68 118:26 127:43 128:21 157:24 170:80 202:100 223:25 225:28 230:11 231:51'),
            (35,'0:322 1:169 2:53 3:400 4:255 11:45 12:33 13:124 19:7 21:95 32:28 40:84 42:47 43:23 49:7 59:162 61:95 66:77 70:16 72:49 75:96 77:47 80:114 99:95 103:28 111:6 121:48 127:49 134:28 143:62 151:3 157:106 170:69 188:125 200:118 230:129'),
            (15,'0:164 1:55 3:190 4:167 7:10 11:36 13:33 19:88 21:22 30:10 43:6 44:15 58:20 59:62 61:44 67:33 71:9 76:125 77:24 79:5 94:16 96:2 103:7 127:20 128:28 135:72 146:120 181:7 188:75 200:38 202:51 203:8 204:2 223:33 238:2 261:10'),
            (41,'0:26 1:9 2:2 3:31 4:17 6:5 10:4 11:10 13:10 19:7 26:1 32:7 33:5 38:4 43:5 48:4 51:5 54:14 58:1 59:6 70:6 76:20 80:13 99:14 108:5 115:1 118:5 128:12 137:1 146:7 157:9 200:10 201:3 231:10'),
            (25,'0:88 1:19 3:57 4:21 12:12 13:13 23:12 26:1 27:4 32:15 33:8 36:43 42:9 44:10 54:26 67:22 70:7 72:2 76:38 80:46 102:16 103:5 111:43 121:58 128:14 135:14 143:4 146:27 151:12 157:27 170:31 189:43 205:43 225:19'),
            (40,'0:4 3:9 9:5 19:3 27:1 30:1 33:3 51:7 54:1 61:3 76:7 80:5 81:3 99:5 114:1 127:2 128:1 147:1 151:5 170:1 202:3 225:2'),
            (38,'0:13 1:1 3:26 4:11 6:4 9:11 11:6 12:1 13:11 19:9 29:5 30:9 33:5 34:1 44:1 54:9 70:10 73:4 76:16 80:10 81:8 98:4 102:7 111:9 127:11 134:4 151:14 170:10 188:6 200:10 201:6'),
            (34,'0:20 3:20 4:23 11:4 12:6 13:12 20:5 30:11 36:10 49:19 51:7 58:10 59:6 60:7 61:1 64:2 68:7 73:10 77:4 80:12 99:16 121:5 128:6 134:5 181:1 189:2 201:5 232:4 262:9'),
            (42,'0:6 3:6 4:1 11:1 13:4 19:1 29:1 32:2 33:1 36:1 54:6 80:1 81:1 99:2 100:4 121:1 123:1 127:6 151:1 158:4 225:6'),
            (12,'0:12 3:15 4:5 12:4 13:8 19:8 33:7 36:1 49:6 54:11 59:5 60:3 61:1 64:3 70:3 77:1 79:1 80:3 81:1 102:3 103:3 110:1 127:10 134:3 138:2 157:10 222:2 225:4 261:1'),
            (24,'0:14 3:16 4:3 6:2 12:4 33:14 34:2 44:10 54:11 58:2 59:1 61:1 77:1 80:5 81:2 100:17 111:1 123:2 127:13 134:3 157:8 170:3 203:2 225:13'),
            (31,'0:2 3:1 4:1 6:1 13:2 19:1 54:1 76:1 98:1 121:1 157:2 188:1 205:1 225:1'),
            (14,'0:1 3:1 4:1 13:1 29:1 68:1 99:1 127:1 188:1'),
            (30,'0:3 3:3 13:3 19:2 42:1 49:1 54:3 60:1 72:1 99:1 121:1 127:2 157:2 225:2'),
            (36,'4:2 9:1 13:2 14:1 19:1 58:1 75:2 99:1 114:1 134:1 151:1 188:1 205:2'),
            (2,'0:4 3:4 4:4 13:3 49:1 59:1 68:2 75:1 76:1 98:4 127:3 128:1 146:1 157:2 188:3'),
            (5,'0:2 3:3 4:6 6:3 9:1 12:2 13:1 19:2 23:1 33:5 34:4 44:2 64:1 76:2 80:1 98:2 114:4 118:2 121:2 123:1 133:2 205:3'),
            (3,'0:3 3:4 4:6 12:2 13:6 19:5 29:4 48:1 58:2 60:3 72:2 76:2 98:1 118:1 163:2 188:4 205:2 264:1'),
        ],[
            (1, [], 10, '3:1 4:1 6:1 9:2 33:1 59:1 72:1 80:1 114:2 133:2 160:1 170:1 205:1 222:1 261:2'),
        ]),
        (35,[
            (39,'0:100 1:11 2:21 3:100 4:33 13:24 15:6 21:11 24:37 30:20 33:2 40:11 42:8 43:1 44:22 46:25 59:54 61:6 62:23 66:16 67:17 72:8 79:7 99:35 122:28 127:20 142:43 170:33 188:5 192:8 210:18 221:20 230:39'),
            (24,'0:158 1:32 3:200 4:107 11:42 15:51 21:36 24:55 30:21 33:1 40:21 43:2 45:60 58:32 59:24 61:54 67:33 68:47 70:9 78:1 79:64 80:74 100:26 113:49 121:9 127:9 142:84 147:1 156:37 170:61 185:42 210:68 228:21 230:90'),
            (28,'0:91 1:10 3:100 4:25 9:9 13:40 15:9 19:24 24:18 40:16 41:3 42:14 51:1 53:7 54:6 59:24 67:26 75:24 79:30 80:25 99:39 113:57 137:3 142:35 151:8 156:25 170:35 192:18 193:9 210:27 221:34 225:17 242:6'),
            (32,'0:24 3:30 4:13 11:3 12:3 15:2 21:6 45:11 46:8 59:15 67:12 70:2 75:7 77:6 78:3 79:1 99:10 103:2 104:10 113:10 121:9 122:3 127:13 142:15 171:4 192:7 210:6 221:2 230:4'),
            (34,'0:10 1:2 3:12 4:4 11:2 13:2 19:3 24:1 38:2 40:2 58:2 99:2 103:4 113:5 122:2 142:6 151:1 156:4 170:8 210:2 221:7 228:5 242:7 243:2'),
            (42,'0:15 1:1 3:17 4:4 11:3 13:10 21:11 33:4 43:1 45:6 53:7 62:4 89:3 99:6 119:2 127:12 142:4 153:2 155:1 158:7 162:1 176:4 188:2 197:1 208:1 220:1 221:1 230:16 243:2'),
            (12,'0:21 1:1 3:30 4:18 11:9 13:12 15:4 19:5 21:15 28:5 33:4 46:1 58:4 59:5 67:4 75:2 77:1 79:12 113:2 127:25 155:5 157:21 170:5 176:3 185:5 197:3 223:12 230:12 243:3'),
            (26,'0:11 3:6 4:7 8:6 11:1 15:1 30:2 33:4 34:2 35:1 45:10 79:1 89:1 98:6 99:2 104:2 122:1 142:4 170:4 185:1 188:3 192:3 208:6 221:5 230:7 243:1'),
            (41,'0:8 3:6 4:4 8:1 10:2 13:2 19:2 21:4 33:2 40:3 43:2 45:2 59:2 62:2 68:2 79:1 99:2 141:2 155:2 157:2 160:1 162:1 170:4 208:2 220:2 228:4'),
            (23,'0:8 3:9 4:7 10:1 13:2 15:4 33:1 43:1 44:5 49:1 59:1 62:3 68:3 99:2 104:2 112:1 121:3 127:3 143:1 151:1 170:2 188:6 210:2 230:6'),
            (25,'0:4 3:4 4:4 5:1 7:1 13:1 15:2 40:1 44:1 68:1 89:1 103:2 113:1 121:2 157:3 188:4 197:1 206:1 230:3 243:3'),
            (38,'0:4 3:8 4:3 5:1 9:5 13:5 18:7 40:1 44:2 65:1 89:5 98:1 121:2 127:2 141:1 143:1 151:5 155:1 162:1 170:2 188:7 208:2 210:5 228:8 243:1'),
            (30,'0:7 3:9 13:7 18:3 30:3 34:1 38:2 49:1 51:3 67:2 89:2 99:6 121:1 127:3 134:2 141:2 157:5 179:2 188:4 210:3 228:7 243:2'),
            (8,'0:3 3:3 4:3 30:1 33:1 34:1 59:1 71:2 75:1 99:3 127:3 157:2 188:2'),
        ],[
            (1, [], 10, '0:1 4:5 9:3 11:1 18:3 29:1 33:1 64:4 75:1 77:2 79:1 99:2 134:2 143:4 160:2 162:2 206:5 234:3 243:5'),
        ]),
        (38,[
            (32,'0:177 1:40 2:10 3:165 4:74 8:35 12:23 19:29 24:55 30:16 38:5 54:63 57:25 59:96 67:64 70:9 76:70 98:35 102:7 103:34 113:34 118:18 122:54 127:10 142:110 144:10 146:59 147:14 151:5 155:12 160:3 188:14 203:10 210:96 223:2 230:31 241:104'),
            (39,'0:182 1:40 3:200 4:30 5:9 12:9 13:76 15:4 19:56 21:57 27:13 30:5 40:61 44:37 46:30 67:12 76:16 78:14 103:21 115:18 118:1 122:19 142:94 153:45 155:25 170:159 181:17 188:24 210:139 223:76 230:19 231:68 241:31 242:12'),
            (34,'0:47 3:60 4:20 11:13 19:32 24:5 25:4 27:6 40:16 41:22 70:13 76:12 103:8 111:5 113:16 118:6 121:1 122:4 142:22 144:32 146:6 156:5 170:40 181:7 202:16 210:12 228:16 231:19 241:20 242:1'),
            (41,'0:39 1:8 3:60 4:21 5:3 11:18 13:13 19:8 20:2 24:1 28:3 30:15 33:21 40:25 41:15 45:2 53:26 67:2 70:13 76:46 79:3 94:6 96:17 102:13 127:13 144:19 153:3 155:13 170:11 181:5 210:23 241:22'),
            (42,'0:23 3:60 4:34 9:37 13:22 28:24 33:11 40:19 54:26 94:11 96:21 111:3 113:19 121:18 127:4 144:6 146:20 147:1 151:4 155:10 160:8 181:11 188:14 210:18 223:23 230:37 241:2'),
            (23,'0:21 3:24 4:12 12:3 13:8 15:12 19:2 28:1 32:4 59:6 67:2 76:10 79:3 103:1 104:4 111:3 113:5 127:8 136:4 144:5 147:2 151:3 155:9 170:10 188:8 210:11 223:7 225:1 241:5'),
            (28,'0:9 3:16 5:6 9:1 13:5 28:1 30:2 33:4 34:7 35:2 40:10 59:1 70:2 71:9 89:4 96:7 102:2 142:5 146:11 155:3 170:12 188:3 210:5 223:5'),
            (30,'0:5 3:5 5:1 13:1 30:3 40:1 59:2 65:1 67:1 76:3 89:1 96:1 103:3 113:1 121:2 142:5 146:2 170:4 203:1 210:3 220:1 241:2'),
            (33,'3:5 4:5 9:2 11:2 12:1 20:1 34:1 40:2 48:1 59:2 71:2 75:2 96:3 103:1 122:3 127:1 146:4 188:1 197:1 202:1 241:1'),
            (24,'0:10 3:9 4:2 15:1 20:1 28:6 34:4 40:5 59:2 70:2 71:2 74:1 75:4 89:1 103:1 122:4 142:4 143:5 146:5 162:1 170:6 190:1 210:5'),
            (25,'0:5 3:4 4:5 5:1 15:2 28:2 40:4 48:1 59:1 75:4 122:4 146:4 155:1 162:2 170:1 188:2 205:2 220:2 241:2'),
            (26,'0:2 3:2 4:2 9:1 28:2 34:2 70:1 71:1 75:1 98:1 122:1 127:2 146:1 147:2 162:1 170:1 188:1 205:1'),
            (15,'0:4 3:3 4:3 13:1 18:4 40:2 59:1 75:3 89:1 127:1 146:1 155:3 162:1 188:1 205:1 220:1 241:2'),
            (12,'0:2 3:4 4:2 5:1 11:1 24:3 33:2 34:1 40:1 59:1 69:2 75:1 121:1 127:3 146:1 151:2 155:1 170:2 241:3'),
            (36,'4:7 6:1 9:6 12:1 24:2 27:1 59:3 65:2 75:4 80:1 86:1 87:1 96:4 121:7 144:4 151:3 188:4 205:5 210:1 234:2'),
            (3,'0:3 3:2 4:3 33:3 59:2 71:1 75:1 98:3 143:3 162:1 205:1 210:2 220:1'),
        ],[
            (1, [], 10, '3:2 9:2 15:1 40:2 75:2 80:2 98:1 121:1 141:2 151:2 170:2'),
        ]),
        (32,[
            (15,'0:180 3:200 4:122 11:20 15:39 21:28 30:20 43:12 58:14 59:90 67:72 71:34 76:11 77:18 78:27 79:37 99:29 100:81 103:24 113:112 118:2 127:71 142:78 144:24 146:45 180:6 192:71 202:18 221:49 230:8 231:27 241:49'),
            (34,'0:48 3:85 4:33 11:5 12:47 15:13 24:47 36:15 49:19 59:32 60:8 72:9 75:13 76:24 77:5 78:5 80:5 99:28 100:11 113:43 118:26 121:16 122:2 130:4 142:67 144:27 157:11 169:11 171:52 209:15 210:19 232:6 238:21 241:37'),
            (40,'0:200 1:14 2:5 3:176 6:24 19:1 24:111 29:31 30:4 38:36 42:37 44:4 53:75 54:10 59:103 64:34 67:115 79:14 99:70 100:5 113:9 121:56 122:55 123:24 127:89 144:50 157:83 188:12 202:12 208:24 225:52 241:93'),
            (41,'0:53 2:7 3:44 4:20 12:7 20:10 24:23 29:10 45:7 54:31 59:29 64:6 67:10 70:7 76:11 99:13 100:7 102:7 118:7 120:10 123:16 126:16 127:20 142:24 144:16 157:20 208:16 222:10 231:2 232:8 241:24'),
            (31,'0:91 3:79 4:26 12:9 15:14 19:1 24:5 36:21 49:15 52:11 54:48 59:33 64:33 67:7 98:12 100:59 104:9 113:50 122:29 123:6 133:2 138:33 142:31 151:7 157:28 171:8 201:8 204:21 230:51 241:66'),
            (26,'0:52 1:11 3:60 4:54 12:1 15:39 23:2 24:3 44:8 48:1 49:2 54:5 60:43 70:4 72:4 80:39 99:5 113:7 115:4 127:10 146:9 154:7 157:12 184:8 188:47 225:1 230:50 241:4'),
            (24,'0:9 3:9 4:9 5:3 12:4 15:3 21:3 24:1 42:4 43:2 59:9 60:5 68:9 79:2 80:7 102:6 115:7 121:3 127:4 141:3 151:7 157:3 169:7 209:7 230:3 237:7 253:1'),
            (29,'0:3 3:2 4:2 19:2 36:1 59:2 68:1 72:1 102:1 122:1 127:1 141:1 144:1 146:1 157:1 169:1 208:1 227:1 241:1'),
            (21,'0:7 3:11 4:10 12:8 19:3 24:5 54:2 60:1 68:2 69:2 72:3 80:6 84:2 102:2 104:5 115:6 118:6 127:10 137:4 141:1 146:2 147:1 157:7 169:4 188:10 204:4 237:1 241:6'),
            (39,'0:13 3:10 4:10 12:3 19:12 21:1 24:3 36:6 43:3 59:3 60:2 68:3 78:11 79:3 115:3 127:2 141:6 151:3 157:10 169:6 188:7 204:6 227:10 241:2'),
            (42,'0:3 3:6 4:2 12:3 24:1 42:1 54:4 68:2 72:1 78:1 80:5 102:2 111:2 115:3 121:2 127:3 141:1 151:3 188:2 210:2'),
        ],[
            (1, [], 10, '0:14 3:10 4:14 12:2 15:5 24:2 35:9 36:6 38:1 49:14 54:2 59:14 68:1 76:7 79:15 80:1 96:2 104:7 115:2 127:2 137:1 141:1 201:1 204:6 220:6'),
        ]),
        (26,[
            (34,'0:42 3:60 4:27 11:9 12:9 15:22 24:9 26:2 30:1 61:26 76:6 90:2 99:25 113:18 115:13 122:4 135:5 142:33 144:19 146:7 157:3 170:30 171:3 185:18 202:16 228:8 231:18 232:19 241:26 242:9'),
            (29,'0:33 3:45 4:22 5:8 8:3 11:7 13:6 15:5 28:2 33:17 58:2 61:14 67:2 75:7 76:12 94:10 99:22 113:16 127:12 135:7 142:20 144:20 146:4 157:8 170:24 180:1 185:15 208:1 223:6 230:22 241:18 256:2 261:1'),
            (39,'0:9 1:4 3:18 4:15 5:1 12:8 24:3 30:6 41:3 61:2 67:3 79:11 94:2 99:1 104:6 115:5 127:7 142:3 143:1 157:1 185:9 188:5 192:4 202:7 210:1 221:2 230:5 241:4 242:1'),
            (28,'0:4 3:5 4:5 12:3 13:2 24:2 30:2 36:2 41:2 42:1 49:2 54:1 67:1 73:1 79:4 94:2 99:1 115:1 146:1 157:1 185:3 192:2 202:3 204:1 210:1 221:1 225:1 261:2'),
            (24,'0:30 3:56 4:45 8:2 11:2 12:29 15:13 28:14 30:25 32:3 33:3 41:15 49:2 54:12 58:16 61:18 76:5 79:27 83:3 90:11 104:13 110:4 127:15 142:10 144:33 185:30 201:4 202:21 230:26 261:4'),
            (42,'0:19 3:30 4:16 12:11 24:5 33:5 41:7 54:7 61:6 67:7 70:3 90:2 96:11 99:13 113:13 115:9 122:2 127:12 142:11 146:8 185:1 188:7 192:16 230:9 241:1 242:21'),
            (23,'0:7 1:2 3:10 4:9 12:3 33:1 41:2 49:2 67:1 70:1 76:3 79:5 99:2 104:5 113:4 115:2 127:6 185:3 188:6 192:1 221:2 241:5'),
            (30,'0:2 3:7 5:1 12:4 13:1 30:4 35:2 54:1 76:3 79:1 89:3 96:4 103:2 113:1 127:3 142:4 157:2 176:1 180:2 185:1 192:2 202:3 243:4'),
            (41,'0:2 3:2 4:2 11:1 30:1 33:1 65:1 71:2 79:3 90:1 96:1 127:2 142:1 157:2 180:1 192:1 207:1'),
            (25,'0:2 3:1 4:2 15:1 36:1 71:1 75:1 79:1 90:1 157:2 188:1 190:1 202:1 243:1'),
            (33,'3:5 4:5 9:2 12:2 24:2 30:4 33:1 49:1 61:1 75:3 77:1 79:1 99:3 127:3 185:3 188:2 197:1 243:2'),
            (20,'0:2 3:2 13:2 30:1 33:1 75:2 99:2 127:2 157:1 180:2'),
            (36,'0:2 4:1 24:2 34:2 70:1 89:1 127:2 147:2 188:2 249:2'),
            (15,'0:5 3:5 4:3 15:1 28:2 30:1 34:3 58:2 70:2 71:2 75:1 89:1 98:2 127:4 147:4 180:1 188:2 202:1 243:1'),
        ],[
            (1, [], 10, '0:4 3:6 4:6 12:2 24:4 26:1 64:2 75:2 96:1 122:6 127:6 157:6 185:1 188:5 242:4'),
        ]),
    ]),
    (29,[
        (37,[
            (43,'0:186 1:138 3:174 4:170 9:14 10:13 13:25 18:24 21:14 22:21 30:10 38:12 40:13 41:5 43:8 47:13 48:9 49:15 54:30 57:19 60:20 61:73 62:58 68:20 73:7 76:165 79:7 80:126 81:1 84:5 101:3 121:14 128:10 146:2 188:125 189:26 202:13 212:8 234:13'),
            (35,'0:908 1:312 2:364 3:786 4:854 5:92 13:146 15:2 21:60 24:113 30:37 34:100 38:146 40:223 41:258 45:38 49:249 54:146 56:22 57:101 60:267 65:209 68:296 79:167 80:193 81:92 104:422 121:93 122:33 137:60 188:565 189:94 192:73 212:4 217:92 220:7 227:115 228:160 230:117'),
            (25,'0:1000 1:366 2:219 3:772 4:816 13:173 15:43 21:228 24:9 25:286 27:57 36:81 38:173 41:204 45:10 54:184 57:195 65:147 68:53 76:399 79:362 80:123 111:11 121:121 122:23 128:133 144:113 156:96 159:197 188:258 192:363 202:360 204:34 221:172 258:228'),
            (34,'0:130 3:85 4:104 8:60 9:52 13:87 14:18 15:1 18:54 20:46 24:69 30:69 34:9 41:49 47:25 49:66 51:87 57:52 60:66 64:6 65:22 68:10 76:100 81:43 83:7 84:7 91:7 104:24 122:15 128:36 141:2 144:40 180:2 189:52 192:7 202:37 217:63'),
            (28,'0:87 1:18 2:1 3:62 4:50 13:31 15:4 18:11 19:2 24:50 30:36 34:27 38:24 42:19 45:7 49:17 54:50 60:45 68:15 69:4 73:8 74:10 79:40 84:1 106:12 111:3 128:23 137:12 144:20 188:50 201:2 204:5 212:38 217:13 226:13'),
            (39,'0:32 3:3 4:36 8:12 9:11 13:12 14:5 18:5 24:4 27:3 30:33 33:5 34:5 38:4 40:1 41:2 43:4 47:15 56:9 60:17 68:9 79:15 104:28 106:7 128:14 165:8 177:4 188:26 212:11 217:16 235:5 249:12 258:12'),
            (31,'0:306 1:122 3:278 4:208 9:94 13:153 18:55 20:15 24:137 30:78 34:60 36:8 38:164 45:125 49:75 54:192 58:15 61:216 65:31 69:28 76:234 79:17 81:51 101:71 104:1 122:55 123:15 137:13 188:193 201:12 217:94 235:55 249:28 258:13'),
            (41,'0:6 3:4 4:3 13:3 14:1 18:1 27:1 30:1 38:3 43:4 49:3 54:5 57:2 60:4 76:4 80:2 84:2 90:1 91:3 94:1 114:1 137:1 144:3 186:1 220:4 249:1'),
            (42,'0:7 3:5 4:7 5:1 9:2 18:2 20:2 27:3 30:3 43:5 47:3 54:3 57:2 60:6 80:2 84:1 111:2 121:2 128:2 144:4 188:5 204:1 212:4 217:2 232:1 243:1 258:3'),
            (26,'0:4 3:6 4:9 9:3 15:2 27:1 30:2 39:3 49:3 54:1 60:6 76:5 79:2 80:4 84:1 94:4 104:3 114:2 133:1 134:1 144:2 159:1 188:7 190:1 204:1 212:3 217:2 243:2'),
            (36,'0:6 4:6 20:4 34:1 40:2 49:1 57:3 76:4 104:2 121:1 128:2 137:2 144:2 159:3 188:2 204:2 212:2 234:3 241:1'),
            (24,'0:4 3:2 4:4 9:2 20:4 34:2 43:1 49:1 54:2 56:4 60:1 68:1 76:3 80:2 81:1 84:2 104:2 128:3 144:3 155:1 202:2 212:2'),
            (15,'0:16 3:12 4:9 13:7 18:11 19:4 38:4 49:4 56:1 60:3 76:12 91:1 128:5 137:6 144:6 155:6 176:7 188:4 192:4 204:3 212:2 220:2 234:2 243:1'),
            (30,'0:1 3:1 13:1 38:1 49:1 54:1 104:1 121:1 220:1'),
            (40,'0:4 3:4 24:3 27:1 33:1 38:2 49:2 50:2 54:2 76:1 80:2 121:3 128:2 144:1 155:1 220:3'),
            (38,'0:1 3:3 4:2 24:2 27:1 33:1 39:2 40:1 47:1 48:2 54:1 76:1 80:2 121:2 188:2 220:1'),
        ],[
            (1, [], 10, '0:23 3:23 4:19 24:22 27:4 39:4 49:23 54:11 56:7 64:4 68:23 76:3 80:26 84:7 111:1 112:3 114:7 121:23 128:26 188:7 192:5'),
        ]),
        (32,[
            (39,'0:108 1:86 3:173 4:173 12:92 18:10 21:5 30:14 38:4 43:14 59:72 60:16 64:9 67:8 68:54 71:18 78:101 79:27 81:10 83:19 84:6 96:9 104:81 108:10 116:30 118:56 127:79 142:17 147:53 159:17 163:2 188:41 192:84 199:4 202:96 217:18'),
            (35,'0:624 1:432 3:948 4:890 7:8 8:27 12:376 18:2 21:52 24:16 34:176 35:102 38:102 54:110 57:52 58:7 59:124 68:302 72:229 75:94 78:505 80:127 99:76 100:85 104:337 113:199 119:2 121:35 127:179 137:245 142:8 147:369 163:17 188:338 189:52 192:301 197:374 210:113'),
            (25,'0:2449 1:379 3:3334 4:4040 12:2551 15:9 21:1666 24:160 36:1666 38:311 54:960 59:9 64:193 68:278 76:1638 78:1656 79:877 80:868 96:927 108:1377 111:482 113:447 116:2499 137:2468 142:167 143:52 144:1355 151:268 188:880 189:289 192:2863 197:1357 201:311 202:619 203:247 204:42 231:339'),
            (43,'0:58 1:21 3:154 4:132 12:142 18:67 19:22 22:25 30:24 34:18 49:14 54:33 59:60 60:87 68:15 71:25 78:90 83:3 84:6 99:1 100:19 108:8 110:38 116:45 118:4 127:47 133:38 134:95 147:97 176:8 188:99 201:62 202:5 231:18 234:13 245:24'),
            (28,'0:13 3:14 4:12 12:7 15:5 18:7 24:5 30:5 36:2 42:1 49:5 54:8 59:3 71:2 72:4 75:1 78:9 79:2 84:1 100:3 113:3 126:1 137:5 138:1 142:5 147:7 188:3 192:6 210:14 217:6 235:1'),
            (41,'0:61 3:56 4:69 8:9 12:39 18:31 20:10 30:34 45:30 47:5 49:8 54:17 58:9 59:27 76:21 78:39 83:9 99:27 104:28 108:5 116:9 120:16 127:57 137:4 142:31 156:14 180:4 192:42 210:34 217:39 235:14 236:12'),
            (23,'0:19 3:35 4:48 9:17 12:24 20:23 24:2 49:14 59:10 78:23 81:14 83:12 84:12 99:10 100:3 104:21 113:20 116:4 121:13 127:27 133:1 134:5 137:10 147:22 188:32 192:18 210:14 217:23 231:9 232:4 249:1'),
            (24,'0:4 3:4 4:5 5:1 9:2 12:2 20:1 30:4 34:4 54:2 59:1 68:1 71:3 75:1 80:4 83:2 100:6 104:1 127:3 142:4 147:5 163:2 190:3 197:4 202:1 203:1 217:1 258:1'),
            (38,'0:4 3:6 4:4 5:1 9:2 12:2 18:3 30:3 34:1 71:1 75:4 76:2 80:4 84:3 96:2 104:2 111:1 121:1 127:2 137:4 142:1 147:5 176:5 190:3 202:7'),
            (34,'0:11 3:9 4:13 9:4 12:1 18:8 30:6 36:7 49:7 59:3 60:2 64:3 76:3 80:10 99:8 121:2 137:3 142:3 146:1 147:3 180:3 190:1 192:10 202:7 203:1 217:5 221:1 227:2 258:1'),
            (16,'0:9 3:18 4:19 9:4 12:7 18:11 30:2 49:1 76:6 79:8 83:1 96:3 99:5 121:7 127:15 142:1 147:11 158:1 159:6 188:11 192:9 197:5 217:2 227:5 230:1 235:2'),
            (36,'0:6 4:4 12:1 18:3 30:4 49:1 59:3 71:3 78:2 80:4 83:2 99:4 127:3 137:1 142:3 159:1 180:1 192:3 197:1 202:1 203:2 249:3 257:2'),
            (42,'0:2 3:2 4:2 12:1 18:2 30:1 78:1 80:1 83:1 98:1 127:2 141:1 147:1 158:1 188:1 190:1 192:1 197:1 258:2'),
            (26,'0:16 3:10 4:13 5:11 12:3 30:16 34:14 44:5 71:17 76:3 78:3 80:18 83:4 98:19 127:12 133:1 142:17 159:9 163:9 180:14 190:7 197:13 203:6 241:4 257:7'),
        ],[
            (1, [], 10, '0:746 3:695 4:847 12:254 18:1000 44:136 59:746 60:17 71:153 72:339 76:254 80:305 83:153 84:153 127:17 137:983 146:169 147:254 159:441 192:254 197:102 202:559 203:305 241:136'),
        ]),
        (39,[
            (43,'0:67 1:25 3:71 4:76 12:33 13:24 21:6 22:2 25:24 30:24 32:22 40:28 41:11 42:10 44:19 56:17 58:5 61:46 68:13 72:1 76:53 79:18 86:12 88:10 91:19 96:17 100:7 116:5 128:25 147:23 151:3 159:2 162:17 167:14 183:4 188:31 189:12 242:16'),
            (28,'0:33 1:11 3:72 4:70 12:67 13:12 15:20 24:30 28:15 30:24 32:3 40:34 41:17 42:12 44:13 59:23 61:9 62:4 67:4 78:9 79:37 84:18 88:21 100:24 116:43 128:6 147:9 177:5 188:15 192:57 202:42 210:5 212:1 217:28 237:9 242:10'),
            (38,'0:45 2:9 3:57 4:84 12:55 21:25 30:19 40:47 41:41 43:1 44:8 59:6 76:27 78:23 79:13 84:16 88:9 91:6 104:45 108:24 116:29 118:13 127:11 147:26 155:10 162:27 177:7 188:58 190:1 202:7 210:27 217:18 242:22'),
            (34,'0:13 3:8 4:10 12:5 13:2 21:6 30:2 44:4 49:7 61:2 72:1 76:1 78:8 83:6 91:4 104:8 116:3 122:3 128:12 142:6 147:2 162:4 167:2 185:2 189:2 190:4 192:3 202:2 209:2 217:3 221:7 242:2'),
            (23,'0:19 1:4 3:21 4:27 10:2 12:11 13:2 21:8 32:4 41:3 43:1 44:7 49:6 59:1 61:4 62:4 68:3 78:11 79:8 83:3 84:2 91:3 104:15 116:11 127:7 128:15 185:1 188:19 192:10 212:4 217:9 232:4'),
            (35,'0:15 3:10 4:16 5:3 12:6 13:2 28:3 30:14 40:18 43:4 44:2 68:6 71:1 78:4 79:6 83:3 86:2 89:6 91:8 104:11 124:2 142:3 159:7 162:7 188:9 190:8 198:4 210:2 211:3 217:5 221:4 242:9'),
            (25,'0:12 3:11 4:14 10:2 12:12 13:4 21:10 40:12 43:5 68:2 71:6 76:2 79:10 83:8 89:2 91:4 96:9 106:1 116:10 142:6 159:12 162:6 185:3 190:12 192:2 202:12 232:3 242:9'),
            (41,'0:5 3:4 4:4 12:3 13:3 30:4 33:2 34:2 49:2 71:2 79:1 89:1 100:6 104:1 106:1 127:7 142:1 159:1 162:2 165:1 180:2 192:3 210:1 217:3 235:2 242:2'),
            (31,'0:17 3:8 4:25 9:7 12:6 20:1 30:16 33:5 34:7 40:18 61:6 79:4 83:5 86:5 100:11 104:18 142:5 147:13 159:1 185:5 188:14 190:9 192:3 202:6 211:12 217:8 242:14 258:5'),
            (26,'0:12 3:9 4:7 5:3 12:1 13:8 25:1 30:7 43:9 52:5 60:1 79:7 89:3 91:9 96:2 104:1 127:7 147:1 159:8 188:5 190:5 202:1 210:7 211:7 217:2 232:6'),
            (36,'0:6 4:7 12:3 13:2 18:5 30:2 33:1 40:7 43:2 49:1 52:2 59:3 60:2 68:4 79:3 86:6 87:3 100:4 147:3 159:2 185:3 188:1 232:1 242:1'),
            (42,'0:7 3:2 4:5 13:1 18:2 25:2 30:5 38:1 40:4 43:1 56:3 60:1 68:3 86:1 100:3 141:1 158:2 162:1 169:2 202:1 232:4 235:2 242:3'),
            (24,'0:6 3:1 4:6 30:5 34:1 40:5 56:3 59:3 68:5 79:2 86:1 104:5 106:1 136:1 202:1 234:4'),
            (27,'0:2 4:2 18:2 40:2 56:1 72:1 79:1 86:1 159:2 188:1 211:1 242:1'),
            (15,'0:6 3:6 4:6 18:2 30:4 40:6 46:2 59:4 68:1 72:5 79:2 98:4 188:1 192:1 241:2'),
        ],[
            (1, [], 10, '0:5 3:8 4:3 12:4 13:5 18:3 33:1 40:9 52:1 76:4 84:1 88:1 89:4 96:1 104:5 122:5 157:9 188:8 217:1 242:4'),
        ]),
        (31,[
            (35,'0:79 1:17 3:63 4:79 12:21 13:19 21:23 24:1 30:5 32:11 33:14 35:2 40:62 41:21 45:18 49:20 54:14 61:21 65:30 73:15 79:42 83:7 100:5 104:33 110:21 113:17 119:7 122:4 143:21 151:2 183:4 185:8 188:19 189:36 192:18 217:1 228:33'),
            (43,'0:321 1:103 3:220 4:281 12:79 13:119 21:96 22:6 30:84 32:83 33:35 41:105 44:34 48:51 49:22 54:89 59:31 61:18 62:53 65:53 73:90 76:178 79:117 98:81 99:25 110:89 128:192 147:79 151:28 162:105 163:22 167:30 188:25 189:98 202:137 242:51'),
            (25,'0:820 1:134 3:709 4:548 12:180 13:203 21:291 24:63 31:10 32:77 33:37 35:38 40:81 41:254 45:183 54:452 65:291 76:529 79:365 96:69 97:83 104:68 110:291 113:273 118:28 122:112 128:369 142:161 143:180 156:230 189:208 192:340 201:50 202:227 242:68'),
            (28,'0:81 3:39 4:61 8:11 9:1 12:18 13:23 15:10 24:39 30:54 32:5 34:32 40:4 41:16 45:7 49:20 51:23 54:16 59:14 61:29 73:61 79:13 98:42 111:10 128:51 142:6 147:19 183:12 188:16 189:20 202:4 212:20 235:30 239:8'),
            (42,'0:76 1:10 3:65 4:65 9:12 12:12 13:12 20:18 24:18 30:16 32:22 33:10 40:25 41:15 45:20 54:35 61:38 65:9 98:5 100:36 110:12 113:23 128:13 142:23 147:24 151:2 156:5 162:26 188:32 189:7 217:23 228:56 242:44'),
            (34,'0:32 3:33 4:42 8:13 11:9 12:19 13:18 15:9 20:16 24:1 31:4 34:31 40:11 45:8 49:11 51:18 59:14 61:27 65:14 73:20 99:16 104:19 128:6 134:21 147:28 156:13 189:20 202:3 217:7 241:2 242:4'),
            (19,'0:22 3:13 4:21 10:3 12:2 13:3 28:1 30:11 33:3 49:3 54:3 59:4 65:11 73:9 79:17 98:5 104:15 113:6 128:18 136:2 147:1 188:15 189:1 217:2 261:3'),
            (12,'0:5 3:6 4:7 9:5 12:1 13:3 20:5 32:4 34:3 38:2 41:2 48:5 59:3 61:9 65:3 76:6 104:2 107:5 142:2 147:7 162:1 176:5 192:3 217:1 234:1 241:1'),
            (33,'3:4 4:5 8:1 9:1 12:3 20:1 34:4 45:5 61:2 62:2 76:1 96:1 100:1 104:1 134:3 186:1 188:4 217:1'),
            (26,'0:5 3:3 4:6 8:4 12:2 28:2 34:6 41:2 48:1 58:3 61:3 70:1 73:1 76:1 104:2 107:2 143:4 159:1 176:1 188:3 217:1 241:3 259:1'),
            (24,'0:9 3:8 4:7 20:1 28:2 32:7 34:1 40:8 41:1 54:1 58:2 59:6 69:1 73:1 74:1 100:5 104:1 143:9 194:1 219:2 231:1 244:1 258:1'),
            (30,'0:3 3:2 28:1 32:1 34:2 41:1 47:1 69:1 74:2 98:1 104:1 128:1 143:1 159:1 176:2 188:1 204:1 241:1 245:1'),
            (20,'0:3 3:2 8:1 9:1 28:1 32:2 34:2 41:1 47:2 48:1 74:4 83:1 98:2 99:1 128:1 158:1 176:3 188:1 204:2 241:2'),
            (27,'0:3 12:1 13:1 32:2 34:2 38:2 41:2 47:1 48:1 58:1 59:1 74:3 98:2 110:2 143:2 188:2 207:2 244:4'),
            (15,'0:2 3:2 4:2 19:2 38:2 59:1 76:1 143:1 155:1 188:1 219:1 241:1'),
        ],[
            (1, [], 10, '3:8 4:8 12:8 24:7 32:1 34:6 38:2 41:2 48:8 58:1 61:2 79:2 99:1 121:1 128:4 188:7 241:6'),
        ]),
        (5,[
            (41,'0:38 3:78 4:68 5:13 12:49 13:6 25:19 27:13 30:22 40:4 43:61 49:7 62:22 68:26 73:9 79:38 84:22 88:32 91:9 96:1 98:19 100:1 104:18 110:6 116:62 119:7 128:26 136:5 142:4 156:9 208:7 210:42 221:4 232:8 243:56 258:3'),
            (34,'0:251 3:379 4:271 9:36 12:113 15:13 24:10 25:8 40:134 41:108 49:97 60:8 72:227 73:21 78:27 80:46 84:21 88:129 91:118 98:21 100:18 103:21 104:82 111:108 116:129 121:140 128:50 136:58 144:154 147:21 202:68 210:140 228:39 243:152'),
            (43,'0:39 3:72 4:51 9:9 12:49 13:39 14:2 21:20 27:30 30:4 42:39 43:24 44:2 49:8 62:39 68:32 73:5 79:26 84:7 86:18 88:49 91:15 98:28 100:4 111:3 116:61 127:27 146:4 151:4 159:16 202:29 204:4 228:13 243:29'),
            (38,'0:48 3:165 4:117 12:148 13:3 14:3 21:31 25:10 27:11 40:43 41:1 43:118 73:30 79:49 84:32 88:83 94:33 96:19 98:17 104:31 111:49 116:119 119:18 127:2 136:37 144:9 155:72 208:5 210:150 223:3 230:1 243:139 258:18'),
            (35,'0:88 3:100 4:88 12:12 13:12 15:13 24:12 25:20 28:12 32:8 40:25 41:4 42:12 43:39 49:8 68:15 79:36 88:12 100:42 104:1 113:62 121:17 127:7 159:30 210:6 221:36 228:36 242:7 243:45'),
            (42,'0:138 3:175 4:191 5:29 12:2 14:13 25:58 30:25 32:109 41:27 43:26 60:55 84:9 86:3 96:14 99:67 100:32 116:62 121:3 128:144 130:3 144:86 150:18 158:9 202:2 214:5 217:22 232:171 243:114'),
            (25,'0:34 3:47 4:35 12:8 13:12 21:1 25:2 42:5 43:11 68:14 72:9 76:2 79:24 84:1 88:13 91:13 94:3 104:21 110:1 112:6 113:19 116:11 124:1 128:10 136:22 154:1 159:17 202:19 221:15 243:12'),
            (26,'0:5 3:12 4:14 12:10 30:3 33:1 34:1 41:2 43:4 49:9 60:3 73:2 79:4 80:2 84:1 88:1 94:7 99:6 104:2 116:3 127:2 133:2 134:4 210:9 212:2 217:1 243:9'),
            (36,'0:17 4:18 14:1 19:8 30:1 49:14 60:2 68:15 73:3 79:4 86:6 87:2 100:2 104:8 116:1 121:8 128:16 134:1 136:1 144:1 159:1 234:2 243:10 249:7'),
            (14,'0:13 3:13 4:13 12:2 13:1 18:1 20:2 25:1 27:1 49:13 68:10 79:2 83:1 84:1 91:1 94:2 100:5 110:1 121:8 128:15 159:2 214:1 217:1 243:12'),
            (27,'0:2 4:4 13:2 14:4 24:1 33:1 34:1 42:2 43:1 49:2 68:1 73:5 86:1 88:2 100:1 104:4 116:4 128:2 133:1 210:4 243:4'),
            (15,'0:3 3:3 4:3 20:2 30:1 49:2 68:2 72:1 79:1 103:1 128:2 136:1 210:1 243:2'),
            (24,'0:2 3:3 4:2 12:1 24:1 42:1 49:2 68:2 80:3 88:1 102:1 104:1 114:1 121:2 128:2 210:1'),
            (12,'0:6 3:6 4:6 19:3 49:1 60:1 72:5 79:1 80:1 104:3 121:3 128:5 136:1 157:5 242:4'),
            (23,'0:1 3:2 4:1 12:1 13:1 24:1 42:1 72:1 88:1 104:1 114:1 121:1 136:1 144:1 210:2'),
            (40,'0:1 3:2 12:1 24:2 40:1 42:1 76:1 80:2 88:1 89:1 121:1 157:2 202:1'),
            (21,'0:3 3:3 4:3 13:3 18:1 40:3 72:3 98:1 104:1 121:2 157:3'),
            (13,'0:2 3:3 4:2 12:1 13:3 34:3 40:3 49:3 75:1 88:1 104:3 225:1'),
        ],[
            (1, [], 10, '0:3 3:3 4:2 14:1 49:3 60:3 72:1 75:2 79:4 88:1 89:1 98:4 121:4 136:4 157:1 203:1 222:1'),
        ]),
        (18,[
            (36,'0:9 4:12 11:35 12:12 14:4 15:4 40:37 41:16 54:35 59:20 60:20 65:10 70:8 72:5 76:9 79:5 84:41 91:29 92:19 99:8 116:8 128:4 144:32 146:4 147:16 162:5 170:13 183:10 188:20 192:24 228:17 243:3'),
            (41,'0:10 4:14 11:36 12:14 40:26 41:15 49:2 54:35 58:5 59:32 60:18 65:2 72:20 79:12 84:43 91:15 92:30 98:14 116:14 127:13 128:2 133:1 142:2 144:33 146:10 162:14 170:11 183:3 185:3 192:9 220:12 228:11 243:5'),
            (35,'0:8 1:3 4:13 7:4 11:14 12:14 15:4 40:15 41:6 54:22 59:16 60:10 65:2 68:4 70:1 75:5 79:10 84:16 91:17 92:1 103:5 111:2 113:7 147:26 162:14 178:1 181:2 185:10 189:22 192:8 220:6 223:4 263:4'),
            (43,'0:2 4:1 9:3 11:1 12:1 13:1 14:2 41:1 54:7 59:4 60:4 71:2 76:4 84:7 91:3 92:3 94:2 103:1 116:1 128:5 146:7 147:1 166:1 189:8 228:1'),
            (42,'4:13 11:7 12:15 14:14 24:6 30:1 40:22 41:9 54:16 60:4 78:3 84:16 91:17 94:11 111:3 116:7 128:1 142:4 144:2 146:8 147:18 160:6 162:2 178:7 185:20 189:25 192:11 210:9 212:4 258:17'),
            (34,'0:5 4:9 11:1 12:8 15:9 24:1 41:2 59:8 60:8 76:4 78:1 84:6 91:2 92:2 116:1 128:3 144:1 146:6 147:7 162:9 170:6 183:2 185:2 189:14 192:1 194:3'),
            (23,'0:2 4:6 11:12 12:1 14:2 24:5 54:12 59:7 74:1 76:2 79:9 84:11 91:3 94:10 116:5 127:13 128:4 136:1 144:9 155:4 185:5 188:2 192:9 194:1 212:5 220:7 223:1'),
            (25,'0:2 4:3 5:1 12:1 14:1 40:3 54:2 59:1 62:1 71:1 79:3 91:1 94:3 113:1 142:2 146:2 159:2 162:4 185:2 188:3 220:2'),
            (28,'0:1 4:1 9:1 12:1 14:2 15:1 40:3 54:5 59:3 60:3 71:2 75:3 84:4 94:5 142:1 144:1 146:5 185:1 188:5 192:1'),
            (13,'0:1 12:3 54:1 59:4 84:2 91:4 127:2 142:2 146:4 162:2 180:2 188:1 192:2 197:1 210:1 220:1'),
            (40,'0:7 14:5 30:4 41:2 54:7 60:8 65:5 79:12 89:5 91:6 98:6 121:2 127:4 133:3 136:4 155:6 159:2 162:2 185:2 188:6 223:7'),
            (7,'0:3 4:1 30:1 54:2 59:2 60:3 79:1 91:1 98:2 122:1 136:1 142:2 146:2 162:3 188:1'),
            (38,'0:1 12:1 54:1 65:2 69:1 76:2 91:2 127:1 130:1 146:2 197:1 220:2'),
        ],[
            (1, [], 10, '4:6 12:20 30:12 60:17 65:12 69:6 72:2 79:20 91:6 98:10 100:4 118:2 127:3 133:10 142:7 155:8 162:8 180:14 185:8 188:3 220:3'),
        ]),
    ]),
    (30,[
        (43,[
            (39,'0:174 1:52 2:50 3:185 4:200 9:26 18:51 27:58 31:39 33:5 40:43 41:25 43:52 44:40 46:15 48:26 58:10 59:72 60:64 61:5 62:22 64:70 68:6 71:5 76:104 79:9 91:3 98:15 99:16 100:5 127:2 147:16 158:2 163:15 188:104 205:15 231:15'),
            (37,'0:86 1:54 2:18 3:90 4:100 7:10 9:6 11:7 18:23 27:13 33:4 40:1 43:4 47:1 48:14 49:1 57:10 58:3 61:41 62:19 68:7 76:85 80:60 81:10 101:9 128:10 137:14 146:3 158:9 160:5 188:64 189:10 228:8 243:3'),
            (42,'0:322 1:254 3:345 4:391 7:36 9:19 11:55 13:9 14:3 18:85 33:53 36:8 44:21 47:14 48:78 57:55 58:10 60:8 61:122 62:143 68:10 71:46 80:269 81:20 100:61 116:8 127:46 128:37 147:25 160:7 188:216 189:55 231:344 242:35 244:9'),
            (19,'0:848 1:171 2:222 3:692 4:1000 11:80 12:72 27:107 33:498 36:221 40:161 43:113 44:65 49:53 57:197 59:381 64:170 71:334 76:424 79:142 91:109 98:75 99:495 103:43 127:225 128:60 137:48 146:184 147:152 151:152 163:86 188:22 189:233 205:110 243:65'),
            (24,'0:33 1:2 2:1 3:32 4:100 7:38 9:44 12:23 21:9 32:30 34:31 41:16 44:16 46:30 48:39 58:32 59:38 62:13 68:19 71:30 76:7 77:29 79:24 91:20 108:68 116:5 121:1 158:7 161:30 194:20 200:26 202:2'),
            (41,'0:139 1:41 2:22 3:78 4:110 6:55 11:42 12:20 13:90 32:66 34:71 38:18 46:78 48:58 58:56 59:24 61:25 62:19 68:61 71:14 76:106 77:3 98:37 108:86 110:37 127:14 137:72 161:6 163:19 176:54 200:47 234:7 244:36'),
            (35,'0:52 1:18 2:9 3:63 4:73 7:35 9:48 13:27 27:9 44:2 46:20 48:43 58:12 59:26 60:16 62:22 68:5 72:4 75:72 77:4 79:2 81:36 83:2 91:34 103:12 110:27 121:39 158:8 176:13 188:22 189:27 194:8 206:10 214:12'),
            (33,'1:6 2:7 3:19 4:40 9:33 13:6 14:15 18:7 27:12 34:8 36:9 46:10 48:25 59:8 62:17 71:16 76:30 77:19 91:5 108:13 110:2 111:2 118:4 121:11 163:1 176:4 188:19 189:16 194:1 205:13 243:6 244:4'),
            (34,'0:47 3:17 4:58 7:34 9:13 27:20 31:7 34:18 41:13 46:12 58:22 59:18 64:7 68:9 70:2 75:15 76:9 77:13 81:9 103:5 108:35 116:19 121:15 147:20 157:9 161:9 170:2 189:8 194:18 205:8'),
            (36,'0:6 4:6 9:3 28:1 32:1 36:1 46:2 48:1 59:3 70:3 76:6 77:2 87:1 93:7 103:1 137:5 158:6 161:2 176:3 188:1 205:8 236:5'),
            (28,'0:10 3:9 4:9 7:1 9:5 32:3 36:4 42:2 46:2 48:4 59:6 62:1 67:1 71:3 74:6 75:2 77:1 79:6 81:5 93:9 98:4 158:8 176:5 188:4 195:1 205:6 223:2 259:2 264:1'),
            (23,'0:12 3:14 4:13 9:4 13:1 28:8 36:2 44:2 48:4 58:7 59:5 68:1 70:2 76:9 79:2 93:4 98:2 107:2 121:6 123:5 127:10 143:10 176:3 188:1 194:3 195:1'),
            (26,'0:6 3:3 4:6 7:2 28:2 34:3 46:1 64:1 71:3 75:1 79:2 93:1 103:1 127:2 158:5 161:1 188:2 190:3 202:2 243:1 259:2'),
            (32,'0:12 3:7 4:7 18:8 38:5 43:1 46:5 58:1 59:9 68:4 71:2 74:5 75:1 79:2 80:1 98:1 107:3 121:4 129:5 158:7 161:2 202:5 205:2 234:3'),
            (27,'0:5 4:4 34:4 40:3 65:1 68:1 69:1 75:1 98:1 107:4 121:1 129:1 143:1 158:4 161:4 188:1 194:1 205:1 243:4'),
            (12,'0:2 3:2 4:1 28:1 34:2 40:2 46:1 58:1 69:1 103:1 157:1 170:1 243:1'),
            (38,'3:1 4:2 9:2 46:2 59:1 71:1 75:1 96:2 121:2 188:1 202:1 205:1'),
        ],[
            (1, [], 10, '3:2 4:2 9:2 21:1 28:1 58:2 62:2 68:2 77:1 124:1 157:2 242:1'),
        ]),
        (34,[
            (35,'0:90 2:23 3:80 4:82 8:20 11:10 13:18 15:51 24:40 27:1 40:17 41:11 45:1 49:20 50:18 59:29 64:22 75:28 77:3 81:10 91:7 122:18 156:55 182:3 185:4 189:5 190:15 192:16 208:5 210:35 221:34 228:16 242:4 243:18'),
            (28,'0:58 2:4 3:41 4:53 8:13 11:1 12:1 13:7 15:34 24:7 27:19 30:6 31:9 34:6 36:5 40:3 47:2 49:1 50:7 57:2 59:19 60:13 61:3 64:16 73:10 75:28 128:4 144:15 156:32 189:17 192:14 205:4 210:9 217:2 221:2 241:12 242:3'),
            (25,'0:93 1:8 3:47 4:93 8:36 11:7 15:10 27:20 36:15 40:21 59:30 64:29 76:48 91:37 108:25 113:4 122:41 135:2 142:7 144:30 156:48 157:10 162:2 180:7 183:2 185:6 189:7 190:8 192:30 202:4 205:10 220:3 231:20 241:30 243:10 256:10'),
            (24,'0:63 1:17 3:72 4:100 8:26 9:26 11:12 15:1 20:1 24:29 34:7 40:14 45:20 49:11 58:12 59:39 61:11 64:50 65:1 76:25 81:25 91:52 122:21 134:16 144:5 156:46 162:1 185:15 190:21 202:6 210:43 218:6 231:17'),
            (37,'0:36 1:10 3:20 4:31 8:13 13:5 15:2 18:6 24:1 27:12 34:4 36:3 40:7 49:8 50:1 51:4 57:6 60:4 64:10 76:21 91:4 122:8 146:2 156:16 189:12 190:1 192:11 205:8 220:3 228:2 241:14 243:5'),
            (29,'0:50 3:50 4:22 9:10 13:33 15:35 18:13 19:1 27:4 36:4 39:1 49:14 50:33 58:5 59:6 61:3 64:14 71:4 99:7 113:1 122:9 134:5 142:5 146:4 156:41 162:6 180:5 185:5 210:41 221:2 231:40 243:9 256:10'),
            (39,'0:11 3:9 4:21 8:4 9:1 12:7 14:4 24:6 30:3 40:13 41:1 49:8 59:10 71:1 83:3 91:10 99:8 120:5 122:5 131:2 142:3 147:13 163:3 189:5 192:5 208:5 210:2 217:10 231:6 241:11'),
            (23,'0:8 3:13 4:20 8:4 11:2 12:10 24:2 36:3 41:1 49:2 59:10 91:12 99:5 120:8 128:4 134:7 147:12 156:6 189:2 192:5 204:2 210:7 217:5 231:5 241:5 242:2'),
            (41,'0:4 3:3 4:4 5:1 12:2 24:2 30:3 34:3 40:3 75:1 80:2 99:3 142:3 156:4 163:4 180:3 210:3 217:3 241:1 242:2 243:2 256:1'),
            (42,'0:1 3:2 4:2 9:2 18:1 65:1 75:2 90:1 99:1 122:1 142:1 147:1 151:2 180:1 190:1 192:1 202:2 243:2'),
            (31,'0:8 3:6 4:12 9:3 11:1 18:2 24:6 30:4 34:6 40:4 49:1 59:4 64:5 65:6 99:4 134:4 147:4 156:2 190:6 192:1 202:8 241:1 242:1'),
            (32,'0:2 3:2 4:4 9:2 18:1 24:1 49:1 59:2 60:1 75:1 80:1 90:1 122:2 137:1 146:1 147:2 163:2 202:3 217:2 221:1'),
            (27,'0:4 4:4 12:1 24:1 27:1 40:4 49:4 57:1 86:2 88:1 91:3 122:2 142:1 147:1 162:2 190:2 220:3 221:1 243:4'),
            (38,'0:4 3:3 4:2 27:1 40:1 57:1 75:4 90:3 122:1 136:1 142:2 146:3 156:1 170:2 210:3 243:1'),
        ],[
            (1, [], 10, '0:331 3:362 4:346 12:69 24:69 40:362 49:277 57:38 70:15 72:8 75:123 90:192 99:138 122:208 142:38 146:69 157:54 162:38 180:54 185:69 189:38 192:162 202:38 221:185 243:331'),
        ]),
        (25,[
            (39,'0:94 2:18 3:64 4:100 5:6 8:31 15:42 27:33 33:13 43:14 46:16 58:6 59:30 62:11 64:27 71:18 79:25 91:19 122:8 128:13 155:47 158:19 162:5 185:6 188:26 190:9 192:18 205:15 207:3 208:1 220:16 231:39 241:13 256:7'),
            (28,'0:89 3:67 4:100 8:13 11:11 15:48 24:21 27:16 28:11 33:33 36:20 40:19 48:2 57:20 59:28 62:16 64:23 71:23 75:26 79:25 96:5 113:19 144:35 153:22 155:17 158:5 185:5 188:5 192:31 205:8 220:29 241:18 256:5'),
            (35,'0:51 3:53 4:47 5:2 8:7 11:7 13:13 15:28 24:9 27:19 33:6 40:14 43:10 45:16 53:10 57:3 58:9 59:12 62:7 64:8 75:24 79:20 110:2 113:20 122:6 155:21 158:2 160:2 176:2 188:6 192:8 197:9 220:5 221:23 256:2'),
            (37,'0:70 1:7 3:71 4:82 5:28 8:11 11:2 13:18 15:26 27:15 33:10 36:17 38:11 45:35 53:7 54:11 57:25 58:30 64:7 76:68 79:3 91:24 122:34 128:28 144:5 155:36 158:17 188:21 190:2 192:1 197:30 207:2 220:25 241:26 243:5'),
            (42,'0:180 3:85 4:195 5:9 8:80 11:11 13:5 27:55 28:11 40:25 45:16 54:5 57:54 58:9 64:9 80:1 91:61 110:5 113:31 122:49 128:35 144:21 155:50 158:81 188:74 190:47 197:20 231:191 237:35 241:104 243:8 256:9 261:60'),
            (24,'0:55 3:89 4:100 8:7 11:11 12:33 15:67 24:10 27:13 28:8 33:18 41:12 58:36 59:41 62:29 65:4 68:8 71:19 76:36 79:23 91:2 122:13 128:12 135:2 144:77 155:10 158:13 190:11 197:45 202:8'),
            (32,'0:84 3:55 4:92 11:15 15:60 24:40 36:14 43:18 53:8 59:53 64:27 71:18 76:1 79:43 113:17 116:16 122:7 126:8 153:3 155:47 158:17 163:23 188:1 197:16 207:33 208:12 220:12 221:41 241:29'),
            (23,'0:93 3:87 4:54 8:11 11:7 13:46 15:44 27:32 33:21 36:2 48:7 53:40 62:36 76:89 79:11 91:9 93:7 110:7 113:18 128:27 135:16 144:37 155:37 176:7 188:35 192:11 207:3 208:3 220:10 221:1 241:5'),
            (27,'0:24 4:28 5:6 15:10 33:11 35:2 40:17 65:11 75:13 79:8 86:5 93:4 96:6 110:2 124:1 142:1 155:11 158:19 162:13 180:2 188:4 190:11 207:13 220:3 221:4 237:2 243:19 261:2'),
            (33,'3:12 4:12 5:1 11:11 21:1 40:9 75:9 96:10 113:2 118:2 122:6 135:3 146:4 157:6 192:1 202:1 221:1 230:2 241:1 243:7'),
            (41,'0:3 3:5 11:3 13:5 33:2 40:5 59:1 75:5 89:5 93:3 96:3 115:1 142:1 144:1 157:4 162:1 180:1 207:1 221:1'),
            (12,'0:3 3:3 4:2 28:2 40:3 58:1 70:1 75:2 93:1 122:2 146:2 157:1 180:1 241:1'),
            (26,'0:8 3:6 4:8 5:2 7:4 13:2 15:3 75:8 89:2 97:2 103:2 113:2 122:4 135:2 144:2 157:6 188:10 205:4 220:1 221:1 243:6 260:1'),
            (38,'0:4 3:4 4:6 5:2 15:2 27:1 33:1 40:4 59:1 75:3 96:1 121:3 144:2 151:1 155:3 162:2 188:2 205:2 220:2 241:4'),
            (20,'0:5 3:6 5:1 13:5 33:1 35:1 40:5 43:1 68:2 75:4 93:2 96:1 103:1 121:2 155:3 157:3 180:6 202:1 243:1'),
            (36,'0:2 4:1 5:1 21:1 38:1 59:1 68:1 75:1 87:1 89:2 96:1 121:1 141:2 143:1 157:2 162:2 205:2 243:2'),
            (1,'0:10 3:10 4:8 33:4 38:8 58:5 59:5 64:1 68:4 75:5 89:2 113:2 121:4 141:2 143:2 144:1 155:3 157:1 243:5'),
        ],[
            (1, [], 10, '3:5 4:4 5:8 7:1 13:2 15:3 21:3 28:6 38:3 64:3 68:3 69:2 93:2 96:8 103:6 144:3 157:5 162:2 180:4 188:2 205:3'),
        ]),
        (42,[
            (35,'0:39 1:7 3:40 4:48 9:9 18:20 19:2 24:16 27:2 33:11 45:21 47:3 56:1 57:2 60:3 61:12 64:4 68:7 71:7 75:9 81:6 122:6 124:2 127:32 153:9 158:9 160:15 185:5 188:19 192:6 206:1 212:8 217:4 228:10'),
            (36,'0:87 1:17 4:100 8:5 9:13 18:42 20:3 24:32 30:7 33:25 36:2 47:6 58:4 60:2 61:28 64:8 68:8 73:26 75:15 77:13 81:3 101:6 122:7 127:64 144:26 153:17 158:28 160:41 188:55 212:20 228:1 231:21 241:3 249:74'),
            (41,'0:53 1:2 3:54 4:60 5:7 8:6 18:21 24:11 28:7 30:2 33:32 41:4 45:29 61:9 64:7 71:13 98:3 101:4 106:3 124:1 127:42 128:4 153:10 155:7 158:10 160:24 185:4 192:18 217:3 220:18 258:18 261:3'),
            (38,'0:18 3:23 4:36 9:18 18:12 24:20 29:2 40:4 48:6 75:9 81:15 93:3 96:1 113:9 122:10 127:13 133:1 144:7 146:2 155:9 160:11 182:7 188:12 190:6 205:5 210:5 212:13 218:2 220:5 228:6 241:1'),
            (39,'0:40 3:42 4:60 9:20 18:31 24:19 33:1 36:18 44:33 56:14 60:4 61:15 64:18 81:10 93:10 122:11 124:7 127:9 128:13 152:13 155:2 158:12 185:18 188:27 192:2 205:1 218:3 231:18 232:22'),
            (31,'0:7 3:8 4:10 9:3 18:4 24:2 36:1 45:3 61:3 64:2 81:3 101:1 106:1 113:2 122:2 128:3 133:1 152:1 158:4 160:2 185:2 188:5 205:1 212:1 228:1 231:6 261:2'),
            (26,'0:15 3:13 4:16 9:1 27:7 30:2 33:3 36:1 60:10 64:1 75:1 80:3 116:1 127:5 144:7 146:1 152:3 158:1 188:9 191:3 192:4 212:2 232:11 243:3 261:9'),
            (37,'0:11 3:8 4:12 9:1 18:5 19:1 20:2 27:4 36:4 56:4 60:1 68:3 80:6 121:1 124:3 128:7 144:5 155:6 185:1 188:3 192:2 193:1 232:9'),
            (29,'0:5 3:4 4:6 13:1 14:2 18:2 19:2 27:3 33:1 42:1 56:3 68:2 75:3 80:1 124:2 127:6 144:4 151:1 155:2 178:1 185:1 193:2 210:1 231:1 235:1'),
            (21,'0:6 3:5 4:7 14:1 19:2 24:1 56:2 68:4 71:3 80:4 91:3 116:1 127:3 128:4 144:1 151:1 155:4 188:2 192:3 235:1'),
            (28,'0:1 3:2 4:2 5:1 24:1 68:1 75:1 78:2 116:1 124:1 128:2 151:1 188:1'),
            (23,'0:2 3:2 4:1 27:1 111:1 121:1 127:2 144:1 152:1 178:1 188:1 231:2 242:1'),
            (32,'0:2 3:3 4:2 5:1 18:1 75:3 78:2 80:1 100:1 116:1 124:1 127:3 158:1 178:1 188:2'),
            (12,'0:2 3:2 4:1 33:1 40:2 75:2 91:1 111:1 152:1 158:1 178:1 242:2'),
            (16,'0:3 3:3 4:3 24:1 40:2 68:2 75:1 91:1 100:1 121:2 144:3 188:3 210:1'),
            (14,'0:4 3:5 4:5 5:2 29:1 40:6 56:1 68:6 80:4 84:1 91:2 100:2 116:2 121:1 151:1 152:2 172:1 188:4 242:2'),
        ],[
            (1, [], 10, '0:4 4:5 5:1 22:1 29:3 43:5 58:1 71:4 86:2 100:3 121:2 158:2 162:3 181:1 203:3 210:2 230:1 242:5'),
        ]),
        (28,[
            (35,'0:32 3:25 4:35 8:11 9:2 11:3 13:1 15:22 24:14 30:3 33:5 40:1 48:1 49:5 54:1 59:17 60:4 61:3 64:11 73:10 75:4 79:10 80:2 113:6 155:18 158:2 185:4 188:5 192:2 193:4 207:2 210:9 220:10 223:1 243:12'),
            (39,'0:83 2:12 3:73 4:77 8:22 9:16 13:23 14:2 15:48 24:18 27:16 30:9 33:13 40:8 42:5 49:15 50:18 59:23 61:1 64:34 71:18 75:26 79:31 86:1 93:17 155:64 178:5 185:17 188:3 191:2 192:32 205:24 210:32 212:2 220:19'),
            (24,'0:177 3:164 4:177 8:11 9:16 11:7 15:126 24:74 33:43 34:31 40:20 42:17 49:36 54:23 59:89 60:27 61:53 64:60 70:6 71:52 73:36 74:17 75:3 79:40 137:10 144:100 155:63 185:23 202:33 210:55 212:25'),
            (32,'0:191 3:129 4:184 8:55 11:9 15:113 24:87 30:12 34:38 42:16 48:9 49:32 54:16 57:30 59:90 60:50 64:78 71:57 72:24 79:40 80:9 113:37 126:16 144:23 146:6 155:80 188:39 192:7 193:9 205:12 207:30 220:42 241:44'),
            (41,'0:23 1:8 3:10 4:24 8:8 11:1 27:6 33:16 40:7 49:4 59:14 61:8 64:1 65:3 73:14 79:6 98:10 128:1 146:12 192:9 220:4 221:1 234:2 236:1 241:1'),
            (23,'0:55 3:38 4:47 9:1 11:5 13:13 15:34 24:26 33:21 36:10 42:7 49:5 59:36 61:37 73:22 79:11 88:2 113:5 128:8 144:29 147:5 151:3 155:12 170:10 188:9 212:11 220:22 225:6 234:1 241:1'),
            (5,'0:8 3:8 4:10 9:4 13:2 30:2 33:7 40:8 49:2 61:2 65:2 73:1 75:9 86:2 89:2 93:2 96:4 98:3 101:3 146:1 155:1 158:5 202:1 205:1 243:8'),
            (36,'0:15 4:9 5:3 13:6 15:10 18:2 33:3 34:2 36:2 40:4 50:6 57:6 59:6 61:10 65:7 70:2 73:2 75:7 86:9 96:3 142:1 146:12 158:6 170:4 188:14 205:2'),
            (27,'0:17 4:13 5:2 9:5 13:11 15:4 18:11 34:3 36:8 40:8 50:11 61:1 65:7 75:17 86:5 96:7 113:6 147:1 155:4 158:13 160:1 188:16 191:17 193:2 205:2 236:4 243:7'),
            (33,'3:1 4:1 7:1 11:2 13:1 18:1 34:1 40:1 75:1 96:1 146:1 157:1 170:1 185:1 191:1 223:1'),
            (12,'0:2 3:4 4:1 11:2 15:1 18:1 28:1 29:1 40:3 61:1 70:3 75:1 93:1 146:3 170:3 182:2 193:3'),
        ],[
            (1, [], 10, '0:15 3:6 7:8 13:7 15:7 18:1 29:7 50:7 59:7 65:1 70:8 73:2 75:1 98:4 101:3 144:8 169:4 170:3 188:15 193:12 205:7 220:3'),
        ]),
        (37,[
            (39,'0:99 2:13 3:66 4:72 8:26 10:28 13:28 15:25 20:31 27:43 30:2 34:18 39:1 40:5 43:21 56:5 60:28 64:21 76:79 79:3 91:2 122:9 128:21 155:30 158:27 177:26 180:1 185:1 188:41 190:25 207:5 234:8'),
            (35,'0:75 2:2 3:60 4:74 8:6 13:26 15:43 20:39 24:19 34:13 38:12 39:25 45:20 49:21 50:14 54:12 57:15 58:25 60:22 64:9 65:13 79:24 80:20 122:4 134:15 155:34 158:23 188:34 197:10 207:23 212:19 220:17 228:42 249:2'),
            (5,'0:86 3:82 4:100 9:14 15:25 18:36 24:26 27:13 33:24 36:3 49:26 60:7 61:29 64:4 76:74 81:6 122:15 128:14 137:44 144:51 155:6 158:17 197:14 202:16 205:16 207:2 212:6 220:16 236:8 241:18 243:13'),
            (36,'0:84 1:5 2:1 4:57 8:28 11:16 13:43 15:50 18:3 20:25 24:1 36:3 38:14 50:29 54:14 57:51 60:1 61:37 65:5 76:95 79:5 91:15 144:25 146:7 155:6 158:55 188:47 192:3 197:16 236:16 241:3 249:49'),
            (29,'0:25 3:13 4:13 8:13 11:11 13:23 15:16 18:3 20:11 27:6 34:6 36:7 45:3 49:5 50:23 56:11 58:11 60:1 61:3 76:25 144:10 155:10 158:7 185:1 190:10 197:10 207:2 212:3 220:8'),
            (40,'0:5 3:4 10:1 11:1 15:1 30:1 38:5 45:2 49:1 54:6 58:1 60:1 76:2 79:3 91:4 106:1 155:1 188:2 192:3 212:2 217:1 220:1'),
            (6,'0:26 3:25 4:29 9:3 11:1 13:7 15:3 20:2 24:2 30:1 33:1 34:1 54:1 58:4 64:4 76:23 79:7 80:1 91:22 133:1 137:22 141:1 144:7 158:22 188:23 190:1 216:4 234:5'),
            (41,'0:4 2:3 3:4 4:3 8:1 13:3 20:2 24:2 28:1 37:1 38:2 39:1 48:1 49:2 54:3 60:4 65:1 69:1 76:4 91:1 137:1 197:1 201:2 207:2'),
            (26,'0:4 3:3 4:7 11:1 13:4 15:3 24:3 27:1 30:2 36:2 39:2 47:3 48:2 60:4 76:4 122:1 188:3 190:1 201:2 203:2 212:2 216:1'),
            (16,'0:3 2:4 3:3 4:2 5:1 24:2 40:3 54:2 60:3 69:1 76:2 111:1 128:1 188:4 216:1'),
            (31,'0:12 2:7 3:6 4:10 11:4 13:8 20:7 22:4 36:2 45:1 49:4 54:6 58:4 76:7 111:6 121:2 137:14 158:4 188:6 192:2 197:3 203:9 212:8 216:1'),
            (33,'2:4 3:4 4:5 13:1 20:2 27:6 30:2 39:8 45:2 54:1 56:1 60:7 76:7 80:1 84:3 172:1 188:3 192:1 197:5 204:3 212:1'),
            (24,'0:8 4:5 7:1 22:1 27:4 36:3 54:1 56:4 58:4 68:1 76:3 80:2 81:6 111:3 114:8 137:4 172:2 201:2 203:4 212:4'),
            (38,'0:3 3:1 13:2 18:1 22:1 38:2 47:1 54:2 56:2 76:1 111:1 114:2 137:1 161:1 176:1 188:3 212:1'),
        ],[
            (1, [], 10, '0:5 3:1 4:3 13:1 18:1 27:4 36:4 38:1 49:1 58:1 60:4 69:1 76:4 80:1 81:3 114:4 180:2 188:1 204:4'),
        ]),
        (19,[
            (35,'0:23 3:22 4:30 12:7 18:1 20:8 24:2 33:8 44:2 45:1 49:11 59:14 64:8 71:6 73:8 79:5 98:8 99:5 100:5 113:7 122:5 127:23 134:7 147:7 155:2 162:6 163:1 188:9 212:1 243:7'),
            (39,'0:30 3:29 4:33 12:6 13:3 18:14 24:4 33:18 44:17 49:2 59:7 64:5 71:3 76:22 79:5 91:4 99:13 127:32 128:4 147:6 155:11 162:2 163:5 165:3 185:6 188:6 190:7'),
            (32,'0:12 2:1 3:12 4:15 11:3 18:6 24:4 45:5 49:4 57:1 59:5 64:4 71:4 76:5 79:1 99:4 122:7 127:14 147:3 155:2 163:1 188:5 217:2 234:1 261:1'),
            (38,'0:20 3:25 4:36 5:1 11:10 12:5 18:10 20:1 24:2 33:17 45:10 59:15 71:6 73:11 76:10 79:10 96:12 98:11 122:9 127:36 147:16 151:4 155:6 162:7 188:3 212:4'),
            (41,'0:23 3:16 4:18 10:1 11:1 13:6 30:5 33:12 45:5 49:6 50:5 59:9 64:8 71:1 73:8 76:8 79:2 91:7 98:8 99:9 127:14 128:10 144:1 155:6 162:8 180:1 185:1 243:2'),
            (36,'0:18 4:20 12:2 15:1 20:10 24:1 49:13 59:4 64:7 73:9 79:3 99:8 122:9 127:12 128:6 134:1 144:4 147:2 162:9 185:1 188:6 205:2 212:2 243:4 249:9'),
            (24,'0:50 3:42 4:60 11:10 24:6 33:31 44:28 49:19 59:10 64:18 71:10 76:27 79:4 91:21 100:32 113:3 122:5 127:39 128:18 133:2 147:10 162:14 185:8 190:18 212:5'),
            (26,'0:13 3:13 4:12 11:1 12:1 13:3 15:4 24:3 49:7 50:3 64:3 71:3 76:6 98:8 113:6 122:5 127:9 133:1 147:2 162:1 185:1 188:7 190:2 212:1 242:1 243:6'),
            (23,'0:9 3:5 4:9 11:1 13:1 19:4 24:2 33:2 50:1 59:7 73:5 76:3 98:3 121:4 127:5 128:5 144:5 147:1 151:1 155:3 188:1 212:2 234:3'),
            (12,'0:6 3:5 4:6 18:4 24:2 30:1 33:1 40:3 59:3 64:3 75:3 127:3 155:5 162:1 190:1 243:3'),
            (27,'0:3 4:3 18:1 33:1 40:2 49:1 59:2 64:1 65:1 73:1 86:2 98:2 121:1 127:1 144:2 188:1'),
            (33,'3:3 4:3 11:3 29:1 40:3 71:1 75:2 96:2 98:1 121:2 144:1 151:1 243:2'),
            (20,'0:4 3:5 12:1 13:5 30:3 33:2 43:1 49:1 75:4 98:5 127:4 151:1 180:5 202:1'),
            (15,'0:3 3:3 4:1 13:1 18:2 38:1 59:1 71:1 75:2 89:2 98:1 113:1 127:1 141:1 144:2 188:2'),
            (14,'0:1 3:2 4:2 12:1 33:2 38:1 59:2 64:1 98:2 127:1 144:1 151:1'),
            (3,'0:3 4:3 24:3 33:1 49:2 71:1 75:1 80:2 121:2 144:1 162:3 205:3 223:1'),
            (22,'4:1 10:1 24:1 42:1 75:1 121:1 133:1 162:1 205:1'),
            (4,'0:3 3:3 4:1 5:3 11:1 12:1 13:2 38:2 39:1 42:2 50:2 63:1 71:1 121:3'),
            (5,'0:2 1:1 3:2 5:1 10:2 12:2 29:1 39:2 89:2 138:2'),
        ],[
            (1, [], 10, '0:2 1:1 4:2 5:1 10:2 11:2 12:2 29:1 39:2 162:2 190:2'),
        ]),
        (2,[
            (39,'0:4 3:8 4:11 9:11 24:4 28:2 48:4 58:5 59:4 61:1 69:4 75:4 76:1 77:1 79:6 96:3 107:5 127:4 155:4 158:6 162:1 177:4 188:1 210:10 212:3 218:1 221:1 234:3 241:5'),
            (35,'0:2 3:13 4:9 9:16 13:4 24:4 28:9 40:1 48:10 58:2 59:4 61:3 69:5 75:10 77:5 79:4 98:1 110:4 134:1 155:4 158:3 163:1 176:9 190:1 210:14 220:3 234:4 243:1'),
            (23,'3:3 4:2 9:4 13:1 24:1 28:2 48:3 58:1 59:1 61:1 69:1 76:2 77:1 79:1 110:1 155:1 176:2 210:3 220:1 234:1'),
            (26,'0:13 3:7 4:11 9:7 24:1 28:5 48:1 65:8 75:8 77:2 79:9 96:4 103:4 107:6 127:4 142:8 147:1 158:18 162:4 176:9 190:7 210:16 228:3 236:1 241:7'),
            (32,'0:9 3:12 4:14 9:11 24:6 58:2 59:9 68:3 69:6 71:3 75:7 79:4 96:7 103:2 107:5 127:7 137:2 147:2 155:4 158:14 176:6 190:2 197:3 210:9 234:8 241:6'),
            (41,'0:11 3:5 4:11 5:1 24:3 40:9 46:1 57:3 59:7 73:3 75:4 96:1 98:1 100:4 107:1 127:2 141:1 155:3 158:8 162:1 170:1 210:1 220:5 234:6 241:5'),
            (29,'0:7 3:6 4:14 9:8 28:5 57:1 58:1 59:4 69:1 75:11 96:8 103:2 127:7 155:1 158:14 170:1 190:8 194:2 210:6 220:1 234:9 241:6'),
            (24,'0:8 3:9 4:12 9:3 12:1 24:11 40:9 59:10 68:9 71:1 77:3 79:2 147:4 155:8 190:2 210:3 217:1 234:3'),
            (33,'3:4 4:3 9:4 24:1 48:1 61:2 75:3 96:2 111:1 155:1 158:2 176:1 188:2 194:1 197:1 243:4'),
            (31,'0:6 3:4 4:4 24:1 28:2 40:6 59:1 65:1 74:2 75:2 79:3 89:1 98:2 110:1 147:1 158:5 176:1 188:4 241:2'),
            (27,'0:7 4:4 24:1 28:3 40:6 43:1 57:2 59:1 60:1 79:3 86:5 111:3 155:1 158:6 176:3 220:7 234:2 243:2'),
            (15,'0:6 3:6 4:2 28:1 40:4 41:1 43:1 46:2 58:2 68:4 75:2 103:1 111:4 155:4 176:4 210:2 241:4'),
            (21,'0:2 3:1 4:1 24:2 40:2 54:1 69:1 80:2 87:1 157:2 188:1 220:1'),
            (17,'3:1 9:1 59:1 75:1 79:1 88:1 111:1 157:1 210:1'),
            (36,'0:1 4:1 25:1 40:1 49:1 75:1 79:1 87:1 188:1'),
            (22,'3:2 40:1 43:1 49:2 59:2 75:1 79:2 88:2 111:2 202:1 220:1'),
        ],[
            (1, [], 10, '0:1 3:1 4:1 5:1 9:1 11:1 12:1 49:1 78:1 202:1'),
        ]),
    ]),
    (31,[
        (43,[
            (37,'0:94 1:50 2:11 3:82 4:73 7:5 10:9 13:20 14:6 18:8 25:6 27:27 34:11 40:22 42:9 43:14 49:11 52:2 54:9 57:13 60:62 68:25 73:3 76:71 79:4 80:25 84:6 86:2 94:6 101:2 111:2 121:14 146:18 159:1 169:17 188:58 189:1 228:2 243:13'),
            (32,'0:171 1:112 2:15 3:160 4:178 7:16 12:11 14:17 18:33 21:11 43:48 46:1 54:3 57:16 59:56 60:121 68:43 72:35 76:110 79:18 80:144 84:6 98:11 103:7 108:10 111:16 116:28 127:24 146:20 151:22 169:19 188:106 200:9 202:1 204:14'),
            (41,'0:11 1:4 2:2 3:12 4:9 11:4 12:3 13:8 27:7 32:3 33:2 40:4 42:5 49:3 57:5 60:2 62:1 68:8 76:4 79:2 88:6 97:1 98:5 110:1 116:7 127:5 146:2 162:6 167:3 200:3 201:1 232:3 243:3'),
            (39,'0:45 1:10 2:15 3:43 4:32 12:6 13:28 14:9 25:5 27:19 32:11 33:6 40:20 42:15 43:4 46:17 49:3 52:11 56:6 59:8 60:10 68:21 76:31 88:15 91:3 99:19 100:4 116:15 127:11 162:8 167:2 188:13 191:11 202:3 232:2'),
            (42,'0:179 1:104 2:9 3:144 4:114 7:22 13:51 14:21 27:64 32:21 33:8 42:51 44:1 54:55 57:49 60:84 62:8 68:58 84:7 86:7 94:4 111:28 116:17 121:38 127:21 128:2 146:56 151:14 178:31 188:40 189:25 202:54 228:95 232:47 243:83'),
            (35,'0:359 1:178 2:68 3:309 4:314 12:41 13:12 25:24 27:78 32:42 35:43 40:63 49:59 57:20 59:126 68:131 72:157 73:71 79:119 80:47 84:10 88:31 91:8 103:91 111:21 121:61 127:159 143:41 159:53 162:81 167:55 188:27 189:91 200:110 243:113'),
            (36,'0:21 4:32 9:3 11:3 13:9 14:21 19:2 25:12 27:16 32:10 34:9 36:18 42:6 49:5 57:23 59:2 60:3 68:19 73:3 76:26 84:7 87:2 88:6 94:14 110:3 116:13 127:8 134:13 146:30 170:10 188:10 200:1 204:17 243:9'),
            (34,'0:39 1:14 2:9 3:32 4:42 9:5 13:2 14:4 25:17 27:6 34:10 36:11 40:1 56:10 59:2 60:10 62:10 68:9 73:6 76:33 80:14 98:8 111:3 116:9 121:6 128:7 133:9 146:16 166:2 169:3 189:31 243:7'),
            (29,'0:17 2:3 3:24 4:25 11:9 13:23 14:22 27:3 33:14 36:2 42:16 44:7 48:3 49:1 53:7 56:15 59:15 60:2 68:16 72:8 73:6 76:18 88:14 94:31 96:14 98:1 127:30 146:15 159:19 169:2 200:8 205:3'),
            (25,'0:13 3:15 4:10 12:9 13:13 14:8 27:7 41:7 42:13 54:9 56:3 59:2 62:9 68:5 76:16 79:2 84:7 88:10 91:13 94:6 103:1 107:2 116:11 128:10 146:14 159:5 176:1 188:15 203:10 243:1'),
            (26,'0:9 3:11 4:13 9:8 12:2 27:6 30:8 44:4 49:6 54:7 60:11 73:9 76:7 79:7 80:3 84:7 91:1 94:11 98:2 127:8 133:4 146:1 159:1 188:13 202:1 212:2 243:5'),
            (24,'0:6 3:2 4:7 9:1 12:1 20:3 30:3 32:2 40:2 43:1 54:1 59:7 73:6 76:1 80:1 84:1 100:5 127:3 147:2 151:1 159:2 200:2 234:5'),
            (19,'0:10 3:12 4:13 12:5 13:2 14:3 18:5 19:3 42:2 49:5 54:5 59:4 72:2 73:4 76:7 79:2 84:3 98:7 103:3 116:7 121:3 127:5 128:11 147:1 151:5 188:10 204:2 243:13'),
            (28,'0:6 3:12 4:2 9:9 13:3 19:3 27:4 32:2 34:8 42:6 48:9 60:7 68:5 72:3 73:2 74:3 111:7 116:3 147:3 176:13 188:2 200:8 212:1 234:2 243:7'),
            (20,'0:10 3:12 9:2 13:12 32:2 34:3 43:3 48:2 60:4 76:9 91:4 98:8 116:2 127:7 158:5 159:2 176:9 188:3 202:1 214:3'),
            (30,'0:3 3:3 9:1 13:3 19:1 32:2 42:1 60:1 68:1 76:3 84:1 98:2 107:1 116:1 127:2 159:2 176:4 200:1 243:1'),
        ],[
            (1, [], 10, '0:13 3:20 4:20 9:7 27:3 41:4 42:1 48:7 60:12 68:1 76:19 79:1 91:17 121:3 127:8 147:6 158:7 188:19 243:13'),
        ]),
        (34,[
            (29,'0:1000 1:330 3:719 4:587 8:184 13:154 15:213 18:102 25:295 27:59 36:13 46:115 49:92 52:143 56:4 57:270 59:223 60:225 62:140 72:354 76:471 122:354 141:1 142:258 144:296 146:166 162:83 166:11 169:138 178:121 191:7 210:436 221:83 227:38 232:54 243:268'),
            (28,'0:115 3:137 4:125 5:16 9:12 12:55 13:26 14:1 15:86 24:75 25:23 30:11 34:33 40:72 41:30 47:15 52:26 57:63 59:49 60:72 65:13 72:117 78:34 80:21 84:49 88:32 115:39 116:31 144:95 146:8 178:16 182:4 189:34 192:8 202:25 210:30 220:12 221:3'),
            (37,'0:178 1:50 2:15 3:107 4:140 7:28 9:22 13:38 21:42 25:53 27:5 30:38 38:20 40:56 41:24 46:7 47:20 49:30 52:18 57:82 60:69 72:23 76:149 80:79 81:2 83:42 84:22 90:5 91:24 104:20 122:25 144:40 189:93 192:8 204:11 221:28'),
            (35,'0:37 1:3 3:40 4:34 8:2 12:23 21:4 30:12 40:19 41:5 45:1 57:20 59:13 72:14 78:31 80:6 83:15 84:3 88:10 91:22 104:30 113:19 134:7 137:1 142:23 147:22 156:4 171:1 185:4 189:20 192:3 210:20 221:17 227:6'),
            (41,'0:34 3:67 4:50 11:4 12:62 25:10 40:32 57:28 59:40 60:22 72:31 78:37 80:1 83:19 84:14 88:14 90:18 91:32 98:13 104:26 116:50 131:19 133:13 142:36 144:40 146:11 180:17 192:11 210:46 217:6 220:2 242:9 243:3'),
            (25,'0:28 3:21 4:34 12:20 15:14 36:5 41:13 57:24 59:4 76:5 78:9 83:12 84:11 88:2 91:8 104:23 108:3 113:5 116:20 118:1 128:13 142:4 146:18 151:6 189:16 192:4 202:26 221:7 232:8 241:10 242:10 243:1 258:8'),
            (39,'0:11 3:31 4:26 9:32 13:16 14:17 20:12 24:7 25:4 30:16 36:3 40:11 41:7 52:16 59:32 60:4 72:22 84:9 88:12 91:10 99:11 104:16 118:5 122:17 142:8 147:44 180:5 189:6 202:20 209:6 210:17 217:23 232:16'),
            (24,'0:11 3:26 4:37 11:17 12:17 14:16 15:10 20:17 25:5 49:27 57:23 59:1 60:5 80:33 81:4 83:3 84:15 91:23 104:5 116:10 128:3 133:23 137:17 142:7 144:8 147:15 180:20 210:52 217:11 228:29 232:3'),
            (23,'0:6 3:22 4:43 9:5 12:31 14:6 19:22 25:16 36:10 49:6 57:22 59:4 60:16 72:4 76:3 83:5 84:5 90:4 91:1 99:4 104:1 116:21 134:33 147:21 189:22 210:22 217:4 227:4 228:3 242:27'),
            (42,'0:5 3:2 4:2 5:1 14:1 18:3 24:1 30:4 40:1 57:1 65:1 75:2 80:4 83:3 99:1 142:5 146:1 151:2 180:2 190:4 202:2 210:4 227:1 228:3 243:2'),
            (30,'0:3 3:2 12:3 18:3 30:3 49:2 57:1 76:3 83:1 84:2 88:1 104:3 130:1 137:1 142:4 146:1 180:3 190:2 210:5 243:5'),
            (32,'0:2 3:2 4:4 9:2 18:1 24:1 49:1 59:2 60:1 75:1 80:1 90:1 122:2 137:1 146:1 147:2 163:2 202:3 217:2 221:1'),
            (27,'0:4 4:4 12:1 24:1 27:1 40:4 49:4 57:1 86:2 88:1 91:3 122:2 142:1 147:1 162:2 190:2 220:3 221:1 243:4'),
            (38,'0:4 3:3 4:2 27:1 40:1 57:1 75:4 90:3 122:1 136:1 142:2 146:3 156:1 170:2 210:3 243:1'),
        ],[
            (1, [], 10, '0:331 3:362 4:346 12:69 24:69 40:362 49:277 57:38 70:15 72:8 75:123 90:192 99:138 122:208 142:38 146:69 157:54 162:38 180:54 185:69 189:38 192:162 202:38 221:185 243:331'),
        ]),
        (37,[
            (41,'0:159 2:47 3:101 4:134 5:14 8:58 11:8 13:43 14:19 18:38 19:3 21:15 25:23 27:66 30:45 34:1 35:9 38:37 42:15 43:90 49:55 54:54 56:39 57:60 60:58 76:95 79:24 80:41 84:14 94:41 144:37 159:16 177:11 182:2 185:26 220:60 221:46 237:8'),
            (35,'0:186 1:27 2:65 3:127 4:155 5:14 7:12 10:4 13:30 15:66 18:13 27:41 40:36 42:16 43:44 45:18 49:39 57:64 60:87 68:27 79:14 80:52 84:14 86:10 89:11 93:4 104:34 111:1 121:25 159:47 178:35 188:101 212:38 220:38 228:24 230:73 243:17'),
            (26,'0:182 1:69 3:133 4:145 5:18 13:48 15:38 25:5 27:53 30:40 32:35 36:41 41:12 42:6 43:35 49:8 53:42 54:8 60:132 76:141 79:8 80:57 84:7 88:5 94:18 144:54 146:27 153:2 188:104 191:46 197:6 204:21 212:19 220:21 232:19 243:6'),
            (42,'0:327 2:29 3:149 4:149 5:51 13:157 14:22 18:141 24:1 27:153 29:1 30:79 32:23 36:52 38:105 43:243 48:33 57:149 60:112 68:178 80:23 84:40 111:54 115:73 121:53 144:120 155:64 169:113 178:138 204:102 212:67 225:52 230:45 232:58 237:70'),
            (25,'0:19 2:2 3:18 4:14 13:6 14:1 15:15 21:2 23:2 25:1 38:4 53:2 57:2 62:11 65:1 72:1 76:17 80:6 137:1 144:6 155:3 156:1 159:7 169:1 173:3 188:12 197:1 202:1 220:1'),
            (36,'0:60 4:45 7:4 13:15 15:19 19:26 24:7 25:3 27:4 32:2 34:5 40:32 43:5 49:8 52:15 57:26 60:23 68:9 76:47 104:1 121:7 144:27 155:4 159:21 188:19 202:2 212:4 234:18 249:34'),
            (39,'0:48 2:1 3:37 4:20 7:6 10:14 13:28 15:14 18:11 20:7 24:1 27:6 30:4 34:11 38:8 40:7 42:6 49:4 56:11 60:16 68:16 76:32 104:9 128:7 155:21 159:4 169:28 188:9 202:3 234:5'),
            (24,'0:10 3:5 4:8 9:1 11:1 15:2 20:6 24:2 27:2 34:4 40:1 42:2 43:2 49:4 56:7 60:4 68:1 74:2 76:4 80:4 84:2 128:3 137:1 144:8 169:4 202:3 212:5'),
            (20,'0:10 3:8 13:8 18:7 24:1 30:1 36:2 40:1 43:4 49:3 60:4 76:4 104:1 121:1 128:1 137:2 144:2 155:3 169:7 178:3 204:2 220:6'),
            (28,'0:14 3:7 4:7 13:7 14:1 18:6 19:4 24:5 33:2 34:3 36:1 38:6 42:5 49:7 51:8 56:6 60:6 84:1 137:2 144:8 204:1 205:1 212:5 220:5 225:4'),
            (5,'0:15 3:14 4:17 9:2 13:1 18:1 19:4 27:1 38:8 39:1 42:4 49:11 60:7 76:5 94:3 104:7 106:2 121:10 133:2 137:1 144:7 204:2 212:3 220:9 234:1 243:9 251:1'),
            (30,'0:2 13:2 18:1 19:3 38:2 39:2 49:2 51:4 56:4 58:1 76:2 84:1 144:2 161:1 185:1 188:1 212:1 220:1'),
            (40,'0:10 3:2 18:2 19:14 36:5 38:5 39:6 48:6 49:3 50:10 56:14 58:6 76:7 144:5 155:2 178:6 188:9 192:2 212:7 220:2 234:2 243:9'),
            (33,'4:12 11:3 13:11 18:1 19:8 27:1 36:2 39:6 56:8 76:10 84:7 111:1 121:2 133:2 141:2 144:1 155:1 158:9 188:5 205:4 220:2 248:3'),
            (15,'0:9 3:5 4:9 7:3 13:8 15:1 18:4 19:1 38:3 49:3 56:2 58:6 69:5 76:3 111:3 114:3 141:1 144:1 155:2 188:3 205:2 212:1'),
            (38,'0:1 3:2 4:2 27:1 33:1 38:1 39:1 48:1 69:1 76:1 80:1 111:1 121:1 144:1 188:1'),
        ],[
            (1, [], 10, '0:400 3:303 4:400 13:227 15:76 19:97 27:173 36:97 38:205 49:184 58:238 64:65 69:173 76:162 111:54 121:227 141:22 144:108 158:108 188:195 205:97'),
        ]),
        (32,[
            (41,'0:42 1:24 3:39 4:47 5:7 14:11 20:1 21:4 24:7 35:5 43:10 53:5 54:2 56:12 57:8 59:32 60:9 67:6 72:32 79:13 80:28 84:8 96:9 104:9 116:18 120:7 123:2 127:26 144:8 146:10 159:1 198:1 210:24 220:6 221:13 232:3 237:2'),
            (35,'0:45 1:11 3:45 4:43 5:12 12:3 15:10 18:2 24:7 43:30 46:10 57:6 59:33 60:9 68:11 69:3 72:12 79:11 80:27 84:15 99:13 104:6 113:27 122:10 127:9 147:12 159:1 169:6 188:6 191:9 210:15 214:11 221:15 230:5'),
            (24,'0:35 1:4 3:26 4:29 5:4 12:6 14:3 15:17 20:5 24:14 43:16 57:1 59:27 60:21 67:17 68:7 80:18 84:13 104:1 106:3 113:5 116:13 122:4 127:5 142:6 144:24 159:2 169:1 191:18 210:17 232:17 237:6'),
            (15,'0:11 3:11 4:20 5:1 14:8 15:1 18:5 43:4 57:3 59:11 72:11 76:1 79:7 96:9 106:2 107:2 113:5 116:9 127:15 144:3 146:3 191:2 192:4 220:3 221:5 237:1 241:6'),
            (40,'0:18 3:23 5:8 14:4 15:4 19:2 24:11 42:10 53:14 59:11 72:5 79:7 80:14 99:6 116:12 118:2 121:2 122:9 127:16 151:10 159:8 166:5 208:7 210:7 214:11 220:2 221:8 225:1 227:3 237:4 241:5'),
            (21,'0:29 3:21 4:27 14:19 15:14 19:10 52:7 53:5 57:12 69:4 72:31 80:31 98:5 104:17 107:1 116:15 118:3 122:5 126:8 127:26 151:16 159:17 166:5 169:3 188:15 208:14 220:13 241:17'),
            (25,'0:12 3:10 4:11 5:8 15:3 43:4 54:3 59:9 79:7 80:7 96:2 111:7 116:8 118:5 123:3 126:10 142:2 144:2 151:1 153:8 159:2 169:6 188:3 208:10 221:4 227:11 230:6 241:4 261:1'),
            (39,'0:17 3:22 4:5 9:7 15:1 18:14 23:7 43:2 44:1 47:7 48:1 49:16 52:19 59:2 75:10 76:5 78:14 98:2 118:6 122:2 127:14 188:4 208:2 210:8 214:1 221:8 225:1 235:2 241:1'),
            (38,'0:20 3:21 4:4 12:4 15:3 19:3 24:2 34:3 42:7 54:14 59:10 75:7 76:7 80:14 98:3 111:13 116:4 118:4 121:7 126:3 127:10 144:10 153:10 208:3 210:8 214:6'),
            (26,'0:6 3:4 4:2 36:2 49:6 54:4 80:6 99:2 111:2 122:4 127:1 192:2 208:2 221:2 225:2 227:1 261:2'),
            (29,'0:5 3:4 4:5 9:1 18:1 19:2 36:2 42:1 49:5 57:2 59:1 68:1 80:5 99:1 121:1 127:1 151:1 160:1 169:1 193:1 210:3 227:4 261:1'),
            (33,'3:4 4:1 12:6 19:2 24:3 42:1 49:4 54:5 79:1 80:5 84:2 111:1 121:4 133:2 137:1 141:1 151:2 204:2 210:4'),
            (23,'0:3 3:3 4:2 24:1 54:1 59:2 68:2 72:1 79:1 81:1 99:1 111:1 116:3 127:3'),
        ],[
            (1, [], 10, '0:9 3:9 4:2 18:4 24:2 49:3 54:7 59:1 69:2 75:5 79:1 80:8 99:3 116:2 121:3 127:4 141:5 159:4 188:1 210:5 227:2'),
        ]),
        (29,[
            (41,'0:37 1:9 2:1 3:41 4:29 5:15 13:11 14:7 27:10 32:11 33:16 42:3 43:3 53:7 56:14 57:6 59:21 60:5 62:2 68:13 72:21 88:23 94:23 99:3 127:44 144:30 155:5 159:15 162:12 167:1 210:9 220:6 222:19 227:1 243:18'),
            (39,'0:10 2:2 3:16 4:12 5:10 13:18 14:10 33:8 42:5 43:6 44:6 46:3 49:3 56:4 59:5 68:11 72:7 88:10 94:20 127:19 151:10 159:4 162:4 166:1 167:5 170:2 191:9 208:1 210:8 221:4 223:7 230:1'),
            (23,'0:168 3:168 4:92 13:64 14:32 15:70 19:3 27:51 32:10 33:29 43:56 53:63 57:32 59:85 60:70 62:17 68:11 72:85 88:25 94:32 102:4 111:40 113:36 121:20 127:74 144:136 151:7 155:20 170:20 210:3 220:32 221:17 223:5 228:50'),
            (36,'0:20 4:16 5:8 14:2 33:13 43:2 57:15 59:5 62:2 65:11 68:7 72:1 75:1 86:13 88:8 94:10 96:2 99:8 103:1 113:5 121:1 127:14 142:14 146:15 159:10 162:4 170:6 208:1 210:8 221:3 230:8 243:15'),
            (35,'0:5 3:4 4:2 5:1 15:1 49:1 67:1 68:1 75:2 80:1 88:1 93:1 100:2 103:1 113:3 121:1 127:1 142:4 159:2 162:2 169:2 191:2 210:2 220:1 243:5'),
            (38,'0:4 3:4 4:3 14:4 18:2 27:2 43:2 59:1 76:5 88:2 94:4 113:2 142:5 146:4 151:2 169:3 191:4 210:6 220:2 243:4'),
            (42,'0:18 3:16 4:10 5:1 14:5 33:4 43:4 60:3 65:3 68:1 72:2 94:6 96:4 100:9 113:9 127:2 142:14 146:5 158:10 169:10 178:4 185:2 191:8 210:11 232:19 243:19 261:4'),
            (26,'0:4 3:5 4:6 5:1 14:5 15:1 33:2 71:1 72:3 75:1 76:5 88:2 94:6 96:1 127:5 142:4 144:4 159:5 170:2 185:3 191:5 210:5 243:6'),
            (28,'0:16 3:11 4:4 15:3 18:3 33:2 49:1 59:5 62:6 68:5 72:1 75:10 86:5 100:9 113:7 130:1 141:12 146:5 159:3 169:11 210:2 243:11'),
            (24,'0:3 3:1 4:5 5:2 43:2 49:1 56:2 59:2 65:1 68:4 80:2 86:2 94:2 100:1 121:2 127:3 146:3 159:1 162:1 197:2'),
            (27,'0:4 4:5 14:2 18:3 33:1 36:3 43:1 49:2 56:4 68:2 76:4 94:1 96:2 127:1 141:1 159:4 162:1 180:1 208:2 243:6'),
            (33,'3:8 4:9 5:1 11:7 14:1 18:1 43:2 59:2 68:3 76:6 96:5 103:1 113:1 118:4 121:3 127:7 146:2 157:6 208:1 243:7'),
            (12,'0:3 3:3 4:1 33:1 49:1 62:1 69:1 76:2 93:1 94:1 103:1 127:2 141:1 157:2 180:2 243:2'),
            (30,'0:7 3:5 28:1 49:1 69:1 76:4 89:1 94:4 98:1 121:3 127:2 141:4 144:1 157:4 162:1 180:6 208:2 210:2 229:1 243:6'),
            (25,'0:4 3:2 4:7 5:2 7:2 14:1 27:1 33:1 43:5 59:5 68:7 93:1 96:3 121:5 144:6 155:1 162:2 205:5 243:1'),
        ],[
            (1, [], 10, '0:15 3:15 4:15 18:1 33:13 43:2 58:5 59:10 68:7 71:3 75:5 98:14 121:1 127:13 144:14 157:1 210:2 243:1'),
        ]),
    ]),
    (33,[
        (43,[
            (37,'0:100 1:56 3:78 4:86 6:9 7:13 13:9 18:7 19:15 28:13 33:4 40:9 43:2 47:17 49:2 53:6 57:17 58:13 61:42 62:15 68:8 74:4 76:81 80:59 81:15 94:7 101:2 115:7 121:4 129:7 137:4 158:5 159:13 188:49 189:14 195:7 205:5'),
            (35,'0:200 1:69 3:172 4:148 7:28 13:49 26:77 28:13 34:82 35:3 40:24 54:24 57:23 58:75 59:42 62:3 67:11 68:2 72:78 75:47 79:27 80:11 98:23 99:17 121:46 127:78 143:105 159:25 170:16 188:20 194:10 195:51 207:5 214:1 243:8'),
            (24,'0:100 1:48 3:84 4:67 7:16 26:1 28:3 32:2 33:25 40:17 43:3 49:8 54:25 57:7 58:36 59:31 61:26 68:7 69:16 70:16 75:8 76:53 80:38 81:26 94:25 100:14 108:9 127:8 129:7 135:1 143:29 147:7 159:8 200:11 202:22'),
            (39,'0:200 1:34 3:140 4:104 6:49 13:35 26:44 32:38 36:11 40:29 42:4 46:37 52:26 58:96 59:68 64:17 67:23 69:61 75:27 76:73 79:32 81:52 94:48 98:11 99:55 108:8 116:80 127:31 129:42 143:1 147:26 159:21 167:6 188:4 202:27 205:53'),
            (15,'0:1000 1:471 3:785 4:726 13:206 18:9 28:198 34:229 36:135 40:118 43:59 57:20 58:292 59:129 62:252 68:76 69:69 72:16 75:80 76:554 79:9 81:241 98:92 99:230 116:291 127:96 129:122 146:215 147:23 176:152 188:407 195:206 205:194 236:80 243:227'),
            (41,'0:200 1:47 3:117 4:113 6:82 13:54 19:15 26:25 32:55 33:46 38:36 40:20 47:43 49:32 54:61 57:48 58:77 59:14 67:26 69:21 74:12 76:90 80:103 87:1 98:49 99:50 108:15 116:37 127:12 137:3 157:41 195:30 207:20 231:21'),
            (32,'0:91 1:26 3:52 4:45 9:9 19:4 34:4 36:48 42:14 53:2 54:52 59:18 67:1 70:13 72:17 74:16 75:9 76:44 80:53 81:29 98:34 108:10 111:26 116:2 121:53 127:3 147:18 151:9 157:31 159:4 188:24 189:4 205:38 264:11'),
            (31,'0:18 3:10 4:4 9:2 13:10 26:8 32:3 33:4 36:10 40:6 51:1 53:9 73:6 75:6 76:6 98:6 111:6 121:12 135:2 143:6 147:4 151:2 157:4 159:3 170:6 189:4 205:4 228:1'),
            (42,'0:8 3:5 4:4 6:3 27:3 31:1 43:2 54:1 57:3 60:1 68:2 72:3 80:5 99:1 111:4 116:5 127:3 146:3 169:2 178:1 188:1 200:1 227:1 228:2'),
            (23,'0:7 3:5 4:2 6:1 13:4 27:3 31:1 32:2 33:1 36:1 42:1 43:1 49:1 57:2 62:2 68:2 76:5 98:2 111:1 116:3 127:1 128:1 143:1 147:2 167:3 170:2'),
            (28,'0:5 3:1 4:3 6:2 25:1 34:2 40:3 49:1 69:1 70:1 72:1 75:2 80:4 86:2 94:3 98:1 146:1 159:2 170:2 189:2 191:1'),
            (25,'0:15 3:6 4:11 6:7 25:6 40:6 43:2 64:4 76:11 80:9 86:2 94:5 111:4 116:1 121:9 143:1 146:2 157:5 159:6 170:3 175:1 188:2 189:3 190:6 202:2'),
            (40,'0:3 3:4 9:1 27:2 34:1 43:1 51:4 64:1 76:3 80:1 99:1 121:3 127:2 147:2 151:1 159:1 202:2'),
            (26,'0:9 3:4 4:8 13:4 25:3 31:1 34:7 49:1 65:2 70:1 73:4 76:1 98:1 99:5 116:1 127:9 147:4 157:2 162:3 170:1 189:3 190:1'),
            (34,'0:5 3:5 4:6 9:2 13:6 18:5 40:4 49:4 57:2 59:1 68:2 69:1 74:2 76:1 98:2 121:2 134:1 146:1 151:1 162:2 201:3'),
        ],[
            (1, [], 10, '0:15 3:12 4:13 13:13 18:8 27:2 54:2 57:1 69:2 76:13 79:1 87:2 98:3 102:1 121:7 127:15 159:15 188:12 234:1'),
        ]),
        (35,[
            (39,'0:48 1:1 2:7 3:36 4:10 8:12 13:12 15:18 24:14 26:2 27:1 28:12 33:12 40:8 43:9 47:16 49:8 58:2 59:17 69:16 70:3 74:6 81:4 89:18 114:1 122:9 147:9 155:1 159:6 171:4 180:16 193:10 208:12 210:10 220:12 221:3 230:8'),
            (24,'0:100 3:91 4:47 8:9 15:56 24:5 26:4 28:35 33:12 40:28 43:7 45:26 47:6 49:25 54:28 56:3 57:5 58:43 68:7 69:39 70:9 75:23 79:19 80:33 81:2 89:5 113:18 121:7 122:2 125:5 143:14 156:11 171:10 180:10 191:1 210:45 228:22'),
            (42,'0:100 1:27 3:81 4:51 8:19 13:24 19:11 24:5 26:11 28:42 40:22 47:53 69:13 70:4 72:1 75:37 80:12 81:10 89:24 111:3 113:12 121:50 127:27 142:4 153:4 156:3 160:1 171:22 188:21 193:56 208:19 213:3 220:19 221:21 230:1'),
            (28,'0:48 3:35 4:12 8:11 13:28 15:31 19:7 24:11 33:6 40:6 49:19 53:1 54:17 59:11 69:7 70:1 72:6 73:4 75:7 79:6 80:5 89:17 113:5 147:4 156:12 159:8 188:4 193:15 195:5 208:8 210:12 220:13 225:5 236:2 243:4'),
            (34,'0:48 3:36 4:21 8:10 13:14 15:22 26:1 34:8 40:9 47:11 49:8 58:12 59:13 70:7 81:10 89:6 104:25 113:9 120:5 122:4 142:6 147:2 156:18 161:2 170:5 171:8 180:7 195:7 208:12 220:12 221:13 228:8 243:10'),
            (23,'0:9 3:9 4:6 13:3 15:4 28:1 32:2 45:3 49:1 53:1 58:2 59:2 68:1 79:3 104:4 113:2 121:1 127:5 155:3 171:1 188:2 195:2 221:3 228:3'),
            (30,'0:17 2:3 3:14 5:1 8:1 13:11 15:3 18:9 34:1 40:1 43:4 59:4 65:3 69:1 79:3 89:13 104:4 113:1 127:5 142:3 159:13 180:5 188:9 197:1 208:4 220:4 228:3 229:2 230:4'),
            (25,'0:9 3:6 4:8 5:1 8:2 15:5 21:2 28:1 40:2 58:2 59:1 64:1 70:2 71:1 75:5 79:2 80:1 93:1 122:2 155:4 158:6 163:1 176:1 180:1 188:3 197:1 207:3 208:1 220:1 243:6'),
            (27,'0:6 4:6 15:1 18:5 43:1 65:3 75:2 79:2 127:3 137:1 158:6 163:1 188:2 190:2 207:3 228:1 236:2 243:2'),
            (32,'0:7 3:5 4:4 18:4 24:2 34:3 45:2 58:1 70:3 71:1 79:1 80:1 81:1 127:6 137:1 155:2 157:3 180:3 188:3 207:1 230:3 236:1'),
            (37,'0:2 3:1 4:1 8:1 13:1 18:1 40:1 89:1 93:1 157:2 188:1 190:1 228:2 243:1'),
            (26,'0:7 3:6 4:3 13:3 28:2 33:2 34:4 50:2 70:1 71:2 73:1 75:3 89:1 98:1 99:3 127:7 147:4 157:2 162:1 180:1 188:2'),
            (41,'0:5 3:4 4:4 18:4 33:1 40:4 58:1 59:2 64:1 68:1 73:1 75:2 79:1 98:1 141:1 155:3 157:2 162:1 170:1 210:1 243:3'),
            (12,'0:4 3:4 4:2 18:3 28:1 33:1 40:3 58:1 69:1 75:3 79:1 127:1 155:2 157:2 170:1 243:3'),
            (38,'0:6 3:7 4:12 9:6 18:7 40:3 59:6 65:1 73:5 75:6 80:1 81:2 98:5 121:5 127:3 143:4 151:6 155:2 162:1 188:5 210:6 234:3 243:2'),
            (20,'0:5 3:5 13:5 30:2 33:3 40:3 43:1 49:1 68:2 75:3 99:5 127:1 157:2 180:5 210:1'),
            (40,'0:2 3:2 18:2 38:1 49:1 58:1 64:1 75:1 89:2 127:1 157:1 188:1 243:1'),
        ],[
            (1, [], 10, '0:7 3:7 4:7 13:7 18:3 29:1 30:1 58:1 69:1 75:6 99:4 121:2 127:6 141:1 157:5 188:6 210:1'),
        ]),
        (39,[
            (15,'0:36 1:7 3:31 4:17 8:5 13:8 15:9 28:7 34:2 40:8 47:6 58:6 59:6 69:7 70:3 75:3 76:15 79:3 81:13 89:8 94:10 99:3 116:7 127:4 128:3 143:4 155:11 180:11 188:1 193:11 202:3 205:5 210:8 220:5 221:2 241:1'),
            (41,'0:60 1:20 2:4 3:44 6:14 13:21 18:5 24:30 26:5 33:28 40:5 43:8 47:13 49:8 56:1 59:21 64:2 69:24 70:3 74:3 76:13 79:5 89:27 116:3 127:6 141:2 142:4 159:12 171:33 193:6 201:3 209:15 210:12 220:15 236:2 241:13'),
            (34,'0:100 3:69 4:29 6:31 13:23 15:38 26:62 40:15 47:43 49:2 52:6 59:3 68:13 69:30 74:2 75:18 76:34 81:12 89:20 115:8 116:3 122:50 141:5 142:10 147:22 157:22 169:31 171:15 193:45 202:9 205:2 208:27 209:1 210:15 221:2'),
            (37,'0:20 3:10 4:6 6:8 13:5 15:5 24:3 26:5 34:2 36:2 40:2 43:2 47:6 52:3 56:1 69:9 76:1 81:9 89:2 94:7 122:6 135:1 158:2 159:12 169:8 188:3 193:3 204:6 205:2 230:10'),
            (24,'0:60 3:51 4:6 15:7 24:7 26:24 32:7 33:14 36:1 59:29 62:3 69:5 70:9 74:23 75:22 79:9 81:7 89:23 94:12 122:11 126:9 127:27 138:8 143:39 147:5 159:16 168:9 171:22 209:9 210:12 260:9'),
            (26,'0:36 3:22 4:10 13:17 15:14 26:19 36:6 52:13 70:2 75:11 76:2 79:6 89:11 98:2 116:6 122:12 123:2 124:2 126:8 127:7 147:13 153:3 159:14 171:2 188:11 193:10 208:14 220:9 225:1 230:12'),
            (38,'0:29 3:30 4:1 5:7 13:1 15:6 18:4 19:1 24:7 26:9 32:10 33:11 52:1 59:26 69:7 74:26 89:25 94:1 98:1 122:4 127:30 143:29 151:7 167:2 169:5 170:2 205:6 230:3 237:6'),
            (21,'0:15 3:12 4:3 13:9 19:3 24:1 36:3 68:1 69:2 71:2 72:8 81:3 99:5 104:2 122:8 127:2 128:6 143:1 147:1 159:13 168:9 171:2 188:3 208:3 219:1 260:3'),
            (31,'0:16 3:8 4:5 13:6 18:3 32:1 36:2 49:8 59:6 69:4 89:5 99:4 122:3 128:6 158:6 159:2 171:6 193:4 204:7 205:1 219:3 225:2 229:1 230:6 237:6 242:3 260:8'),
            (23,'0:8 3:6 4:6 13:1 25:1 36:1 42:1 43:1 47:1 49:1 59:4 68:4 69:1 79:2 94:5 99:2 116:3 127:4 128:1 152:2 154:1 169:2 193:2 208:2 227:3 237:1 241:2'),
            (25,'0:3 3:2 5:1 13:2 36:1 59:2 75:1 79:2 89:2 94:2 96:1 116:1 141:2 158:3 169:1 171:1 202:1 208:2 227:2 230:1'),
            (40,'0:2 3:2 18:1 33:1 47:1 49:1 52:1 59:1 68:1 75:1 89:1 99:1 127:2 242:1'),
            (29,'0:3 3:2 4:1 13:3 18:1 29:1 34:1 36:1 49:2 69:1 75:2 99:2 127:1 141:1 169:1 171:1 193:1 208:1'),
            (13,'0:4 3:4 4:4 13:2 18:4 40:2 43:1 47:2 49:2 59:2 68:2 127:1 188:1 192:1 210:1 227:2'),
        ],[
            (1, [], 10, '14:3 40:1 41:1 56:3 60:2 78:1 79:2 89:3 99:3 118:3 136:1 152:3 227:3'),
        ]),
        (24,[
            (34,'0:100 1:17 3:97 4:46 8:3 15:41 24:13 26:30 31:9 34:6 35:4 40:25 41:8 47:9 57:3 58:27 59:26 61:26 69:37 70:3 74:6 75:28 76:23 80:1 81:36 89:10 116:19 122:3 128:3 142:4 144:54 156:1 171:44 202:21 210:23 258:3'),
            (41,'0:100 1:4 2:15 3:87 4:35 8:13 24:8 28:47 33:31 34:38 45:13 54:48 58:37 59:15 69:32 70:13 71:11 73:1 74:13 75:12 76:17 79:18 80:1 89:18 101:16 105:12 127:46 128:21 142:2 144:53 155:3 159:12 201:5 260:13'),
            (25,'0:60 3:56 4:28 15:23 28:29 36:4 40:4 54:29 58:19 59:11 62:13 68:8 69:10 74:4 75:14 76:18 79:8 80:12 89:3 107:4 111:3 113:19 121:2 122:16 128:7 135:7 142:14 144:40 158:1 195:1 202:12 230:4 231:1'),
            (23,'0:40 3:42 4:23 7:4 9:8 15:18 24:10 45:6 47:2 48:3 49:18 54:25 58:11 59:12 61:3 69:19 70:6 73:6 81:28 94:13 101:7 113:6 122:11 127:4 128:8 133:6 144:8 147:4 155:2 210:23 212:2 228:16'),
            (37,'0:24 3:15 4:14 7:8 15:5 24:1 28:4 29:7 34:3 40:10 54:8 58:7 65:1 69:6 70:1 74:2 76:14 80:4 81:14 89:2 94:8 101:5 144:5 158:9 159:2 190:3 191:6 202:5'),
            (32,'0:12 3:12 4:1 15:5 24:1 54:4 59:3 69:2 71:2 75:7 76:1 81:7 89:2 100:4 111:1 113:2 116:2 121:3 127:2 142:5 147:5 159:3 180:5 210:8'),
            (12,'0:20 3:15 4:9 28:4 40:9 54:1 59:5 61:8 65:2 74:3 75:11 76:1 80:1 81:8 89:3 94:16 121:4 126:1 127:3 142:8 147:11 159:9 162:2 170:5 180:3 190:5 228:3'),
            (36,'0:7 4:2 7:1 15:1 33:2 34:1 59:2 65:1 73:2 75:1 86:1 94:1 100:5 122:2 142:5 143:7 170:3 180:2 210:6 228:3 249:4'),
            (42,'0:5 3:4 4:1 29:1 44:3 54:3 58:1 65:1 75:3 81:1 94:1 100:3 121:2 142:4 143:1 180:1 203:1 210:4 228:1 259:1'),
            (15,'0:8 3:7 4:3 15:3 34:4 44:1 59:2 70:1 71:5 76:2 94:1 100:4 129:1 142:4 143:4 144:3 162:1 180:4 190:1 202:4 210:4'),
            (40,'0:8 3:8 9:1 15:2 26:2 33:6 40:3 51:6 59:1 65:1 75:2 76:5 80:5 89:2 100:4 122:1 127:1 133:1 143:4 159:5 190:1 202:1 210:3'),
            (28,'0:5 3:2 6:3 24:1 33:2 34:1 59:2 69:1 73:2 75:2 80:3 89:2 94:1 100:2 142:2 143:2 159:3 170:3 203:1 210:1'),
            (30,'0:7 3:5 6:1 15:1 26:3 51:2 65:1 76:6 80:3 100:1 104:1 111:1 121:6 127:1 142:4 143:4 159:3 170:2 171:3 203:2 210:3'),
            (26,'0:3 3:2 4:2 6:1 24:1 27:2 34:1 64:1 75:2 81:1 122:2 127:1 142:1 143:1 158:2 170:1 190:1 201:1'),
            (17,'0:1 3:3 4:3 9:1 24:3 59:3 63:1 64:2 121:3 127:2 151:2 158:1 210:1'),
        ],[
            (1, [], 10, '0:4 3:2 4:1 26:1 33:4 43:1 49:1 59:1 68:2 75:2 81:2 100:1 107:2 141:3 155:3 169:1 170:2 201:4 234:2'),
        ]),
        (34,[
            (37,'0:60 3:37 4:35 8:23 13:18 15:20 18:12 26:28 38:4 40:13 47:20 49:12 51:5 57:11 60:4 69:3 70:3 76:28 80:4 81:8 89:8 115:9 121:4 122:15 146:9 156:10 171:4 180:9 193:32 195:2 202:2 204:12 220:23 241:2'),
            (41,'0:200 1:2 3:108 4:89 8:92 13:52 18:49 26:41 31:17 40:28 47:21 51:25 57:29 59:27 61:21 64:47 76:151 89:16 92:1 98:55 99:15 108:37 116:131 128:19 142:59 156:46 167:9 170:12 171:49 193:49 195:1 208:26 210:13 241:80'),
            (32,'0:30 3:20 4:7 7:1 15:12 24:7 36:9 59:11 70:3 74:6 75:7 76:7 80:2 81:10 89:6 98:4 99:2 111:5 113:3 116:8 121:5 122:1 142:8 147:11 156:8 171:14 180:2 193:3 202:4 208:10 210:3 220:6 241:6'),
            (25,'0:60 3:46 4:23 13:22 15:19 26:27 36:8 40:33 57:8 64:1 76:32 87:5 89:22 111:14 113:19 116:4 122:18 144:24 156:13 170:9 171:5 180:1 189:14 193:23 221:22 231:5 233:1 242:9 243:2'),
            (15,'0:16 3:14 4:11 15:10 18:1 40:3 59:5 61:3 65:1 69:1 70:2 73:2 81:7 99:5 116:4 142:2 147:6 156:5 162:1 180:5 189:2 193:3 210:9 228:10 243:2'),
            (26,'0:5 3:3 4:1 13:2 26:1 27:2 34:2 36:2 49:1 51:2 61:1 73:2 98:1 99:1 116:1 122:2 142:2 147:3 170:2 189:1 210:2 228:2'),
            (42,'0:4 3:4 4:1 9:2 13:4 18:2 26:2 51:4 68:1 75:2 87:1 99:2 116:1 121:3 128:3 141:1 147:2 151:2 156:1 169:1 210:3 228:3'),
            (38,'0:2 3:2 4:1 6:1 9:1 18:1 24:1 26:1 59:1 69:1 73:1 76:1 81:1 121:2 141:1 147:2 151:1 169:1 170:1 210:2'),
            (23,'0:6 3:5 4:3 13:3 15:1 19:1 27:2 36:1 49:4 51:3 68:3 72:1 76:2 81:1 98:1 99:1 121:4 128:4 147:2 193:3 205:1'),
            (36,'0:8 4:5 18:4 40:6 49:3 59:4 64:3 68:3 69:1 76:1 80:4 86:6 87:2 99:3 104:1 121:4 141:2 147:1 157:4 162:1 170:2 171:2 202:1 208:1 210:1'),
            (30,'0:7 3:4 13:4 18:4 40:5 49:4 51:3 68:3 69:1 76:3 80:3 86:3 89:1 98:2 121:3 141:2 157:3 169:1 171:1 193:1 202:1'),
            (12,'0:1 3:1 4:1 27:1 40:1 49:1 64:1 121:1 193:1'),
            (28,'0:3 3:2 4:4 6:1 9:1 18:2 31:2 40:2 59:2 64:1 68:1 75:2 80:2 86:1 98:2 144:1 151:1 157:2 189:2 205:1'),
            (27,'0:2 4:4 6:2 9:2 18:1 24:2 49:2 59:2 64:2 68:2 80:2 86:2 98:1 121:3 151:2 189:2 205:2'),
        ],[
            (1, [], 10, '0:12 3:10 4:7 18:5 27:1 40:7 49:1 59:1 64:2 75:10 80:10 98:5 121:7 141:5 157:11 162:2 170:5 189:3 202:2 205:2 210:1'),
        ]),
        (25,[
            (37,'0:48 1:5 3:39 4:22 8:6 13:12 15:14 28:16 35:1 36:3 38:11 54:17 69:10 76:26 80:11 94:13 121:13 124:1 128:7 141:2 144:16 153:20 155:1 159:6 180:9 193:22 195:3 202:8 204:4 205:5 220:8 241:9'),
            (26,'0:200 3:134 4:46 8:28 13:43 15:37 27:16 28:113 36:37 54:83 58:6 70:38 76:83 79:77 89:43 94:5 104:3 113:69 116:22 122:41 142:72 144:52 158:57 180:28 188:15 193:69 208:66 220:40 231:39 241:28 259:23 260:3'),
            (23,'0:48 1:5 3:34 4:30 15:8 24:5 28:19 36:1 53:3 54:13 59:19 67:2 69:4 74:8 76:21 110:1 111:7 113:4 121:27 128:29 137:1 144:25 155:14 193:13 195:2 208:13 220:10 225:2 237:13 241:10 260:4'),
            (42,'0:10 3:17 5:10 13:5 28:1 38:2 40:9 53:1 65:1 71:1 74:5 75:10 80:5 89:8 96:10 113:7 116:5 121:9 141:9 155:3 158:6 180:11 188:5 193:3 208:3 220:3 237:2 241:3 243:5'),
            (30,'0:9 3:7 13:3 15:3 40:3 59:6 67:1 69:1 74:3 76:3 89:6 94:3 104:2 121:2 141:2 144:3 146:1 159:5 180:2 193:1 202:3 208:2 237:2 260:1'),
            (28,'0:17 3:14 4:15 8:3 13:3 14:1 15:8 24:3 33:2 40:6 59:9 64:6 71:2 75:6 79:3 80:3 89:3 93:7 118:1 137:1 146:3 155:10 158:5 188:2 193:7 202:4 205:4 220:4 241:1'),
            (41,'0:6 3:3 4:5 5:1 21:1 40:3 59:2 64:2 75:4 93:4 96:1 120:1 137:2 141:2 144:1 155:3 158:3 163:3 180:2 207:3 208:1 220:1 237:1 241:3'),
            (36,'0:11 4:11 5:1 15:5 21:3 40:6 57:2 59:4 65:1 68:3 69:1 75:7 87:4 96:1 103:2 121:4 137:1 146:2 155:2 158:8 163:3 180:1 188:2 205:6 237:4 241:1 243:5'),
            (38,'0:7 3:4 4:9 5:2 15:4 24:3 33:2 40:5 59:4 75:3 113:1 121:2 146:2 151:2 155:4 163:3 190:2 205:3 220:6 237:2 241:3 243:1'),
            (32,'0:24 3:15 4:24 15:14 21:7 24:3 36:9 58:13 59:11 64:7 68:9 75:8 79:4 80:11 116:2 121:1 137:1 146:2 155:18 158:2 202:6 205:9'),
            (12,'0:5 3:5 4:3 13:1 28:1 33:1 40:5 58:2 59:2 64:2 75:3 89:1 93:4 155:3 158:2 180:1 243:1'),
            (20,'0:2 3:3 5:1 13:3 40:2 43:1 68:1 75:2 93:1 96:1 121:1 155:1 158:2 180:3 202:1'),
            (27,'0:3 4:2 5:1 15:1 38:1 59:2 65:1 68:1 75:1 86:1 89:2 93:1 96:1 121:2 141:2 143:2 158:2 162:1 188:1 205:3 219:1 237:1 243:1'),
            (1,'0:10 3:10 4:8 33:4 38:8 58:5 59:5 64:1 68:4 75:5 89:2 113:2 121:4 141:2 143:2 144:1 155:3 157:1 243:5'),
        ],[
            (1, [], 10, '3:5 4:4 5:8 7:1 13:2 15:3 21:3 28:6 38:3 64:3 68:3 69:2 93:2 96:8 103:6 144:3 157:5 162:2 180:4 188:2 205:3'),
        ]),
        (29,[
            (41,'0:48 1:4 3:31 4:14 8:16 13:29 18:26 19:1 33:6 34:11 45:2 49:14 51:29 60:1 67:3 70:5 73:13 76:18 80:9 98:5 99:12 127:28 153:5 155:21 159:2 171:2 193:17 207:3 208:1 220:9 241:8'),
            (15,'0:55 3:43 4:27 7:3 9:5 13:21 15:21 18:21 19:3 28:4 34:7 49:15 59:12 69:5 70:8 81:13 89:21 96:5 98:7 113:9 127:32 144:19 155:17 160:3 180:7 193:38 205:17 212:10 213:6 220:10 228:22 236:4'),
            (23,'0:13 3:9 4:5 9:2 13:9 15:4 19:6 36:4 49:5 51:10 73:3 74:1 76:6 81:4 94:1 98:3 99:1 121:4 127:5 144:2 151:2 153:4 155:2 193:5 205:2 210:4 212:2 220:3'),
            (40,'0:7 3:5 6:3 9:1 18:4 33:4 51:6 59:1 73:2 75:1 80:5 81:2 89:2 96:1 98:3 127:3 155:1 159:7 160:1 205:1 228:2 230:3'),
            (31,'0:36 3:15 4:6 6:5 13:34 18:21 29:9 51:14 70:1 74:5 76:17 81:2 98:15 122:6 126:15 141:10 142:5 153:8 159:19 171:5 190:5 193:12 205:15 213:11 228:2'),
            (32,'0:7 3:5 4:6 6:3 11:1 14:2 18:7 29:2 43:3 49:3 51:2 57:2 70:2 72:1 75:3 76:2 80:10 96:3 122:1 127:4 159:5 169:1 191:3 193:1 210:3 214:1 220:1'),
            (27,'0:11 4:9 6:3 13:15 14:4 33:4 49:8 57:4 69:3 75:2 86:7 94:11 96:4 127:9 141:2 142:1 159:7 162:1 169:6 191:4 210:3 220:5 228:6'),
            (12,'0:4 3:3 13:2 27:2 29:1 33:1 60:3 70:1 94:2 127:1 141:3 146:2 157:1 169:1 170:3 228:3'),
            (42,'0:1 3:1 4:1 11:1 13:2 29:2 43:1 70:1 86:1 96:1 101:1 127:1 169:1 210:1 221:1'),
            (26,'0:7 3:4 4:4 6:4 11:1 13:8 29:1 33:2 34:1 43:3 49:2 70:4 76:4 94:4 96:1 98:2 127:1 157:5 170:4 191:2 193:1 205:2 210:1'),
            (30,'0:3 3:1 6:1 13:3 18:2 49:1 69:1 76:2 102:1 121:1 141:2 157:2 169:2 170:1 208:1 210:1'),
            (37,'0:3 3:1 4:2 6:2 13:1 27:2 33:2 57:1 76:2 101:1 121:1 141:1 144:2 157:1 169:1 193:1 205:1 220:1'),
        ],[
            (1, [], 10, '0:9 3:9 4:4 13:2 27:5 33:5 59:2 68:1 69:1 75:7 99:4 121:4 127:5 141:4 144:7 157:2 170:5 193:2 210:4'),
        ]),
    ]),
    (21,[
        (43,[
            (37,'0:373 1:290 3:381 4:350 6:19 9:27 10:24 13:49 18:51 22:11 27:11 29:19 32:25 34:6 40:50 47:4 48:27 49:37 52:25 54:9 57:14 60:86 61:56 62:162 68:11 76:357 80:263 81:24 101:34 106:3 121:11 128:15 160:37 172:15 188:299 202:12 204:1 228:32'),
            (35,'0:190 1:43 2:69 3:159 4:101 6:34 7:7 12:10 13:3 32:35 35:8 40:38 43:64 44:5 46:2 49:71 53:12 54:37 59:88 67:24 68:30 75:99 79:7 80:12 88:10 99:70 111:87 121:44 127:14 143:10 170:15 188:6 190:41 200:38 227:30 228:7 242:91'),
            (24,'0:357 1:217 3:332 4:323 6:68 9:43 32:179 34:4 40:9 44:62 47:43 49:36 54:60 56:14 59:182 61:86 75:36 76:111 78:37 79:51 80:92 88:17 100:95 108:11 111:77 127:36 128:26 146:41 160:73 181:27 191:44 202:174 228:56 231:40 232:156'),
            (41,'0:48 1:17 2:3 3:34 4:27 6:14 13:10 18:3 32:21 34:1 35:3 38:11 43:1 49:14 53:10 57:10 59:17 62:6 68:1 75:5 76:13 78:7 80:3 98:10 99:14 108:4 127:5 146:14 176:11 200:1 201:8 227:13 231:16 242:11'),
            (15,'0:196 1:58 3:116 4:110 9:4 29:84 34:43 36:84 43:44 44:25 49:18 57:31 59:31 62:56 75:6 76:98 98:26 99:26 111:90 116:4 118:4 124:6 130:9 154:10 160:31 178:37 188:64 190:6 202:13 204:14 205:33 214:44 231:51 242:105 243:39'),
            (31,'0:80 1:27 3:49 4:28 9:20 13:60 26:2 32:20 36:51 49:19 52:30 53:29 54:5 59:24 62:1 75:53 76:21 78:1 79:12 98:21 99:10 108:27 111:12 121:53 129:3 143:15 151:20 157:20 170:4 188:6 202:25 204:23 230:27 242:12'),
            (32,'0:40 1:16 3:41 4:37 9:2 12:10 14:8 19:3 34:6 36:12 43:15 46:17 49:3 59:19 60:13 72:16 76:29 78:3 79:3 80:37 98:1 99:17 111:23 116:20 118:15 127:16 151:5 169:18 188:23 204:2 205:18 214:4'),
            (39,'0:13 3:16 4:6 6:1 9:4 12:1 13:18 14:6 25:6 32:13 36:1 40:13 42:1 46:6 52:2 75:2 76:8 94:3 98:5 99:10 116:7 127:3 151:11 167:15 170:1 188:3 191:3 205:5 227:13'),
            (34,'0:13 3:9 4:4 6:7 9:7 13:3 27:7 31:1 36:4 49:6 57:5 60:1 72:7 75:5 76:3 80:8 88:7 98:1 111:12 116:7 121:12 128:2 146:7 166:3 169:1 170:4 189:6 204:3 205:3 228:5 242:2'),
            (12,'0:11 3:18 12:7 13:13 14:6 27:2 33:9 42:7 49:6 54:14 57:4 62:6 75:6 76:1 79:2 80:9 88:6 94:11 111:11 116:1 121:2 127:17 151:7 154:2 159:7 169:4 191:2 225:6 227:3 228:1 264:1'),
            (26,'0:2 3:2 6:1 12:1 13:4 14:1 32:1 33:1 42:1 53:3 76:1 88:1 96:1 98:2 99:1 116:2 127:1 159:2 188:1 205:2 230:2'),
            (25,'0:6 3:5 4:5 6:1 13:5 14:6 27:2 33:1 40:1 42:5 43:4 59:5 68:8 76:4 79:1 88:1 94:6 96:2 111:3 121:5 128:2 146:7 151:4 154:1 159:1 169:7 202:2 204:6'),
            (42,'0:3 3:4 4:3 6:1 9:1 13:3 14:1 29:2 32:1 42:2 51:1 68:2 80:3 94:2 99:4 116:1 127:2 151:3 169:2 188:3 200:1 204:2 228:4'),
        ],[
            (1, [], 10, '0:126 3:126 4:158 6:69 9:74 13:40 19:2 34:123 49:183 59:160 76:160 79:138 88:15 94:74 96:59 98:62 111:2 127:40 128:17 146:17 169:12 170:15 188:12 204:32 205:42 225:40 234:5'),
        ]),
        (41,[
            (35,'0:788 1:407 2:125 3:771 4:551 5:212 8:229 13:189 24:369 29:178 32:123 34:95 35:9 43:113 49:271 53:143 54:106 58:12 59:410 62:219 78:311 79:203 80:39 89:55 104:12 120:62 141:239 142:13 153:18 160:133 171:146 182:51 197:161 208:229 210:38 220:229 221:276 227:77 228:418'),
            (24,'0:295 1:182 3:314 4:306 5:105 8:86 24:46 32:172 34:15 38:21 40:42 45:5 47:66 49:44 54:55 57:15 59:126 61:100 68:46 75:8 76:215 78:90 80:93 89:4 101:68 124:32 142:69 144:63 153:40 160:83 171:35 182:86 197:19 201:25 209:71 210:36 232:76 258:55'),
            (39,'0:115 1:35 3:142 4:78 5:85 8:58 13:111 18:24 19:7 24:30 25:19 29:15 32:40 38:38 40:20 43:12 47:37 49:25 59:33 76:116 79:26 89:7 118:75 120:4 127:26 141:3 142:8 153:88 165:66 171:41 177:8 182:10 192:42 208:58 220:58 221:26 241:26'),
            (37,'0:815 1:169 3:527 4:503 5:185 8:473 13:497 18:145 19:24 24:105 25:19 26:168 29:138 32:25 33:51 34:213 38:118 45:4 49:311 53:362 54:118 57:473 60:169 76:476 89:16 96:168 97:16 120:151 124:84 128:239 144:188 153:191 192:46 221:151 241:312 258:373'),
            (15,'0:32 1:11 2:8 3:49 4:35 5:28 8:11 29:4 49:18 59:21 62:9 67:7 76:21 94:7 98:10 99:4 116:3 118:26 124:1 127:14 142:25 144:9 153:7 160:4 176:17 180:1 193:17 197:2 208:11 210:5 221:10 228:5 231:18 242:39'),
            (38,'0:19 1:14 3:30 4:10 5:11 13:7 26:4 31:3 32:2 40:3 47:3 48:1 53:4 54:13 59:8 76:22 89:3 118:10 142:13 144:3 153:5 156:3 160:5 210:27 231:8 242:11'),
            (34,'0:11 1:1 2:2 3:18 4:12 5:13 6:6 31:1 49:16 59:5 61:4 62:1 64:1 80:2 99:4 118:13 120:1 128:5 142:6 144:2 157:2 168:6 171:6 192:6 193:1 208:6 221:6 227:8 231:9 241:4 242:13 262:6'),
            (26,'0:15 3:9 4:1 12:1 13:5 24:3 29:2 33:7 49:3 53:12 54:4 70:1 76:1 78:5 79:1 96:1 99:9 123:3 126:7 127:3 142:3 154:1 159:11 181:1 208:7 227:7 231:5 241:3 242:3 261:4'),
            (28,'0:4 3:8 4:7 5:3 12:3 13:2 19:1 45:2 49:6 53:2 59:3 68:2 72:2 75:3 80:2 89:1 99:3 118:6 128:7 144:1 159:1 193:5 208:2 237:2 241:1 261:2'),
            (12,'0:4 3:5 4:4 5:3 13:2 19:2 49:3 53:1 59:3 76:1 78:2 110:2 118:3 123:2 127:2 128:5 158:3 160:1 171:2 227:5 229:1 237:2'),
            (23,'0:13 3:12 4:10 6:3 12:2 19:1 21:1 32:7 45:5 49:1 53:1 54:2 59:9 68:2 76:5 99:13 118:2 123:3 128:8 138:3 144:9 171:1 192:1 208:3 229:1 231:5 241:1'),
            (25,'3:3 5:3 33:1 40:2 53:1 76:2 80:3 89:1 118:2 141:1 158:2 159:1 171:1 201:1 229:1'),
            (36,'0:6 4:2 6:1 29:3 34:3 40:1 54:4 59:2 75:1 79:1 80:2 99:5 141:4 158:3 208:4 228:5 235:2 249:2'),
            (40,'0:3 3:3 34:1 38:1 40:1 49:2 51:2 54:1 75:1 80:3 98:3 123:1 158:1 228:2'),
            (32,'0:2 3:2 4:1 18:2 59:1 80:1 130:1 141:1 158:1 159:1 160:1 201:1 227:1 258:1'),
        ],[
            (1, [], 10, '0:8 3:8 4:4 12:1 13:6 18:1 29:1 33:1 34:5 49:1 54:5 59:3 98:8 118:1 127:5 141:4 144:3 158:4 162:1 201:3 208:1 228:8'),
        ]),
        (35,[
        ],[
            (1, [[1, 0], [2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0], [8, 0], [9, 0], [10, 0], [12, 0], [13, 0], [14, 0], [15, 0], [16, 0], [17, 0], [18, 0], [19, 0], [20, 0], [23, 0], [24, 0], [25, 0], [26, 0], [27, 0], [28, 0], [29, 0], [30, 0], [31, 0], [32, 0], [34, 0], [36, 0], [37, 0], [38, 0], [39, 0], [40, 0], [42, 0]], 1, '0:1'),
            (1, [[5, 0], [6, 0], [7, 0], [8, 0], [9, 0], [10, 0], [11, 0], [12, 0], [13, 0], [14, 0], [15, 0], [16, 0], [17, 0], [18, 0], [19, 0], [20, 0], [22, 0], [23, 0], [24, 0], [25, 0], [26, 0], [27, 0], [28, 0], [29, 0], [30, 0], [31, 0], [32, 0], [33, 0], [34, 0], [36, 0], [37, 0], [38, 0], [39, 0], [40, 0], [42, 0]], 1, '1:1'),
            (1, [[1, 0], [2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0], [8, 0], [10, 0], [11, 0], [12, 0], [13, 0], [14, 0], [15, 0], [16, 0], [17, 0], [19, 0], [20, 0], [22, 0], [23, 0], [24, 0], [25, 0], [26, 0], [28, 0], [29, 0], [30, 0], [31, 0], [32, 0], [33, 0], [34, 0], [37, 0], [38, 0], [39, 0], [40, 0], [42, 0]], 1, '3:1'),
            (7, [[1, 0], [2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0], [8, 0], [9, 0], [11, 0], [12, 0], [13, 0], [14, 0], [15, 0], [16, 0], [17, 0], [18, 0], [19, 0], [22, 0], [23, 0], [24, 0], [25, 0], [26, 0], [27, 0], [28, 0], [29, 0], [31, 0], [32, 0], [33, 0], [34, 0], [36, 0], [37, 0], [38, 0], [39, 0], [42, 0]], 1, '4:1'),
            (1, [[1, 0], [5, 2]], 9, '0:883 2:285 3:590 4:470 7:410 9:117 13:224 29:26 32:181 35:16 40:181 41:2 45:100 46:24 47:72 49:340 52:151 53:89 54:108 57:182 58:44 59:454 75:133 79:191 80:103 113:124 122:368 142:290 153:29 178:182 182:117 188:160 190:50 191:178 192:286 221:330 228:294 230:243'),
            (3, [[1, 0], [6, 2]], 9, '0:387 2:71 3:197 4:316 7:203 9:13 13:68 32:98 35:12 40:165 43:19 49:193 52:84 59:133 60:72 72:44 73:25 74:5 75:9 78:62 79:62 80:129 81:8 113:131 121:58 122:30 153:5 189:20 190:72 192:91 194:39 197:13 206:41 208:66 220:71 228:5 230:203'),
            (1, [[1, 0], [7, 2]], 9, '0:1913 2:1002 3:1350 4:882 7:564 12:87 13:300 32:134 40:313 41:391 49:837 52:300 54:600 57:89 59:844 65:86 69:87 73:307 75:528 78:204 79:319 80:175 113:121 121:153 122:551 124:39 141:515 142:217 153:40 190:131 191:36 214:218 217:87 220:358 221:1078 227:46 228:469 230:650'),
            (1, [[1, 0], [13, 2]], 9, '0:366 3:205 4:182 7:195 9:34 13:172 29:1 32:37 34:34 40:29 41:95 45:34 49:223 52:90 57:39 59:7 62:32 75:131 78:73 79:102 80:19 88:34 89:34 113:74 121:234 122:20 142:46 153:67 178:59 189:26 191:104 192:75 208:52 210:17 220:6 221:69 225:47 230:147'),
            (1, [[3, 0], [39, 2]], 9, '0:1366 2:5 3:1732 4:973 5:634 13:437 18:31 24:731 45:197 49:551 52:182 59:642 61:217 62:161 68:259 75:79 79:511 80:370 81:354 86:268 88:297 89:255 101:13 111:590 113:1247 121:500 122:217 160:126 178:268 180:25 188:758 197:337 210:32 221:741 227:33 228:619 230:268'),
            (1, [[4, 0], [16, 2]], 9, '0:658 3:571 4:772 5:342 7:429 13:224 15:281 18:10 24:228 25:65 34:99 38:58 41:231 52:95 54:50 59:598 61:177 72:27 73:140 78:197 80:299 81:281 88:13 89:61 101:70 111:4 121:264 124:345 182:106 188:152 197:130 208:206 217:84 221:143 227:238 228:45 230:323 251:9'),
            (2, [[6, 0], [17, 2]], 9, '0:1409 1:350 3:1938 4:520 5:585 9:6 13:611 15:564 24:19 32:414 41:68 43:624 44:90 45:128 46:62 47:6 49:879 52:611 58:114 68:466 75:966 78:809 81:221 82:62 88:557 111:482 121:662 122:10 141:387 149:34 156:451 171:250 188:963 189:62 221:291 228:277 242:73'),
            (6, [[1, 2], [10, 0]], 9, '0:975 1:111 2:14 3:1060 5:1025 7:940 13:458 15:580 24:179 25:326 28:203 40:368 47:755 49:624 59:548 62:116 68:13 75:360 79:248 80:34 81:67 100:34 111:1542 122:965 124:329 151:496 160:424 182:363 188:219 189:232 190:32 191:181 208:207 209:355 218:166 225:458 227:884 230:119'),
            (1, [[3, 2], [13, 0]], 9, '0:295 1:81 2:61 3:328 4:192 7:72 9:105 13:78 15:190 34:11 40:196 43:142 45:71 49:97 52:78 54:47 59:103 64:42 68:18 75:83 80:67 81:22 111:129 113:7 124:50 133:13 142:1 151:83 171:83 188:89 208:63 217:9 221:87 227:23 228:66 230:72 242:59'),
            (6, [[13, 0], [23, 2]], 9, '0:1347 1:276 2:141 3:1516 4:1091 5:653 7:328 13:313 15:460 24:15 32:183 34:641 40:935 44:355 45:84 47:216 48:59 49:543 52:313 58:26 59:357 68:196 75:508 80:766 86:155 111:596 124:299 151:327 171:336 178:184 180:75 188:708 197:267 208:328 227:525 228:288 230:484 242:125'),
            (1, [[13, 0], [31, 2]], 9, '0:779 1:282 2:255 3:985 4:679 5:221 7:15 13:34 15:162 24:48 32:107 33:194 40:308 43:185 44:46 47:199 49:169 52:30 54:100 58:22 59:488 64:34 68:149 80:432 88:176 111:287 127:48 151:44 159:5 166:4 178:11 188:345 209:15 210:358 221:72 227:549 228:181 230:15'),
            (1, [[17, 0], [19, 2]], 9, '0:295 1:163 3:294 4:201 5:68 7:106 9:37 13:52 24:21 34:147 40:95 44:52 45:18 47:8 48:105 52:52 54:40 58:26 59:103 61:15 62:79 78:120 79:96 80:36 111:148 121:17 122:73 159:54 171:2 178:106 192:2 193:69 208:106 221:118 227:35 228:141 230:106 242:18'),
            (1, [[4, 2], [20, 0]], 9, '0:138 1:105 3:116 5:62 7:73 13:135 24:34 35:38 40:4 41:18 45:15 46:1 47:17 49:135 54:92 57:6 60:2 62:16 75:56 78:32 82:7 83:4 88:27 113:27 121:19 122:11 149:35 153:25 156:40 171:10 175:8 178:53 190:31 208:31 210:46 221:34 229:27 230:83'),
            (5, [[20, 0], [42, 2]], 9, '0:134 3:131 5:48 7:69 9:18 13:113 15:113 24:39 35:63 45:1 49:120 54:85 57:1 59:32 62:27 68:2 75:47 78:44 79:32 80:10 88:40 121:2 122:22 149:13 156:66 171:30 175:12 178:34 190:7 197:14 206:14 208:36 210:41 220:15 221:22 228:21 229:24 230:69'),
            (1, [[15, 2], [23, 0]], 9, '0:803 2:95 3:661 4:267 6:106 7:233 12:197 13:519 15:397 24:341 26:48 32:83 43:264 45:47 47:41 49:514 52:338 53:181 54:133 57:139 59:88 62:295 68:134 73:35 78:247 81:51 111:214 113:106 121:125 122:195 151:197 171:57 178:23 189:40 208:165 220:275 228:21 230:339'),
            (1, [[23, 0], [24, 2]], 9, '0:182 3:116 4:60 7:84 9:18 13:73 15:98 24:35 47:10 49:81 52:73 57:9 59:21 62:25 81:7 111:67 113:22 121:80 149:3 151:8 153:68 156:7 160:11 178:35 188:5 192:45 206:18 208:50 214:32 217:6 220:25 221:17 227:32 228:4 230:84 242:98'),
            (1, [[23, 0], [28, 2]], 9, '0:347 1:71 2:73 3:156 4:160 7:211 9:53 13:19 15:9 24:4 25:46 43:55 45:25 49:231 52:19 57:64 59:78 62:39 68:37 79:51 82:32 104:31 109:18 111:221 121:47 122:200 171:53 178:136 188:50 206:37 208:40 217:32 218:21 227:23 228:44 230:244 242:232'),
            (1, [[23, 0], [32, 2]], 9, '0:184 1:61 3:116 4:103 7:84 12:16 13:41 15:43 24:30 25:7 27:2 32:38 33:29 43:12 44:26 49:92 52:18 53:1 54:7 57:47 59:27 62:80 79:38 111:56 122:28 143:13 153:8 166:22 171:2 178:47 182:16 189:14 208:37 221:26 228:90 230:68 242:82'),
            (1, [[23, 0], [38, 2]], 9, '0:400 1:56 3:239 4:174 7:161 13:220 15:121 24:127 33:4 43:30 49:257 52:61 53:69 54:44 57:59 59:22 61:13 62:96 68:149 78:115 110:90 111:6 113:86 122:95 124:38 127:33 160:22 178:52 189:71 209:11 221:8 227:58 228:24 230:161 242:43'),
            (1, [[12, 2], [25, 0]], 9, '0:150 1:43 2:9 3:106 4:101 5:50 7:59 13:18 15:32 24:52 32:34 40:7 45:113 59:56 62:56 68:49 75:17 79:47 80:13 86:35 88:50 89:10 111:23 113:20 121:31 122:30 142:58 154:15 168:8 171:32 188:10 189:83 190:11 208:48 221:38 227:3 230:94'),
            (1, [[25, 0], [26, 2]], 9, '0:294 1:23 2:37 3:311 4:219 5:106 7:72 13:11 15:110 26:13 32:87 40:173 44:106 45:92 59:157 62:77 68:17 72:169 75:39 79:133 86:17 89:11 111:148 121:143 141:22 149:70 151:36 153:20 156:17 171:51 175:32 178:88 188:71 189:2 208:40 227:85 230:89 242:21'),
            (1, [[25, 0], [29, 2]], 9, '0:332 1:63 2:102 3:391 4:208 5:68 7:9 15:1 25:1 32:53 35:4 38:4 40:202 41:76 45:112 54:57 59:111 68:82 72:106 75:64 78:95 79:87 80:4 88:68 104:124 111:143 113:84 122:94 142:45 153:35 154:5 171:68 188:155 190:9 221:41 227:97 230:9'),
            (1, [[25, 0], [34, 2]], 9, '0:318 1:157 3:254 4:190 5:82 7:132 13:79 24:11 26:19 32:95 40:111 44:14 45:62 53:60 54:38 59:156 62:40 68:25 75:74 79:175 80:70 86:14 88:43 89:19 111:131 113:16 121:23 124:109 151:39 153:85 154:26 171:44 178:6 188:65 190:31 208:101 227:155 230:146'),
            (1, [[25, 0], [37, 2]], 9, '0:1300 1:616 2:168 3:1620 4:691 5:590 7:380 12:111 13:79 24:151 32:346 40:31 43:387 45:436 53:79 54:13 59:827 62:583 72:169 75:793 78:210 79:659 88:513 111:644 113:459 121:369 122:43 142:586 151:187 153:135 171:700 178:3 189:377 208:380 221:428 227:120 230:380 242:447'),
            (6, [[25, 2], [30, 0]], 9, '0:1898 1:421 3:668 5:102 7:827 13:908 15:131 18:367 32:104 34:290 40:403 43:15 49:1579 52:837 54:451 60:138 73:52 78:1073 80:19 86:505 89:71 98:1 99:90 111:889 121:589 124:98 142:204 178:641 191:39 193:31 208:89 209:544 217:74 218:28 220:450 227:64 230:1332'),
            (6, [[13, 2], [40, 0]], 9, '0:267 2:30 3:321 5:133 7:79 15:261 24:6 38:4 40:13 43:43 45:59 47:11 49:42 52:193 59:69 62:175 75:49 78:140 79:28 80:65 81:4 89:117 121:108 122:2 149:27 153:230 178:4 189:60 192:75 197:20 208:79 220:15 221:108 228:149 230:79 242:63 250:86'),
            (1, [[8, 2], [42, 0]], 9, '0:262 1:146 2:101 3:304 4:128 5:138 7:95 13:199 32:36 40:13 43:146 45:33 47:121 52:192 54:5 62:70 64:51 68:97 72:32 75:136 77:85 78:160 86:1 89:7 101:15 109:28 111:73 121:105 124:12 160:43 171:11 178:57 188:93 197:54 208:68 228:72 230:12 242:9'),
            (2, [[13, 2], [42, 0]], 9, '0:344 1:193 3:266 4:102 5:56 7:108 13:155 24:65 29:32 40:12 43:29 45:36 52:112 54:27 57:28 61:195 68:34 72:72 75:93 78:209 86:25 89:43 111:85 121:175 141:29 142:28 151:21 153:119 178:102 180:13 188:87 190:32 197:36 209:49 221:86 228:13 230:102'),
            (1, [[14, 2], [42, 0]], 9, '0:351 1:154 3:218 4:134 5:49 7:76 13:130 18:18 24:124 40:2 43:87 44:18 45:144 52:104 54:16 61:141 62:22 72:93 75:112 78:85 81:23 86:106 89:26 111:55 113:54 121:126 124:48 141:82 151:30 178:121 188:63 192:97 197:5 209:62 210:38 217:14 230:182'),
        ]),
        (34,[
            (37,'0:932 1:384 3:781 4:260 5:68 13:562 15:82 18:68 24:219 34:247 36:219 41:14 49:68 52:534 57:219 61:41 62:14 76:603 80:27 81:41 89:27 111:178 121:27 122:192 128:164 135:137 144:219 156:329 178:178 182:68 202:562 221:219 232:137 241:151 258:41'),
            (39,'0:686 1:462 3:810 4:162 5:314 13:478 15:137 24:87 36:41 49:210 52:478 59:139 62:324 75:45 76:356 78:342 87:149 88:116 116:67 118:75 122:259 142:360 143:139 151:122 170:41 171:12 178:190 192:43 193:96 202:282 208:41 210:312 221:226 231:325 232:48 242:40'),
            (24,'0:26 3:27 4:11 9:10 15:10 25:3 31:2 36:9 49:10 51:1 59:9 73:8 75:18 78:17 88:4 108:1 111:22 113:6 121:16 125:1 128:4 135:1 142:2 144:19 170:3 171:10 178:7 181:6 202:15 210:1 228:5 231:4 232:1'),
            (15,'0:19 3:19 4:11 5:4 9:7 15:6 36:6 49:1 57:6 59:3 75:7 76:14 87:5 88:6 99:12 111:8 113:17 116:2 118:5 142:11 144:3 156:6 178:4 180:8 189:7 193:1 210:7 221:1 228:3 231:5 241:6 242:21'),
            (3,'0:158 3:190 5:35 13:97 14:7 24:63 31:7 49:68 51:97 59:41 62:10 64:10 72:17 75:81 76:39 78:27 88:42 111:103 113:74 121:109 122:10 144:29 156:29 169:9 170:10 171:42 189:1 202:75 208:7 210:34 221:53 233:2 242:34'),
            (25,'0:53 1:24 3:22 4:10 6:5 12:7 15:27 24:4 36:33 41:9 57:11 76:14 108:5 121:9 130:11 135:17 142:49 144:27 151:7 156:3 169:19 170:19 171:1 189:3 193:6 204:22 221:3 231:36 241:19 242:14'),
            (31,'3:11 4:7 9:24 13:2 15:11 29:6 36:13 47:7 51:5 59:6 75:6 78:4 81:11 98:8 99:5 118:7 133:3 142:12 151:11 170:7 171:6 181:1 204:11 216:3 228:15 231:1'),
            (27,'0:1 4:3 6:3 9:6 15:3 27:2 36:4 47:1 49:1 57:5 80:3 81:1 88:3 98:2 116:4 133:2 142:4 144:1 169:1 217:1 220:1 227:2 228:1 231:2 242:1'),
            (33,'3:11 9:10 12:8 13:7 15:1 19:9 24:3 29:5 36:7 49:7 51:7 57:3 78:7 88:7 98:1 99:4 122:3 133:2 134:3 142:11 144:2 146:2 151:2 169:4 181:4 208:3 210:8 231:10'),
            (13,'0:3 3:3 4:1 19:2 27:1 47:2 59:1 80:1 114:1 142:2 170:2 210:3 227:2 231:1'),
            (29,'0:8 3:7 6:3 9:2 14:2 23:1 29:6 49:1 57:5 60:9 70:8 75:1 80:1 81:8 88:1 89:4 98:5 99:1 102:4 122:6 134:3 135:1 144:2 156:3 170:7 228:3'),
        ],[
            (1, [], 10, '0:20 3:20 6:20 12:20 14:8 24:31 41:20 47:23 57:28 60:28 70:11 76:17 78:25 88:28 98:6 99:11 114:25 121:6 122:17 129:11 137:3 142:37 171:8 189:11'),
        ]),
        (39,[
            (25,'0:222 1:96 3:193 4:200 5:178 13:105 32:223 36:207 43:24 44:105 48:80 56:27 58:30 59:189 62:13 69:22 79:189 89:62 94:59 96:66 122:22 142:73 151:33 153:65 159:21 166:17 171:5 178:116 188:16 204:180 220:33 225:27 230:180 232:124 258:14'),
            (26,'0:44 1:13 3:34 4:20 5:16 7:10 13:31 24:18 29:2 34:30 35:9 36:14 47:8 49:17 52:40 78:13 79:3 81:5 94:3 96:1 98:9 99:1 122:3 127:15 135:9 153:20 188:18 191:2 209:9 210:12 212:3 218:15 230:24 232:19'),
            (15,'0:6 1:1 3:3 4:8 9:3 10:1 13:1 18:4 29:1 34:2 43:2 47:3 49:2 56:3 59:5 61:2 96:2 100:2 128:3 153:1 178:1 204:2 210:2 212:2 218:1 230:5 235:4 258:1'),
            (31,'0:3 3:4 4:2 6:3 9:4 13:3 18:4 24:1 29:1 32:1 49:3 52:5 59:2 61:2 79:2 81:2 100:2 122:1 151:3 203:2 218:1 229:2 230:2 258:2'),
            (24,'0:21 3:6 4:2 6:1 9:15 27:31 29:25 35:6 42:2 43:10 47:1 49:7 52:6 56:3 60:2 68:4 69:9 79:23 84:12 94:5 127:2 141:5 151:3 169:27 209:22 210:9 232:24 235:12 249:5'),
            (33,'3:8 4:2 5:1 9:8 13:12 14:7 18:14 27:1 42:3 49:6 52:3 59:2 60:5 76:1 79:3 88:2 122:1 127:4 141:1 151:9 169:4 188:6 204:7 220:3 225:2 227:5 230:5 250:2 251:2'),
            (23,'0:5 3:4 4:4 6:1 43:4 47:4 59:4 60:3 68:2 69:1 94:5 153:1 169:1 208:1 230:1'),
            (30,'0:4 3:3 13:2 18:4 40:1 43:1 47:2 49:1 59:2 68:2 86:1 89:3 127:1 141:1 159:1 169:1 188:1 210:1 229:1 230:1'),
        ],[
            (1, [], 10, '0:991 3:574 4:491 5:9 6:343 13:111 18:315 24:46 27:620 33:269 34:74 43:28 47:74 50:83 59:269 64:74 75:500 79:657 96:9 122:343 127:231 141:398 158:926 169:426 188:222 205:426 225:28 230:398 235:83'),
        ]),
        (25,[
            (24,'0:84 3:72 4:38 5:16 15:11 28:16 33:21 36:28 54:43 57:1 59:33 75:27 76:40 78:6 80:9 88:16 106:5 111:50 113:21 121:27 124:19 128:16 135:31 142:12 144:65 153:15 160:20 178:4 202:13 203:22 230:28 232:5 261:1'),
            (37,'0:42 1:8 3:26 4:17 5:6 13:18 15:14 28:2 32:3 36:21 40:3 42:1 45:1 53:2 54:9 76:26 96:6 111:13 121:22 124:2 128:2 153:26 158:5 159:8 178:21 188:12 193:5 204:22 221:6 225:16 237:1 241:7 243:20'),
            (38,'0:31 3:29 4:9 5:5 7:7 13:9 15:8 32:7 40:10 43:10 53:4 54:16 59:13 75:9 76:13 79:1 89:5 96:5 111:17 113:11 121:9 144:8 153:17 160:3 208:7 214:2 220:7 230:3 231:1 241:4 242:9 243:1'),
            (15,'0:10 3:14 4:15 5:10 13:3 15:4 36:6 59:7 79:2 96:4 110:3 113:5 118:6 124:6 128:7 135:2 142:2 144:6 152:2 154:8 160:1 180:5 188:3 193:5 205:3 221:5 227:10 230:6 242:9'),
            (26,'0:11 3:6 4:1 5:1 13:7 24:3 33:1 36:6 53:6 54:4 75:1 80:1 89:1 96:1 111:2 122:5 123:1 142:1 154:6 159:6 188:2 208:6 221:3 227:1 230:6 242:3 261:5'),
            (33,'3:9 4:3 5:13 13:6 24:1 36:2 53:2 54:7 59:6 62:1 68:6 76:5 79:1 88:1 96:1 121:10 123:5 128:6 130:1 138:5 140:1 144:2 150:1 151:11 154:1 208:6 225:4 237:4 241:2'),
            (36,'0:21 4:11 5:9 13:16 15:8 24:5 26:4 36:9 54:14 59:10 68:11 75:4 87:15 89:5 110:4 121:22 128:10 141:3 144:9 151:9 154:3 159:9 193:5 208:10 225:7 230:7 237:5'),
            (12,'0:8 3:8 4:2 13:2 24:1 53:2 54:1 59:2 62:1 64:1 72:5 76:2 79:1 80:3 111:4 113:2 121:3 128:5 154:3 158:3 171:3 260:3'),
            (17,'0:1 3:2 4:2 5:1 59:2 96:1 121:2 128:2 144:2 219:2'),
        ],[
            (1, [], 10, '0:2 4:1 26:2 43:1 67:1 123:2 141:1 154:2 188:2 205:1 208:1 230:1 237:2'),
        ]),
        (26,[
            (38,'0:42 3:30 4:9 5:6 7:7 13:21 15:11 34:30 42:3 45:1 51:2 54:37 73:3 75:1 76:4 79:4 80:9 81:6 96:1 98:12 111:18 113:8 127:22 133:5 144:8 153:31 188:8 191:1 205:6 209:4 212:8 225:15 228:17 249:3'),
            (36,'0:38 4:20 5:6 9:4 13:9 29:15 33:5 34:17 36:25 47:3 49:21 51:9 54:19 60:3 73:24 75:6 77:5 79:11 80:4 81:7 99:23 110:1 111:19 122:11 127:19 144:9 182:5 188:15 205:1 228:5 232:13 249:23'),
            (23,'0:14 3:11 4:6 9:1 13:6 27:1 36:3 45:4 49:11 51:3 54:6 60:5 78:1 79:4 111:3 122:4 124:1 135:1 182:1 188:3 193:1 205:4 210:3 212:1 225:3 228:5 232:6 261:10'),
            (32,'0:4 3:2 4:4 5:2 29:3 34:3 36:4 49:3 54:2 60:1 75:2 80:4 81:1 96:2 98:2 142:2 190:3 193:1 203:1 220:1 230:1 258:2'),
            (37,'0:6 3:7 4:9 5:9 13:3 29:5 34:7 36:8 49:7 54:2 61:3 64:3 70:2 79:1 80:7 89:3 94:3 96:3 133:5 135:2 158:3 182:1 188:8 191:4 203:4 228:10 243:1'),
            (29,'0:2 3:2 4:1 5:1 13:1 29:2 34:2 36:2 49:2 51:1 61:1 75:3 80:3 96:1 98:2 142:2 180:2 190:1 209:1 228:1'),
            (31,'0:5 3:6 4:3 5:3 29:2 34:4 36:2 47:3 49:1 54:5 61:2 75:1 78:1 98:4 122:1 142:5 158:2 183:3 202:2 203:2 228:7 242:4 261:1'),
            (12,'0:4 3:5 4:1 5:3 27:1 29:2 34:2 49:3 54:5 60:4 75:3 79:1 84:2 88:1 94:3 127:3 142:4 158:1 191:2 227:1 228:3 242:6'),
            (30,'0:2 3:5 5:2 14:1 29:1 34:1 54:4 79:1 80:2 88:2 98:4 116:4 142:6 144:1 183:2 203:1 210:5 228:6 242:2'),
        ],[
            (1, [], 10, '0:7 3:7 4:8 14:1 27:7 34:6 41:1 75:8 79:2 98:1 116:1 122:1 127:7 144:6 152:1 188:7 191:1 210:1'),
        ]),
    ]),
    (23,[
        (43,[
            (37,'0:189 1:129 3:173 4:179 7:9 10:11 11:11 13:19 18:57 22:2 29:9 30:3 34:3 40:25 41:7 43:22 46:5 48:11 49:8 52:9 54:3 56:15 57:8 58:10 61:81 62:50 64:7 68:8 74:2 76:165 80:142 101:12 130:8 159:24 160:15 188:124 190:4 202:35 211:18'),
            (35,'0:386 1:76 2:38 3:214 4:247 11:5 12:8 18:71 28:14 30:13 34:39 35:131 38:71 40:219 43:19 44:98 49:55 65:25 66:21 67:132 68:7 72:54 75:153 80:240 98:39 99:126 103:14 110:39 111:22 121:32 127:15 159:120 162:119 163:42 188:87 190:147 197:14 200:43 243:23'),
            (34,'0:842 1:492 3:545 4:759 6:4 9:98 12:60 13:178 18:82 34:269 36:10 40:334 46:120 49:125 51:106 57:63 58:95 59:121 62:46 64:46 65:112 66:72 68:70 69:63 72:91 75:196 76:290 80:589 99:320 108:106 118:158 130:63 146:67 157:196 162:329 190:286 202:606'),
            (39,'0:160 1:35 2:22 3:132 4:139 12:40 13:61 18:76 32:48 36:14 40:20 42:37 43:7 44:38 52:7 58:19 59:57 67:50 68:27 75:61 76:3 78:43 79:35 94:16 96:38 99:22 100:13 118:2 127:83 129:5 159:105 162:54 190:34 191:29 202:57 203:5 223:17'),
            (28,'0:174 1:17 3:113 4:63 9:25 13:80 14:1 18:65 34:51 35:5 36:26 40:5 42:4 53:81 54:21 57:77 59:19 61:24 65:58 71:41 73:6 75:95 79:30 80:3 86:2 94:26 96:26 98:13 99:17 130:35 138:52 146:87 159:95 191:3 202:144 261:37'),
            (24,'0:82 1:32 3:48 4:88 9:4 11:8 12:6 20:7 32:9 34:40 40:36 43:15 44:9 54:12 58:18 59:1 65:42 75:12 76:37 80:48 100:45 110:8 121:4 138:4 146:37 159:22 160:6 162:10 190:44 197:18 201:8 202:38 228:3 261:8'),
            (13,'0:29 1:8 3:27 4:15 9:1 13:15 18:19 36:3 40:4 43:3 44:2 53:13 58:1 59:2 68:4 76:25 110:2 124:2 127:10 146:2 158:15 159:2 176:2 188:12 197:1 202:11 243:11'),
            (33,'2:2 3:3 4:6 11:2 12:1 13:2 14:4 41:6 43:1 53:1 76:7 79:1 96:1 98:1 99:6 118:2 121:4 146:3 148:1 158:2 190:4 197:5'),
            (12,'0:29 1:4 2:4 3:23 4:20 18:1 28:25 36:1 54:2 58:19 65:5 67:4 69:9 75:10 76:2 79:18 116:3 121:18 127:24 129:1 146:3 147:5 148:1 159:10 174:1 176:2 190:6 197:1'),
            (19,'0:16 3:7 4:3 6:5 10:4 13:6 31:4 43:3 53:3 59:4 67:2 70:5 76:9 79:2 98:1 99:15 116:8 121:3 129:8 146:2 154:1 162:4 188:4 201:2 205:9 243:2'),
            (30,'0:5 10:2 14:1 28:1 32:2 35:2 41:3 43:1 46:2 58:3 70:4 76:2 82:5 96:1 98:4 121:2 129:1 159:2 160:2 200:2 202:2 203:1'),
            (42,'0:2 2:1 3:2 4:4 7:1 14:2 31:2 41:3 43:1 46:1 70:1 71:2 75:2 98:3 99:2 118:2 158:3 160:3 176:1 188:1 205:3'),
            (26,'0:1 4:1 14:1 31:1 34:1 46:1 70:1 71:1 79:1 96:1 98:1 135:1 158:1 161:1 176:1 205:1 207:1'),
        ],[
            (1, [], 10, '0:22 4:29 43:6 44:2 46:12 57:12 62:23 69:1 71:6 75:16 79:2 87:18 96:1 98:29 118:7 121:23 129:1 137:22 143:1 148:8 158:7 160:12 161:2 188:4 194:7 234:1'),
        ]),
        (35,[
        ],[
            (81, [[1, 0], [2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0], [8, 0], [9, 0], [10, 0], [12, 0], [13, 0], [14, 0], [15, 0], [16, 0], [17, 0], [18, 0], [19, 0], [20, 0], [21, 0], [24, 0], [25, 0], [26, 0], [27, 0], [28, 0], [29, 0], [30, 0], [31, 0], [32, 0], [34, 0], [36, 0], [37, 0], [38, 0], [39, 0], [40, 0], [41, 0], [42, 0]], 1, '0:1'),
            (81, [[1, 0], [2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0], [8, 0], [10, 0], [11, 0], [12, 0], [13, 0], [14, 0], [15, 0], [16, 0], [17, 0], [19, 0], [20, 0], [21, 0], [22, 0], [24, 0], [25, 0], [26, 0], [28, 0], [29, 0], [30, 0], [31, 0], [32, 0], [33, 0], [34, 0], [37, 0], [38, 0], [39, 0], [40, 0], [41, 0], [42, 0]], 1, '3:1'),
            (230, [[2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0], [8, 0], [9, 0], [10, 0], [11, 0], [12, 0], [13, 0], [14, 0], [15, 0], [16, 0], [17, 0], [18, 0], [19, 0], [20, 0], [24, 0], [25, 0], [26, 0], [27, 0], [28, 0], [29, 0], [30, 0], [31, 0], [32, 0], [33, 0], [34, 0], [36, 0], [37, 0], [38, 0], [39, 0], [40, 0], [41, 0], [42, 0]], 1, '5:1'),
            (81, [[1, 0], [3, 0], [5, 0], [6, 0], [7, 0], [8, 0], [9, 0], [10, 0], [11, 0], [12, 0], [13, 0], [14, 0], [15, 0], [16, 0], [17, 0], [18, 0], [19, 0], [20, 0], [21, 0], [22, 0], [24, 0], [26, 0], [28, 0], [30, 0], [31, 0], [32, 0], [33, 0], [34, 0], [36, 0], [37, 0], [38, 0], [39, 0], [40, 0], [41, 0], [42, 0]], 1, '30:1'),
            (81, [[1, 0], [2, 0], [3, 0], [5, 0], [6, 0], [7, 0], [8, 0], [9, 0], [10, 0], [11, 0], [12, 0], [13, 0], [14, 0], [15, 0], [16, 0], [18, 0], [19, 0], [20, 0], [22, 0], [24, 0], [26, 0], [27, 0], [28, 0], [29, 0], [30, 0], [31, 0], [32, 0], [33, 0], [34, 0], [36, 0], [37, 0], [39, 0], [40, 0], [41, 0]], 1, '49:1'),
            (419, [[1, 0], [2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [8, 0], [9, 0], [10, 0], [11, 0], [12, 0], [13, 0], [15, 0], [16, 0], [17, 0], [18, 0], [19, 0], [20, 0], [22, 0], [24, 0], [25, 0], [26, 0], [27, 0], [28, 0], [29, 0], [31, 0], [32, 0], [33, 0], [34, 0], [36, 0], [38, 0], [39, 0], [40, 0], [41, 0], [42, 0]], 1, '75:1'),
            (81, [[1, 0], [8, 2]], 9, '0:89111 2:26390 3:81486 4:46573 9:4908 11:5981 13:36080 30:1105 34:37001 40:47358 43:30387 44:5405 45:51550 46:4389 52:35640 62:7526 64:28584 67:6898 68:6990 72:25990 75:24843 79:38015 89:440 119:10889 121:24615 142:17347 159:11161 162:2070 163:13823 180:10449 188:10776 190:18514 192:2746 210:18725 221:6553 230:142 235:2621 243:6965'),
            (81, [[1, 0], [19, 2]], 9, '0:856 3:577 4:524 8:212 9:58 12:86 13:201 29:12 30:102 32:1 34:615 40:343 43:112 44:11 45:288 46:201 49:99 52:57 62:243 67:108 71:201 72:80 75:275 80:299 86:80 89:144 121:270 141:144 142:131 159:287 162:131 177:167 188:181 190:343 192:121 197:144 210:57 220:80 221:170'),
            (81, [[3, 0], [10, 2]], 9, '0:608 2:268 3:697 4:664 5:392 13:331 18:276 30:101 34:226 44:290 45:111 49:169 54:477 62:283 65:86 67:170 68:249 71:183 72:228 75:41 86:129 88:171 89:336 103:32 104:299 121:63 122:65 156:47 159:14 163:88 169:81 180:57 188:74 189:48 190:174 197:216 198:5 210:227 214:43'),
            (81, [[3, 0], [16, 2]], 9, '0:474 2:80 3:592 4:474 5:526 10:78 13:395 18:179 30:373 34:102 45:193 59:372 60:71 62:162 65:106 68:246 71:431 72:94 80:254 86:179 89:448 104:295 113:46 121:42 122:95 123:83 159:230 180:78 185:35 188:190 189:142 191:183 197:359 198:131 209:46 210:105 211:117 212:6'),
            (986, [[4, 0], [31, 2]], 9, '0:3867 3:3316 4:3545 5:1133 13:63 15:1281 18:1525 33:706 34:634 35:648 40:2330 43:645 54:317 61:172 65:644 67:5 68:1145 72:1615 75:542 79:1338 80:3600 89:711 99:610 103:280 104:172 122:206 142:744 162:392 163:648 180:422 185:693 188:844 190:1091 191:593 197:439 210:2059 221:343 230:705'),
            (14, [[1, 2], [6, 0]], 9, '0:3280 3:2443 4:1590 5:1720 13:719 15:1384 18:2901 24:2068 30:148 32:362 34:204 43:830 45:1522 46:1938 48:140 54:474 65:2338 67:44 68:671 75:1203 79:615 80:206 83:125 86:94 88:1047 89:719 100:1061 101:366 104:499 133:94 142:2691 159:1252 180:1001 185:215 188:1072 190:2239 218:225 221:308 230:212'),
            (257, [[4, 2], [7, 0]], 9, '0:117 3:126 4:96 5:83 8:29 13:60 18:70 24:35 29:15 30:29 35:19 40:74 43:72 44:4 45:113 46:14 49:48 59:14 80:10 88:21 89:78 99:8 103:4 113:40 122:27 142:26 151:34 156:9 157:12 159:83 162:45 180:5 188:18 190:20 191:54 192:44 197:28 210:29'),
            (81, [[7, 0], [40, 2]], 9, '0:1631 3:1135 4:1626 5:369 8:423 13:842 18:224 24:279 29:298 30:173 35:956 40:752 43:616 44:126 49:377 54:5 80:1032 86:150 89:165 98:150 100:576 102:353 103:41 104:7 113:350 142:209 151:95 159:582 162:256 163:36 180:204 188:523 190:565 191:150 192:261 197:260 198:14 210:202'),
            (338, [[14, 0], [26, 2]], 9, '0:1357 3:1116 4:1138 5:643 8:189 13:117 15:69 18:1288 34:48 35:35 40:1130 45:322 46:507 49:340 59:462 64:179 65:696 67:260 68:571 69:43 70:55 79:472 80:403 89:152 121:191 122:369 142:613 151:284 156:30 157:5 159:511 170:58 180:393 188:398 190:688 197:358 209:196 210:127 220:196'),
            (649, [[4, 2], [21, 0]], 9, '0:200 1:36 2:30 3:52 4:149 8:30 13:10 18:80 24:7 30:46 40:92 45:91 46:42 52:10 64:6 65:67 67:41 71:10 72:71 73:5 80:21 86:11 98:16 99:4 103:20 104:36 113:8 142:41 155:21 156:7 159:119 162:15 163:25 188:19 190:105 191:27 210:39'),
            (41, [[12, 2], [26, 0]], 9, '0:1288 3:791 4:1025 5:712 8:1073 13:415 15:545 30:679 32:203 33:410 35:164 45:916 54:133 64:42 72:316 73:373 75:524 79:292 80:334 88:121 89:593 99:279 104:464 142:382 159:405 162:136 170:9 180:119 185:334 188:113 189:319 190:836 197:243 198:14 210:670 220:54 221:504 230:187'),
            (81, [[26, 0], [28, 2]], 9, '0:101 3:77 4:77 5:99 8:72 13:65 15:29 30:114 34:38 41:8 43:34 44:13 45:15 52:11 61:4 64:37 65:23 67:9 71:7 75:59 80:3 86:6 88:4 89:54 104:72 122:19 142:58 159:58 162:23 180:45 188:7 190:115 197:93 210:31 218:2 220:6 221:56 243:66'),
            (135, [[26, 0], [41, 2]], 9, '0:1259 3:896 4:921 5:741 7:508 13:683 15:1055 30:945 44:237 46:159 49:39 52:124 54:167 61:616 65:194 72:239 75:1079 79:35 80:886 86:314 88:47 89:559 104:204 127:23 133:18 142:396 159:620 162:88 180:182 188:478 189:171 190:750 191:40 197:676 210:177 220:125 221:304 228:59'),
            (81, [[15, 2], [27, 0]], 9, '0:231 1:21 2:11 4:206 5:92 8:235 12:77 13:51 18:220 24:11 25:5 32:93 35:16 40:85 45:32 49:112 54:18 56:13 65:6 68:34 75:179 80:305 86:106 89:136 104:51 119:30 121:8 142:58 151:3 159:221 162:53 169:7 180:33 189:63 190:213 198:42 199:26 217:68 220:36'),
            (243, [[3, 2], [30, 0]], 9, '0:215 1:49 2:14 3:99 5:185 8:240 13:125 15:41 18:121 30:105 34:11 35:59 40:145 44:32 45:32 46:17 49:4 54:74 59:31 67:101 68:91 72:79 73:4 80:180 86:46 88:33 89:185 100:5 130:7 133:43 134:60 142:215 159:146 163:15 190:203 192:76 198:1 218:48 230:78'),
            (95, [[6, 2], [30, 0]], 9, '0:4970 2:2911 3:6505 5:5030 8:3495 13:4220 15:835 18:1165 30:929 34:307 35:1148 40:3469 45:1627 52:2249 54:2267 59:2911 61:1363 67:454 68:2455 72:3879 73:693 80:1243 89:5030 103:558 104:2412 113:2705 133:430 142:1771 159:1829 190:2099 192:474 197:1036 198:2861 210:2160 217:448 218:255 220:263 223:950 230:604'),
            (81, [[5, 2], [31, 0]], 9, '0:502 1:84 2:170 3:394 4:268 5:384 8:249 11:114 13:199 15:55 18:415 24:61 34:275 40:261 45:398 52:67 54:291 59:5 61:161 64:233 65:39 67:25 71:102 74:183 75:336 89:315 141:136 142:214 157:208 159:139 163:318 177:33 185:258 188:353 190:524 197:158 218:82'),
            (81, [[24, 2], [31, 0]], 9, '0:551 3:581 4:298 5:298 8:330 12:150 13:503 15:51 18:622 34:166 40:320 45:416 49:53 64:81 65:44 71:36 73:31 75:483 86:23 89:446 99:29 113:1 121:58 122:102 134:100 142:199 157:224 159:306 163:22 167:57 170:22 180:3 188:171 189:54 190:366 192:305 197:349 213:174'),
            (149, [[25, 2], [31, 0]], 9, '0:358 3:245 4:144 5:19 8:94 9:23 13:82 18:253 30:29 34:117 40:93 45:236 49:62 52:50 54:110 61:187 64:63 67:53 71:50 75:143 89:32 101:5 103:20 104:103 121:1 134:16 141:29 142:145 159:73 163:9 180:11 188:65 190:155 197:26 211:32 228:6 230:53 235:20'),
            (392, [[31, 0], [32, 2]], 9, '0:609 3:470 4:461 5:391 8:136 13:391 15:177 18:259 30:63 32:150 34:226 40:540 45:435 61:93 62:28 64:174 65:51 67:148 73:179 75:334 86:52 89:391 100:79 103:48 104:47 121:95 122:31 142:148 157:136 159:366 162:291 185:123 188:120 189:230 190:235 197:203 218:65 228:37 230:12'),
            (122, [[31, 0], [34, 2]], 9, '0:1486 2:36 3:1224 4:892 5:514 8:485 13:493 15:250 18:1056 32:198 34:331 40:704 45:909 54:480 61:261 64:139 65:3 67:115 71:596 73:113 75:374 79:364 86:16 89:304 100:143 101:37 123:130 142:560 159:1055 162:213 180:209 188:425 190:647 192:27 197:458 198:55 223:244 230:418 235:59'),
            (81, [[31, 0], [39, 2]], 9, '0:6211 3:6901 4:3462 5:2616 8:1093 9:751 11:422 13:2875 15:1155 18:3017 34:3085 40:3339 45:5214 54:2748 61:61 62:263 64:1911 65:1583 71:328 73:1519 75:4298 89:2875 98:194 101:1372 103:1645 113:1094 121:1649 142:3662 157:1032 159:2660 163:423 180:914 188:802 189:1324 190:1580 192:1787 194:361 197:3789'),
            (41, [[12, 2], [34, 0]], 9, '0:678 3:342 4:374 5:322 8:506 13:178 18:282 24:61 30:187 34:188 35:132 40:178 45:588 64:174 66:62 68:264 72:165 73:76 75:211 80:59 86:151 88:148 89:248 103:38 104:298 120:58 121:153 142:316 156:122 157:102 170:95 180:73 185:174 189:277 190:380 208:50 210:266 221:47'),
            (81, [[13, 2], [37, 0]], 9, '0:128 1:24 3:45 4:74 5:72 8:146 13:105 18:18 24:43 30:64 32:2 34:92 40:10 54:48 62:20 64:3 65:9 68:51 72:73 73:4 79:27 80:65 88:7 89:72 102:1 103:35 104:8 141:20 155:33 156:47 159:32 185:21 190:131 191:1 197:24 218:20 220:4 223:34 228:3'),
            (257, [[37, 0], [41, 2]], 9, '0:1669 1:14 3:581 4:1468 5:331 8:666 13:243 15:747 18:626 24:282 29:19 30:172 34:422 40:573 45:395 46:353 49:354 52:232 61:131 62:299 64:35 65:344 68:256 72:417 74:30 80:974 86:365 89:300 156:215 159:477 188:318 189:365 190:1054 192:31 197:72 199:259 211:44 230:874'),
            (81, [[20, 2], [32, 0], [41, 0]], 9, '0:1046 2:52 3:1134 4:838 5:954 8:683 10:697 18:734 30:700 34:513 38:281 45:50 51:12 53:196 56:471 57:326 59:188 64:517 71:604 72:89 79:223 80:462 89:814 104:312 134:40 142:996 159:501 163:183 180:140 192:484 197:915 207:41 208:29 220:355 221:146 222:166 227:122'),
            (230, [[22, 0], [25, 0], [32, 0], [41, 0]], 8, '1:97 2:26 3:174 4:24 8:26 21:8 24:71 35:31 38:2 45:50 46:6 48:20 54:8 57:6 59:88 64:29 70:12 71:15 75:40 79:41 80:47 89:104 104:23 119:38 131:17 141:58 177:5 180:59 192:8 193:26 197:50 198:43 199:33 208:20 220:26 221:78'),
        ]),
        (34,[
            (37,'0:834 1:375 3:686 4:564 5:104 8:143 9:7 13:270 14:54 18:333 24:61 25:5 30:51 31:78 34:162 40:153 46:115 52:270 57:122 61:175 64:75 65:118 68:5 76:733 80:406 97:122 135:157 141:166 144:133 156:222 157:104 180:166 185:44 190:101 191:92 192:206 202:529 221:69'),
            (41,'0:369 1:2 2:75 3:587 4:178 5:351 12:280 13:122 18:46 24:21 30:234 34:294 40:298 45:8 59:138 61:360 64:62 65:89 71:352 75:217 80:291 82:81 89:122 97:282 104:167 108:130 118:349 142:700 144:442 156:170 157:69 162:21 163:221 170:110 180:509 208:202 210:66'),
            (25,'0:91 3:96 4:91 5:102 12:7 13:41 15:98 40:34 44:16 46:20 59:5 62:15 65:36 68:22 75:54 76:40 80:89 86:42 89:41 113:31 118:66 121:4 142:68 146:21 151:43 156:12 157:57 162:26 180:68 190:62 192:39 202:120 220:42 241:6 243:7'),
            (39,'0:5 3:8 4:1 5:1 9:4 13:5 15:1 18:5 30:2 49:2 52:5 60:3 64:1 71:4 76:4 88:3 100:3 122:2 142:4 147:4 151:2 162:1 180:1 190:1 191:1 202:4 210:3 211:1'),
            (15,'0:61 3:33 4:80 5:9 9:30 18:59 30:2 34:39 36:8 49:11 59:26 60:16 61:8 65:53 71:7 73:25 75:13 76:1 99:20 100:12 130:3 133:23 134:17 142:20 146:65 147:21 163:6 180:18 190:36 191:6 192:8 202:68 243:13'),
            (40,'0:3 3:5 9:3 18:2 26:1 34:1 40:2 49:2 51:6 65:1 72:1 73:1 75:1 76:1 80:4 98:1 99:2 122:3 134:1 147:2 151:1 157:1 202:2 210:1 228:1'),
            (24,'0:8 3:11 5:2 9:3 12:2 24:6 34:6 49:1 51:5 61:2 64:1 65:4 73:3 76:3 80:11 100:7 113:5 121:1 122:2 130:1 133:1 142:10 147:3 151:5 170:4 171:4 190:1 201:4 210:4 228:2'),
            (28,'0:11 3:12 12:7 13:6 18:4 24:5 34:8 36:3 49:3 51:6 57:2 60:1 65:2 73:3 75:6 80:10 86:1 89:1 98:2 99:7 113:5 130:4 142:10 147:2 151:7 170:6 193:3 201:4 210:5'),
            (32,'0:7 3:20 5:2 6:1 9:8 12:7 18:1 36:1 51:5 76:17 80:20 82:2 97:1 98:1 99:6 104:7 111:5 113:8 121:7 122:8 142:14 151:16 171:17 190:2 201:10 210:4 241:4'),
            (31,'0:7 3:7 4:3 5:1 9:1 12:7 13:15 18:5 34:7 40:2 61:5 65:1 86:4 98:9 104:1 113:2 122:2 142:13 147:1 151:9 157:3 162:3 170:5 171:8 201:3 203:3 205:2 228:8'),
            (42,'0:5 3:9 4:3 5:7 12:7 13:13 18:1 25:3 27:2 30:5 40:3 60:3 83:3 86:5 97:5 116:1 121:6 122:5 142:15 146:5 151:8 162:1 171:13 190:4 210:13 228:11'),
            (33,'3:7 4:7 5:3 12:12 13:15 18:6 36:2 49:7 76:1 88:3 97:1 99:1 104:3 121:5 122:4 134:5 142:8 151:4 157:4 162:6 170:4 190:5 208:1 210:11 218:2'),
            (26,'0:5 3:4 13:1 27:2 34:1 60:1 65:1 76:4 98:1 104:1 116:1 122:3 142:5 146:1 147:3 171:4 208:1 210:3'),
            (30,'0:2 3:1 13:1 18:1 65:1 76:1 104:1 121:1 141:2 147:1 157:1 169:1 171:1 208:1 210:1'),
            (29,'0:3 3:3 4:1 5:1 9:1 13:1 27:4 49:1 64:2 75:3 86:1 121:5 141:4 146:2 151:2 162:1 169:2 171:2 205:1 210:4'),
        ],[
            (1, [], 10, '0:12 3:10 4:16 12:3 13:7 14:1 24:16 34:5 40:16 49:2 57:1 59:9 64:3 68:10 87:5 121:11 147:6 151:4 156:3 157:1 189:6'),
        ]),
        (37,[
        ],[
            (42, [[5, 0], [6, 0], [7, 0], [8, 0], [9, 0], [10, 0], [11, 0], [12, 0], [13, 0], [14, 0], [15, 0], [16, 0], [17, 0], [18, 0], [19, 0], [20, 0], [21, 0], [22, 0], [24, 0], [25, 0], [26, 0], [27, 0], [28, 0], [29, 0], [30, 0], [31, 0], [32, 0], [33, 0], [36, 0], [38, 0], [39, 0], [40, 0], [41, 0], [42, 0]], 1, '1:1'),
            (13, [[1, 0], [2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0], [8, 0], [10, 0], [11, 0], [12, 0], [13, 0], [14, 0], [15, 0], [16, 0], [17, 0], [19, 0], [20, 0], [21, 0], [22, 0], [24, 0], [25, 0], [26, 0], [28, 0], [29, 0], [30, 0], [31, 0], [32, 0], [33, 0], [38, 0], [39, 0], [40, 0], [41, 0], [42, 0]], 1, '3:1'),
            (13, [[2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0], [8, 0], [9, 0], [10, 0], [11, 0], [12, 0], [13, 0], [14, 0], [15, 0], [16, 0], [17, 0], [18, 0], [19, 0], [20, 0], [24, 0], [25, 0], [26, 0], [27, 0], [28, 0], [29, 0], [30, 0], [31, 0], [32, 0], [33, 0], [36, 0], [38, 0], [39, 0], [40, 0], [41, 0], [42, 0]], 1, '5:1'),
            (13, [[1, 0], [2, 0], [4, 0], [5, 0], [7, 0], [8, 0], [10, 0], [11, 0], [13, 0], [14, 0], [15, 0], [16, 0], [17, 0], [18, 0], [19, 0], [20, 0], [21, 0], [22, 0], [24, 0], [25, 0], [26, 0], [27, 0], [28, 0], [29, 0], [30, 0], [31, 0], [32, 0], [33, 0], [36, 0], [38, 0], [39, 0], [40, 0], [41, 0], [42, 0]], 1, '8:1'),
            (13, [[1, 0], [2, 0], [3, 0], [4, 0], [6, 0], [7, 0], [8, 0], [9, 0], [11, 0], [12, 0], [13, 0], [14, 0], [16, 0], [17, 0], [18, 0], [19, 0], [21, 0], [22, 0], [24, 0], [25, 0], [26, 0], [27, 0], [28, 0], [29, 0], [30, 0], [31, 0], [32, 0], [33, 0], [36, 0], [38, 0], [40, 0], [41, 0], [42, 0]], 1, '53:1'),
            (13, [[1, 0], [2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0], [9, 0], [10, 0], [11, 0], [12, 0], [13, 0], [14, 0], [17, 0], [18, 0], [19, 0], [20, 0], [21, 0], [22, 0], [24, 0], [25, 0], [26, 0], [27, 0], [28, 0], [29, 0], [30, 0], [32, 0], [33, 0], [36, 0], [38, 0], [40, 0], [41, 0], [42, 0]], 1, '80:1'),
            (13, [[2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0], [8, 0], [9, 0], [10, 0], [13, 0], [14, 0], [15, 0], [16, 0], [17, 0], [18, 0], [19, 0], [20, 0], [21, 0], [22, 0], [25, 0], [26, 0], [27, 0], [28, 0], [29, 0], [30, 0], [31, 0], [32, 0], [33, 0], [36, 0], [38, 0], [39, 0], [40, 0], [41, 0], [42, 0]], 1, '96:1'),
            (68, [[1, 0], [17, 2]], 9, '0:1965 3:1382 4:576 8:237 11:35 13:1281 29:134 30:450 33:46 34:1324 36:210 40:316 43:805 45:231 49:4 53:1192 54:32 57:77 64:330 65:145 68:268 72:657 76:538 80:131 121:46 130:77 135:212 141:143 155:1047 159:134 165:88 180:35 190:542 197:35 202:1202 221:62 237:26'),
            (29, [[2, 0], [31, 2]], 9, '0:2654 3:3114 4:4202 5:2209 8:338 9:137 13:137 28:445 38:58 40:2855 43:1453 56:500 57:128 58:256 60:1749 65:73 69:305 73:15 74:198 76:2791 80:2791 81:79 89:277 96:2346 141:158 144:107 146:1886 155:798 159:2209 177:21 180:500 188:2066 191:1243 193:286 211:1475 220:143'),
            (26, [[3, 0], [13, 2]], 9, '0:112 2:15 3:96 4:113 5:39 11:2 13:34 14:46 18:80 30:58 33:26 35:21 45:23 54:31 58:32 61:57 62:31 64:4 65:39 76:126 79:5 80:92 89:55 96:76 101:5 155:57 159:47 160:8 185:12 190:41 191:62 192:10 201:31 202:65 223:31 237:19'),
            (3, [[3, 0], [30, 2]], 9, '0:4246 2:447 3:3605 4:5000 5:495 11:260 18:3161 24:807 27:537 34:673 45:40 56:630 58:754 61:1166 64:299 65:1395 76:3305 79:528 80:745 122:719 144:1413 155:1208 158:1414 159:479 185:754 188:161 190:222 191:528 192:133 202:3371 207:16 241:381 243:1147'),
            (13, [[3, 0], [40, 2]], 9, '0:1561 2:16 3:781 4:1791 5:439 13:701 18:1051 24:124 29:207 30:449 35:96 53:188 58:439 61:293 62:168 65:722 76:949 80:482 86:20 96:248 102:138 121:146 122:36 144:325 158:49 159:955 169:20 185:96 190:25 191:1173 198:96 201:1178 202:249 223:20 230:309 237:477'),
            (13, [[4, 0], [19, 2]], 9, '0:251 3:230 4:289 5:92 8:34 9:7 11:49 15:92 18:28 24:39 32:42 34:215 40:116 43:98 54:57 57:11 58:28 61:149 64:50 65:93 68:91 74:58 76:92 80:190 89:55 96:149 122:22 141:53 188:14 190:159 192:73 193:7 202:101 220:11 223:4 237:43 241:117'),
            (3, [[4, 0], [31, 2]], 9, '0:278 3:294 4:332 5:61 8:27 11:25 14:36 15:61 18:147 33:27 34:85 35:42 40:162 43:142 54:4 58:19 60:67 61:101 64:41 65:43 68:82 76:182 79:31 80:328 89:7 94:39 96:93 141:8 180:57 185:29 188:155 191:106 192:4 201:18 202:26 223:53'),
            (13, [[4, 0], [33, 2]], 9, '0:335 3:309 4:252 5:38 8:52 9:14 11:12 13:38 15:52 18:86 28:71 33:14 34:195 40:186 43:90 54:1 57:6 61:34 64:97 65:39 70:79 74:31 76:153 80:251 89:69 94:17 96:65 101:71 122:37 130:6 160:13 180:72 188:85 190:49 191:36 193:126 202:128'),
            (13, [[9, 0], [11, 2]], 9, '0:2000 1:208 2:212 4:1530 13:41 18:196 29:545 30:445 34:366 40:643 43:302 54:51 61:2 62:272 64:428 73:445 76:1086 80:948 96:1266 106:42 107:287 123:25 124:2 130:418 141:429 155:42 159:547 185:597 190:475 191:750 192:126 197:137 202:734 223:41 241:371'),
            (13, [[1, 2], [11, 0]], 9, '1:15 3:398 4:578 5:623 8:305 9:141 11:189 13:164 14:47 15:152 18:720 24:165 28:298 30:113 40:261 43:125 45:136 58:280 64:257 65:251 68:18 73:26 76:377 80:107 89:422 104:27 144:35 146:256 159:445 190:191 191:340 201:258 202:130 203:45 220:71 241:44'),
            (13, [[12, 0], [26, 2]], 9, '0:154 1:25 2:10 3:86 4:153 5:46 13:3 18:129 30:28 34:8 36:21 40:104 43:8 54:29 61:6 62:25 65:46 73:3 74:5 76:104 80:83 81:26 89:7 130:3 141:40 146:2 155:47 159:88 180:8 185:13 190:5 191:106 192:39 197:33 230:42 237:47 241:29'),
            (13, [[13, 0], [14, 2]], 9, '0:669 1:139 2:218 3:711 4:729 5:197 8:97 9:134 13:153 18:488 24:176 29:5 33:26 34:124 40:148 42:150 43:192 45:207 53:29 58:87 65:99 73:201 74:26 76:674 80:256 86:88 133:47 141:92 144:160 158:69 159:202 169:242 185:284 192:139 193:219 202:536 237:5'),
            (19, [[15, 0], [26, 2]], 9, '0:161 3:108 4:159 5:35 9:4 15:26 18:123 30:6 34:44 36:8 40:79 43:31 45:102 60:9 62:48 65:38 68:27 76:120 96:15 135:1 137:9 141:41 146:51 155:41 177:2 180:39 185:19 190:9 191:82 192:48 202:56 211:14 237:31 239:5 241:11'),
            (13, [[7, 2], [17, 0]], 9, '0:295 1:77 3:94 4:259 5:92 8:119 9:13 13:73 18:127 30:164 34:33 36:28 40:163 45:51 53:64 54:41 60:57 64:141 65:158 68:53 70:10 73:7 74:58 76:276 80:63 89:8 96:105 146:17 159:92 180:29 190:96 191:171 193:1 203:33 220:39 223:59 241:55'),
            (6, [[15, 2], [17, 0]], 9, '0:307 3:167 4:231 5:93 8:219 13:155 18:127 24:67 29:124 30:29 34:22 40:181 52:40 53:12 54:93 58:39 64:14 65:14 68:68 69:14 73:40 76:132 80:231 89:16 94:10 96:93 101:10 122:88 159:246 165:8 190:112 191:81 193:14 220:11 223:79 258:29'),
            (23, [[17, 0], [28, 2]], 9, '0:221 2:5 3:158 4:342 5:105 8:121 9:47 10:16 13:58 14:26 18:116 30:195 34:16 36:26 38:21 40:184 58:121 61:26 62:16 65:68 68:53 76:263 80:211 89:21 96:179 121:11 122:58 144:32 146:32 159:121 180:37 190:242 230:16 243:47'),
            (13, [[17, 0], [29, 2]], 9, '0:144 3:70 4:158 5:53 7:32 8:18 9:3 13:31 15:10 18:31 24:41 30:130 34:27 35:1 36:24 40:113 58:2 65:56 68:39 69:9 76:83 79:33 80:113 89:32 96:56 101:8 144:23 159:46 180:9 190:103 191:15 192:68 193:3 203:13 220:10 258:2'),
            (26, [[26, 0], [41, 2]], 9, '0:111 1:32 3:75 4:123 5:51 9:38 13:77 15:26 24:4 30:67 33:31 34:45 36:64 43:40 52:3 53:20 54:16 61:21 64:19 65:61 76:93 80:48 81:15 89:38 96:87 146:42 158:23 159:36 190:54 191:71 193:36 197:2 202:113 223:16 228:11'),
            (10, [[28, 0], [30, 2]], 9, '0:670 3:426 4:935 5:237 8:313 11:93 13:65 15:202 18:39 23:6 24:259 29:239 34:519 40:474 45:207 49:4 54:55 64:323 65:189 72:214 73:126 80:302 96:151 97:105 130:10 146:18 155:477 159:55 185:74 191:448 193:330 202:213 211:72 220:11 223:65 241:85'),
            (6, [[26, 2], [31, 0]], 9, '0:328 3:240 4:201 5:69 8:82 9:3 13:53 15:9 18:320 24:1 32:8 33:13 34:49 40:118 45:180 53:24 54:142 58:13 62:61 64:46 74:32 76:260 81:27 86:33 130:33 135:41 141:113 155:54 158:85 159:81 160:21 185:72 190:127 202:139 223:62 237:46 241:26'),
            (13, [[31, 0], [32, 2]], 9, '0:270 1:54 3:260 4:229 5:129 9:2 13:134 15:50 18:48 29:47 30:3 33:165 34:34 40:219 45:171 52:26 53:8 54:69 58:69 61:169 64:6 65:73 73:39 76:190 81:22 89:10 96:120 130:29 133:10 141:37 159:126 180:29 188:98 190:101 202:12 223:90 237:67'),
            (13, [[31, 0], [42, 2]], 9, '0:328 3:291 4:181 8:73 11:72 13:169 15:169 18:124 24:35 30:17 34:90 40:79 45:139 50:12 51:23 53:67 54:50 61:113 64:70 65:20 76:310 81:5 89:67 96:53 106:19 137:29 141:50 155:102 159:142 185:20 190:90 192:55 202:135 234:16'),
            (13, [[25, 2], [39, 0]], 9, '0:660 3:302 4:605 5:330 8:424 9:10 13:385 18:190 24:57 30:613 34:197 40:118 43:409 52:313 56:568 58:62 61:246 64:282 68:24 76:473 81:196 89:72 96:340 106:83 135:29 141:10 155:39 158:18 159:330 180:10 190:47 202:212 211:222 237:52 241:85'),
            (13, [[38, 2], [41, 0]], 9, '0:668 1:180 3:662 4:621 5:225 8:182 11:106 13:60 18:277 30:231 33:246 34:66 38:233 40:7 43:111 45:294 49:36 54:47 56:338 61:391 64:133 65:156 72:168 76:543 79:131 80:349 96:317 135:141 141:145 144:34 159:225 180:332 192:177 197:14 201:173'),
        ]),
        (32,[
            (41,'0:76 2:19 3:188 4:18 5:100 12:23 18:83 21:4 35:8 38:8 45:7 54:69 57:3 58:11 59:4 71:173 76:4 79:72 80:8 89:23 96:10 98:3 118:87 127:42 142:150 144:75 159:100 160:11 163:12 180:89 197:27 201:23 210:73 241:8 256:9'),
            (28,'0:85 3:67 4:33 5:7 9:8 15:11 18:55 35:1 36:13 44:20 54:21 59:19 67:29 71:22 75:45 79:28 80:38 89:15 96:11 100:16 113:28 118:4 126:17 130:2 142:49 144:11 159:41 191:31 192:29 202:20 203:2 210:20 223:3 237:2'),
            (29,'0:15 3:19 4:14 5:14 14:1 18:10 44:12 71:9 76:16 80:1 96:7 113:2 121:15 122:3 127:14 142:16 144:2 146:2 156:1 158:3 159:9 163:5 180:15 190:11 197:8 210:6 214:1 221:4 237:5 241:9'),
            (39,'0:17 3:14 4:20 12:13 18:4 21:10 30:5 43:1 44:1 59:6 68:1 71:10 78:11 79:7 83:9 96:11 104:5 116:9 118:2 127:18 142:10 147:2 159:12 180:1 188:5 190:10 192:7 202:6 203:6 237:7 241:1 258:6'),
            (26,'0:7 3:10 4:5 5:3 12:5 30:5 34:2 71:10 79:9 80:5 83:5 96:8 99:1 104:2 111:1 113:4 116:3 127:6 142:9 147:1 159:2 176:1 180:4 188:2 190:5 192:3 202:4'),
            (24,'0:23 3:4 4:17 9:7 21:23 54:5 57:5 59:12 71:12 80:3 83:9 84:4 100:7 121:7 127:10 137:3 141:10 144:5 146:3 147:7 151:2 159:14 190:8 197:1 202:6 203:13 237:13 258:18'),
            (31,'0:3 3:4 4:7 5:1 12:4 18:2 21:3 30:1 36:1 59:2 83:1 96:2 121:3 137:6 141:2 147:6 158:2 176:1 188:2 192:4 197:3 203:5 237:2 241:1 258:5'),
            (38,'0:11 3:8 4:12 5:4 14:3 18:6 21:3 35:1 38:1 43:6 57:7 59:5 76:8 80:13 84:5 87:2 96:2 104:4 116:7 121:2 127:11 146:5 155:6 176:6 202:4 203:1 210:1 220:10'),
            (36,'0:6 4:9 14:3 18:3 21:3 43:1 57:4 59:2 68:3 80:5 87:4 96:3 116:3 127:6 137:2 146:2 159:4 188:1 192:2 202:1 203:1 227:6 237:2'),
            (42,'0:3 3:6 4:6 5:3 14:2 18:1 21:1 30:1 56:2 68:4 80:8 96:2 98:1 116:5 127:5 130:1 141:2 155:2 178:1 188:1 192:4 197:3 227:4'),
            (21,'0:3 3:2 4:4 12:1 18:3 36:1 56:2 68:1 72:2 80:2 96:1 116:1 127:1 137:2 146:2 159:1 163:1 192:1 202:2'),
        ],[
            (1, [], 10, '0:4 3:8 4:7 5:4 34:2 43:2 49:1 59:7 64:1 68:1 76:6 79:6 80:1 96:4 116:3 121:2 124:1 127:5 141:1 159:4 180:1 202:3'),
        ]),
        (42,[
            (41,'0:34 3:63 4:27 5:58 12:8 13:43 29:2 30:26 32:46 33:21 40:67 53:7 56:24 61:29 65:8 68:1 71:31 89:36 96:42 118:5 127:1 135:2 142:30 144:50 155:3 158:18 162:30 180:30 185:9 209:4 218:10 220:4 228:29 232:10 243:6'),
            (38,'0:52 3:41 4:33 5:46 9:2 13:43 18:13 28:5 29:14 30:10 32:63 40:66 54:24 65:9 71:26 75:22 86:9 89:43 96:36 127:7 142:25 144:29 146:28 151:12 155:7 162:25 169:1 190:50 210:27 211:17 220:8 228:10 230:8'),
            (36,'0:5 4:4 5:13 13:2 29:1 30:6 33:3 40:6 61:8 64:4 65:1 67:1 68:4 75:2 86:14 89:2 96:5 118:2 121:6 142:12 144:2 146:3 158:5 180:10 185:6 188:2 203:4 211:3 221:1 232:2 243:6'),
            (39,'0:52 3:57 4:28 5:48 13:48 18:13 30:31 32:28 33:28 40:69 43:7 44:44 52:14 61:31 64:6 67:11 68:17 71:4 75:10 89:34 96:39 142:24 158:25 162:37 180:14 185:1 191:34 211:3 218:8 232:42 237:2'),
            (28,'0:43 3:38 4:6 5:5 13:8 40:6 53:4 54:34 61:10 65:4 68:8 73:4 75:31 86:6 89:4 96:2 100:33 113:29 124:12 142:34 144:2 146:6 158:11 185:4 192:6 193:1 202:3 243:32 261:8'),
            (25,'0:20 3:26 4:18 5:12 12:3 40:3 43:3 44:9 62:12 67:2 68:7 96:10 113:8 121:15 142:18 146:2 158:18 162:10 180:16 185:2 190:9 197:4 202:10 230:4 243:25 258:20 261:13'),
            (29,'0:10 3:16 4:6 5:1 9:7 13:4 18:4 33:4 51:4 61:2 65:1 100:12 113:6 121:2 127:2 142:8 144:4 158:7 162:1 180:8 185:2 190:2 197:6 210:2 228:17 243:10 261:1'),
            (26,'0:5 3:3 4:3 5:1 30:3 54:2 61:2 65:1 80:1 83:1 96:1 98:1 142:3 147:1 158:2 162:1 190:3 202:3 210:1 228:5 243:4 261:3'),
            (31,'0:5 3:2 4:3 13:2 30:3 40:4 54:2 65:1 100:3 110:2 121:1 158:2 188:1 190:1 192:1 202:1 228:4 235:2 242:1'),
            (17,'0:5 3:4 4:5 5:2 18:1 30:3 40:7 54:1 56:2 68:3 80:3 84:2 100:4 116:2 121:1 158:2 162:1 178:1 192:2 228:4 243:4'),
        ],[
            (1, [], 10, '0:14 3:5 4:4 11:1 25:10 30:1 33:1 43:4 54:4 56:5 67:4 72:11 106:3 107:2 124:13 141:11 146:3 155:10 178:2 180:1 188:1 197:1 202:14 235:10 243:2'),
        ]),
        (5,[
            (41,'0:12 3:12 4:12 5:2 13:4 14:2 30:4 32:6 33:4 34:1 40:12 43:2 45:1 61:3 65:2 73:1 76:13 89:4 96:4 99:2 100:4 106:3 127:1 144:5 159:6 243:6 261:1'),
            (25,'0:82 3:90 4:79 5:16 13:18 14:1 15:69 40:13 62:10 68:15 76:81 79:3 80:11 86:9 89:13 94:4 96:2 97:3 103:6 118:13 121:13 130:8 136:7 142:3 144:4 155:21 159:75 202:76 203:1 223:4 243:64'),
            (26,'0:14 3:10 4:13 9:1 13:1 15:8 30:3 33:1 34:2 49:2 61:2 67:1 73:3 76:7 79:3 80:3 86:2 89:1 98:5 99:1 103:1 122:1 127:4 134:1 142:1 159:10 202:9 211:3 243:8'),
            (36,'0:89 4:87 9:11 13:11 18:47 33:12 34:21 40:62 44:9 67:2 73:5 76:79 80:10 86:15 87:65 89:11 96:11 100:42 121:21 136:26 141:2 146:33 155:1 159:58 202:13 209:15 210:11 211:14 234:6 243:32'),
            (28,'0:48 3:14 4:34 13:8 18:10 30:6 33:7 34:25 40:42 49:18 67:14 68:3 73:9 75:5 80:27 86:25 98:25 100:13 141:6 144:1 146:6 155:2 159:14 210:6 211:8 223:8 234:1 243:5'),
            (29,'0:66 3:96 4:82 9:34 13:12 18:51 33:15 43:6 44:37 49:9 67:4 73:3 76:91 81:22 89:12 98:9 100:40 121:34 127:52 130:2 141:6 155:3 159:51 197:34 210:15 211:2 218:1 234:2 243:27'),
            (39,'0:16 3:11 4:16 12:2 13:2 18:11 30:7 40:7 43:6 68:7 71:2 76:2 79:11 86:3 89:2 104:5 106:1 136:5 159:11 202:11 211:3 217:2 242:5'),
            (17,'0:4 3:3 4:4 30:1 34:2 40:4 65:1 73:1 76:2 98:1 100:2 104:1 121:1 144:1 159:2 243:3'),
            (38,'0:3 3:1 32:1 34:2 67:2 86:1 104:2 106:1 141:3 155:3 202:3 214:1 234:1 243:2'),
            (27,'0:3 4:2 32:1 33:1 49:3 72:2 106:1 107:2 121:1 136:2 141:1 202:3 214:1 234:3'),
        ],[
            (1, [], 10, '0:14 3:14 4:3 9:1 28:1 32:3 33:12 43:2 49:15 61:2 67:12 68:2 72:1 100:1 103:12 107:1 141:12 197:1 202:12 234:1 241:5 243:9'),
        ]),
        (15,[
            (38,'0:46 2:20 3:12 4:36 5:6 11:8 13:1 15:12 34:15 40:25 46:16 59:28 65:20 67:8 71:11 73:15 75:6 79:5 89:1 94:13 96:14 98:15 142:22 144:1 146:16 155:6 162:28 177:15 188:15 190:32 210:14'),
            (25,'0:10 2:13 3:9 4:14 5:7 11:7 15:7 40:7 59:7 62:4 65:9 68:3 75:7 79:3 94:3 96:6 107:1 142:10 144:8 155:3 162:5 180:10 185:8 188:3 190:8 191:6 192:11 221:4'),
            (41,'0:13 3:13 4:15 5:10 11:4 18:6 30:11 34:11 40:12 49:3 56:2 59:5 61:15 71:15 79:1 94:1 99:12 127:3 142:15 144:16 162:11 180:15 185:2 186:2 192:4 218:15 234:5 243:8'),
            (24,'0:8 4:32 11:27 15:30 30:2 34:3 40:1 59:26 61:16 68:3 75:4 79:2 100:6 142:4 144:9 147:25 162:31 179:1 180:3 185:5 190:2 191:10 202:5 210:14 211:5 218:23'),
            (39,'0:2 4:3 9:1 13:2 18:5 36:3 49:2 61:1 75:2 127:1 147:2 162:2 179:2 185:2 188:3 190:2 191:2 193:1 218:1 221:2'),
            (7,'0:10 3:2 4:16 9:1 11:5 15:4 18:5 34:2 36:11 49:2 59:10 96:6 99:1 113:5 146:9 160:1 162:3 188:9 190:13 191:1 192:7 193:6 243:6'),
            (29,'4:2 9:3 11:4 13:2 18:4 36:1 61:1 65:5 75:5 76:1 99:3 113:3 142:3 144:1 146:3 160:1 162:1 180:5 195:2 218:7 221:3'),
        ],[
            (1, [], 10, '0:6 4:13 5:6 11:3 18:8 30:7 40:7 65:15 70:2 75:2 79:7 127:8 146:3 147:5 180:2 188:12 190:5 191:1 192:13 217:9 221:2'),
        ]),
        (1,[
            (39,'0:7 6:1 12:1 13:5 29:2 30:1 33:4 34:1 40:4 59:3 64:3 70:1 75:1 142:2 159:5 162:7 164:1 167:3 170:4 188:2 190:1 191:5 209:1 210:1 218:1 220:1'),
            (25,'0:7 3:2 6:2 12:1 13:4 33:5 35:1 40:5 53:5 59:3 64:1 70:1 76:3 122:1 142:1 144:2 159:6 162:4 170:3 185:1 188:2 191:4 208:1 220:1 223:1'),
            (36,'0:13 6:3 12:2 13:6 30:3 33:3 34:5 40:2 51:8 57:7 59:6 64:5 70:2 73:4 75:1 79:1 80:1 122:4 126:4 127:2 142:4 146:2 159:10 162:8 170:7 183:2 188:8 205:2 209:3 223:1'),
            (12,'0:11 3:3 12:4 13:7 33:8 34:4 40:9 51:7 59:6 64:4 70:3 75:3 79:1 80:2 113:3 127:1 142:5 146:1 147:1 159:11 162:12 170:8 183:1 191:11 197:2 199:1 218:1'),
            (24,'0:10 6:2 12:2 33:6 34:2 40:4 51:3 59:8 64:3 70:2 73:1 79:2 80:4 113:1 122:2 142:6 144:2 159:9 162:10 170:9 191:4 203:4 210:1 218:2 222:1'),
            (27,'0:5 6:3 12:1 13:3 33:2 34:1 51:3 54:3 59:3 64:1 69:1 73:2 75:1 118:1 121:1 122:1 127:1 142:2 144:1 159:5 162:3 188:2 191:2 207:1 208:1'),
            (41,'0:5 3:2 11:3 30:5 33:1 34:2 40:2 56:1 59:3 64:2 70:3 79:1 80:3 127:1 142:4 157:3 160:2 162:6 170:8 185:2 207:5 220:2 222:1'),
            (40,'0:1 3:2 9:1 51:1 59:2 64:1 113:1 122:1 127:1 144:1 170:1 188:2 193:1 223:1'),
            (38,'0:2 3:1 13:1 29:1 40:1 59:1 122:1 142:1 144:1 162:1 170:2 188:1 205:1 220:1 222:1'),
            (20,'0:1 3:1 6:1 11:1 29:2 40:1 59:1 64:3 121:1 127:1 157:1 162:1 170:3 185:2 188:2 191:2 193:2'),
            (30,'0:2 3:2 13:2 30:1 51:2 121:1 127:1 142:1 157:1 188:1 210:1 225:2'),
            (31,'0:3 3:1 4:3 6:1 30:1 59:3 64:2 122:2 142:2 157:2 162:1 188:1 192:1 205:2 222:1'),
            (3,'0:2 4:2 30:1 33:1 59:2 64:2 162:2 188:1 191:2 210:2'),
        ],[
            (1, [], 10, '0:8 3:1 4:16 6:9 9:8 29:1 30:14 59:15 64:16 84:2 122:1 127:7 133:4 142:16 151:1 162:4 185:1 191:15 193:8'),
        ]),
    ]),
    (40,[
        (35,[
            (41,'0:294 1:129 2:104 3:293 4:272 8:102 12:106 13:296 24:40 30:43 33:22 35:102 43:99 49:78 54:128 56:2 57:104 58:56 59:104 60:37 61:27 68:66 70:50 75:53 98:37 101:104 102:7 104:83 142:71 153:1 154:11 155:5 156:7 159:21 162:5 198:106 210:24 220:67 222:7 228:50'),
            (43,'0:315 1:163 2:67 3:275 4:314 7:99 12:85 13:254 25:9 35:56 40:4 43:23 49:139 52:4 54:82 58:25 59:60 61:56 68:115 73:59 74:59 75:81 80:77 84:8 100:39 102:5 103:120 111:63 121:113 127:101 138:10 147:2 151:4 159:25 162:17 188:87 189:59 191:66 199:73'),
            (37,'0:327 1:63 2:53 3:183 4:312 5:25 7:164 9:16 11:33 13:307 15:101 24:88 30:46 35:24 40:15 45:38 49:166 54:88 57:53 60:95 65:1 68:105 73:25 74:73 80:2 104:75 111:47 121:113 141:41 159:34 188:15 189:72 191:139 198:73 212:52 220:6 228:1 230:138'),
            (28,'0:83 1:13 3:78 4:46 12:17 13:74 15:33 24:6 32:15 44:11 49:17 52:1 54:44 57:2 59:16 61:3 68:11 72:15 74:17 75:39 79:16 84:8 98:2 100:33 102:12 111:1 113:40 126:13 142:42 151:8 154:11 169:1 170:8 191:19 192:9 210:44 222:1'),
            (39,'0:31 1:12 2:3 3:13 4:24 12:5 13:31 21:8 30:1 43:2 44:1 49:18 52:2 59:3 68:15 69:2 82:3 83:3 88:1 104:14 122:12 126:14 142:8 162:3 169:3 188:5 190:20 198:3 210:15 229:2 230:12 253:2'),
            (38,'0:25 3:21 4:14 5:4 7:1 12:1 13:21 15:12 35:2 44:4 54:14 57:7 59:2 65:3 67:2 75:3 104:8 111:5 113:8 121:7 126:3 134:3 142:11 147:5 156:13 163:2 188:2 190:2 197:2 210:16 220:7 228:6 230:7'),
            (34,'0:32 3:30 4:29 5:3 7:15 11:5 12:8 13:35 15:9 24:12 49:24 57:5 60:7 68:24 77:7 78:6 83:3 100:6 104:15 109:1 113:24 121:12 133:2 142:19 171:1 180:15 185:7 190:12 192:4 210:3 227:9 228:6 263:3'),
            (42,'0:34 3:27 4:11 5:1 9:1 13:31 21:2 43:17 54:23 68:12 75:11 78:1 83:2 100:19 111:15 113:27 122:7 126:1 127:7 142:10 147:2 155:1 158:6 188:5 190:8 197:1 212:4 216:1 228:1 230:7 235:2'),
            (25,'0:14 3:9 4:13 5:1 13:12 15:5 33:1 43:2 59:3 68:12 79:3 103:1 104:8 113:8 122:1 126:6 142:2 154:4 159:3 170:1 180:1 188:3 190:6 197:1 230:3'),
            (23,'0:12 3:18 4:22 11:5 12:7 13:17 15:7 20:1 49:16 51:2 54:1 58:12 59:3 68:8 79:5 84:1 99:5 100:5 104:6 113:8 121:6 122:2 127:11 134:6 188:2 210:4 212:4 216:3 218:3 234:1'),
            (36,'0:5 4:5 12:1 13:3 20:2 30:1 34:2 49:2 64:1 73:3 79:2 99:1 100:3 127:5 142:1 159:3 163:3 180:1 188:2 197:1 249:3'),
            (29,'0:3 3:1 4:2 13:2 20:1 34:1 49:1 64:1 67:1 98:1 100:1 127:2 142:1 159:2 163:2 190:1 209:1 228:1'),
            (26,'0:2 3:1 4:3 9:1 13:1 30:2 34:1 65:2 79:1 104:3 127:2 147:1 188:2 190:1 210:1 216:1'),
            (31,'0:2 3:6 4:8 12:5 13:3 18:1 30:2 34:5 40:4 49:1 59:2 73:1 74:1 100:5 104:2 133:1 137:3 147:5 163:2 188:3 192:1 197:4 216:1'),
            (32,'0:2 3:1 4:2 18:1 30:1 49:1 56:1 68:1 72:1 80:2 100:1 127:2 163:1'),
            (27,'0:3 4:3 13:1 18:2 40:3 49:2 56:1 59:1 68:2 73:1 80:1 86:1 100:1 121:1 159:1 162:1 234:1'),
        ],[
            (1, [], 10, '0:307 3:400 4:373 11:93 13:279 20:132 30:132 40:400 49:159 58:38 59:27 68:279 69:27 79:121 102:88 104:181 121:137 155:27 157:82 180:27 185:93 188:121 228:93'),
        ]),
        (43,[
            (41,'0:73 1:59 3:80 4:76 6:6 11:8 12:19 13:73 18:4 32:17 33:5 35:7 48:6 49:10 54:24 57:20 58:15 59:22 60:27 64:5 68:9 69:4 74:7 76:56 80:5 84:9 98:15 101:21 118:8 127:19 133:4 138:12 146:12 158:8 159:5 160:5 162:5 201:49'),
            (37,'0:90 1:53 3:61 4:79 7:7 9:10 13:61 20:13 30:11 32:1 33:13 35:1 36:26 43:2 48:8 49:9 52:7 54:14 56:36 57:2 60:14 61:18 68:9 74:10 76:75 80:33 101:10 102:10 111:14 121:8 133:2 146:5 159:15 160:1 188:39 201:36 212:6'),
            (39,'0:144 1:112 2:4 3:157 4:150 12:56 13:156 32:34 35:32 36:34 43:38 44:2 46:17 52:50 58:12 59:42 60:61 64:3 68:7 74:26 76:88 79:17 94:10 100:73 116:8 127:17 151:47 159:11 163:9 188:44 191:43 198:9 201:75 230:20 253:6'),
            (25,'0:325 1:158 3:224 4:314 7:6 11:61 12:13 13:342 27:3 32:33 33:8 36:170 43:36 44:24 48:75 54:86 57:45 59:31 68:120 70:5 76:262 79:26 94:14 102:102 108:12 111:81 116:24 121:102 146:8 159:81 188:42 189:15 191:119 201:193 262:30 264:31'),
            (34,'0:62 1:39 3:65 4:76 9:22 11:16 13:39 18:3 19:5 20:10 25:14 34:28 36:25 51:24 57:13 59:12 60:43 65:10 68:4 73:22 74:3 76:46 80:22 81:2 99:18 100:10 121:15 134:14 146:4 147:32 151:24 189:35 201:32 228:14'),
            (38,'0:23 2:3 3:17 4:23 11:9 12:1 13:5 14:3 18:6 34:20 44:5 48:11 54:11 59:10 67:2 73:19 76:2 80:4 98:19 102:6 111:4 121:7 127:27 138:9 146:1 147:13 151:2 188:6 200:1 201:5 212:12 234:4'),
            (28,'0:55 2:7 3:34 4:42 12:5 13:28 23:1 30:9 33:6 34:12 36:26 49:14 54:18 59:19 60:27 68:4 72:9 73:26 75:6 77:2 80:11 100:33 138:8 146:6 147:5 151:3 159:15 188:23 225:9 261:26'),
            (23,'0:6 2:1 3:6 4:7 9:1 12:2 13:6 20:2 33:1 44:2 48:1 49:5 54:2 58:3 60:2 73:1 76:4 84:1 100:4 110:1 121:3 127:6 188:3 212:1 261:2'),
            (29,'0:14 3:15 4:22 9:5 11:6 13:3 18:9 20:3 34:4 44:8 49:4 51:2 64:2 65:2 68:4 76:5 80:1 81:10 96:6 99:6 121:8 127:19 159:12 162:7 190:9 197:5 228:12'),
            (42,'0:12 3:12 4:13 9:8 13:6 18:6 30:8 40:1 43:1 54:5 65:5 71:3 78:1 80:5 83:1 86:2 100:7 111:7 121:6 127:8 133:2 147:8 158:4 188:8 190:6 197:6 201:5 228:6 232:6'),
            (32,'0:9 3:8 4:15 9:5 12:2 18:7 20:1 30:6 34:1 59:3 60:1 76:8 79:4 80:5 81:6 99:4 100:3 127:9 137:1 159:9 163:7 188:4 190:2 197:1 201:4 216:5'),
            (31,'0:3 3:2 4:4 12:1 13:2 20:1 28:1 30:1 34:1 40:2 65:1 73:1 76:1 79:2 134:1 159:3 162:1 188:1 190:1 201:2 261:1'),
            (36,'0:6 4:6 13:1 20:4 34:2 49:1 57:1 65:3 73:2 79:3 80:2 86:3 100:1 103:1 127:6 159:4 188:5'),
            (26,'0:3 3:2 4:3 9:1 13:2 30:1 34:1 43:1 54:1 65:1 76:3 80:1 84:1 91:1 94:1 98:2 127:2 146:1 159:2 190:2 201:2'),
            (27,'0:3 4:3 13:1 18:2 40:3 49:2 56:1 59:1 68:2 73:1 80:1 86:1 100:1 121:1 159:1 162:1 234:1'),
        ],[
            (1, [], 10, '0:32 3:36 4:36 11:4 13:17 20:17 28:4 40:32 43:4 49:2 59:15 68:19 72:1 76:16 79:2 102:15 121:19 146:16 157:17 188:17 197:4'),
        ]),
        (41,[
            (37,'0:963 1:503 3:780 4:479 8:146 13:844 14:37 20:165 24:165 30:55 33:156 34:8 35:100 45:156 49:92 53:125 54:396 56:63 57:157 58:29 60:514 68:41 69:8 76:800 84:37 101:166 120:6 123:7 141:351 155:48 158:145 192:5 201:340 220:150'),
            (38,'0:30 1:20 2:1 3:30 4:15 12:6 13:31 20:3 24:5 35:8 54:21 56:1 57:4 59:4 69:6 75:1 76:22 79:1 80:1 98:4 102:3 118:1 120:2 126:1 142:15 144:2 155:8 156:5 162:4 163:1 198:4 201:2 210:28 218:1'),
            (39,'0:35 1:18 2:9 3:37 4:38 12:13 13:32 33:7 35:7 43:6 49:6 56:8 59:7 60:7 64:4 67:1 68:4 72:1 76:13 79:3 100:29 104:1 116:4 118:1 123:3 126:11 127:3 142:10 159:12 171:9 185:9 192:15 198:3 201:12 209:3 232:12'),
            (34,'0:31 1:22 3:39 4:37 8:5 12:17 13:29 20:3 24:6 35:3 49:18 57:9 58:6 59:3 60:10 62:8 64:3 68:4 76:24 80:10 100:8 118:11 142:11 144:6 156:2 162:4 171:11 185:6 192:8 201:16 210:9 262:9'),
            (28,'0:23 3:11 4:13 12:1 13:18 24:1 30:3 33:4 35:3 49:9 54:11 57:5 59:6 60:3 68:4 70:1 72:3 73:2 75:6 100:5 102:3 110:4 118:1 123:1 126:13 144:6 159:6 192:2 201:6 209:2 222:6 261:11'),
            (29,'0:73 1:9 2:3 3:53 4:84 11:27 13:70 20:9 29:11 32:5 33:16 45:26 53:8 57:39 58:14 59:3 68:9 69:5 76:47 99:22 100:34 123:22 126:47 127:14 142:4 158:1 159:49 180:8 197:27 208:8 228:9 232:29 261:25'),
            (25,'0:19 3:20 4:18 12:11 13:16 21:9 24:1 41:8 48:1 54:12 57:4 59:3 76:13 79:8 84:5 96:3 110:6 116:11 126:5 128:4 137:1 142:1 144:5 155:8 159:5 185:1 192:10 201:21 231:2 232:4 261:10'),
            (23,'0:9 3:10 4:15 12:8 13:10 20:5 32:2 33:3 45:4 49:8 54:3 58:4 59:1 61:2 76:5 79:4 84:1 100:12 116:5 123:2 126:4 127:12 138:1 185:1 186:1 192:8 216:5 247:1 249:2 261:1'),
            (26,'0:2 3:2 4:2 5:1 12:1 13:2 30:2 34:2 71:1 79:1 80:1 99:2 127:2 142:2 158:1 159:1 162:2 180:2 201:2 216:2'),
            (36,'0:12 4:8 13:5 18:5 30:6 34:2 40:7 54:4 57:5 59:1 64:2 68:1 75:2 76:3 100:7 127:1 141:4 159:6 192:3 201:3 209:1 232:5 235:6 249:6'),
            (32,'0:5 3:4 4:5 12:1 18:4 30:2 45:1 56:1 59:1 79:1 80:2 100:2 127:3 137:2 141:1 158:1 159:2 180:1 192:2 201:3 216:1 235:2 258:3'),
            (31,'0:1 3:1 4:2 12:1 13:2 30:1 34:1 40:2 49:1 58:1 100:2 162:1 216:1'),
            (42,'0:5 3:4 4:4 5:1 13:4 18:2 30:2 40:3 54:2 56:2 60:1 68:2 80:2 100:3 116:1 124:1 141:2 158:2 162:2 197:1 201:1 228:4'),
            (24,'0:8 3:2 4:8 20:4 30:2 34:2 40:7 43:1 49:6 56:4 60:1 65:1 68:5 73:2 80:7 100:3 104:1 162:4 234:1'),
            (15,'0:2 3:1 4:2 13:2 18:1 30:1 40:2 49:1 56:1 68:1 72:1 98:1 192:1'),
        ],[
            (1, [], 10, '0:14 3:14 4:9 12:4 13:14 30:4 33:9 34:2 40:14 54:9 56:4 59:4 68:5 69:1 76:8 79:4 84:4 98:9 104:9 116:3 141:4 159:11 201:4'),
        ]),
        (37,[
            (25,'0:91 1:46 3:57 4:72 11:8 13:82 14:1 15:9 25:14 35:14 36:42 43:3 54:28 56:40 57:2 68:18 74:9 76:50 102:10 111:21 121:12 122:19 144:18 155:9 159:27 185:4 188:8 191:1 192:8 198:2 199:3 201:53 220:2 222:6 230:14'),
            (34,'0:139 1:48 3:123 4:121 9:61 13:136 15:42 20:28 24:42 30:22 36:46 49:73 52:71 57:67 60:64 74:54 76:85 80:17 97:23 101:9 111:8 121:31 122:28 133:3 144:37 146:10 149:10 169:1 180:7 182:16 189:37 201:90 211:30 216:10 220:4 228:17'),
            (39,'0:1746 1:834 3:983 4:1163 7:339 9:254 13:1666 15:133 20:348 24:498 30:209 34:205 36:217 43:223 48:67 49:563 52:837 56:883 60:505 68:388 74:254 76:564 79:207 96:187 122:271 159:327 188:147 190:133 201:939 212:334 230:460 235:127'),
            (36,'0:183 4:143 7:3 9:17 13:104 15:84 18:19 20:5 24:15 28:4 33:1 34:22 36:96 54:57 57:66 60:33 73:60 76:22 94:13 102:4 111:57 121:56 144:68 146:19 155:41 159:72 188:77 197:17 201:51 212:19 230:99 235:9 249:74'),
            (26,'0:1707 1:639 3:1268 4:1250 5:161 9:119 11:13 13:1194 15:708 24:198 29:153 36:240 49:172 51:457 54:293 60:1057 73:301 76:629 80:21 81:293 111:293 122:499 133:293 144:491 153:13 158:40 159:491 188:806 191:431 201:703 212:491 228:13 230:565'),
            (42,'0:152 3:128 4:95 11:48 13:94 18:106 24:7 29:7 33:6 36:72 45:100 48:10 56:46 68:44 73:26 74:48 80:5 111:88 121:81 128:73 133:38 141:17 155:73 158:10 160:1 169:82 178:23 185:1 201:55 230:16 258:65'),
            (5,'0:90 3:82 4:100 7:10 9:10 13:58 15:50 18:6 25:2 34:5 40:17 49:59 60:25 73:11 74:10 76:36 80:18 102:18 104:24 121:40 137:14 144:25 159:16 194:3 199:10 201:29 204:7 212:8 220:30'),
            (6,'0:37 3:23 4:39 5:1 9:4 11:6 13:15 15:30 20:7 24:9 30:5 34:4 56:25 58:11 76:23 101:1 121:2 133:4 136:1 141:9 144:14 159:29 160:19 169:8 178:1 185:7 188:33 212:25'),
            (30,'0:17 2:8 3:8 11:7 13:2 18:9 20:6 34:1 36:12 40:10 45:14 49:2 51:16 56:16 61:5 74:7 76:12 102:1 111:8 133:1 137:1 169:8 185:2 188:10 192:2 197:4 212:4'),
            (31,'0:4 2:2 4:6 11:2 20:3 24:3 34:1 36:3 40:2 48:1 61:1 74:1 76:2 81:1 137:1 155:1 158:2 160:3 197:1 205:6 212:3'),
            (29,'0:10 2:3 4:15 7:4 11:5 13:3 19:4 20:1 27:10 33:2 34:5 36:11 48:1 56:7 60:4 74:5 76:10 80:2 144:3 146:4 155:4 197:4 205:8'),
            (28,'0:3 2:3 3:2 11:1 13:1 24:4 38:4 56:1 60:3 68:1 114:1 178:3 188:3 212:2 216:1'),
            (33,'2:2 3:2 4:3 13:1 20:1 27:3 30:1 39:4 54:1 60:4 76:4 84:1 144:1 188:1 197:3 204:2'),
            (16,'0:3 3:2 20:1 36:1 38:1 40:1 47:3 54:3 56:1 58:2 69:2 74:1 91:2 188:3'),
            (23,'0:4 4:3 27:3 36:2 54:1 60:2 76:3 81:4 111:1 114:4 137:2 161:1 204:4 212:1'),
        ],[
            (1, [], 10, '0:6 3:1 18:4 27:2 30:2 38:6 56:5 60:1 65:4 76:2 80:3 146:3 158:1 161:1 172:4 180:2 192:2 201:6'),
        ]),
        (38,[
        ],[
            (40, [[1, 0], [2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0], [8, 0], [9, 0], [10, 0], [12, 0], [13, 0], [14, 0], [15, 0], [16, 0], [17, 0], [18, 0], [19, 0], [20, 0], [21, 0], [23, 0], [24, 0], [25, 0], [26, 0], [27, 0], [28, 0], [29, 0], [30, 0], [31, 0], [32, 0], [34, 0], [36, 0], [39, 0], [42, 0]], 1, '0:1'),
            (65, [[5, 0], [6, 0], [7, 0], [8, 0], [9, 0], [10, 0], [11, 0], [12, 0], [13, 0], [14, 0], [15, 0], [16, 0], [17, 0], [18, 0], [19, 0], [20, 0], [21, 0], [22, 0], [23, 0], [24, 0], [25, 0], [26, 0], [27, 0], [28, 0], [29, 0], [30, 0], [31, 0], [32, 0], [33, 0], [34, 0], [36, 0], [39, 0], [42, 0]], 1, '1:1'),
            (40, [[1, 0], [2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0], [8, 0], [10, 0], [11, 0], [12, 0], [13, 0], [14, 0], [15, 0], [16, 0], [17, 0], [19, 0], [20, 0], [21, 0], [22, 0], [23, 0], [24, 0], [25, 0], [26, 0], [28, 0], [29, 0], [30, 0], [31, 0], [32, 0], [33, 0], [34, 0], [39, 0], [42, 0]], 1, '3:1'),
            (81, [[1, 0], [2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0], [8, 0], [9, 0], [11, 0], [12, 0], [13, 0], [14, 0], [15, 0], [16, 0], [17, 0], [18, 0], [19, 0], [21, 0], [22, 0], [23, 0], [24, 0], [25, 0], [26, 0], [27, 0], [28, 0], [29, 0], [31, 0], [32, 0], [33, 0], [34, 0], [36, 0], [39, 0], [42, 0]], 1, '4:1'),
            (16, [[4, 0], [5, 0], [6, 0], [7, 0], [8, 0], [9, 0], [10, 0], [11, 0], [12, 0], [13, 0], [14, 0], [15, 0], [16, 0], [17, 0], [18, 0], [19, 0], [20, 0], [21, 0], [22, 0], [23, 0], [24, 0], [25, 0], [26, 0], [27, 0], [28, 0], [29, 0], [30, 0], [31, 0], [32, 0], [33, 0], [34, 0], [36, 0], [39, 0]], 1, '15:1'),
            (40, [[1, 0], [2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [8, 0], [9, 0], [10, 0], [11, 0], [12, 0], [13, 0], [15, 0], [16, 0], [17, 0], [18, 0], [19, 0], [20, 0], [22, 0], [23, 0], [24, 0], [25, 0], [26, 0], [27, 0], [29, 0], [30, 0], [31, 0], [32, 0], [33, 0], [34, 0], [36, 0], [39, 0]], 1, '76:1'),
            (129, [[1, 0], [2, 0], [3, 0], [5, 0], [6, 0], [7, 0], [8, 0], [9, 0], [10, 0], [12, 0], [13, 0], [14, 0], [16, 0], [17, 0], [18, 0], [19, 0], [20, 0], [21, 0], [22, 0], [23, 0], [24, 0], [25, 0], [27, 0], [28, 0], [29, 0], [31, 0], [32, 0], [33, 0], [34, 0], [36, 0], [39, 0], [42, 0]], 1, '151:1'),
            (40, [[1, 0], [31, 2]], 9, '0:646 3:721 4:508 9:107 12:148 13:704 14:99 30:87 33:148 41:40 43:190 54:402 56:25 57:33 59:229 74:40 75:91 76:680 113:49 116:314 118:271 121:131 126:162 136:9 142:492 144:187 146:110 151:82 155:81 156:89 169:8 170:82 191:220 210:789 212:17 220:25'),
            (40, [[2, 0], [8, 2]], 9, '0:1288 3:354 4:1074 5:72 7:431 9:177 12:464 13:1618 24:422 46:16 54:228 57:358 59:224 67:317 74:16 76:1203 79:191 97:74 98:284 102:320 108:529 111:261 126:727 142:666 144:369 146:415 147:696 151:505 160:50 170:382 190:759 210:843 237:488 239:134 241:24 253:38'),
            (121, [[3, 0], [30, 2]], 9, '0:260 3:225 4:353 11:59 12:81 13:253 20:22 24:200 35:123 57:21 59:74 65:13 67:47 70:23 76:176 79:3 94:74 96:54 98:21 103:5 111:24 113:136 122:45 146:19 147:43 151:74 156:128 163:20 188:73 190:120 191:34 198:12 210:253 211:5 212:56 237:82'),
            (32, [[4, 0], [15, 2]], 9, '0:336 3:317 4:67 5:50 6:2 12:14 13:334 15:125 24:149 32:17 52:18 54:213 57:38 59:66 67:53 69:64 75:77 76:174 79:4 96:15 98:20 108:27 111:13 118:31 121:120 122:106 126:35 142:237 160:16 169:18 170:31 201:20 210:343 218:18 237:46'),
            (121, [[4, 0], [23, 2]], 9, '0:1825 3:1254 4:778 5:117 12:58 13:1465 15:562 18:279 20:136 21:48 24:241 35:340 40:188 54:1066 57:82 59:188 65:347 67:156 69:41 74:134 75:446 76:773 79:136 96:175 98:36 102:406 121:100 122:535 127:68 142:1181 190:340 191:324 201:263 210:1481 220:45 237:399'),
            (129, [[7, 0], [42, 2]], 9, '0:913 3:713 4:639 9:87 13:615 15:86 35:500 40:3 43:167 54:103 57:152 59:385 79:102 86:124 88:12 98:278 104:594 108:1 113:356 121:58 126:163 127:58 134:75 142:361 144:196 147:87 155:300 156:61 170:246 188:107 190:8 201:4 209:3 210:412 253:41'),
            (40, [[6, 2], [10, 0]], 9, '0:2818 3:3456 5:155 11:1088 12:691 13:4142 15:1264 19:9 20:113 24:2473 33:330 35:111 40:128 56:122 59:858 69:1943 70:239 75:371 76:1661 79:858 111:738 112:248 113:3174 126:1144 127:727 142:1736 151:1506 155:320 162:400 188:849 190:1422 198:676 210:4151 222:95'),
            (129, [[7, 2], [11, 0]], 9, '1:554 3:5614 4:6449 5:3491 9:1063 11:133 12:5313 13:4905 15:1898 28:1946 57:2920 59:1713 65:13 67:2104 70:219 74:5057 76:4796 94:266 98:1845 113:4041 122:3241 126:2803 127:351 142:3332 144:2100 146:483 147:2512 156:310 163:147 170:1447 188:2175 190:1466 210:2805 211:1069 212:355 220:1075'),
            (121, [[13, 2], [15, 0]], 9, '0:805 1:425 3:393 4:763 13:552 14:195 15:123 35:108 41:157 57:95 59:79 65:66 67:237 74:42 76:431 78:18 79:259 98:36 102:371 111:46 113:186 118:158 126:104 142:191 147:153 156:237 162:96 188:254 190:413 191:63 201:63 210:647 212:128 216:36 237:19 258:60'),
            (73, [[19, 0], [29, 2]], 9, '0:1173 1:424 3:1235 4:1381 12:436 13:1180 14:391 15:152 24:511 25:47 30:335 54:619 57:320 59:712 76:1029 79:108 84:3 94:177 98:320 102:207 113:141 116:280 118:212 121:280 126:370 127:439 142:616 144:342 147:370 151:107 181:61 188:288 201:1049 218:444 228:91 253:162'),
            (56, [[19, 0], [39, 2]], 9, '0:971 3:630 4:524 12:29 13:540 15:204 18:16 19:74 24:269 25:38 30:55 33:41 54:370 57:342 59:269 67:88 75:40 76:509 94:29 98:370 113:375 121:189 122:17 126:217 127:103 142:476 144:325 146:135 151:29 156:81 170:18 201:277 209:28 212:153 228:182'),
            (40, [[23, 0], [34, 2]], 9, '0:370 1:160 3:327 4:180 12:30 13:307 15:97 24:38 25:5 32:39 44:26 52:6 54:215 56:43 59:44 69:30 76:234 79:25 111:85 113:36 121:59 122:9 126:18 127:70 138:55 144:6 155:173 188:93 210:276 212:19 218:30 222:45 230:12 237:36 253:16'),
            (40, [[26, 0], [28, 2]], 9, '0:170 1:112 3:136 4:93 11:15 12:8 13:156 14:8 25:3 48:1 54:100 65:41 76:151 82:4 84:9 98:4 103:36 104:13 108:15 111:18 113:13 122:76 126:2 127:7 142:80 146:14 147:30 153:31 177:3 188:37 190:45 198:20 210:159'),
            (48, [[26, 0], [29, 2]], 9, '0:301 1:90 3:266 4:159 12:27 13:288 14:72 15:102 24:96 30:40 41:75 48:14 54:189 65:29 67:35 75:6 76:260 84:33 103:38 111:75 113:94 122:74 142:134 146:13 147:99 153:51 177:18 181:8 188:94 190:28 191:63 201:87 210:219 216:43'),
            (40, [[12, 2], [27, 0]], 9, '0:329 1:93 4:300 7:31 12:71 13:129 15:32 35:59 41:3 44:73 54:90 56:41 59:142 74:37 76:168 86:174 98:145 108:130 116:7 121:140 122:70 126:141 142:100 143:27 144:170 151:30 178:10 188:116 190:1 201:54 203:12 210:161 212:53 218:41 220:10 258:21'),
            (40, [[17, 2], [27, 0]], 9, '0:3549 1:1329 4:2077 7:216 12:328 13:2773 14:1122 44:47 54:2587 57:281 59:1419 76:3581 81:570 86:1419 98:1064 108:2607 113:1239 116:791 118:221 122:1419 126:531 142:2923 147:89 151:612 156:892 169:53 189:659 201:545 209:76 210:2393 211:113 212:78 214:283 218:617 237:1521'),
            (169, [[19, 2], [27, 0]], 9, '0:1130 1:314 4:1295 9:301 12:192 13:1281 14:377 24:61 35:867 41:163 44:212 54:705 57:279 59:132 65:13 74:595 76:1001 84:274 86:137 98:388 108:1238 113:372 121:398 122:49 126:792 142:431 144:233 147:275 151:595 162:207 188:303 189:29 190:346 210:836 212:200'),
            (40, [[29, 0], [32, 2]], 9, '0:761 1:205 3:519 4:599 5:239 13:751 15:147 25:16 28:55 32:376 57:217 59:120 67:95 69:51 73:32 74:122 75:55 76:427 94:10 98:249 102:80 113:200 121:63 126:299 142:350 144:249 151:239 155:108 162:125 170:306 190:226 191:6 210:502 212:58 228:159'),
            (250, [[27, 2], [30, 0]], 9, '0:755958 1:290414 3:945904 5:35304 12:92310 13:745458 14:54097 29:35554 30:124880 32:58519 35:23191 44:114215 46:30470 52:16710 54:574107 57:54096 59:140328 67:213160 69:148539 76:545992 79:94466 96:41013 98:54096 111:125165 113:237347 116:89397 118:140698 142:709586 144:9286 147:6106 150:62331 170:196024 188:18735 190:1 210:762654 253:454008'),
            (40, [[30, 0], [33, 2]], 9, '0:1853 1:750 3:1416 5:147 13:1418 25:27 26:128 28:12 32:259 54:1081 57:141 59:415 69:335 74:228 76:1437 86:38 87:197 89:708 96:147 98:283 104:29 108:209 113:401 116:324 121:266 126:292 142:958 144:112 147:413 169:93 170:119 188:152 201:2 210:1304 237:57 253:268'),
            (40, [[24, 2], [33, 0]], 9, '1:32 3:285 4:197 5:87 9:133 11:27 12:57 13:400 14:96 15:42 18:13 20:11 24:18 54:119 57:47 67:30 76:313 84:19 96:54 98:47 102:24 103:24 104:21 108:27 113:183 118:120 127:10 142:183 151:185 177:54 188:112 191:41 198:21 210:186'),
            (40, [[5, 2], [39, 0]], 9, '0:279 1:221 2:41 3:192 4:210 5:21 12:100 13:234 24:57 32:24 35:19 52:65 56:19 59:166 67:104 70:28 74:34 76:134 79:60 108:46 118:42 122:53 126:83 142:97 147:59 151:79 162:120 170:21 188:124 190:38 191:105 210:276 237:5 253:55'),
            (40, [[25, 2], [39, 0]], 9, '0:65 1:34 3:59 4:42 5:9 9:6 12:20 13:52 15:8 24:29 30:8 32:13 52:26 59:42 67:32 76:42 79:7 86:19 98:19 118:29 122:6 127:19 142:32 147:35 151:6 155:17 162:10 190:22 210:81 212:6 237:6'),
            (145, [[39, 2], [42, 0]], 9, '0:355 1:156 3:303 4:91 5:45 13:313 44:2 54:293 57:67 67:16 74:27 75:7 78:9 96:10 98:20 102:81 108:22 111:65 113:102 118:35 121:107 142:244 144:48 147:18 155:36 156:38 162:11 188:22 190:8 201:12 210:286 211:63 212:13 231:228 237:10 258:46'),
            (40, [[3, 2], [13, 0], [20, 0], [23, 0], [29, 0], [39, 0]], 8, '0:121 1:116 3:93 7:72 9:79 13:131 15:70 32:15 43:55 44:5 48:48 59:22 67:52 74:4 76:54 81:42 82:4 108:15 126:8 151:31 169:52 170:55 178:37 205:66 209:21 210:32 220:3 229:33 231:55 235:22'),
            (40, [[3, 2], [13, 0], [16, 2], [28, 0], [39, 0]], 9, '0:125 1:117 3:126 4:75 6:20 9:70 12:5 13:172 15:15 24:55 35:14 44:28 59:146 67:65 71:51 74:20 75:18 88:19 96:13 116:54 126:54 138:56 142:69 151:1 169:33 170:6 177:2 181:3 188:10 203:35 210:92 216:39 220:2'),
        ]),
        (39,[
            (34,'0:65 1:9 2:20 3:85 4:66 12:35 13:65 15:49 35:10 36:8 44:15 49:30 58:7 59:8 60:22 61:6 62:10 68:10 72:3 86:7 100:42 116:1 122:11 142:34 151:23 157:3 169:7 171:22 180:5 185:12 190:3 191:5 192:31 201:33 232:52'),
            (5,'0:158 1:4 2:6 3:133 4:192 12:42 13:177 15:50 21:7 30:5 35:9 36:67 43:50 44:6 49:38 60:24 62:2 67:8 74:7 76:5 78:10 100:133 106:6 116:35 118:23 123:61 128:20 142:8 155:8 159:97 199:19 203:61 230:47 232:91'),
            (25,'0:15 1:7 2:18 3:13 4:41 5:21 12:12 13:9 15:12 32:7 36:30 44:6 56:34 58:22 59:5 64:7 68:4 76:13 79:2 94:4 96:5 122:1 154:3 159:14 171:7 185:28 188:33 191:1 192:1 222:7 232:5 237:6'),
            (31,'0:16 2:17 3:17 4:19 9:8 12:12 13:11 15:10 18:3 20:2 30:2 33:1 36:17 49:17 52:17 58:20 59:9 61:2 64:6 67:1 75:10 100:20 142:1 185:15 188:16 190:14 192:6 212:1 218:6 235:1'),
            (23,'0:5 3:5 4:5 9:1 12:1 13:5 14:1 15:4 24:2 49:4 52:3 56:3 60:1 68:1 72:1 100:2 116:2 122:1 127:3 147:1 185:3 188:1 192:1 210:4 232:4 235:2'),
            (26,'0:2 4:1 5:3 13:2 15:1 30:3 34:1 36:2 49:1 52:2 64:3 71:1 96:1 142:2 162:1 163:2 180:2 185:2 188:1 191:5 192:1 210:3'),
            (32,'0:5 3:1 4:2 18:2 30:3 46:1 52:2 56:3 59:4 64:1 68:2 71:1 72:1 100:2 127:4 141:1 163:1 169:1 192:2 209:1 235:3'),
        ],[
            (1, [], 10, '0:135 4:88 5:65 13:59 18:131 29:4 30:61 40:90 49:55 56:167 59:76 60:16 64:82 68:106 69:2 72:10 94:4 141:110 147:49 155:14 158:16 162:190 169:33 170:69 180:10 185:65 209:33 210:61 235:10'),
        ]),
        (42,[
            (19,'0:185 3:183 4:59 5:2 11:11 12:2 13:172 24:2 27:14 30:3 33:7 36:17 54:141 57:17 75:39 80:11 91:4 100:161 113:153 116:5 122:12 127:26 142:141 144:7 147:10 151:12 156:10 185:4 188:27 189:1 201:4 231:42 232:117 262:17'),
            (23,'0:7 3:5 4:5 9:8 32:4 36:3 48:7 54:2 58:7 61:7 68:13 74:2 77:2 78:2 82:4 83:4 108:5 110:1 111:8 113:5 122:1 123:2 125:3 135:4 144:2 152:1 192:7 241:8'),
            (25,'0:4 3:2 4:2 5:4 36:1 54:1 58:3 62:4 64:1 68:3 74:1 77:1 82:2 83:3 110:4 113:2 123:2 125:3 135:4 142:2 144:2 158:4 192:4 221:3 238:3 241:1'),
            (11,'3:1 4:1 9:6 30:1 54:1 58:2 60:1 61:4 65:1 68:4 74:1 81:1 83:3 86:1 100:1 110:4 111:1 125:5 158:5 180:1 192:1 193:1 210:1 241:4'),
            (34,'0:3 9:4 51:1 58:1 60:2 61:2 65:1 68:1 73:1 77:1 83:3 86:3 99:2 110:2 111:2 113:1 125:5 142:2 149:6 180:3 192:2 210:2 216:1 221:2 238:6 262:1'),
        ],[
            (1, [], 10, '0:21 3:1 4:3 9:27 36:7 48:45 54:3 58:22 60:15 61:23 65:1 68:33 74:4 82:2 83:21 86:15 96:15 110:20 111:13 113:3 118:10 124:35 133:2 142:12 176:19 192:4 216:1 218:9 235:1 238:47'),
        ]),
        (23,[
            (34,'0:41 3:32 4:46 11:4 12:4 13:27 15:28 24:1 36:16 44:4 49:23 57:16 59:2 60:3 61:16 68:19 70:2 72:1 76:23 77:1 81:5 104:18 113:12 121:7 137:4 144:9 170:2 185:3 189:16 192:5 210:1 238:3'),
            (25,'0:10 3:8 4:10 12:2 13:7 15:6 36:4 43:2 48:1 54:2 57:2 59:4 62:4 68:2 70:2 76:5 103:1 104:4 107:1 113:3 123:3 144:5 154:3 185:1 188:3 205:1 221:1'),
            (5,'0:13 3:18 4:19 12:7 13:18 15:9 24:1 36:2 49:16 60:2 67:1 70:1 72:2 73:1 74:3 76:3 79:1 100:6 104:4 113:1 116:2 121:7 123:1 128:1 134:6 137:2 147:1 210:14 216:1'),
            (30,'0:13 3:13 11:11 13:8 15:14 49:6 51:22 54:2 57:1 58:10 59:6 60:5 69:1 76:4 79:2 84:1 100:10 113:10 127:9 144:8 160:5 188:5 189:1 192:9 212:9 216:3 218:6 234:1'),
            (7,'0:17 3:18 4:20 9:1 11:2 13:7 15:9 24:8 33:3 49:7 56:1 58:3 59:13 61:9 100:3 113:1 122:7 127:8 133:1 134:1 144:11 151:1 188:5 192:7 205:1 234:2'),
            (36,'0:3 4:12 11:2 12:11 15:8 36:1 49:4 57:6 58:3 59:6 67:2 70:3 73:7 76:6 77:9 99:7 113:7 127:6 147:1 151:4 171:1 188:3 205:2 212:8 221:4 236:5 257:1'),
            (33,'3:2 4:7 11:1 12:3 15:4 59:2 60:1 63:3 68:1 72:1 73:2 76:4 77:4 98:3 113:3 127:3 151:1 155:3 188:2 212:5 216:2 220:1'),
            (6,'0:8 3:3 15:8 49:3 54:2 58:1 59:4 68:1 69:3 70:5 72:1 73:5 76:1 81:1 147:5 171:6 188:1 212:3 220:6 236:2'),
        ],[
            (1, [], 10, '0:15 4:10 11:4 20:2 24:13 36:10 59:18 61:10 63:1 67:4 70:10 76:2 81:2 93:5 113:13 127:10 147:7 171:6 193:5 205:15 210:5 218:5 236:10'),
        ]),
    ]),
]
WALLS = [
    ([21, 41, 43],[
        (100000, [23748, 31257, 17400, 27597, 24505, 29202, 30382, 26148, 36340, 26831, 20641, 17060, 20869, 24305, 12812, 24472, 20767, 19769, 15641, 23297, 0, 63304, 12950, 10752, 12558, 12558, 22469, 13570, 17643, 21494, 14684, 10250, 16057, 9275, 5577, 21425, 10871, 11484, 8937, 28380, 0, 27597, 0]),
        (100000, [26316, 31586, 14470, 27630, 24022, 24461, 25364, 22171, 39535, 30307, 17994, 21537, 17322, 18757, 2108, 24076, 18563, 18918, 15784, 32099, 0, 58282, 15403, 3438, 11466, 11793, 27273, 20554, 24388, 28433, 19604, 100000, 23726, 8054, 7261, 14276, 12045, 14276, 16640, 9163, 0, 28066, 0]),
        (100000, [26588, 31899, 12911, 28604, 20633, 27101, 27533, 19276, 41272, 23458, 24460, 18718, 22657, 22065, 9444, 32096, 8395, 18358, 11742, 26446, 0, 55328, 18086, 13405, 20022, 14872, 13560, 11877, 17780, 24126, 14228, 9253, 20214, 100000, 9923, 26811, 8193, 14377, 9254, 25972, 0, 28604, 0]),
        (100000, [25096, 33483, 12654, 28768, 21812, 32126, 25247, 28561, 40892, 33806, 20787, 14331, 16296, 25609, 5327, 25338, 22269, 21050, 21162, 37522, 0, 61859, 13046, 100000, 6478, 13115, 21843, 19765, 18839, 25131, 15050, 10223, 17356, 7538, 612, 16218, 10969, 13719, 12680, 3543, 0, 28768, 0]),
        (100000, [22760, 30927, 19588, 26728, 26460, 24857, 27068, 24284, 37784, 24880, 15448, 17773, 23988, 23566, 12697, 20255, 20475, 13112, 14671, 20133, 0, 65397, 11845, 10292, 15832, 12551, 32954, 8878, 17466, 23513, 19959, 13696, 19156, 7537, 100000, 16153, 14010, 10240, 10963, 31475, 0, 26728, 0]),
        (100000, [26362, 29028, 17463, 27150, 27524, 29193, 27444, 32346, 32175, 26071, 24935, 21171, 18745, 21494, 12346, 22989, 17073, 25309, 17656, 23182, 0, 58351, 15289, 7053, 10880, 11392, 17656, 21612, 14974, 24827, 10153, 11692, 16715, 12207, 2302, 24862, 10949, 100000, 6880, 25922, 0, 27150, 0]),
        (100000, [21902, 32466, 19330, 26303, 23688, 24706, 24761, 27163, 34094, 30546, 17123, 21872, 18397, 25712, 7693, 27303, 17684, 18330, 14801, 24103, 0, 67011, 11089, 10442, 13972, 10442, 26462, 13448, 16697, 27998, 14210, 17739, 15868, 9620, 7955, 21116, 10442, 13917, 100000, 17355, 0, 28126, 0]),
        (100000, [25678, 29609, 16374, 28341, 22627, 26471, 30364, 23144, 39132, 29763, 17408, 18025, 19798, 29110, 100000, 26820, 17412, 22380, 16646, 20151, 0, 63313, 11010, 6765, 14397, 12544, 20114, 5811, 20571, 19848, 16692, 13033, 19280, 14603, 6514, 18376, 9670, 11511, 7287, 30240, 0, 28341, 0]),
        (100000, [26416, 28583, 15441, 29562, 25207, 27956, 24195, 26768, 39701, 29045, 14715, 16904, 16849, 19389, 14198, 17948, 19279, 20005, 17552, 19763, 0, 61069, 12516, 11790, 11790, 11790, 26087, 19763, 16255, 23744, 19752, 16046, 24217, 10569, 7094, 14209, 100000, 9810, 8820, 27450, 0, 29562, 0]),
        (300, [86, 80, 54, 82, 45, 84, 64, 56, 107, 83, 77, 63, 79, 100, 300, 96, 39, 39, 34, 89, 0, 169, 46, 300, 57, 57, 75, 35, 53, 73, 46, 10, 55, 29, 19, 81, 19, 39, 37, 57, 0, 86, 0]),
        (30000, [7363, 7656, 6731, 8252, 6618, 7551, 8568, 6543, 10884, 10250, 5370, 4837, 6950, 8593, 30000, 7358, 6027, 6038, 6012, 4464, 0, 19466, 3173, 4264, 4909, 4242, 7970, 2234, 5620, 6137, 3781, 2686, 5166, 2637, 30000, 5110, 3532, 2562, 3012, 9151, 0, 8252, 0]),
        (1000, [282, 308, 139, 273, 192, 305, 268, 158, 392, 337, 172, 166, 196, 285, 1000, 313, 196, 170, 170, 107, 0, 593, 127, 99, 99, 99, 228, 107, 236, 223, 163, 97, 236, 114, 44, 211, 99, 136, 1000, 335, 0, 299, 0]),
        (300, [53, 93, 72, 84, 58, 69, 70, 69, 119, 124, 51, 42, 67, 88, 31, 89, 65, 70, 300, 34, 0, 208, 41, 56, 56, 46, 80, 34, 52, 79, 42, 24, 42, 30, 300, 33, 25, 14, 32, 65, 0, 84, 0]),
        (3000, [880, 1005, 285, 832, 663, 544, 423, 621, 1389, 1117, 837, 784, 775, 911, 179, 800, 452, 417, 577, 485, 0, 1593, 3000, 336, 558, 340, 867, 450, 439, 593, 554, 439, 571, 350, 3000, 328, 368, 328, 254, 806, 0, 832, 0]),
        (1000, [203, 372, 170, 257, 282, 262, 282, 264, 420, 399, 318, 214, 172, 304, 7, 335, 148, 282, 176, 142, 0, 483, 1000, 67, 173, 57, 160, 142, 178, 311, 124, 186, 201, 115, 0, 140, 54, 150, 1000, 150, 0, 274, 0]),
        (300, [86, 104, 43, 69, 49, 64, 68, 67, 149, 102, 75, 46, 65, 77, 18, 88, 46, 48, 56, 99, 0, 163, 53, 300, 300, 64, 62, 44, 50, 72, 44, 28, 64, 51, 44, 43, 33, 25, 33, 29, 0, 69, 0]),
        (3000, [816, 660, 659, 868, 447, 818, 799, 656, 1237, 1161, 681, 289, 734, 612, 305, 844, 620, 533, 854, 659, 0, 1801, 385, 3000, 544, 491, 795, 467, 415, 854, 467, 235, 520, 329, 3000, 437, 352, 104, 346, 329, 0, 868, 0]),
        (300, [92, 119, 39, 52, 72, 61, 58, 70, 136, 70, 67, 66, 56, 66, 2, 81, 35, 41, 35, 55, 0, 162, 48, 23, 300, 57, 74, 35, 55, 90, 70, 43, 73, 69, 300, 51, 40, 51, 34, 86, 0, 52, 0]),
        (10022, [1894, 3320, 2532, 2276, 1916, 1900, 1287, 2526, 2643, 2404, 1181, 2947, 1937, 3568, 1277, 1588, 1101, 1714, 1722, 2192, 0, 6740, 1388, 775, 10022, 1212, 3276, 1134, 929, 2354, 2101, 2061, 2101, 2354, 1757, 2389, 10022, 1190, 1142, 3072, 0, 2276, 0]),
        (1000, [268, 322, 182, 230, 178, 190, 226, 266, 409, 304, 264, 221, 218, 252, 120, 232, 180, 186, 149, 187, 0, 582, 152, 136, 213, 1000, 257, 118, 138, 224, 121, 83, 156, 150, 1000, 150, 148, 150, 112, 286, 0, 230, 0]),
        (19157, [4655, 6463, 2815, 5224, 2892, 3108, 3208, 4362, 7419, 5823, 3780, 5815, 4633, 6133, 2475, 5206, 2491, 3236, 2483, 4587, 0, 11659, 2843, 2098, 3380, 19157, 5114, 2165, 2473, 3421, 2165, 2165, 3718, 3388, 2427, 3388, 19157, 3388, 2106, 5326, 0, 5224, 0]),
        (1000, [249, 345, 175, 232, 195, 204, 270, 294, 414, 367, 224, 227, 234, 291, 75, 219, 217, 234, 151, 161, 0, 645, 108, 121, 204, 1000, 237, 116, 155, 232, 116, 127, 133, 88, 93, 117, 101, 117, 1000, 241, 0, 232, 0]),
        (1000, [266, 253, 204, 279, 296, 192, 195, 278, 489, 226, 149, 117, 111, 165, 38, 232, 131, 167, 198, 296, 0, 610, 126, 112, 146, 100, 198, 1000, 199, 334, 233, 235, 243, 147, 1000, 147, 182, 167, 96, 146, 0, 279, 0]),
        (1000, [276, 290, 150, 287, 231, 279, 202, 146, 372, 294, 120, 202, 126, 210, 157, 283, 139, 247, 148, 192, 0, 577, 148, 120, 130, 130, 207, 205, 135, 225, 173, 161, 304, 1000, 99, 176, 1000, 159, 96, 292, 0, 287, 0]),
        (1000, [229, 315, 210, 248, 193, 294, 308, 187, 309, 332, 188, 189, 195, 216, 138, 332, 106, 227, 132, 152, 0, 624, 149, 93, 189, 99, 187, 123, 189, 231, 100, 102, 189, 1000, 76, 279, 99, 180, 1000, 288, 0, 280, 0]),
        (1000, [263, 300, 252, 231, 209, 174, 117, 298, 334, 263, 197, 242, 221, 241, 111, 102, 141, 108, 120, 172, 0, 590, 148, 114, 248, 120, 364, 121, 137, 251, 214, 172, 214, 160, 1000, 196, 1000, 196, 130, 317, 0, 187, 0]),
        (300, [91, 108, 47, 56, 69, 65, 48, 73, 124, 66, 71, 66, 63, 70, 16, 75, 20, 29, 25, 84, 0, 163, 47, 34, 67, 50, 76, 30, 40, 85, 57, 54, 68, 79, 300, 74, 52, 300, 35, 67, 0, 56, 0]),
        (3000, [518, 942, 772, 770, 681, 600, 608, 690, 992, 1006, 315, 638, 634, 809, 328, 833, 413, 583, 427, 469, 0, 2138, 345, 363, 518, 349, 910, 243, 476, 871, 449, 461, 548, 432, 3000, 517, 369, 531, 3000, 655, 0, 770, 0]),
        (1000, [222, 281, 266, 232, 213, 212, 333, 297, 318, 356, 164, 206, 196, 206, 89, 125, 195, 195, 146, 143, 0, 653, 127, 127, 202, 71, 248, 136, 184, 301, 121, 252, 184, 79, 80, 242, 1000, 127, 1000, 202, 0, 247, 0]),
    ]),
    ([23, 43],[
        (100000, [32477, 25579, 21884, 24613, 13787, 32019, 21248, 25307, 28763, 25068, 21395, 17335, 9670, 19305, 22029, 25201, 19073, 35600, 22979, 28981, 25201, 42324, 0, 15417, 13050, 13480, 17335, 15774, 19425, 25069, 15869, 13194, 36282, 8098, 5282, 18303, 9180, 9091, 11596, 20884, 6869, 13194, 0]),
        (100000, [25429, 35716, 21143, 17715, 15535, 35123, 16268, 24462, 27950, 13590, 11079, 15786, 9319, 22205, 12480, 26341, 13971, 23773, 14121, 36972, 25771, 48802, 0, 14657, 9544, 14657, 22685, 13451, 15335, 28641, 21020, 13745, 40120, 100000, 7457, 25595, 7118, 18151, 15699, 20798, 12331, 14851, 0]),
        (100000, [27179, 33384, 25556, 13883, 10813, 26488, 20583, 37666, 33038, 38683, 32739, 14919, 14287, 19938, 7098, 26449, 24846, 31500, 14743, 23412, 29180, 43643, 0, 10422, 14404, 14613, 14919, 17266, 23412, 22376, 18791, 9933, 23620, 9999, 4745, 20544, 10657, 100000, 9999, 15532, 5593, 8291, 0]),
        (100000, [28977, 24936, 25468, 22334, 8918, 27294, 17591, 25438, 33054, 28938, 26059, 14185, 12662, 24701, 19586, 22192, 11019, 24798, 21534, 22375, 33108, 37916, 0, 13906, 11346, 20837, 26296, 10266, 15091, 21534, 16933, 11312, 36027, 11616, 5259, 15854, 13986, 15854, 15854, 27155, 100000, 9078, 0]),
        (100000, [28200, 23743, 25798, 22261, 10850, 29756, 17595, 24242, 38504, 40205, 23342, 22368, 100000, 24114, 24255, 23967, 24601, 29557, 16091, 12584, 25798, 46003, 0, 19014, 12109, 16937, 22368, 6641, 19684, 22261, 15362, 7827, 30657, 3486, 3594, 9573, 12066, 11650, 12177, 24953, 0, 22261, 0]),
        (100000, [22304, 32456, 25926, 19870, 15341, 30001, 20662, 27848, 30054, 21433, 11875, 14021, 10003, 13819, 17505, 24672, 13187, 36813, 17724, 33465, 24672, 53026, 0, 18825, 12332, 14086, 18174, 16386, 17170, 29264, 16386, 12818, 35101, 14962, 100000, 14962, 11585, 17123, 13592, 15840, 6498, 12818, 0]),
        (100000, [25918, 29383, 24365, 20336, 15188, 30474, 17995, 24282, 24931, 17166, 10969, 20232, 10172, 21248, 7891, 20986, 15240, 22502, 17877, 35652, 22063, 52021, 0, 20596, 10844, 13262, 25599, 11908, 13841, 31106, 11908, 18061, 37011, 15334, 6953, 26971, 8668, 18728, 100000, 16077, 13262, 19836, 0]),
        (100000, [25987, 33261, 24442, 17793, 17668, 29970, 17811, 27981, 22526, 23569, 17164, 23064, 9820, 18611, 25855, 22072, 20865, 36428, 19265, 35717, 22072, 51942, 0, 15683, 13078, 11993, 19962, 15001, 15908, 31623, 15001, 100000, 30896, 7910, 10196, 21086, 9886, 12869, 9093, 9093, 0, 16312, 0]),
        (100000, [26182, 27970, 23586, 22265, 9143, 31110, 19709, 23858, 31226, 30534, 22928, 14079, 14163, 10378, 16800, 28013, 18930, 45435, 19016, 28716, 23335, 50484, 0, 22416, 11114, 12322, 15320, 19544, 23718, 24303, 19544, 9267, 26589, 8021, 8469, 8021, 100000, 15333, 11788, 16449, 3697, 18568, 0]),
        (100000, [29752, 19413, 27494, 23344, 14333, 29204, 22568, 28042, 35396, 29208, 22609, 14540, 12353, 19386, 21262, 25738, 16855, 38036, 21700, 25562, 25738, 44512, 0, 13964, 100000, 13964, 14540, 11551, 18589, 23725, 15200, 10752, 32880, 10022, 9115, 12030, 8585, 12030, 9762, 21507, 11700, 11645, 0]),
        (100000, [33352, 32127, 23274, 11248, 21586, 27024, 16649, 29603, 27970, 17707, 18263, 21734, 15294, 15832, 11081, 21697, 20175, 28861, 12361, 30216, 21697, 44952, 0, 14440, 10041, 10041, 24889, 6608, 21697, 35784, 21901, 17966, 36786, 12213, 0, 18282, 10041, 17317, 15721, 16296, 9373, 100000, 0]),
        (100000, [31980, 23116, 23192, 33677, 12188, 29304, 20319, 28267, 33173, 44885, 36299, 14333, 15560, 25055, 20704, 27306, 100000, 32722, 22634, 16569, 27306, 40715, 0, 16299, 12308, 16299, 14333, 12683, 16569, 25057, 19160, 14639, 22988, 1092, 0, 19774, 2265, 7258, 4566, 13491, 7075, 14639, 0]),
        (300, [87, 90, 58, 67, 300, 105, 58, 90, 108, 103, 54, 65, 34, 58, 73, 58, 66, 80, 59, 80, 53, 162, 0, 46, 34, 46, 74, 39, 37, 67, 60, 56, 85, 22, 29, 40, 300, 15, 22, 52, 0, 67, 0]),
        (300, [99, 52, 82, 69, 300, 98, 69, 83, 116, 58, 73, 45, 44, 69, 59, 72, 50, 51, 74, 102, 72, 131, 0, 53, 45, 53, 104, 15, 34, 83, 54, 35, 98, 33, 18, 31, 10, 7, 34, 59, 300, 61, 0]),
        (100, [42, 22, 30, 29, 25, 30, 28, 28, 34, 50, 100, 8, 20, 16, 25, 35, 25, 35, 35, 29, 37, 22, 0, 17, 8, 13, 28, 16, 16, 13, 11, 13, 3, 5, 100, 5, 12, 9, 4, 10, 8, 0, 0]),
        (1000, [286, 280, 258, 193, 168, 283, 203, 246, 201, 205, 125, 1000, 100, 213, 192, 255, 158, 402, 191, 340, 196, 519, 0, 157, 157, 123, 219, 152, 153, 301, 152, 186, 357, 128, 1000, 180, 90, 120, 157, 157, 0, 179, 0]),
        (300, [81, 102, 70, 49, 22, 74, 69, 88, 123, 114, 57, 63, 300, 79, 59, 76, 45, 59, 39, 70, 83, 138, 0, 31, 42, 46, 72, 12, 85, 39, 53, 28, 107, 300, 23, 47, 39, 47, 26, 79, 14, 36, 0]),
        (1000, [292, 303, 302, 180, 123, 241, 185, 277, 437, 420, 266, 131, 1000, 218, 171, 259, 186, 242, 236, 154, 259, 451, 0, 155, 117, 137, 168, 0, 235, 204, 141, 88, 285, 155, 1000, 155, 137, 173, 154, 224, 18, 88, 0]),
        (300, [50, 128, 70, 54, 57, 105, 34, 94, 106, 102, 53, 21, 47, 300, 30, 96, 60, 70, 70, 106, 50, 202, 0, 45, 32, 48, 39, 9, 50, 57, 45, 30, 47, 39, 300, 87, 30, 87, 37, 37, 32, 23, 0]),
        (56946, [12035, 14772, 17372, 12767, 2171, 13787, 8468, 15620, 14674, 16515, 9882, 11113, 6378, 12367, 6391, 15998, 7297, 23294, 10680, 16259, 15641, 29270, 0, 7748, 56946, 6166, 8960, 8319, 11833, 14320, 8919, 7788, 17794, 10018, 6150, 10018, 56946, 12147, 10018, 9852, 6766, 6001, 0]),
        (1000, [247, 302, 240, 213, 134, 262, 170, 226, 357, 247, 202, 143, 158, 219, 212, 283, 134, 268, 210, 269, 283, 471, 0, 172, 144, 1000, 211, 128, 133, 229, 143, 64, 328, 139, 1000, 165, 102, 165, 138, 258, 149, 64, 0]),
        (2210, [505, 914, 268, 523, 100, 428, 330, 716, 666, 1107, 730, 848, 363, 961, 280, 721, 282, 807, 493, 328, 637, 1068, 0, 69, 113, 2210, 478, 229, 182, 282, 211, 211, 412, 259, 0, 259, 2210, 602, 282, 493, 470, 53, 0]),
        (300, [79, 74, 75, 74, 21, 79, 58, 75, 90, 93, 63, 58, 21, 26, 44, 88, 52, 117, 95, 84, 88, 135, 0, 66, 36, 48, 58, 300, 71, 82, 58, 29, 104, 37, 0, 37, 48, 43, 37, 43, 300, 10, 0]),
        (1000, [242, 329, 198, 233, 110, 383, 185, 253, 296, 221, 165, 125, 96, 192, 132, 313, 113, 324, 180, 329, 280, 480, 0, 168, 96, 168, 166, 141, 179, 259, 171, 74, 356, 1000, 88, 216, 1000, 174, 134, 194, 116, 118, 0]),
        (1000, [219, 310, 291, 201, 67, 244, 129, 247, 345, 304, 201, 121, 151, 124, 153, 294, 147, 404, 243, 291, 239, 544, 0, 228, 112, 134, 141, 170, 239, 268, 170, 95, 257, 101, 1000, 111, 1000, 205, 139, 139, 100, 99, 0]),
        (3000, [679, 807, 816, 700, 318, 852, 545, 756, 1089, 830, 551, 245, 330, 588, 539, 838, 379, 864, 722, 877, 838, 1485, 0, 564, 388, 564, 585, 427, 523, 699, 463, 248, 965, 330, 3000, 464, 334, 464, 464, 596, 3000, 248, 0]),
        (1000, [241, 317, 249, 195, 192, 319, 231, 267, 267, 252, 136, 167, 148, 159, 135, 248, 173, 440, 144, 303, 194, 567, 0, 199, 120, 125, 197, 124, 174, 294, 200, 136, 298, 98, 1000, 98, 125, 136, 152, 152, 1, 1000, 0]),
    ]),
    ([40, 35, 37, 41, 43],[
        (100000, [16864, 31018, 32432, 19688, 8759, 34399, 20568, 28566, 31861, 40460, 22437, 27699, 18088, 28911, 19246, 33739, 19285, 32200, 16067, 36891, 21835, 49909, 11394, 27619, 11761, 15981, 15379, 9000, 12332, 22651, 10078, 10078, 27656, 4309, 0, 20562, 0, 9611, 14897, 0, 0, 19688, 0]),
        (100000, [15930, 32867, 26410, 24794, 6732, 37504, 11613, 28489, 20966, 21239, 11818, 26866, 10871, 29975, 13294, 31514, 9405, 40672, 12148, 50541, 16547, 62513, 13646, 22572, 8467, 21874, 16517, 17073, 12582, 28222, 15018, 17428, 25671, 100000, 0, 21847, 0, 15995, 4836, 0, 0, 24794, 0]),
        (100000, [20432, 32984, 26455, 22458, 21295, 31539, 22046, 25929, 36173, 30826, 26886, 26680, 16154, 25535, 15216, 24935, 20394, 31802, 16248, 44166, 21652, 48931, 8987, 11989, 13622, 11989, 20901, 10638, 13809, 25010, 11914, 100000, 24184, 5835, 0, 11126, 0, 11126, 13021, 0, 0, 20132, 0]),
        (100000, [22145, 39805, 19433, 21222, 100000, 36359, 26008, 40310, 36488, 19888, 18041, 26366, 16151, 26137, 14295, 26281, 22718, 22114, 15293, 46300, 13649, 56086, 11551, 14179, 12495, 12631, 23667, 14505, 3612, 33813, 9489, 19232, 25874, 7722, 0, 17733, 0, 10216, 2616, 0, 0, 19704, 0]),
        (100000, [21021, 30744, 31840, 16397, 10916, 32031, 14586, 33032, 26502, 32508, 14014, 17303, 8294, 15396, 9104, 34033, 21211, 39419, 20306, 30029, 15634, 59295, 16921, 23928, 17922, 23022, 22069, 100000, 17017, 37465, 12441, 9009, 26693, 9629, 0, 12012, 0, 12441, 20830, 0, 0, 16397, 0]),
        (100000, [24263, 31979, 19356, 24404, 11062, 32520, 18741, 27152, 38398, 40667, 19264, 22670, 12943, 24035, 10422, 30460, 11806, 32815, 17143, 30829, 16669, 58061, 100000, 27712, 12992, 17407, 14812, 16153, 12777, 28505, 14677, 14677, 22676, 13976, 0, 13976, 0, 9728, 11099, 0, 0, 24404, 0]),
        (100000, [16351, 34243, 27605, 24138, 6569, 39098, 18882, 34955, 28714, 35506, 21226, 26011, 21112, 25358, 10485, 27680, 17908, 35261, 17579, 42505, 21787, 49880, 11985, 22163, 4938, 22163, 23123, 12172, 100000, 21991, 12376, 15204, 28896, 4584, 0, 12904, 0, 9429, 2523, 0, 0, 21804, 0]),
        (100000, [15058, 31465, 33034, 20445, 14471, 26433, 24728, 28342, 30251, 29147, 23732, 19395, 6943, 22095, 4788, 31820, 17267, 28669, 16504, 32447, 14335, 53356, 17254, 18931, 100000, 18931, 18577, 18399, 19654, 38407, 10161, 20909, 22914, 10284, 0, 22505, 0, 10284, 21659, 0, 0, 20445, 0]),
        (100000, [13511, 31706, 33198, 21587, 11903, 36037, 13511, 32986, 24123, 37756, 19203, 25089, 11019, 31296, 20878, 30968, 20083, 40681, 16364, 37742, 21713, 55799, 8979, 24242, 10616, 13832, 19673, 11896, 9814, 24503, 11896, 11806, 25000, 8979, 0, 15525, 0, 100000, 10672, 0, 0, 21587, 0]),
        (100000, [18577, 34947, 27170, 23709, 8346, 30695, 17655, 21306, 35827, 42188, 22531, 21218, 16444, 29610, 18745, 33768, 20850, 44866, 9398, 38505, 22871, 49840, 13478, 29517, 13594, 15709, 12998, 10558, 13762, 19308, 100000, 15411, 27631, 6311, 0, 6311, 0, 14461, 10651, 0, 0, 19308, 0]),
        (100000, [23025, 27152, 30575, 19250, 10920, 28094, 28654, 25506, 35263, 29013, 23239, 25870, 16516, 21383, 10679, 37938, 20778, 21981, 21981, 36539, 18200, 47519, 12110, 23214, 12852, 12385, 15488, 11206, 13151, 34449, 11206, 13344, 29243, 6070, 0, 27271, 0, 9354, 100000, 0, 0, 20560, 0]),
        (100000, [25766, 23819, 29235, 21673, 16638, 43985, 22970, 35284, 18346, 37323, 24840, 19775, 26167, 20412, 10527, 23270, 22380, 25451, 19856, 35934, 22693, 49951, 12452, 18106, 3640, 16219, 100000, 12746, 16554, 26744, 12746, 23342, 25210, 8436, 0, 6549, 0, 8436, 10525, 0, 0, 21181, 0]),
        (100000, [100000, 25108, 16232, 25535, 23406, 36400, 26756, 38094, 42916, 29031, 36022, 8310, 5577, 7469, 13451, 28062, 26668, 32546, 32546, 45178, 28062, 43581, 11923, 20463, 7643, 12833, 13092, 30076, 16701, 25792, 15103, 13383, 20398, 4454, 0, 11448, 0, 4454, 12959, 0, 0, 7639, 0]),
        (100000, [17233, 34762, 27882, 21979, 13487, 38933, 19814, 34568, 29265, 37134, 21576, 28184, 16630, 28392, 100000, 26235, 19959, 37634, 12525, 42742, 23174, 50177, 9418, 28256, 9418, 16982, 18767, 8499, 5789, 20125, 10943, 10943, 28249, 4328, 0, 14336, 0, 11555, 4328, 0, 0, 20125, 0]),
        (100000, [30115, 35753, 20179, 13955, 17402, 32695, 100000, 40278, 39586, 34384, 29842, 12663, 11961, 13730, 7642, 42330, 31478, 28968, 23654, 32537, 3272, 50807, 15808, 15483, 15483, 15483, 17149, 11566, 15435, 33081, 15508, 1911, 19352, 7542, 0, 14299, 0, 14299, 17599, 0, 0, 21515, 0]),
        (100000, [25943, 23218, 29075, 24165, 13743, 36001, 29512, 25374, 41760, 36642, 25214, 15240, 100000, 15600, 17266, 35223, 24970, 25587, 25587, 37899, 21373, 44628, 8058, 30316, 4569, 7898, 26622, 11752, 15734, 25460, 18606, 9089, 30160, 0, 0, 6032, 0, 3160, 16617, 0, 0, 21766, 0]),
        (100000, [13268, 31782, 34365, 20587, 8537, 34589, 13268, 31193, 25562, 39458, 22728, 21897, 14592, 32089, 16222, 26325, 17624, 44787, 16496, 37036, 20160, 55597, 10977, 29202, 13739, 100000, 21825, 13898, 14915, 23508, 13282, 13282, 21677, 7828, 0, 7828, 0, 7306, 13043, 0, 0, 20587, 0]),
        (100000, [13441, 30119, 35876, 20565, 11078, 35137, 18034, 29940, 20823, 38822, 21215, 22917, 18146, 30847, 15413, 26580, 20744, 19445, 16970, 33222, 22189, 54212, 10160, 24754, 12579, 24754, 14237, 8367, 12344, 27957, 12400, 18728, 24575, 8166, 0, 100000, 0, 8166, 14181, 0, 0, 20565, 0]),
        (300, [81, 105, 48, 68, 300, 110, 79, 130, 129, 63, 78, 56, 34, 44, 0, 68, 68, 59, 59, 130, 15, 150, 56, 48, 47, 47, 78, 97, 300, 109, 30, 56, 73, 15, 0, 36, 0, 37, 18, 0, 0, 67, 0]),
        (300, [81, 84, 84, 54, 300, 70, 98, 106, 119, 28, 82, 84, 46, 49, 0, 60, 59, 70, 70, 124, 37, 150, 35, 74, 37, 17, 89, 42, 54, 150, 41, 62, 70, 28, 0, 24, 0, 39, 300, 0, 0, 78, 0]),
        (1000, [192, 383, 262, 256, 118, 215, 274, 291, 457, 435, 301, 261, 1000, 370, 86, 413, 214, 286, 148, 362, 152, 493, 164, 194, 1000, 155, 97, 42, 149, 205, 47, 104, 208, 68, 0, 162, 0, 117, 148, 0, 0, 164, 0]),
        (10000, [2221, 2845, 2930, 2005, 1830, 4176, 2194, 3730, 3567, 3777, 3019, 1779, 10000, 2559, 2077, 2636, 2244, 2818, 1908, 4219, 2636, 4537, 608, 2806, 627, 896, 2806, 608, 1195, 2005, 1512, 830, 2446, 149, 0, 811, 0, 10000, 976, 0, 0, 2005, 0]),
        (1000, [388, 259, 180, 260, 91, 264, 304, 219, 515, 313, 348, 177, 294, 78, 108, 347, 211, 217, 1000, 491, 302, 360, 120, 252, 0, 89, 132, 144, 230, 198, 1000, 185, 293, 43, 0, 137, 0, 55, 219, 0, 0, 174, 0]),
        (1000, [192, 353, 250, 208, 64, 324, 178, 273, 310, 427, 141, 240, 69, 258, 156, 298, 111, 397, 185, 266, 242, 548, 1000, 350, 89, 191, 177, 118, 120, 308, 165, 81, 313, 118, 0, 118, 0, 1000, 118, 0, 0, 208, 0]),
        (1000, [182, 364, 223, 234, 176, 314, 179, 319, 451, 353, 262, 154, 143, 303, 121, 295, 236, 236, 171, 410, 149, 538, 133, 174, 1000, 148, 137, 138, 165, 238, 1000, 214, 202, 98, 0, 178, 0, 14, 91, 0, 0, 234, 0]),
        (1000, [157, 375, 285, 185, 103, 345, 151, 337, 223, 251, 168, 253, 43, 305, 119, 288, 148, 413, 102, 438, 209, 606, 131, 217, 1000, 217, 184, 152, 125, 313, 130, 160, 227, 1000, 0, 182, 0, 150, 97, 0, 0, 185, 0]),
        (1000, [190, 403, 276, 133, 149, 295, 230, 397, 319, 314, 275, 203, 70, 295, 102, 311, 196, 333, 85, 377, 181, 514, 153, 189, 1000, 181, 151, 116, 156, 311, 99, 105, 212, 112, 0, 199, 0, 1000, 171, 0, 0, 181, 0]),
        (300, [41, 133, 89, 40, 11, 109, 31, 103, 54, 87, 25, 77, 0, 107, 38, 91, 34, 65, 33, 146, 63, 185, 34, 35, 20, 300, 53, 62, 48, 68, 62, 74, 91, 98, 0, 130, 0, 300, 20, 0, 0, 40, 0]),
        (300, [51, 108, 93, 50, 30, 100, 49, 100, 70, 96, 60, 50, 8, 89, 45, 102, 58, 77, 29, 110, 68, 159, 46, 77, 21, 52, 59, 46, 48, 95, 300, 23, 83, 40, 0, 96, 0, 300, 44, 0, 0, 50, 0]),
        (1000, [280, 298, 201, 224, 151, 233, 270, 248, 511, 286, 274, 185, 156, 183, 41, 345, 223, 223, 175, 403, 131, 505, 175, 199, 122, 152, 166, 195, 187, 313, 1000, 209, 223, 58, 0, 102, 0, 108, 1000, 0, 0, 224, 0]),
        (3000, [429, 903, 972, 699, 0, 922, 429, 527, 640, 912, 545, 759, 291, 841, 353, 1319, 295, 1000, 443, 1222, 353, 1708, 513, 737, 515, 540, 527, 589, 513, 867, 363, 420, 749, 3000, 0, 835, 0, 468, 3000, 0, 0, 791, 0]),
        (1000, [173, 347, 300, 182, 162, 378, 226, 348, 234, 242, 221, 179, 56, 252, 81, 315, 211, 306, 168, 385, 155, 568, 106, 233, 132, 145, 233, 144, 128, 374, 144, 106, 213, 90, 0, 229, 0, 1000, 1000, 0, 0, 226, 0]),
    ]),
]

if __name__ == "__main__":
    faces()
    triangle()
    profiles()
    thirteen()
