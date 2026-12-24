"""Wave 71A. Geometry adapted from Wave 67B, support search from Waves 68A–70A."""

import itertools
from itertools import product
from fractions import Fraction
from functools import lru_cache
from multiprocessing import Pool


def gcd(a, b, *rest):
    while b:
        a, b = b, a % b
    return gcd(abs(a), *rest) if rest else abs(a)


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


def work(job):
    """Search normalized capacities on the face where every row of weight d is tight."""
    n, k, part, parts = job
    d, w = 6, POINTS[n]
    w = [0] + list(map(int, w))

    def cost(a):
        return sum(w[i] for i in bits(a))

    size = len(w)
    rows = sorted(clutter(size, n), key=cost)
    T = [r for r in rows if cost(r) == d]
    free = sum(T)
    check(sum(r.bit_count() for r in T) == free.bit_count(), "tight rows intersect")
    check(
        size == n * 4
        and min(w[1:]) > 0
        and sum(w) == (n - 1) * d
        and min(map(cost, rows)) >= d,
        "test point",
    )
    rows = [r for r in rows if cost(r) > d]
    members = [list(bits(r & ~free)) for r in rows]
    incident = [mask(j for j, r in enumerate(rows) if r >> i & 1) for i in range(size)]
    step = min(map(cost, rows)) - d
    delta = d - 1 - step * (k - 1)
    check(delta > 0 and step == 1, "slack range")
    cheap = mask(j for j, r in enumerate(rows) if cost(r) < d + step + delta)
    opts = []
    for sel in itertools.product(*(list(bits(r)) for r in T)):
        a = mask(sel)
        opts.append((a, mask(i for i, r in enumerate(rows) if not r & a)))
    extra = []

    @lru_cache(maxsize=500000)
    def hit(s):
        """Smallest outside transversal of rows s, or -1 if none exists."""
        if not s:
            return 0
        best = -1
        price = 100
        for i in members[(s & -s).bit_length() - 1]:
            rest = s & ~incident[i]
            if not rest:
                return 1 << i
            if price == 2:
                continue
            h = hit(rest)
            if h >= 0 and h.bit_count() + 1 < price:
                best = h | 1 << i
                price = h.bit_count() + 1
        return best

    def cover(s, b):
        """Price each outside vertex at one plus its multiplicity in extra."""
        if b < 0:
            return -1
        if not s:
            return 0
        h = hit(s)
        if h < 0 or h.bit_count() > b:
            return -1
        if not h & promoted[-1]:
            return h
        for i in members[(s & -s).bit_length() - 1]:
            u = cover(s & ~incident[i], b - 1 - extra.count(i))
            if u >= 0:
                return u | 1 << i
        return -1

    promoted = [0]
    unit_cost = min(w[1:])
    afford = [mask(i for i in range(1, size) if w[i] <= b) for b in range(d * k)]
    impossible = mask(j for j, r in enumerate(rows) if not r & ~free)
    count = [0, 0]

    def lift(a, s, b, ban):
        """Branch on the first allowed increase invalidating a current dual cover."""
        # With at most k induced rows the signed deficit is below one,
        # so integrality would pay for every active row in full.
        if s.bit_count() <= k:
            return
        count[1] += 1
        for sel, m in opts:
            if s & m & impossible:
                continue
            p = k - 1 - (sel & promoted[-1]).bit_count()
            if len(extra) > promoted[-1].bit_count():
                p = k - 1 - sum(sel >> i & 1 for i in extra)
            if p < 0:
                continue
            h = cover(s & m, p) if promoted[-1] & ~free else hit(s & m)
            if 0 <= h and h.bit_count() <= p:
                if h & promoted[-1]:
                    check(
                        h.bit_count() + sum((h >> i) & 1 for i in extra) <= p,
                        "outside price",
                    )
                if h.bit_count() + len(extra) + b // unit_cost < k:
                    return
                h = (h | sel) & ~ban
                break
        else:
            raise ValueError(("no transversal", n, k, a, extra))
        h &= afford[b]
        while h:
            e = h & -h
            h -= e
            i = e.bit_length() - 1
            if (
                (s & (cheap if delta == 1 else -1)) & incident[i]
            ).bit_count() > extra.count(i) + int(not free & e):
                extra.append(i)
                plus = promoted[-1] | e
                promoted.append(plus)
                if not (e & free and any(not t & ~plus for t in T)):
                    lift(a, s, b - w[i], ban)
                promoted.pop()
                extra.pop()
            ban |= e


    # Four 12-bit tables. Five bits per cheap row for the cost still outside.
    def tables(start):
        live = [(1 << len(rows)) - 1]
        weights = [0]
        for i in range(start, start + 12):
            m = incident[i] if i < size else 0
            live += [s & ~m for s in live]
            value = w[i] * sum(1 << (5 * j) for j in bits(m & cheap)) if m else 0
            weights += [s + value for s in weights]
        return live[::-1], weights[::-1]

    (lo, u), (mid, v), (hi, z), (top, ytop) = map(tables, [0, 12, 24, 36])

    def ind(a):
        a |= free
        return lo[a & 4095] & mid[(a >> 12) & 4095] & hi[(a >> 24) & 4095] & top[a >> 36]

    unit = sum(1 << (5 * j) for j in bits(cheap))
    guard = unit << 4
    check(max(cost(rows[j]) for j in bits(cheap)) <= 14, "field range")
    tails = [(0, 0)]
    for i in bits(((1 << (size)) - 2) & ~free):
        tails += [(a | 1 << i, b + w[i]) for a, b in tails if b + w[i] < delta]
    tails.pop(0)
    cheaprows = [r & ~free for j, r in enumerate(rows) if cheap >> j & 1]

    def visit(a, s, start, b, depth):
        """Canonical cheap unions a, their induced rows s and remaining weight b."""
        # All subtrees at depth two are independent. Charge shallower
        # nodes and their tails only to part zero.
        if depth >= 2 or part == 0:
            count[0] += 1
            lift(a, s, b, 0)
            if b < unit_cost:
                return
            for x, price in tails:
                if price > b or x & a:
                    continue
                y = ind(a | x)
                if (y & cheap) == (s & cheap) and all(y & incident[i] for i in bits(x)):
                    lift(a | x, y, b - price, 0)

        if not b:
            return
        t = a | free
        outside = u[t & 4095] + v[(t >> 12) & 4095] + z[(t >> 24) & 4095] + ytop[t >> 36]
        candidates = ((guard + min(b, 14) * unit - outside) &
                      (outside + guard - unit) & guard) >> (5 * start + 4)
        while candidates:
            e = candidates & -candidates
            candidates -= e
            j = start + (e.bit_length() - 1) // 5
            if depth == 1 and (31 * start + j) % parts != part:
                continue
            x = cheaprows[j] & ~a
            p = (outside >> (5 * j)) & 31
            y = ind(a | x)
            if y & ~s & ((1 << j) - 1):
                continue
            visit(a | x, y, j + 1, b - p, depth + 1)

    visit(0, ind(0), 0, d * k - 1, 0)
    hit.cache_clear()
    return count



POINTS = {
    10: "212212222111111212132112111112111112111",
    11: "1222122222211112121213111121121121111111111",
    12: "22221122222211121112122311111111111211121112111",
}


def survivors():
    jobs = []
    for n in POINTS:
        for k in (4, 5, 3, 2, 1):
            parts = 12 if k >= 4 else 1
            jobs.extend((n, k, j, parts) for j in range(parts))
    with Pool(8) as pool:
        results = pool.map(work, jobs, chunksize=1)
    for n in POINTS:
        print("rank one", n, [sum(v) for v in zip(*(r for j, r in zip(jobs, results) if j[0] == n))])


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



def crossings():
    expected = [(4, 10, 2), (4, 11, 3), (4, 12, 3), (3, 14, 3), (3, 15, 3)]
    check([tuple(seq[:3]) for seq in TREES] == expected, "cases")
    for C, n, rank, proof in TREES:
        size = C * n
        rows = clutter(size, n)
        free = set(range(1, size))
        count = [0, 0]

        def verify(c, h, level, data):
            if level == 1:
                count[0] += 1
                q, *terms = data.split()
                q = int(q)
                gain = 0
                loads = [0] * size
                for term in terms:
                    i, a = map(int, term.split(":"))
                    check(0 <= i < len(rows) and a > 0, "leaf")
                    gain += a
                    for t in bits(rows[i]):
                        loads[t] += a
                check(q > 0 and gain > (h - 1) * q, "leaf value")
                check(all(loads[t] <= c[t] * q for t in free), "leaf loads")
                return
            reached = {0}
            for i, j, child in data:
                check(0 < i < size and 0 <= j < size and c[i] > 0, "edge")
                count[1] += int(j != 0)
                d = c.copy()
                d[i] -= 1
                d[j] += 1
                verify(d, h - 1, level - 1, child)
            for _ in data:
                reached.update(i for i, j, _ in data if j in reached)
            check(any(all(t not in free or t in reached for t in bits(row)) for row in rows),
                  "no reachable row")

        check(proof[-1][0] == 0, "terminal")
        for index, (t, data) in enumerate(proof):
            if t == 0:
                check(index + 1 == len(proof), "terminal order")
                verify([1] * size, n, 1, data)
            else:
                check(t in free, "repeated zero")
                c = [1] * size
                c[t] = 0
                verify(c, n - 1, rank, data)
                free.remove(t)
        print("crossing by", rank, C, n, "zeros", len(proof) - 1, "leaves/transfers", count)



def priced_cells():
    # Every nongrid mixed row is constant on a relative-open cell.
    for endpoint in END:
        for poly, w in cells(DOMAIN, endpoint):
            parts = [poly]
            for i, j in w:
                for t in range(1, 18):
                    line = (6 * i, 6 * j, t)
                    parts = [piece for part in parts for _, piece in split(part, line)
                             if any(6 * (i * a + j * b) != t * c for a, b, c in piece)]
            for part in parts:
                bins = []
                for i, j in w:
                    t = min(6 * (i * a + j * b) // c for a, b, c in part)
                    check(0 <= t < 18 and all(6 * (i * a + j * b) <= (t + 1) * c
                                                for a, b, c in part), "bin")
                    bins.append(t)
                edge = None
                if code(w) in ("02 11", "11 20"):
                    u, v = (1, 2) if code(w) == "02 11" else (2, 1)
                    check(all(u * a + v * b == 3 * c for a, b, c in part), "height")
                    edge = u, v
                yield w, tuple(bins), edge


def upper():
    for den, x, _ in PROFILES:
        check(den > 0 and len(x) == 108 and min(x) >= 0, "cover")
    tested = set()
    for w, bins, edge in priced_cells():
        if (w, bins, edge) in tested:
            continue
        tested.add((w, bins, edge))
        for r, s in product(range(6), repeat=2):
            if gcd(r, s, 6) != 1:
                continue
            cols = [6 * t + (i * r + j * s) % 6 for (i, j), t in zip(w, bins)]
            for case, (den, x, _) in enumerate(PROFILES):
                if edge and (not case or (edge[0] * r + edge[1] * s - 3 * case) % 6):
                    continue
                check(sum(x[t] for t in cols) >= den, ("mixed", case, w, bins, r, s))

    # Endpoints of ray intervals are in units of 1/60. Check every open piece.
    for a, b, m in [(0, 20, 3), (20, 30, 4), (30, 36, 5), (36, 45, 4), (45, 60, 3)]:
        marks = sorted({Fraction(a, 60), Fraction(b, 60)} |
                       {Fraction(t, 6 * i) for i in range(1, m + 1)
                        for t in range(19) if a * i < 10 * t < b * i})
        for left, right in zip(marks, marks[1:]):
            for r in range(6):
                cols = [6 * (3 * i * (left + right) // 1) + i * r % 6 for i in range(1, m + 1)]
                for den, x, _ in PROFILES:
                    check(sum(x[t] for t in cols) >= den, "ray")
    print("mixed cell patterns", len(tested))



def template(M, a, b, tag):
    (p, q, h), codes = SHAPES[tag]
    pairs = [divmod(c, 10) for c in codes]
    check(0 < a < M and all(0 < i * a + j * b < 3 * M and 6 * (i * a + j * b) % M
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


def single(case, M, desc):
    a, b, tag, r, s = desc
    check(not b or gcd(r, s, 6) == 1, "primitive")
    if tag >= 18:
        u, v = (2, 1) if tag == 18 else (1, 2)
        check(case and u * a + v * b == 3 * M and (u * r + v * s - 3 * case) % 6 == 0,
              "parity")
    return [6 * (6 * (i * a + j * b) // M) + (i * r + j * s) % 6
            for i, j in template(M, a, b, tag)]


def triangle(desc):
    r, data, p, sign = desc
    check(len(data) == 15 and 0 < p < 60 and abs(sign) == 1, "group")
    sets = []
    for k in (0, 5, 10):
        a, b, tag, u, v = data[k:k + 5]
        check(tag < 18, "open shape")
        if b:
            det = abs(u * b - v * a)
            check(det > 0 and gcd(u, v) == 1 and gcd(a + u * r, b + v * r, 6) == 1,
                  "group residues")
            for prime in (2, 3):
                while not det % prime:
                    det //= prime
            check(det == 1, "smooth")
        pairs = template(2160, 60 * a + p * u, 60 * b + p * v, tag)
        sets.append({(i * a + j * b, i * u + j * v) for i, j in pairs})
    check(not set.intersection(*sets), "triple intersection")
    slots = set.union(*sets)
    check(all(l for w, l in slots), "moving slots")
    return [6 * ((60 * w + p * l) // 360) + sign * (w + l * r) % 6 for w, l in slots]


def prices():
    goal = [Fraction(253, 324), Fraction(343, 432), Fraction(773, 972)]
    gain = [Fraction(127, 162), Fraction(229, 288), Fraction(4090, 5139)]
    check(len(GAPS) == len(PROFILES) == 3, "cases")
    for case, (den, x, sol) in enumerate(PROFILES):
        for level, seq in enumerate((sol, GAPS[case])):
            load = [Fraction(0)] * 108
            total = Fraction(0)
            for desc, a, b in seq:
                check(a > 0 and b > 0, "positive prices")
                value = Fraction(a, b)
                if len(desc) == 4:
                    check(level, "triangle round")
                    columns = triangle(desc)
                    total += 2 * value
                else:
                    columns = single(case, 31 if level else 61, desc)
                    value *= level + 1
                    total += value
                for t in columns:
                    load[t] += value
            check(max(load) <= 1, "dual load")
            bound = Fraction(total, 36)
            if not level:
                check(bound == Fraction(sum(x), den * 36) == goal[case], "exact price")
            else:
                check(bound == gain[case] and bound > goal[case], "strict increase")
            print("profile", case, level, bound)



# Each branch is [source, target, proof]. Target zero means deletion.
# A leaf is a divisor followed by row-index:mass entries.
TREES = [
 [
  4,
  10,
  2,
  [
   [
    25,
    [
     [
      1,
      17,
      "1000 0:708 2:100 3:734 4:682 6:241 9:118 10:172 11:504 27:117 29:284 30:132 31:75 35:377 36:76 37:75 43:129 44:115 46:185 47:117 49:169 50:127 55:46 59:275 68:78 93:284 98:8 100:28 101:44 109:34 134:369 139:85 163:111 166:44 167:100 176:355"
     ],
     [
      7,
      1,
      "1000 0:731 1:289 2:104 3:615 4:670 5:268 7:76 8:34 13:233 20:335 21:199 24:9 28:139 30:113 31:219 35:72 37:74 44:160 46:176 47:383 50:440 76:119 78:168 80:22 81:200 90:153 121:130 134:315 141:149 160:40 165:59 170:96 176:93 179:124"
     ],
     [
      9,
      7,
      "100000 0:64529 1:33007 2:11789 3:73779 10:35470 11:69541 13:41561 19:12478 36:15226 37:3864 41:4314 42:6990 44:14929 46:31850 48:12899 49:33085 51:21587 54:1528 55:33609 59:39644 61:11850 63:6129 68:2814 91:12952 93:13641 112:244 131:13572 134:1753 160:21514 161:9078 163:3103 175:34452 177:1915 179:5080 189:310"
     ],
     [
      12,
      9,
      "1000 0:692 1:464 2:10 3:592 4:909 5:127 10:31 11:501 12:148 13:144 27:55 29:162 31:348 37:42 46:44 47:387 49:506 55:45 61:45 69:91 87:263 97:142 99:19 128:132 129:304 134:87 141:145 145:65 161:20 162:133 165:63 174:38 177:123 179:11 187:88 189:162"
     ],
     [
      17,
      38,
      "10000 0:9202 2:789 3:6028 4:5511 5:797 8:3066 11:4348 13:4263 20:2557 31:1364 36:427 44:4381 46:2360 47:1501 51:535 55:739 59:3319 68:74 71:57 75:262 78:534 80:1583 93:2570 97:1238 98:707 100:168 107:878 121:699 134:1559 140:2407 163:262 172:243 173:1885 174:1338 184:796 202:1592"
     ],
     [
      19,
      0,
      "1000 0:818 1:203 2:195 3:756 4:632 8:355 10:169 11:830 12:11 13:380 16:41 22:169 28:113 36:60 45:96 46:367 49:279 50:161 68:3 80:98 87:73 88:33 93:8 97:10 101:46 134:571 136:21 141:37 162:45 163:98 165:36 172:28 176:288 207:6"
     ],
     [
      26,
      0,
      "10000 0:8953 1:1988 2:1424 3:5553 4:4962 5:83 6:748 7:4288 10:962 11:6185 13:2326 20:2413 30:1003 35:323 42:844 44:4546 46:3109 47:1077 49:1499 55:1927 67:1046 68:895 78:895 87:2291 93:961 98:1702 99:592 116:323 121:234 138:924 169:150 171:934 175:1014 176:2789 179:1077"
     ],
     [
      31,
      0,
      "1000 0:928 1:482 3:659 4:779 6:55 7:164 10:71 11:443 13:224 19:118 20:31 27:49 28:21 29:22 30:65 37:72 44:242 47:289 48:180 50:385 55:134 56:19 58:47 61:69 68:109 80:97 91:46 97:82 99:51 134:275 141:231 149:19 162:52 170:127 174:30 176:248 177:212"
     ],
     [
      38,
      0,
      "1000 0:712 1:548 3:721 4:578 5:277 6:37 7:35 10:9 11:594 22:19 23:29 28:139 31:348 42:121 46:395 49:215 50:266 55:26 58:341 61:13 68:127 80:1 87:121 93:3 97:172 98:135 108:29 131:87 134:239 138:13 161:157 169:129 175:114 176:189 179:92 189:1"
     ]
    ]
   ],
   [
    33,
    [
     [
      7,
      13,
      "10000 0:9472 1:548 2:1490 3:5895 4:7624 5:396 6:1491 12:130 13:1092 18:535 20:4810 22:1189 25:2007 26:1186 35:3874 37:1902 44:2420 46:1724 50:2126 52:1902 97:223 99:2917 106:966 115:124 128:754 133:527 135:1066 141:2614 160:527 170:2202 176:2932 181:1181 182:189 185:651 213:1426"
     ],
     [
      9,
      7,
      "1000 0:743 1:406 2:197 3:608 9:251 11:785 13:118 18:193 22:214 37:77 43:30 44:181 46:163 50:76 52:372 54:73 57:831 59:166 72:67 94:16 106:146 133:149 135:17 152:5 165:177 171:19 175:550 181:201 185:5 189:76 207:51 216:66"
     ],
     [
      12,
      9,
      "1000 0:431 1:634 3:153 4:936 5:31 9:80 11:748 12:456 13:82 17:237 27:45 31:2 37:154 46:55 49:118 52:763 62:161 65:446 68:31 86:6 91:8 113:46 126:14 129:88 133:262 145:42 163:316 165:187 166:63 180:115 189:76 192:12 207:291"
     ],
     [
      13,
      38,
      "1000 0:716 1:144 2:208 3:647 4:714 5:107 11:641 12:141 13:527 18:120 24:66 33:104 35:141 37:43 44:430 49:134 50:301 59:247 61:58 65:144 92:33 106:19 107:13 113:6 133:216 151:32 160:227 165:22 173:285 176:251 180:20 185:199 198:52"
     ],
     [
      19,
      22,
      "100000 0:66942 1:24944 2:17644 3:69138 4:45960 8:16996 9:13968 11:62682 12:5458 13:16789 17:28046 26:2558 35:3057 46:10644 49:10969 50:27330 57:3057 61:30544 65:3744 71:24335 81:6481 97:10015 106:24244 128:3504 133:33057 135:18290 139:9472 155:13629 160:9793 161:2958 165:6674 173:24186 176:22639 185:2814 198:3715 213:23737"
     ],
     [
      22,
      0,
      "1000 0:828 1:454 2:16 3:809 4:772 6:19 9:9 11:722 12:162 13:383 22:145 43:121 44:356 45:127 46:56 49:286 50:277 52:35 57:69 59:194 65:45 68:14 97:145 113:132 131:49 139:100 160:100 163:63 165:7 170:72 171:82 181:363 213:16 216:13"
     ],
     [
      26,
      0,
      "1000 0:839 1:563 2:32 3:572 4:708 6:93 11:818 12:160 13:221 17:105 20:50 23:11 37:1 44:222 46:106 49:220 50:55 52:98 57:137 66:142 91:47 99:76 113:119 135:181 161:160 173:130 176:363 180:11 181:486 187:6 192:37 207:245"
     ],
     [
      31,
      0,
      "1000 0:889 1:244 2:249 3:465 4:609 6:269 9:110 11:648 17:306 22:215 33:77 37:173 44:405 45:143 48:33 49:13 50:120 52:236 57:340 62:10 65:121 68:163 91:49 97:114 99:7 100:77 113:125 131:57 133:42 161:110 170:187 175:64 176:218 213:184"
     ],
     [
      38,
      0,
      "1000 0:825 1:651 3:603 4:593 6:34 9:43 11:733 12:101 18:176 22:156 25:104 33:222 36:17 46:190 49:273 57:156 61:50 65:200 81:14 97:43 99:23 116:29 128:35 129:34 131:174 155:28 160:8 161:136 170:153 175:112 176:369 181:468 198:58 207:195"
     ]
    ]
   ],
   [
    39,
    [
     [
      7,
      17,
      "100000 0:88728 1:27034 3:34465 4:66987 19:21149 20:6289 21:8894 26:1685 28:11271 29:41334 33:11979 35:12125 45:15890 46:12441 47:30969 50:44014 52:1196 65:31729 71:1283 80:524 87:31339 90:4767 98:18674 106:28289 114:20571 120:25049 125:8755 134:18677 135:18798 153:3570 154:7701 170:29426 183:14520"
     ],
     [
      12,
      0,
      "1000 0:772 1:347 3:304 4:463 10:133 11:674 18:292 28:146 31:246 33:161 37:223 46:354 47:320 49:352 52:223 55:5 57:157 65:289 67:52 68:47 73:1 87:255 88:83 91:18 95:128 98:82 106:15 114:5 125:266 134:257 140:11 154:94 161:133 174:86 189:28"
     ],
     [
      17,
      0,
      "1000 0:747 1:307 2:30 3:646 4:594 6:147 11:712 18:130 23:12 28:192 31:258 37:184 44:114 46:196 47:223 52:159 55:13 57:175 58:17 61:34 73:94 80:455 95:244 107:103 120:78 125:25 134:199 140:171 154:252 170:90 174:66 181:279 183:20 189:47"
     ],
     [
      19,
      12,
      "1000 0:649 1:213 3:439 4:313 8:474 9:14 10:154 11:756 18:149 28:221 36:19 41:9 45:43 46:326 50:232 55:89 65:212 80:277 88:251 95:275 101:128 106:21 114:243 120:339 134:109 135:52 154:181 160:105 166:63 170:85 174:194 185:270 212:96 220:11"
     ],
     [
      26,
      0,
      "1000 0:706 1:550 3:528 4:690 6:26 9:123 11:768 27:108 31:174 37:28 44:92 45:218 46:168 47:134 49:118 50:75 52:223 55:141 64:108 66:42 80:298 87:150 95:125 98:118 102:52 103:44 114:96 125:231 154:170 162:123 174:184 181:380 189:90"
     ],
     [
      31,
      0,
      "1000 0:749 1:521 2:103 3:461 4:716 7:202 9:146 10:103 11:548 18:47 28:220 33:41 37:67 45:220 47:270 49:42 50:256 52:352 57:156 58:33 63:127 64:22 65:58 68:184 80:286 88:17 90:127 103:107 114:19 134:374 140:138 161:60 162:189 174:119 187:30"
     ],
     [
      38,
      0,
      "1000 0:873 1:531 3:652 4:665 6:10 9:89 11:677 12:36 18:132 28:126 33:195 45:214 46:240 49:251 50:52 55:94 63:228 64:127 65:158 80:232 87:23 88:80 95:208 103:1 114:92 116:81 134:260 140:60 144:1 161:126 170:33 181:490"
     ]
    ]
   ],
   [
    35,
    [
     [
      1,
      12,
      "1000 0:881 3:771 4:460 6:162 7:359 9:70 10:48 26:372 29:17 41:92 44:175 46:127 47:87 55:43 59:368 61:52 62:118 63:140 64:17 95:118 97:491 106:35 113:13 114:109 115:250 125:118 135:122 162:118 176:666 179:92 181:100 182:109 185:140 200:228"
     ],
     [
      12,
      0,
      "1000 0:819 1:178 3:445 4:627 10:180 13:452 17:25 18:3 20:74 22:29 28:177 31:73 44:171 46:310 47:326 49:183 52:32 55:62 63:468 64:14 87:236 95:163 106:195 113:37 114:62 125:335 134:138 135:12 141:182 163:180 179:515 190:3 192:284 207:18"
     ],
     [
      13,
      12,
      "1000 0:783 1:26 2:235 3:599 4:602 5:216 6:271 13:310 24:179 25:30 26:284 41:113 45:95 48:143 58:19 59:436 63:292 80:160 87:107 95:113 115:392 125:10 134:185 138:4 147:16 162:216 170:65 176:601 179:52 185:297 190:36 192:109 200:100 207:2"
     ],
     [
      26,
      12,
      "1000 0:710 1:179 3:570 4:462 5:140 6:336 10:148 13:172 24:7 26:167 27:281 41:179 44:7 47:229 53:114 57:128 61:28 80:450 87:49 95:198 115:310 125:250 135:17 138:70 162:289 175:22 176:387 179:110 181:397 182:154 192:85 199:129 200:294"
     ],
     [
      37,
      0,
      "1000 0:859 1:400 3:841 4:538 5:62 6:152 8:308 10:77 18:26 20:133 24:45 26:53 44:85 46:327 47:131 49:73 52:26 55:26 57:107 59:30 63:663 80:198 87:132 95:303 97:215 106:111 115:26 135:156 141:64 162:140 174:26 176:310 179:327 190:94"
     ],
     [
      38,
      0,
      "10000 0:7907 1:4650 3:6953 4:5376 5:406 6:764 7:1474 9:271 10:720 17:1647 24:1967 26:395 31:666 46:3463 48:2379 55:1159 63:6276 87:1327 95:807 97:2498 106:417 113:596 115:1159 125:2921 134:1224 155:693 163:1398 175:2699 176:1745 179:981 181:3317 187:124 192:1718"
     ]
    ]
   ],
   [
    5,
    [
     [
      1,
      19,
      "1000 0:942 3:536 4:772 9:57 11:596 29:9 31:33 37:364 44:416 50:280 55:40 59:209 63:154 65:172 95:205 97:123 98:430 102:39 103:191 106:8 107:167 108:17 111:35 113:249 116:65 125:240 134:137 181:344 183:165 207:33 208:21"
     ],
     [
      12,
      38,
      "1000 0:990 3:424 4:748 9:9 11:681 13:547 18:257 20:89 22:66 28:9 37:276 44:135 49:263 52:549 55:95 57:117 61:86 65:251 91:38 95:185 106:74 107:25 111:9 113:56 125:24 134:379 135:274 179:87 199:18 207:298"
     ],
     [
      13,
      0,
      "1000 0:941 3:760 4:653 5:58 6:107 11:631 13:390 18:115 24:57 30:141 37:77 44:261 49:62 50:389 55:129 59:128 63:110 65:239 79:58 81:33 82:124 87:97 88:64 95:346 103:4 106:209 107:14 114:99 115:100 134:391 183:217"
     ],
     [
      17,
      1,
      "1000 0:876 1:302 3:585 4:751 5:123 6:52 11:471 13:97 18:256 20:228 22:128 23:123 31:195 37:109 44:96 52:313 57:248 59:232 63:47 79:100 81:489 93:143 95:119 97:80 106:218 109:23 125:256 134:81 181:76 207:157 213:149"
     ],
     [
      19,
      13,
      "10000 0:8431 1:642 3:6325 4:5773 6:367 10:1568 11:4579 13:911 20:1771 22:28 31:2272 50:3558 55:2495 71:767 81:1242 87:987 93:2220 95:1445 97:2617 98:987 101:1175 106:1031 107:549 111:1568 114:2657 121:414 125:178 129:818 135:4278 190:393 200:962 207:2687 213:4416"
     ],
     [
      21,
      17,
      "1000 0:842 3:629 4:577 9:27 10:129 13:24 17:285 27:142 37:19 43:14 44:347 50:239 52:93 54:84 55:259 59:239 61:260 65:337 87:223 88:26 90:74 91:89 93:338 95:208 106:116 111:73 113:739 120:32 129:58 179:1 181:211 192:26 213:276"
     ],
     [
      22,
      21,
      "1000 0:893 3:701 4:796 5:106 6:203 11:589 13:483 35:51 36:46 44:117 49:195 50:211 57:59 59:30 63:320 82:228 87:181 95:195 97:320 107:70 111:106 115:37 121:7 123:7 125:213 130:106 135:351 181:159 182:16 183:143 207:70"
     ],
     [
      26,
      0,
      "1000 0:987 1:40 3:501 4:825 6:43 10:12 11:800 13:453 20:54 31:83 44:520 49:91 50:297 52:26 54:12 55:150 57:23 64:46 81:91 87:309 88:50 98:486 103:20 106:129 108:12 113:14 114:129 116:91 120:91 121:148 123:156 125:43 181:328"
     ],
     [
      37,
      0,
      "1000 0:947 1:92 3:593 4:653 5:52 6:239 11:594 18:245 22:123 36:38 37:65 44:332 50:238 52:158 55:187 57:12 59:204 65:106 81:129 82:2 87:156 90:146 95:222 97:227 98:159 106:177 111:52 114:281 123:299 135:52 182:186 218:52"
     ],
     [
      38,
      22,
      "1000 0:983 1:36 3:254 4:677 9:16 11:643 17:598 25:126 33:88 36:167 50:242 55:223 61:7 63:125 65:284 68:29 71:37 87:8 88:295 90:61 98:147 101:16 103:74 106:267 111:16 114:223 116:182 120:71 121:284 125:74 134:405 181:401"
     ]
    ]
   ],
   [
    15,
    [
     [
      8,
      17,
      "1000 0:779 1:607 4:563 5:13 9:123 10:83 11:350 13:220 22:85 37:48 43:196 45:532 46:364 47:467 50:99 52:205 59:57 63:96 91:71 93:5 95:166 126:24 165:189 167:31 170:350 175:69 176:201 179:649 181:39 192:412"
     ],
     [
      9,
      0,
      "10000 0:10000 1:4299 3:6182 11:3909 13:2025 22:2169 33:2788 45:240 46:6493 47:3576 48:1313 49:1364 50:428 52:706 57:3162 59:2928 73:1160 90:344 93:2514 106:141 107:400 115:344 121:436 125:2749 141:630 170:2710 174:762 175:5471 176:493 179:343"
     ],
     [
      17,
      0,
      "1000 0:929 1:214 3:548 4:501 7:115 11:556 12:70 13:61 31:112 33:310 36:81 37:7 46:291 47:381 52:26 57:207 59:140 76:70 80:455 93:338 95:314 107:94 120:90 129:41 141:361 144:62 169:70 170:82 174:184 192:95 213:197"
     ],
     [
      26,
      0,
      "1000 0:840 1:634 3:498 4:406 7:51 10:3 11:741 12:155 13:244 31:69 45:75 46:566 47:258 49:85 52:213 57:27 64:89 67:159 80:120 93:112 98:7 120:54 125:198 169:159 171:60 174:123 175:246 176:242 179:258 181:208 192:227"
     ],
     [
      34,
      0,
      "1000 0:869 1:439 3:514 4:587 10:28 11:580 12:102 13:315 18:127 22:117 33:44 46:382 47:301 50:437 57:29 59:309 64:56 95:61 98:44 100:11 108:130 116:70 120:110 125:187 129:201 167:130 170:231 174:73 179:375 181:143 192:52"
     ]
    ]
   ],
   [
    31,
    [
     [
      12,
      0,
      "10000 0:5870 1:4227 3:4923 4:8450 5:2068 9:1949 10:111 11:5907 13:774 18:540 22:1437 27:1335 28:1290 37:2551 47:1726 49:4215 52:3628 55:928 57:620 61:928 64:1549 88:950 93:1684 97:147 107:471 116:25 134:4088 141:2023 162:1319 163:2809 187:1503"
     ],
     [
      17,
      0,
      "10000 0:6664 1:867 3:5322 4:7817 5:1493 6:2182 10:1842 11:5411 13:1352 23:715 25:259 28:2620 36:256 37:1863 44:224 47:3309 52:942 55:159 57:2022 58:404 61:159 81:5571 93:4899 107:1975 116:1502 120:1841 134:1906 141:2835 162:1967 163:1367 174:339"
     ],
     [
      22,
      0,
      "1000 0:596 1:376 3:474 4:671 6:292 9:43 10:217 11:448 13:217 27:47 44:49 47:471 50:556 57:289 58:12 62:16 82:37 84:16 88:329 91:22 93:150 97:207 116:69 120:84 131:339 141:441 144:35 155:142 162:261 171:110 198:16"
     ],
     [
      34,
      0,
      "1000 0:763 1:463 3:694 4:899 5:146 10:89 11:635 13:196 27:105 37:73 47:140 50:774 52:225 55:66 57:14 58:37 63:156 64:100 68:61 91:19 97:70 98:164 108:130 111:37 114:29 116:69 120:13 134:523 161:10 162:188 213:175"
     ],
     [
      29,
      0,
      "10000 0:7924 1:3157 3:5229 4:6262 6:2979 9:2075 11:5296 13:587 25:169 27:514 37:684 44:1071 47:1044 52:4241 58:531 63:2082 64:758 83:3046 90:3033 91:174 93:2779 97:2112 98:679 114:516 134:2822 141:2451 162:2075 174:294 175:3442 187:1560 198:528"
     ]
    ]
   ],
   [
    37,
    [
     [
      22,
      0,
      "100 0:34 1:10 3:28 4:18 5:26 6:81 10:5 11:44 45:16 46:40 47:47 48:18 57:12 67:2 87:63 95:63 97:25 115:7 121:1 130:24 139:28 154:1 155:32 160:21 162:2 163:7 172:8 190:38"
     ],
     [
      17,
      0,
      "1000 0:349 1:233 3:655 4:216 5:137 6:557 11:553 12:172 17:141 24:162 28:75 46:467 47:203 52:233 55:108 59:191 61:6 66:34 81:250 85:74 95:549 106:208 128:16 130:200 139:207 155:340 160:309 174:233 190:103 192:36"
     ],
     [
      12,
      0,
      "1000 0:703 1:508 3:49 4:511 10:55 11:165 12:241 35:56 46:253 47:638 49:21 52:143 55:184 63:139 64:9 87:491 95:433 98:37 102:20 106:377 107:57 130:57 139:49 141:460 160:234 163:62 179:400 190:217 192:237 207:211"
     ],
     [
      27,
      0,
      "1000 0:443 1:336 2:253 3:448 5:14 6:570 11:560 12:375 17:97 28:263 44:248 46:575 47:439 55:278 59:82 65:19 66:53 87:551 96:34 98:14 106:92 130:63 132:97 139:146 155:131 160:424 176:346 179:82 190:78"
     ],
     [
      34,
      0,
      "100 0:58 1:12 3:37 4:8 5:22 6:62 11:42 12:18 17:13 26:1 28:12 35:10 46:58 47:46 55:17 59:21 87:51 95:59 98:1 107:5 108:9 121:16 128:11 139:16 160:33 162:2 167:4 174:10 179:32 190:19"
     ]
    ]
   ],
   [
    30,
    [
     [
      22,
      0,
      "1000 3:229 4:185 5:141 6:406 9:224 10:26 11:526 12:223 13:184 29:2 31:185 42:163 46:389 47:473 49:99 57:228 59:218 87:673 93:309 95:151 97:352 121:375 139:197 141:34 155:383 160:197 162:121 163:297 171:97"
     ],
     [
      17,
      0,
      "1000 3:896 4:218 5:236 6:411 11:543 12:146 13:322 20:73 22:118 31:135 33:130 46:499 47:103 52:103 55:155 57:23 58:33 59:203 61:39 81:248 93:117 95:560 134:322 139:103 144:87 155:616 160:219 162:164 174:103 181:102"
     ],
     [
      12,
      0,
      "1000 1:194 3:184 4:152 5:37 9:40 10:190 11:545 12:289 13:278 18:17 25:17 31:314 33:171 42:92 46:447 47:454 52:225 55:264 65:243 87:472 93:45 95:446 134:203 139:135 155:441 160:399 161:117 162:40 179:243 207:343"
     ],
     [
      27,
      0,
      "1000 1:314 2:57 3:591 5:39 6:319 9:2 11:620 12:438 13:245 25:96 33:117 46:657 47:379 55:240 59:138 65:241 87:400 93:258 98:20 103:7 134:273 139:101 152:90 155:429 160:244 162:235 176:320 179:26 181:220 207:7"
     ],
     [
      34,
      0,
      "1000 3:157 5:258 6:634 9:132 10:23 11:553 12:280 13:206 35:26 42:31 46:414 47:419 55:156 59:174 64:85 87:535 93:121 95:563 98:108 121:74 134:208 138:92 139:429 152:305 160:188 161:306 162:200 179:219 181:24 207:221"
     ]
    ]
   ],
   [
    29,
    [
     [
      2,
      0,
      "10000 0:6111 3:2818 4:2679 5:2401 6:4910 10:1486 11:5302 31:2410 35:392 46:6062 47:4305 54:1160 67:1299 82:416 87:7181 106:2107 121:2107 131:392 132:874 134:6625 138:727 139:686 141:1764 160:531 162:2197 175:1266 185:571 190:1323"
     ],
     [
      17,
      0,
      "10000 0:4054 1:3299 3:7430 4:3739 5:2597 6:4232 11:6764 22:500 28:2790 31:2027 46:5996 47:2569 52:74 59:2673 67:1369 81:3093 85:165 93:3567 106:97 130:715 134:2417 139:263 141:374 155:3348 160:263 161:1986 162:347 174:2403 190:562 218:342"
     ],
     [
      30,
      0,
      "1000 3:429 4:369 5:55 6:606 10:80 11:687 13:393 18:23 26:5 29:105 42:338 46:500 47:291 59:210 65:24 87:527 93:162 97:80 98:228 121:71 134:421 139:109 155:863 160:130 161:5 171:15 175:111 179:231 198:21 207:27"
     ],
     [
      34,
      0,
      "1000 0:701 1:66 3:165 4:463 5:126 6:536 9:171 11:604 13:117 25:67 26:47 27:14 33:100 46:383 47:395 59:210 67:91 87:689 93:237 97:154 98:293 108:7 121:252 134:328 139:153 160:153 161:145 179:124 190:184 207:145"
     ],
     [
      19,
      0,
      "1000 0:500 1:27 3:506 4:513 6:486 11:751 13:132 18:171 22:41 35:153 43:146 46:433 82:146 87:374 93:430 98:132 106:41 115:52 134:395 139:10 141:234 154:500 172:13 174:104 175:325 185:41 190:248 218:104"
     ],
     [
      32,
      0,
      "1000 0:891 1:537 4:375 5:67 6:59 10:41 11:629 13:139 18:25 22:10 31:263 46:437 47:359 59:251 64:302 82:153 90:65 93:235 97:62 131:108 134:118 138:77 139:121 141:193 160:108 174:249 175:324 179:308 181:134 207:383"
     ]
    ]
   ],
   [
    3,
    [
     [
      22,
      0,
      "1000 0:173 3:77 4:552 5:39 11:566 12:447 24:7 28:310 46:332 47:425 50:192 59:123 67:120 82:144 87:807 93:594 97:94 121:327 131:77 141:164 155:339 160:114 162:20 163:352 170:114 181:97 183:114 190:310"
     ],
     [
      12,
      0,
      "1000 0:195 4:693 5:164 11:377 12:253 17:38 24:71 28:251 46:197 47:440 49:28 52:259 55:108 63:58 66:25 87:725 93:466 95:243 134:290 141:291 144:52 155:386 160:108 161:15 163:294 174:47 179:246 187:227 190:227 207:227"
     ],
     [
      1,
      0,
      "10000 0:6645 3:3842 4:5051 11:6690 12:3354 46:3230 47:3309 50:395 52:2795 55:386 59:888 64:804 93:5911 95:1362 97:1744 102:981 130:1127 134:1598 139:1331 160:1717 162:1564 163:72 170:1591 174:196 175:3389 176:4429 181:897 190:1245 192:788 207:2775"
     ],
     [
      34,
      0,
      "1000 0:576 3:311 4:639 11:738 12:360 17:311 28:108 46:146 47:261 50:304 59:122 66:176 87:688 93:238 95:237 98:103 121:122 125:48 134:352 139:202 154:63 160:213 162:146 179:6 181:300 182:138 185:11 189:48 190:90"
     ],
     [
      23,
      0,
      "1000 0:492 3:354 4:866 5:81 11:574 12:133 24:239 28:95 47:186 52:4 57:133 59:291 66:172 87:641 93:650 97:9 98:244 121:129 134:220 141:344 154:129 155:162 163:215 174:4 176:277 179:81 181:90 182:172 213:38"
     ],
     [
      11,
      0,
      "1000 0:627 3:270 4:778 5:221 10:75 11:489 18:157 24:270 28:29 44:12 46:221 47:204 52:211 59:350 87:350 93:788 95:24 128:174 141:289 147:35 154:27 155:48 161:121 162:175 176:649 189:54 190:18 192:11 207:367"
     ]
    ]
   ],
   [
    21,
    [
     [
      24,
      0,
      "100 0:87 4:50 9:12 13:50 23:12 24:37 31:50 35:25 36:50 46:12 50:12 57:12 95:50 107:12 115:25 116:37 120:12 131:37 162:12 176:50 183:25 189:50 190:37"
     ],
     [
      34,
      0,
      "100 0:70 3:10 4:29 6:70 9:29 13:45 24:31 33:14 35:36 36:54 46:41 47:32 57:13 67:4 84:1 86:21 95:54 116:2 131:45 137:13 161:11 162:17 185:14 189:73 207:11"
     ],
     [
      12,
      0,
      "100 0:36 3:5 4:34 9:63 13:32 24:60 31:36 33:19 35:12 36:67 37:6 46:32 47:27 57:33 64:9 67:14 86:7 93:16 95:51 104:19 131:32 163:63 179:7 189:66 207:4"
     ],
     [
      17,
      0,
      "100 0:20 3:11 4:13 7:14 10:17 12:61 13:21 24:68 31:9 36:33 37:51 46:48 57:6 59:22 95:68 107:44 115:31 120:31 163:79 183:26 185:5 189:48 190:4 207:2 217:10"
     ]
    ]
   ],
   [
    27,
    [
     [
      24,
      0,
      "100 0:78 6:54 9:21 11:18 13:61 24:38 28:12 31:32 35:11 36:32 37:30 46:39 57:47 62:6 102:25 107:12 115:12 116:15 120:4 125:67 131:27 143:12 162:7 165:14 176:41 189:27"
     ],
     [
      34,
      0,
      "100 0:31 1:41 3:37 6:100 9:68 13:10 24:34 27:27 28:6 35:3 36:24 37:13 46:17 47:62 55:55 57:27 76:13 116:24 125:44 133:13 160:55 162:13 189:17"
     ],
     [
      12,
      0,
      "100 0:27 1:41 3:17 9:51 12:20 13:3 24:44 27:44 31:68 36:31 37:41 46:17 47:51 55:37 57:41 64:3 76:10 104:3 107:27 116:6 125:58 143:3 160:41 163:31 189:20"
     ],
     [
      17,
      0,
      "100 0:40 1:11 7:40 11:40 12:59 13:13 23:9 24:24 28:34 36:7 37:72 46:58 47:14 57:23 61:10 107:41 120:34 125:48 131:5 138:7 163:59 170:10 185:18 189:17 217:40"
     ]
    ]
   ],
   [
    19,
    [
     [
      24,
      0,
      "100 0:93 4:25 6:37 9:6 11:22 13:53 24:46 31:37 35:30 36:57 46:40 57:32 95:46 107:25 125:53 139:1 160:1 165:5 170:8 171:8 174:19 176:62 189:17 190:27"
     ],
     [
      34,
      0,
      "100 0:38 4:18 6:81 9:61 11:12 13:59 23:3 24:37 36:77 46:22 55:11 57:29 95:40 113:33 114:7 125:59 160:22 161:22 162:16 174:18 185:18 189:40 199:5"
     ],
     [
      12,
      0,
      "100 0:45 4:45 9:54 11:25 13:62 24:37 31:50 35:20 36:75 46:25 55:12 57:16 93:8 95:29 104:4 107:20 114:8 125:62 160:4 163:50 174:25 179:16 189:37 199:8"
     ],
     [
      17,
      0,
      "100 0:29 4:34 6:6 10:2 11:54 12:59 13:72 23:2 24:20 34:9 36:54 46:43 61:22 80:4 95:27 106:25 107:36 120:36 125:36 163:70 171:9 174:27 185:22 189:20 207:6"
     ]
    ]
   ],
   [
    26,
    [
     [
      24,
      0,
      "100 0:80 4:17 6:32 9:19 11:26 13:53 24:46 31:50 35:19 37:15 46:36 50:11 57:40 62:1 95:46 108:15 115:5 116:63 125:53 161:17 162:1 171:19 176:50 183:5 189:1 190:28"
     ],
     [
      34,
      0,
      "100 0:73 4:15 6:84 9:26 13:11 24:38 27:19 33:15 46:46 47:61 55:15 57:23 86:50 95:46 98:23 116:11 125:53 137:3 138:11 162:26 171:38 189:46"
     ],
     [
      12,
      0,
      "100 0:22 4:33 9:60 11:30 12:16 13:54 16:1 23:24 24:19 31:30 33:10 46:38 47:25 57:28 95:43 104:19 116:61 125:56 161:7 163:69 171:11 179:40 189:40 205:3"
     ],
     [
      17,
      0,
      "100 0:60 3:2 6:60 11:22 12:39 13:28 24:47 37:22 44:13 46:79 47:30 57:8 76:3 95:47 106:26 116:20 120:13 125:25 138:12 163:39 171:52 185:12 189:51 190:5 207:1 217:20"
     ]
    ]
   ],
   [
    9,
    [
     [
      12,
      0,
      "100 5:55 9:44 28:50 30:11 33:50 37:50 44:5 47:22 57:22 63:77 67:11 91:44 95:38 107:50 125:38 131:16 139:33 141:16 160:22 163:77 170:50"
     ],
     [
      34,
      0,
      "100 9:100 36:100 47:100 74:100 131:100 160:100 183:100 189:100"
     ],
     [
      24,
      0,
      "100 5:60 9:40 24:4 28:40 37:64 44:20 59:4 63:96 67:12 73:36 102:24 107:40 125:28 131:52 139:40 140:20 160:100 170:36 175:36 183:60"
     ],
     [
      17,
      0,
      "100 5:100 28:50 37:50 46:50 47:30 58:20 59:20 63:50 95:50 107:50 108:50 125:50 138:10 160:40 163:60 170:50 183:50"
     ]
    ]
   ],
   [
    17,
    [
     [
      12,
      0,
      "100 4:100 5:100 28:91 33:8 37:75 63:100 67:25 95:8 107:91 108:16 125:41 131:50 141:8 163:91 165:8 170:8 207:8"
     ],
     [
      1,
      0,
      "100 0:83 4:82 28:34 33:61 34:16 44:33 47:40 58:52 59:26 71:14 95:65 107:22 108:23 131:1 138:17 140:50 144:3 163:16 170:74 200:3 207:25"
     ],
     [
      13,
      0,
      "100 0:8 3:16 4:58 5:91 33:16 37:25 47:16 59:58 63:41 73:8 95:91 107:41 108:58 125:8 144:41 160:41 163:50 170:41 183:41 207:16"
     ],
     [
      38,
      0,
      "100 4:100 5:100 26:22 28:44 33:55 36:22 63:100 95:33 107:44 108:33 131:44 140:33 161:11 163:66 165:22 170:22 207:33"
     ]
    ]
   ],
   [
    23,
    [
     [
      12,
      0,
      "100 4:50 5:100 30:50 33:100 36:100 63:100 67:50 95:50 131:50 163:100 203:50"
     ],
     [
      34,
      0,
      "100 4:8 5:100 7:20 27:29 28:12 33:58 36:58 47:58 59:41 63:41 95:58 108:29 131:41 138:16 160:75 161:12 165:12 170:29 185:20 203:70"
     ],
     [
      24,
      0,
      "100 4:35 5:100 7:6 28:54 31:20 33:29 36:45 37:27 59:16 63:83 67:39 102:45 125:39 131:60 146:16 160:64 161:9 165:26 175:33 183:43 203:20"
     ],
     [
      17,
      0,
      "100 4:75 5:100 7:25 28:50 33:50 36:8 37:16 47:41 58:8 59:41 63:50 95:50 108:16 125:41 131:8 140:41 160:25 161:16 163:58 170:75 183:25"
     ]
    ]
   ],
   [
    24,
    [
     [
      12,
      0,
      "100 4:60 5:100 28:40 29:20 33:40 37:60 63:100 65:40 102:40 107:60 131:100 139:40 140:20 160:40 162:20 165:40"
     ],
     [
      34,
      0,
      "100 4:33 5:33 7:50 9:66 24:16 28:33 29:16 36:50 37:50 59:16 63:83 67:16 73:50 107:16 108:16 125:33 131:66 139:16 160:66 161:33 183:33 203:16"
     ],
     [
      22,
      0,
      "100 4:66 5:40 7:6 9:60 24:60 28:40 29:6 31:26 36:20 59:60 63:40 67:33 95:20 102:33 107:33 125:26 131:53 141:40 160:33 165:66 170:13 183:33"
     ],
     [
      17,
      0,
      "100 4:50 5:85 28:30 33:5 37:50 42:5 59:50 63:50 74:15 95:55 107:45 108:25 130:15 131:25 140:70 144:50 155:15 160:50 161:20 165:15 170:35 183:50"
     ]
    ]
   ],
   [
    0,
    "100 4:57 9:100 18:100 33:28 36:28 37:14 45:100 63:85 64:57 67:28 69:57 71:42 107:71 126:28 131:71 144:14 160:42 187:14"
   ]
  ]
 ],
 [
  4,
  11,
  3,
  [
   [
    37,
    [
     [
      16,
      0,
      [
       [
        4,
        0,
        "100 0:91 3:79 4:68 7:12 8:8 11:8 15:31 18:18 19:11 32:12 35:7 40:13 43:35 51:15 52:9 57:14 61:32 64:31 72:2 76:21 79:11 88:7 94:8 104:21 111:7 121:9 160:32 189:13 192:7 201:16 202:11 204:5 220:6 221:25 228:12"
       ],
       [
        11,
        0,
        "1000 1:90 2:267 3:732 4:811 5:326 6:211 9:417 11:235 14:21 18:185 33:70 40:206 43:74 47:66 57:112 58:46 61:140 62:174 64:70 69:188 72:166 73:155 76:410 79:196 93:47 94:205 103:32 104:113 121:133 144:363 159:212 171:188 188:158 189:258 220:8 236:35"
       ],
       [
        30,
        0,
        "100 0:93 1:40 2:18 3:87 5:2 7:12 9:3 18:25 32:7 35:7 40:4 43:10 46:1 52:51 53:8 54:28 61:7 62:41 72:25 73:12 76:37 79:40 97:6 103:9 104:4 111:11 141:28 144:39 180:6 189:5 201:17 213:1 214:3 221:19"
       ],
       [
        19,
        0,
        "100 0:88 1:11 2:20 3:58 4:58 5:10 8:20 15:7 18:7 19:22 33:22 36:21 40:35 43:2 49:24 52:17 53:13 54:11 56:20 64:13 70:11 72:31 76:24 79:21 96:9 101:9 103:8 104:13 121:3 122:4 144:44 188:17 190:20 198:1 228:18"
       ],
       [
        15,
        0,
        "100 0:88 1:38 2:8 3:76 4:100 5:8 14:2 15:33 18:19 36:1 40:25 43:1 46:9 49:2 57:12 58:11 61:48 62:5 68:12 72:13 76:46 79:15 86:1 144:26 146:14 160:7 188:47 189:6 190:9 192:6 197:11 220:7 228:19 234:1 235:8 237:8"
       ],
       [
        34,
        0,
        "100 0:88 1:41 3:56 4:69 5:2 6:12 8:11 11:9 15:10 18:8 19:6 31:4 35:9 40:19 46:23 47:7 52:15 57:23 61:51 64:25 72:14 76:48 86:1 87:3 88:11 102:1 104:19 111:10 121:18 141:4 144:27 171:3 189:43 192:4 201:4 228:10 233:15"
       ]
      ]
     ],
     [
      1,
      0,
      [
       [
        4,
        0,
        "100 0:90 3:57 4:78 8:40 11:9 13:21 34:41 38:8 43:12 54:5 56:21 61:18 68:12 72:13 73:19 76:49 79:8 80:40 81:9 121:17 122:21 123:7 128:30 130:7 165:8 185:9 188:41 189:4 202:1 223:4 235:1 241:18"
       ],
       [
        11,
        0,
        "1000 2:224 3:677 4:489 7:6 8:74 9:370 11:100 13:367 14:241 29:107 33:352 34:28 39:161 40:263 45:222 49:331 53:100 54:91 56:68 58:82 68:228 69:143 76:532 80:186 89:266 115:114 121:172 128:16 137:107 180:51 186:18 187:11 188:184 193:289 203:95 206:158 224:95"
       ],
       [
        30,
        0,
        "100 0:99 2:13 3:65 8:18 10:7 13:62 30:34 35:18 36:15 41:12 42:26 43:10 45:16 49:27 52:25 53:32 54:8 56:16 61:11 62:12 68:22 72:8 76:54 121:32 130:9 135:1 141:6 177:14 190:2 201:12 203:15 214:7 220:6"
       ],
       [
        19,
        0,
        "100 0:97 2:8 3:47 4:64 8:48 11:2 13:35 29:5 30:34 33:15 36:4 38:1 40:4 45:20 49:29 52:9 53:5 56:32 72:24 73:4 76:64 80:22 81:2 121:19 122:15 128:26 130:8 137:5 165:12 185:2 188:24 191:10 202:1 205:3 206:1 223:6 243:10"
       ],
       [
        15,
        0,
        "100 0:92 2:37 3:64 4:89 9:2 11:4 13:10 29:3 30:18 34:39 36:19 38:5 43:26 45:29 56:9 57:22 61:7 62:16 68:8 72:5 76:51 128:13 130:3 133:7 135:12 137:9 155:10 180:7 188:41 189:11 190:3 212:15 221:8 223:5 228:4 241:3 243:18"
       ],
       [
        34,
        0,
        "100 0:89 2:23 3:69 4:71 8:30 9:10 13:27 30:18 31:11 34:13 40:32 41:8 45:15 49:29 51:4 52:22 57:30 58:9 68:5 72:24 76:56 80:21 120:2 121:22 122:7 135:15 141:1 144:4 149:6 171:1 185:4 189:17 192:9 202:12 220:13 241:7"
       ]
      ]
     ],
     [
      15,
      0,
      [
       [
        21,
        0,
        "100 0:96 1:23 2:44 3:41 4:96 10:3 11:3 13:3 15:11 20:20 40:27 43:30 45:14 56:2 60:19 61:8 65:37 68:15 72:8 73:12 101:14 103:17 106:11 137:5 144:7 146:3 155:3 180:3 188:32 190:28 192:30 212:10 217:3 220:12 234:10 241:13"
       ],
       [
        4,
        0,
        "100 0:91 3:53 4:100 7:1 8:33 11:7 15:36 18:13 20:24 21:2 40:8 41:5 43:13 60:21 61:16 65:12 68:22 73:14 76:45 79:18 81:8 106:23 124:2 160:28 185:4 188:13 189:11 190:9 192:21 202:18 232:5 238:4 241:3 243:36"
       ],
       [
        42,
        0,
        "100 0:88 1:63 2:11 3:71 4:100 5:11 7:2 18:24 40:5 41:3 43:24 45:24 57:19 60:8 61:22 62:15 65:7 68:11 81:11 160:22 182:5 188:29 190:9 192:14 197:4 202:29 212:18 220:1 228:15 232:28 237:1 241:23 243:6 258:17"
       ],
       [
        17,
        0,
        "100 0:92 1:24 3:70 4:83 5:4 7:9 9:2 10:16 13:16 15:24 18:5 19:5 30:23 36:8 40:29 45:36 57:9 58:1 60:38 62:8 68:5 76:73 91:10 94:5 96:6 101:11 137:1 160:15 176:9 178:6 190:14 192:25 205:5 212:12 220:8 243:15"
       ],
       [
        25,
        0,
        "100 0:85 1:48 2:19 3:74 4:95 5:14 15:26 21:3 28:5 35:3 36:4 43:13 45:23 56:15 57:6 58:8 62:46 65:20 68:11 72:1 76:49 79:15 111:1 137:5 146:4 155:4 172:3 185:2 188:46 191:3 192:12 197:12 202:15 220:2 223:2 232:11 241:13 243:24"
       ],
       [
        38,
        0,
        "100 0:65 1:7 2:50 3:51 4:89 5:12 8:19 9:17 11:4 13:3 18:26 28:34 34:15 40:14 41:20 42:3 45:4 46:13 57:48 76:62 79:4 84:6 96:2 103:16 133:16 144:14 155:2 156:7 177:10 182:4 188:16 189:16 197:3 202:10 212:22 220:14 241:9"
       ]
      ]
     ],
     [
      17,
      0,
      [
       [
        16,
        0,
        "100 0:93 1:23 2:9 3:62 4:63 7:37 9:6 15:3 18:9 19:30 24:1 40:28 52:15 53:13 54:7 56:16 57:11 61:24 64:21 76:42 79:25 91:5 94:6 96:6 104:5 111:7 121:3 122:8 144:43 159:23 190:9 192:26 220:11 227:4 228:12 230:7"
       ],
       [
        1,
        0,
        "100 0:97 2:10 3:58 4:58 7:41 9:2 10:4 13:41 29:23 30:18 34:12 40:10 45:15 52:20 53:16 54:4 56:32 60:12 68:8 73:9 76:63 80:5 121:6 122:28 128:24 133:1 135:1 137:18 144:9 158:11 159:5 192:23 193:2 220:8 221:10 243:12"
       ],
       [
        30,
        0,
        "100 0:83 1:53 3:71 5:6 7:11 8:4 9:9 13:83 15:5 30:24 35:3 38:5 40:10 45:16 52:10 53:50 54:1 56:4 60:38 62:6 68:22 76:72 84:11 89:16 96:4 101:16 104:12 111:1 121:13 159:5 169:5 178:15 192:10 203:22 220:1 223:3"
       ],
       [
        15,
        0,
        "100 0:92 1:24 3:70 4:83 5:4 7:9 9:2 10:16 13:16 15:24 18:5 19:5 30:23 36:8 40:29 45:36 57:9 58:1 60:38 62:8 68:5 76:73 91:10 94:5 96:6 101:11 137:1 160:15 176:9 178:6 190:14 192:25 205:5 212:12 220:8 243:15"
       ],
       [
        31,
        0,
        "100 0:82 1:22 3:77 4:46 5:1 7:20 8:1 9:16 10:23 13:35 15:22 18:34 19:5 24:4 38:9 40:7 45:27 54:53 61:37 62:5 69:17 76:77 96:2 97:1 101:5 122:15 158:27 160:13 182:2 185:10 190:5 192:13 203:10 205:6 225:3 258:1"
       ],
       [
        32,
        0,
        "100 0:94 1:29 3:37 4:74 7:13 8:11 9:5 10:7 18:15 19:38 20:5 22:8 35:4 36:30 38:8 45:38 54:25 56:25 60:24 68:1 69:5 76:58 79:21 80:32 111:3 122:7 158:8 159:15 190:15 192:19 204:10 216:5 220:16 230:12 249:5"
       ]
      ]
     ],
     [
      31,
      0,
      [
       [
        4,
        0,
        "100 0:87 3:57 4:60 6:3 8:39 11:12 13:39 15:26 18:13 19:11 22:11 32:15 34:7 38:17 41:13 52:12 53:10 54:17 62:18 64:21 73:12 76:62 79:3 81:12 101:31 106:6 120:6 121:1 124:17 160:6 188:12 190:17 192:10 197:7 202:9 203:4 230:2 239:4 241:12"
       ],
       [
        11,
        0,
        "100 1:7 2:36 3:82 4:50 5:29 6:13 9:43 10:3 11:17 13:26 18:27 26:4 28:20 33:20 36:4 45:27 49:7 54:25 58:28 61:10 62:3 64:5 69:22 76:63 89:23 101:10 122:7 128:14 137:17 155:2 158:2 159:11 171:1 188:17 189:9 204:7 205:10 224:8"
       ],
       [
        30,
        0,
        "100 0:86 1:49 2:8 3:82 5:8 8:13 9:4 10:29 13:50 15:1 18:5 35:14 45:7 49:2 52:31 54:42 61:25 62:21 73:1 74:3 76:71 79:3 89:9 101:22 104:3 106:7 107:1 121:15 123:4 141:29 159:2 188:6 192:19 197:9 199:1 202:19 213:17 217:2 257:3"
       ],
       [
        19,
        0,
        "100 0:89 1:32 2:14 3:62 4:41 5:4 8:27 11:6 13:58 18:22 22:1 24:7 33:18 36:10 38:16 40:7 45:13 49:27 54:36 64:8 73:3 76:68 81:4 89:6 101:25 106:6 121:9 122:2 128:1 137:4 155:11 165:15 185:10 188:7 189:3 190:19 202:14 206:8 223:19"
       ],
       [
        15,
        0,
        "100 0:79 1:40 2:11 3:82 4:95 8:1 9:11 11:8 15:13 18:34 40:17 45:46 61:28 62:23 65:15 76:76 77:2 79:9 81:17 101:5 106:6 135:10 141:4 155:2 160:12 180:3 185:3 188:42 190:7 192:22 197:11 202:5 213:1 217:3 230:1"
       ],
       [
        34,
        0,
        "100 0:87 1:51 3:73 4:60 5:2 6:8 8:16 11:9 13:34 18:22 24:14 34:9 41:14 45:26 49:21 51:19 52:15 62:28 64:21 76:61 77:3 81:7 87:1 101:5 104:3 121:17 137:4 141:4 175:4 182:4 189:12 190:13 192:20 194:17 202:22 204:7 239:4 241:2"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        4,
        0,
        "100 0:90 3:45 4:81 6:14 8:39 9:5 11:4 15:25 18:13 20:21 22:10 34:11 35:4 38:14 54:18 57:7 60:27 64:8 68:6 72:25 76:49 79:8 80:33 81:9 101:6 106:22 121:12 123:1 125:9 160:16 188:27 190:15 192:10 204:4 217:5 222:4 238:4 241:19"
       ],
       [
        11,
        0,
        "100 1:26 2:30 3:77 4:70 5:45 6:7 9:10 11:4 14:15 18:9 19:13 23:1 39:17 43:8 45:17 54:21 58:11 60:18 68:10 69:29 76:54 80:24 81:27 101:2 115:4 123:14 137:28 155:5 159:15 171:8 188:34 189:1 193:18 202:3 205:21 224:5"
       ],
       [
        30,
        0,
        "100 0:86 1:35 2:4 3:81 5:13 7:15 10:49 15:9 18:17 35:14 36:3 45:9 52:15 54:48 60:47 69:2 72:35 76:60 79:8 80:4 81:8 101:10 106:6 111:2 121:17 137:6 141:29 169:10 171:2 177:21 190:1 198:13 201:4 204:10 214:1 241:14 253:4"
       ],
       [
        19,
        0,
        "100 0:96 1:18 2:12 3:27 4:77 5:1 8:38 18:11 19:38 30:7 36:32 38:4 39:1 45:25 49:35 54:22 56:35 64:9 70:3 72:19 76:39 79:9 80:43 101:3 104:12 106:13 122:12 137:4 155:1 188:25 190:16 198:3 201:1 204:5 222:14 230:7 249:1 258:7"
       ],
       [
        15,
        0,
        "100 0:76 1:44 2:19 3:78 4:100 5:20 8:5 11:3 15:3 18:30 21:1 36:8 43:6 45:27 60:41 68:25 76:65 81:23 137:30 146:7 160:9 188:39 191:18 192:23 197:22 202:1 237:3 239:1 241:7 257:3 258:3"
       ],
       [
        34,
        0,
        "100 0:80 1:42 2:12 3:54 4:89 5:16 6:31 8:11 11:2 18:19 21:10 22:2 45:10 49:29 52:8 57:27 60:28 64:4 68:2 72:13 74:7 76:50 80:28 81:11 83:2 104:5 111:2 121:15 137:13 149:3 189:27 190:15 192:19 202:15 217:2 239:12 241:20"
       ]
      ]
     ]
    ]
   ],
   [
    43,
    [
     [
      16,
      0,
      [
       [
        4,
        0,
        "100 0:81 3:63 4:68 7:28 9:8 11:4 12:6 18:33 32:33 40:21 43:9 51:10 54:2 57:29 58:8 64:18 72:22 73:1 76:50 77:13 79:30 94:10 97:5 99:16 110:2 111:19 121:9 127:14 128:5 162:8 170:19 189:18 200:14 202:12 204:3 262:12"
       ],
       [
        11,
        0,
        "1000 2:261 3:584 4:825 6:240 9:288 11:362 12:290 14:25 16:32 18:146 32:4 35:90 40:221 43:249 49:200 53:90 57:223 58:115 62:276 64:174 72:34 76:500 79:43 86:99 94:397 98:299 99:15 108:24 111:84 121:66 143:369 146:52 159:115 160:48 169:16 174:67 189:74 236:49"
       ],
       [
        30,
        0,
        "1000 0:970 1:227 2:394 3:660 9:29 18:53 32:169 35:44 36:35 40:439 43:174 49:21 51:207 52:178 53:187 57:7 62:126 68:248 69:12 72:73 76:539 79:249 82:149 83:5 84:29 86:100 98:3 99:489 108:81 111:145 121:112 138:93 146:339 147:17 162:19 167:145 189:254 201:4 214:126"
       ],
       [
        19,
        0,
        "100 0:82 1:10 2:40 3:69 4:70 6:9 7:3 12:17 18:12 33:3 36:15 40:26 43:24 49:26 57:28 64:24 76:32 79:14 86:1 94:17 96:14 99:31 102:11 121:13 127:4 138:3 146:19 151:2 167:25 169:4 188:16 189:24 228:24 263:1"
       ],
       [
        15,
        0,
        "100 0:97 1:50 2:14 3:62 4:97 7:16 9:2 18:32 35:2 40:13 43:10 57:14 58:2 61:48 68:24 72:6 73:3 76:63 77:2 79:27 108:1 109:13 110:2 127:6 146:34 160:6 162:14 188:38 189:20 190:2 214:2 234:6"
       ],
       [
        34,
        0,
        "100 0:85 1:19 2:22 3:46 4:70 6:35 9:13 12:1 18:11 31:7 35:11 40:23 46:11 51:1 57:30 61:10 64:8 68:3 72:27 73:2 76:50 77:9 83:3 84:1 88:2 91:3 99:28 108:20 111:16 121:23 128:8 145:12 146:20 147:14 162:13 167:10 170:11 189:32 228:5"
       ]
      ]
     ],
     [
      1,
      0,
      [
       [
        4,
        0,
        "100 0:78 3:72 4:59 7:27 9:2 11:19 13:40 33:19 34:32 42:10 43:3 51:27 58:21 59:6 61:5 64:2 67:8 68:25 71:18 72:13 73:4 76:26 78:2 79:32 80:21 118:21 121:24 123:1 127:23 128:19 130:2 135:9 164:2 189:22 203:21"
       ],
       [
        11,
        0,
        "1000 2:123 3:636 4:604 7:197 9:108 10:213 11:307 12:419 13:395 14:165 29:55 33:94 34:177 40:94 42:131 43:8 49:259 53:51 58:314 59:154 61:194 68:33 72:26 73:89 75:27 76:296 79:30 80:105 116:283 121:265 127:116 129:294 130:49 159:64 188:173 205:255 207:18 219:107 243:131"
       ],
       [
        30,
        0,
        "100 0:82 2:7 3:76 7:19 9:2 12:15 13:59 30:18 35:29 38:15 41:3 43:36 44:33 49:22 51:12 52:10 53:50 54:2 57:9 59:4 61:33 62:4 66:4 68:23 72:12 76:44 83:3 116:17 118:17 121:8 130:16 138:6 188:3 190:6 201:5 202:8 204:6"
       ],
       [
        19,
        0,
        "100 0:95 2:13 3:68 4:47 7:24 10:4 13:52 14:4 30:31 31:8 33:5 42:5 44:8 49:37 53:38 57:15 59:5 64:6 71:24 72:22 75:6 76:40 79:10 80:5 116:4 118:4 121:31 127:26 128:33 130:9 163:1 164:4 188:13 189:6 191:15"
       ],
       [
        15,
        0,
        "100 0:74 2:31 3:79 4:86 9:13 10:4 11:11 13:13 30:4 34:25 36:1 42:9 43:14 44:27 49:13 57:13 58:12 59:3 61:26 65:19 68:16 71:13 76:49 79:6 116:12 119:24 127:16 128:24 130:13 135:5 146:5 188:50 190:6 243:10"
       ],
       [
        34,
        0,
        "100 0:83 2:31 3:71 4:74 6:14 7:14 9:15 11:1 13:25 30:18 31:11 34:10 40:24 41:20 44:10 49:26 51:25 57:24 58:16 59:2 68:16 72:22 76:54 80:22 118:12 121:15 135:11 146:3 151:4 157:5 189:28 200:3 202:8 205:3 231:5 243:6"
       ]
      ]
     ],
     [
      15,
      0,
      [
       [
        21,
        0,
        "100 0:100 1:32 2:42 3:46 4:87 10:2 13:12 18:9 20:3 21:8 43:7 44:8 61:37 65:2 67:11 68:36 71:12 72:8 73:17 103:17 107:15 110:10 127:17 128:3 137:35 146:13 163:36 188:28 189:24 190:10 212:10 234:4 243:16 261:3"
       ],
       [
        4,
        0,
        "100 0:86 3:40 4:77 7:53 11:13 13:22 18:31 21:16 34:7 42:10 43:9 56:1 57:14 58:7 59:19 60:12 61:24 66:11 67:5 68:17 71:10 73:18 76:36 78:6 79:29 81:5 91:12 108:13 163:6 176:5 188:12 189:6 190:11 202:10 238:13 243:22 261:26"
       ],
       [
        42,
        0,
        "100 0:90 1:54 2:6 3:78 4:79 9:3 11:6 13:17 18:24 20:6 38:8 42:9 43:12 44:31 57:10 58:9 61:38 62:8 65:20 68:10 71:12 78:17 108:11 111:2 118:7 127:11 146:7 160:18 176:15 178:4 188:28 189:5 197:2 202:23 228:14 231:8 232:32"
       ],
       [
        17,
        0,
        "100 0:85 1:39 2:22 3:66 4:79 9:14 13:20 18:3 30:18 36:20 38:5 40:3 44:19 57:9 58:14 59:35 60:9 61:13 68:28 71:3 73:4 76:48 79:16 91:16 96:12 98:22 101:5 127:6 128:7 133:1 162:12 176:20 191:8 203:10 223:14 243:21"
       ],
       [
        25,
        0,
        "100 0:90 1:68 2:20 3:78 4:89 11:4 13:6 14:5 36:5 43:17 44:6 57:6 58:9 59:20 62:44 65:10 67:2 68:25 71:10 76:51 78:7 79:16 103:10 108:1 110:6 111:3 119:2 146:4 176:8 188:40 189:4 190:3 191:2 197:6 202:23 243:38 261:8"
       ],
       [
        38,
        0,
        "100 0:90 1:42 2:27 3:73 4:95 9:9 13:2 18:21 20:5 40:3 41:13 42:2 43:20 44:7 57:9 59:32 65:5 71:2 73:3 76:50 79:14 81:6 91:2 96:2 98:5 103:2 107:2 108:10 111:2 133:7 146:18 147:3 162:10 176:4 188:42 194:27 200:27 202:14 212:9 243:20"
       ]
      ]
     ],
     [
      17,
      0,
      [
       [
        16,
        0,
        "100 0:61 1:16 2:27 3:54 4:68 7:34 9:13 12:25 19:19 35:25 53:14 54:6 57:23 58:35 64:9 68:10 73:20 76:26 79:35 84:2 91:4 94:2 96:18 98:35 111:4 121:4 127:11 128:24 146:26 151:17 159:11 162:8 166:10 167:1 204:1 227:8"
       ],
       [
        1,
        0,
        "100 0:76 2:6 3:57 4:41 7:31 9:23 10:5 13:58 30:39 44:9 53:46 54:8 56:9 57:4 58:2 59:12 60:17 68:27 75:27 76:32 79:18 116:20 118:9 121:24 127:6 128:13 133:11 134:2 135:12 158:4 159:13 162:11 167:3 191:2 205:6 207:19 223:2 227:4 232:5 243:1"
       ],
       [
        30,
        0,
        "100 0:92 1:49 3:75 9:1 13:73 14:5 30:15 35:19 38:34 44:26 53:54 54:32 60:34 62:10 68:27 76:72 83:1 86:16 97:3 98:7 99:12 100:13 102:2 103:6 111:4 116:7 118:2 121:4 127:12 133:1 163:1 166:6 169:1 178:3 203:8"
       ],
       [
        15,
        0,
        "100 0:85 1:39 2:22 3:66 4:79 9:14 13:20 18:3 30:18 36:20 38:5 40:3 44:19 57:9 58:14 59:35 60:9 61:13 68:28 71:3 73:4 76:48 79:16 91:16 96:12 98:22 101:5 127:6 128:7 133:1 162:12 176:20 191:8 203:10 223:14 243:21"
       ],
       [
        31,
        0,
        "100 0:61 1:39 2:14 3:85 4:68 7:14 9:18 10:14 12:19 13:31 18:8 30:4 34:5 40:13 44:9 48:1 53:6 54:24 58:31 59:37 61:35 64:11 71:6 73:6 75:4 76:41 79:11 96:37 98:14 121:27 128:13 147:6 158:4 159:4 204:5 205:3 223:10"
       ],
       [
        32,
        0,
        "100 0:66 1:31 2:36 3:62 4:81 9:21 12:12 18:16 30:10 36:28 44:3 48:11 54:18 57:11 58:33 59:33 60:5 68:21 71:4 76:35 79:14 80:46 84:8 96:13 98:34 99:4 121:5 127:6 137:12 158:1 159:4 190:2 204:23 222:9 230:16"
       ]
      ]
     ],
     [
      31,
      0,
      [
       [
        4,
        0,
        "100 0:83 3:46 4:61 7:53 11:16 13:38 18:18 19:19 20:7 21:4 32:17 38:13 41:10 53:25 54:10 58:16 59:22 61:6 62:1 64:23 67:3 71:12 73:18 76:42 77:3 78:10 79:24 99:18 108:19 109:5 119:2 121:10 123:12 134:10 135:6 189:2 190:7 202:23 203:1 261:5"
       ],
       [
        11,
        0,
        "100 1:18 2:37 3:84 4:64 7:3 9:40 10:13 11:15 12:35 13:33 18:13 28:29 32:6 33:12 40:16 49:7 53:19 58:39 59:15 65:2 69:2 75:12 76:48 79:8 99:36 101:1 121:12 129:15 137:5 148:9 159:13 160:7 188:1 202:27 204:4 205:10"
       ],
       [
        30,
        0,
        "100 0:82 1:59 2:6 3:87 7:2 9:5 10:8 12:12 13:65 18:4 34:16 38:5 44:9 49:5 51:17 52:19 53:21 54:12 58:3 59:6 62:34 67:12 74:13 76:61 78:10 83:10 99:13 100:2 101:14 110:5 119:6 121:5 130:5 138:21 159:10 188:10 190:7 197:11 202:38"
       ],
       [
        19,
        0,
        "100 0:89 1:38 2:24 3:85 4:45 11:10 13:49 33:20 36:14 38:14 40:26 44:8 49:21 51:6 53:27 54:21 59:5 64:2 70:1 71:25 73:1 76:66 79:4 81:9 98:1 99:32 100:15 101:10 121:16 128:2 138:3 151:6 188:15 190:12 197:4 202:14 223:2"
       ],
       [
        15,
        0,
        "100 0:75 1:37 2:26 3:81 4:86 9:13 11:11 13:13 18:25 38:2 40:23 44:30 49:2 58:20 59:11 61:33 65:15 67:7 71:13 76:63 79:19 81:1 100:5 101:11 108:7 110:11 118:8 130:5 133:2 135:13 147:2 160:3 188:51 189:1 197:13 234:3 261:1"
       ],
       [
        34,
        0,
        "100 0:77 1:57 2:8 3:78 4:53 6:10 11:14 12:7 13:46 18:12 41:15 44:10 49:1 51:38 58:14 59:13 62:36 64:16 75:22 76:51 81:7 82:7 87:2 99:18 108:4 110:7 119:5 121:14 134:10 137:6 145:10 149:6 157:4 163:1 189:17 194:1 202:42"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        4,
        0,
        "100 0:78 3:35 4:87 6:11 7:53 11:3 12:18 18:22 19:37 35:1 38:5 57:21 58:21 59:9 60:25 64:5 67:12 71:7 72:4 76:52 78:15 79:22 80:46 106:7 108:18 110:4 123:18 127:2 134:11 137:4 138:3 188:32 190:11 204:2 238:10 261:1 262:7"
       ],
       [
        11,
        0,
        "100 1:45 2:38 3:87 4:93 9:34 11:11 12:41 14:12 18:10 43:18 58:36 59:40 60:10 68:6 74:6 76:37 79:6 80:50 81:4 98:11 99:6 101:22 105:4 121:6 129:1 152:1 154:12 159:1 176:3 188:8 195:6 202:36 204:4 205:4 213:1"
       ],
       [
        30,
        0,
        "100 0:96 1:47 2:16 3:83 9:3 10:16 18:11 35:3 36:3 38:17 43:5 44:18 52:30 53:12 59:29 60:29 68:9 69:3 72:19 76:53 79:13 80:34 83:12 99:24 107:4 108:8 121:21 130:3 138:18 176:27 198:3 201:26 204:3 213:12 253:3"
       ],
       [
        19,
        0,
        "100 0:92 1:36 2:37 3:76 4:79 12:7 18:2 19:7 36:23 38:14 43:7 49:21 54:19 56:21 59:15 71:15 72:5 76:56 80:53 81:7 99:38 100:6 101:3 102:3 106:1 121:14 127:11 137:6 151:3 188:43 198:3 201:8 213:1 222:5 230:6"
       ],
       [
        15,
        0,
        "100 0:82 1:39 2:21 3:76 4:84 9:8 10:2 11:8 18:36 36:18 43:8 44:21 57:7 58:7 59:14 60:34 68:27 71:15 72:4 76:53 78:17 79:12 81:9 98:8 106:5 110:5 111:1 127:2 137:14 138:5 146:15 163:5 176:15 188:32 189:2 190:5 197:17 201:5 262:2"
       ],
       [
        34,
        0,
        "100 0:61 1:61 2:19 3:71 4:80 6:10 9:9 11:14 12:14 18:3 38:13 52:4 57:17 58:11 59:25 60:27 64:1 72:8 74:9 76:64 77:3 78:7 80:46 81:17 82:8 83:7 87:2 99:32 111:2 119:11 121:3 134:5 149:14 157:4 189:27 201:8 202:21 238:2"
       ]
      ]
     ]
    ]
   ],
   [
    35,
    [
     [
      16,
      0,
      [
       [
        4,
        0,
        "100 0:92 3:69 4:63 7:22 12:7 15:35 18:26 21:12 32:10 35:7 43:25 51:7 54:12 57:10 58:7 62:29 64:36 68:3 72:17 73:1 79:36 98:5 99:1 104:3 111:13 119:2 121:3 142:15 160:9 162:7 170:17 189:24 192:2 197:5 208:18 210:23 228:33"
       ],
       [
        11,
        0,
        "1000 2:279 3:636 4:870 5:467 6:126 7:123 9:52 11:274 12:205 15:237 18:138 32:13 33:116 40:186 43:155 49:129 53:40 57:236 58:345 62:106 69:89 72:197 73:66 74:40 79:223 93:12 98:143 121:201 127:117 143:326 147:57 159:207 170:89 193:14 208:60 220:220 228:180 236:113"
       ],
       [
        30,
        0,
        "100 0:99 1:9 2:75 3:76 35:7 40:19 43:17 49:12 52:11 54:30 57:6 62:3 68:23 79:24 82:4 86:12 98:12 99:28 103:16 104:12 111:20 121:8 141:26 142:25 159:3 162:5 167:15 169:11 170:7 177:6 188:6 214:12 221:28 228:34"
       ],
       [
        19,
        0,
        "100 0:100 1:32 2:24 3:69 4:63 7:4 8:10 15:1 18:7 40:8 49:17 53:6 57:13 64:36 72:18 79:38 98:16 101:19 103:3 104:18 113:25 121:7 127:11 141:30 162:14 169:12 170:17 188:34 191:1 208:14 227:8 228:27 230:9"
       ],
       [
        15,
        0,
        "100 0:83 1:13 2:35 3:76 4:96 5:13 11:3 15:48 18:2 40:20 43:14 46:18 49:13 57:16 58:1 62:27 67:1 68:18 72:7 73:4 79:19 98:21 109:1 142:3 147:15 156:3 160:10 162:4 163:18 176:1 188:35 190:1 192:6 197:16 221:24 228:43"
       ],
       [
        34,
        0,
        "100 0:93 1:20 2:27 3:56 4:68 6:8 7:9 8:16 9:5 12:1 15:16 18:10 34:6 46:24 47:6 49:2 57:36 62:35 64:23 72:14 75:8 82:6 88:6 99:10 104:31 111:8 121:17 142:23 145:17 162:2 170:18 189:42 210:2 221:8 227:4 228:37"
       ]
      ]
     ],
     [
      1,
      0,
      [
       [
        4,
        0,
        "100 0:94 3:61 4:64 7:12 8:26 9:1 11:4 13:35 34:33 38:1 40:19 43:27 53:6 59:31 61:3 64:11 66:21 67:1 68:7 71:8 72:7 73:31 79:34 80:14 121:39 122:15 123:12 127:11 180:5 185:5 189:25 190:1 192:19 208:5 210:18 221:3 223:5 243:3"
       ],
       [
        11,
        0,
        "1000 2:175 3:723 4:499 7:265 9:226 11:95 12:391 13:500 30:32 33:176 34:31 39:134 40:84 43:289 45:124 49:252 56:71 58:161 59:302 60:17 68:259 72:5 73:23 75:153 79:127 86:10 89:500 113:152 114:149 121:282 159:114 186:117 188:62 193:188 207:170 224:34 228:131 243:72"
       ],
       [
        30,
        0,
        "100 0:63 2:9 3:75 8:24 10:23 12:36 13:63 30:7 35:33 38:8 43:51 49:31 52:29 54:28 59:12 61:1 62:22 67:1 68:34 72:3 73:7 79:2 88:4 89:36 113:26 119:16 121:5 133:1 134:14 189:10 190:12 192:5 209:4 210:1 222:1 230:14"
       ],
       [
        19,
        0,
        "100 0:97 3:57 4:62 8:42 12:2 13:37 30:36 33:1 40:27 43:14 44:7 45:20 49:25 53:18 56:4 59:34 64:9 72:50 73:15 75:9 79:25 113:10 121:34 122:17 127:15 167:15 180:2 188:8 190:8 191:6 209:4 218:2 223:3 227:3 230:2"
       ],
       [
        15,
        0,
        "100 0:80 2:34 3:88 4:81 8:2 9:19 10:6 13:10 30:9 34:13 40:11 43:34 45:10 49:3 59:30 61:21 65:2 68:23 71:12 72:12 79:28 81:1 89:1 113:29 119:12 134:7 136:16 142:7 156:5 162:6 180:17 188:34 190:11 221:22 223:2 228:23 243:7"
       ],
       [
        34,
        0,
        "100 0:85 2:31 3:69 4:76 8:28 10:2 12:14 13:15 34:12 40:26 41:23 44:5 45:8 46:20 49:32 52:9 57:2 58:10 59:28 72:32 73:15 75:10 78:7 80:9 89:3 120:1 121:42 122:11 131:2 134:11 142:8 163:2 170:10 189:23 190:7 192:5 208:5 210:9 221:18 228:9"
       ]
      ]
     ],
     [
      15,
      0,
      [
       [
        21,
        0,
        "100 0:94 2:38 3:44 4:80 11:5 13:19 15:31 18:12 21:8 30:8 40:12 43:29 44:8 45:25 56:16 60:2 61:25 65:36 67:15 68:27 71:5 72:3 73:6 98:10 103:17 110:19 127:20 137:5 147:5 155:13 163:15 176:1 177:1 188:13 189:14 190:8 192:22 217:5 234:3"
       ],
       [
        4,
        0,
        "100 0:77 3:60 4:88 5:9 7:5 8:22 11:7 13:11 15:53 18:14 20:21 42:1 43:4 58:22 59:17 61:4 62:18 65:2 66:5 68:25 71:11 72:17 73:31 78:32 79:29 83:2 124:9 127:12 160:2 162:6 176:3 186:4 188:5 189:22 190:8 197:22 210:14 223:5 243:24"
       ],
       [
        42,
        0,
        "100 0:83 1:59 2:5 3:81 4:96 5:16 13:3 18:12 20:9 28:1 40:10 43:19 44:20 45:1 57:1 61:4 62:23 65:18 67:1 68:23 72:17 75:3 78:30 81:14 89:1 113:12 127:10 160:18 185:3 188:32 190:17 192:26 197:13 210:20 220:1 223:1 228:28 230:1 243:5"
       ],
       [
        17,
        0,
        "100 0:100 1:39 2:20 3:71 4:98 7:7 10:1 13:1 15:12 18:10 30:2 40:22 44:8 45:13 59:32 60:3 65:16 68:34 73:1 79:33 99:14 103:22 113:14 127:18 176:1 190:24 191:1 192:40 206:1 210:11 212:5 220:1 221:5 228:30 230:3 243:22"
       ],
       [
        25,
        0,
        "100 0:86 1:31 2:26 3:66 4:81 5:13 13:18 15:12 21:8 40:15 41:2 43:36 45:20 57:6 58:9 59:30 62:26 65:25 67:4 68:11 72:10 75:18 79:32 82:3 88:4 89:3 103:19 110:14 113:21 162:4 176:1 188:14 189:23 190:8 197:8 220:1 221:26 243:1"
       ],
       [
        38,
        0,
        "100 0:94 1:38 2:30 3:61 4:85 5:5 13:12 15:12 18:17 38:12 40:1 41:2 43:30 44:2 46:13 59:38 65:26 73:18 78:12 79:22 81:5 82:6 86:3 103:24 142:1 156:14 163:1 177:8 188:32 189:8 190:9 194:13 197:5 210:36 220:20 228:20"
       ]
      ]
     ],
     [
      17,
      0,
      [
       [
        16,
        0,
        "100 0:92 1:7 2:30 3:64 4:78 7:18 12:7 15:36 19:8 29:7 40:22 46:10 52:6 53:8 54:4 57:22 64:13 68:14 79:22 98:30 104:10 111:6 121:9 127:14 143:7 151:7 159:28 160:14 162:16 170:2 192:24 208:12 220:5 221:10 227:8 228:32 230:6"
       ],
       [
        1,
        0,
        "100 0:96 2:13 3:61 4:69 7:15 8:22 9:3 13:30 29:13 30:19 34:2 40:12 44:16 45:8 53:20 58:3 59:25 61:1 68:19 73:27 75:14 79:25 80:1 113:5 121:28 122:16 127:28 133:3 136:13 159:22 167:7 170:2 191:10 192:29 220:16 223:2 227:18 243:3"
       ],
       [
        30,
        0,
        "100 0:79 1:40 3:76 5:15 8:5 9:2 10:20 12:3 13:64 35:22 38:16 44:1 52:29 54:43 59:14 60:7 62:14 68:50 73:4 79:14 83:1 86:11 88:4 89:20 98:15 99:1 100:4 104:21 113:36 127:18 134:15 159:1 163:4 190:8 222:12 227:18 230:10"
       ],
       [
        15,
        0,
        "100 0:100 1:39 2:20 3:71 4:98 7:7 10:1 13:1 15:12 18:10 30:2 40:22 44:8 45:13 59:32 60:3 65:16 68:34 73:1 79:33 99:14 103:22 113:14 127:18 176:1 190:24 191:1 192:40 206:1 210:11 212:5 220:1 221:5 228:30 230:3 243:22"
       ],
       [
        31,
        0,
        "100 0:91 1:15 2:16 3:65 4:65 7:9 8:25 10:12 12:8 13:34 15:27 18:6 21:11 38:18 40:4 44:4 45:15 48:5 54:19 58:8 59:33 61:22 64:10 73:16 75:17 79:6 98:20 99:12 104:2 110:3 121:22 159:29 177:14 190:12 192:11 194:2 217:2 228:18 230:23"
       ],
       [
        32,
        0,
        "100 0:86 1:34 2:27 3:71 4:82 7:28 9:7 12:6 18:22 38:4 45:21 54:17 57:6 59:39 60:17 69:8 71:10 74:4 75:4 79:21 80:29 99:20 104:18 111:3 113:1 121:13 127:17 134:6 159:14 190:12 192:24 206:2 217:7 220:6 221:20 227:2 230:28"
       ]
      ]
     ],
     [
      31,
      0,
      [
       [
        4,
        0,
        "100 0:80 3:50 4:64 8:48 9:11 11:7 13:35 15:25 18:20 32:16 34:14 38:10 41:2 53:16 58:19 59:25 62:15 64:24 66:8 67:10 71:5 73:29 78:31 79:8 98:2 99:7 101:12 104:20 109:8 121:14 123:6 188:1 189:20 190:4 192:4 197:19 207:5 230:21"
       ],
       [
        11,
        0,
        "100 1:7 2:28 3:68 4:68 5:16 8:31 9:25 10:3 11:14 12:43 13:31 15:12 18:14 28:31 38:9 40:8 45:19 49:25 53:2 58:51 59:14 62:8 67:9 73:19 75:17 79:17 89:15 98:14 104:2 121:37 130:4 156:1 159:14 188:17 207:12 228:1 230:7"
       ],
       [
        30,
        0,
        "100 0:83 1:27 2:13 3:47 5:13 7:37 8:5 10:28 12:3 13:56 34:7 35:19 38:15 49:29 52:3 53:32 54:2 59:13 62:19 67:44 73:24 74:11 78:1 83:8 89:5 98:15 100:10 104:30 111:2 121:27 124:4 130:2 142:10 189:2 190:18 192:26 197:7 217:8 230:7"
       ],
       [
        19,
        0,
        "100 0:97 1:22 2:33 3:71 4:49 5:2 8:28 13:47 15:12 24:4 38:14 40:20 45:1 49:32 53:32 59:18 64:10 67:14 71:31 73:14 79:6 99:19 100:14 101:3 104:20 120:4 121:27 142:2 154:10 180:1 188:18 189:14 190:13 197:2 228:16 230:13"
       ],
       [
        15,
        0,
        "100 0:84 1:26 2:21 3:80 4:71 5:2 8:6 9:12 10:4 13:13 15:34 18:18 38:10 45:33 49:14 58:10 59:19 62:38 67:19 71:28 73:3 74:4 79:27 83:8 98:5 99:8 110:4 142:9 163:3 188:38 189:2 190:12 192:13 194:7 197:15 228:35"
       ],
       [
        34,
        0,
        "100 0:91 1:35 2:4 3:49 4:58 6:26 7:10 8:11 9:4 11:4 13:38 18:16 20:1 34:12 40:11 45:29 49:30 58:2 59:21 61:16 62:2 64:8 66:36 73:13 75:24 77:8 78:8 81:3 82:2 99:1 104:35 109:4 110:2 111:3 121:29 175:2 189:21 190:24 192:23 194:17"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        4,
        0,
        "100 0:69 3:59 4:67 8:39 9:25 12:5 15:34 20:39 34:8 35:8 53:32 57:8 58:6 59:21 60:6 64:12 68:5 71:3 72:45 74:24 78:48 79:11 80:26 98:6 99:8 104:11 121:1 123:7 188:15 190:9 192:6 197:30 206:12 207:3 209:6 230:1"
       ],
       [
        11,
        0,
        "100 1:36 2:9 3:80 4:82 5:38 7:19 9:1 11:12 12:46 18:19 34:7 43:13 45:37 49:2 54:4 58:29 59:26 60:22 72:26 74:17 79:22 80:8 81:22 89:12 103:5 121:26 127:23 137:4 159:12 188:21 193:5 195:4 207:17 208:2 220:2 230:1"
       ],
       [
        30,
        0,
        "100 0:68 1:15 2:33 3:89 7:5 9:31 10:12 15:10 18:8 35:26 38:11 43:13 44:5 45:34 52:24 54:39 59:33 60:11 67:6 68:10 69:21 72:40 78:15 82:2 83:2 89:9 98:2 99:21 104:29 111:11 121:6 130:8 142:5 177:2 198:31 208:7 214:3 222:3 227:13"
       ],
       [
        19,
        0,
        "100 0:91 1:16 2:36 3:67 4:79 8:32 12:8 15:12 18:15 24:15 30:3 38:4 45:18 49:24 54:17 59:37 67:2 69:8 71:3 72:44 79:10 80:33 99:22 101:7 104:8 121:15 127:20 137:5 141:3 142:2 188:16 190:27 199:4 217:4 230:27"
       ],
       [
        15,
        0,
        "100 0:63 1:39 3:73 4:86 5:6 7:17 8:5 9:29 15:7 18:19 21:22 34:1 38:1 45:45 58:17 59:39 60:14 67:2 68:3 69:11 71:13 72:61 74:1 78:1 79:47 99:2 101:1 111:1 113:9 147:6 163:4 176:11 188:5 190:21 197:31 210:20 217:4 230:2"
       ],
       [
        34,
        0,
        "100 0:71 1:38 2:20 3:54 4:74 6:6 7:24 8:10 11:27 18:23 37:1 38:4 45:6 49:26 59:24 60:24 64:3 66:18 72:10 74:22 75:11 78:34 80:30 81:4 82:4 104:34 111:3 121:17 134:15 149:8 175:2 189:14 190:24 192:6 206:1 208:6 217:5 221:29"
       ]
      ]
     ]
    ]
   ],
   [
    41,
    [
     [
      16,
      0,
      [
       [
        4,
        0,
        "100 0:86 3:66 4:65 5:3 8:33 11:9 18:21 19:11 21:2 32:45 40:10 51:3 54:20 57:31 58:13 60:10 64:19 72:13 76:64 79:25 91:14 97:13 98:15 99:12 127:3 128:17 142:30 160:4 170:10 192:7 208:1 210:21 227:2 262:3"
       ],
       [
        11,
        0,
        "1000 1:152 2:209 3:753 4:889 5:304 6:85 8:9 11:246 12:449 18:110 32:369 33:76 34:22 40:429 43:34 49:119 57:221 58:356 61:46 62:18 64:9 69:108 76:432 79:121 94:59 98:110 99:262 127:176 129:110 142:1 144:507 159:10 193:176 207:25 236:151"
       ],
       [
        30,
        0,
        "100 0:88 1:19 2:42 3:92 5:11 18:12 21:2 32:22 40:25 43:19 46:4 47:1 51:42 54:19 57:1 62:26 68:20 69:9 72:11 76:57 79:18 84:2 88:8 98:1 99:41 104:5 108:6 142:35 144:31 160:1 162:5 167:10 176:2 177:16 201:5 228:1"
       ],
       [
        19,
        0,
        "100 0:89 1:12 2:34 3:79 4:56 8:7 11:10 18:19 33:33 40:43 49:14 53:3 54:30 56:17 57:3 64:9 69:2 70:4 72:16 76:62 79:3 84:8 98:3 99:51 104:13 126:1 127:11 142:23 144:37 160:14 162:2 170:5 171:3 198:1 227:5"
       ],
       [
        15,
        0,
        "100 0:67 1:44 2:16 3:64 4:96 11:32 18:8 34:6 40:46 49:17 57:11 58:24 61:6 67:3 68:2 73:18 76:32 79:42 91:3 94:8 96:1 98:27 108:4 118:11 127:6 142:3 144:20 162:15 192:8 197:17 210:6 218:1 220:1 221:39 237:19"
       ],
       [
        34,
        0,
        "100 0:82 1:19 2:14 3:51 4:62 6:35 11:14 12:2 18:15 21:19 31:10 35:8 40:16 47:14 49:3 51:8 57:29 58:2 61:21 62:11 64:23 72:11 76:46 83:4 88:9 91:3 98:18 104:4 108:18 119:8 142:28 144:34 145:12 162:8 170:14 192:21 220:10 228:4"
       ]
      ]
     ],
     [
      1,
      0,
      [
       [
        4,
        0,
        "100 0:68 3:77 4:40 8:22 11:22 13:49 33:26 34:22 38:10 43:10 51:35 54:2 58:17 61:1 68:23 71:21 76:40 78:7 79:29 80:13 89:8 118:28 120:10 123:10 127:11 128:22 130:6 133:2 137:7 142:4 180:6 186:8 192:7 201:4 209:22 210:2 220:2 221:11"
       ],
       [
        11,
        0,
        "1000 2:104 3:682 4:552 6:108 11:167 12:519 13:378 14:208 29:105 30:43 33:342 34:353 38:74 40:3 43:206 45:516 49:179 54:29 56:96 57:105 58:220 59:104 62:100 68:7 69:69 76:256 89:303 116:49 127:317 128:174 129:39 130:75 186:104 193:170 207:105 208:9 219:146"
       ],
       [
        30,
        0,
        "100 0:77 2:12 3:69 8:25 10:12 12:22 13:59 30:30 34:5 35:9 43:39 45:15 49:19 51:21 53:31 54:14 56:9 57:4 59:9 61:16 62:20 68:21 76:55 83:4 89:12 116:9 118:22 123:10 130:10 135:2 141:1 142:20 177:4 192:4 201:9 208:9 209:5"
       ],
       [
        19,
        0,
        "100 0:79 3:55 4:39 6:9 8:27 12:14 13:51 30:44 31:6 33:28 38:4 43:11 45:30 49:14 51:15 53:20 56:30 57:4 59:16 64:3 72:19 75:8 76:54 79:6 89:20 118:14 119:5 120:1 127:26 128:13 130:4 137:1 144:7 156:4 163:6 186:5 201:9 256:8"
       ],
       [
        15,
        0,
        "100 0:60 2:27 3:76 4:81 8:7 10:13 11:15 13:16 30:7 34:19 40:24 43:29 45:17 49:20 57:5 58:13 59:17 61:14 65:13 71:12 73:17 76:19 79:23 89:2 116:6 118:39 127:21 128:5 135:8 142:2 156:6 180:16 186:23 192:7 220:23 221:13 237:1"
       ],
       [
        34,
        0,
        "100 0:61 2:16 3:79 4:64 6:12 8:8 10:3 11:14 12:23 13:28 30:5 31:3 34:19 40:39 41:28 45:8 49:34 51:28 56:6 58:32 59:11 64:1 68:7 71:9 72:18 76:33 80:9 118:32 120:22 130:1 133:5 142:3 144:30 180:5 200:5 201:2 208:13 220:6"
       ]
      ]
     ],
     [
      15,
      0,
      [
       [
        21,
        0,
        "100 0:79 1:39 2:26 3:56 4:68 10:19 11:4 13:26 18:7 21:17 28:7 30:2 38:6 43:17 57:21 61:41 65:3 67:18 68:9 71:24 73:12 91:6 98:8 99:10 107:2 127:9 128:3 137:18 142:4 144:11 163:23 180:13 186:15 192:22 197:13 217:7 220:24 237:16"
       ],
       [
        4,
        0,
        "100 0:65 3:33 4:75 8:63 11:34 13:20 18:24 21:15 34:14 42:8 43:10 56:5 57:4 58:26 59:13 61:23 66:16 68:19 71:12 73:12 76:23 78:3 79:45 91:12 97:2 99:1 106:18 108:7 118:16 163:3 180:8 192:3 201:4 209:2 210:5 217:15 243:30 261:17"
       ],
       [
        42,
        0,
        "100 0:84 1:49 3:66 4:66 8:8 10:33 11:15 13:17 18:31 28:7 40:14 43:13 57:33 61:33 65:17 67:15 68:6 72:1 78:21 96:5 98:5 118:2 124:16 127:14 144:16 160:3 177:9 180:8 185:2 192:26 197:5 201:16 210:8 228:6 231:33 232:5 237:7 258:12"
       ],
       [
        17,
        0,
        "100 0:92 1:27 2:7 3:69 4:81 5:7 8:10 10:17 13:18 18:8 20:9 21:6 30:14 40:21 45:16 57:30 59:20 61:39 65:7 68:3 71:18 76:50 79:21 94:6 96:7 98:7 127:20 144:16 162:5 163:7 176:8 177:8 192:18 220:2 221:18 243:1 261:19"
       ],
       [
        25,
        0,
        "100 0:63 1:55 2:21 3:82 4:83 11:15 13:13 21:1 28:18 40:18 43:14 45:4 57:6 58:1 59:24 62:30 71:12 76:41 78:17 79:16 89:16 91:3 96:4 108:8 118:11 128:5 144:18 163:17 186:21 192:12 197:19 201:2 208:2 220:2 221:43 243:8 261:5"
       ],
       [
        38,
        0,
        "100 0:76 1:26 2:34 3:64 4:78 8:6 10:7 11:23 13:12 18:22 28:17 30:11 40:13 41:34 42:4 43:5 57:29 59:17 65:2 71:8 73:6 76:61 79:11 91:3 96:8 98:20 142:8 144:11 145:3 156:3 162:9 176:8 177:11 197:14 210:29 220:15 231:5 236:5 237:12"
       ]
      ]
     ],
     [
      17,
      0,
      [
       [
        16,
        0,
        "100 0:82 1:27 2:14 3:87 4:66 6:4 8:4 12:17 18:16 19:4 20:2 24:9 35:26 40:32 48:8 53:26 54:1 57:12 58:10 61:12 64:15 69:7 76:47 79:10 99:32 104:5 118:8 127:30 144:43 159:5 160:16 162:3 170:5 192:23 220:12"
       ],
       [
        1,
        0,
        "100 0:75 3:69 4:58 6:2 8:28 12:24 13:41 30:30 34:23 45:25 53:41 56:27 58:10 59:1 61:11 62:9 64:1 75:13 76:46 79:3 80:6 118:19 119:4 127:32 128:12 136:23 144:20 158:22 192:4 193:13 221:3 227:9 228:1 256:3"
       ],
       [
        30,
        0,
        "100 0:78 1:57 3:84 5:6 10:5 12:8 13:78 14:6 30:13 35:16 38:21 40:6 45:15 53:45 54:32 56:7 60:10 62:15 68:12 76:66 84:4 89:21 97:2 100:26 104:5 118:11 127:9 133:3 159:7 163:4 192:8 209:7 210:28 222:1 232:11 261:2"
       ],
       [
        15,
        0,
        "100 0:92 1:27 2:7 3:69 4:81 5:7 8:10 10:17 13:18 18:8 20:9 21:6 30:14 40:21 45:16 57:30 59:20 61:39 65:7 68:3 71:18 76:50 79:21 94:6 96:7 98:7 127:20 144:16 162:5 163:7 176:8 177:8 192:18 220:2 221:18 243:1 261:19"
       ],
       [
        31,
        0,
        "100 0:68 1:44 3:78 4:57 8:21 12:31 13:41 18:3 20:13 30:8 34:13 35:1 38:12 40:14 45:30 53:30 54:12 58:31 59:12 61:36 64:4 71:9 73:6 76:48 79:10 96:16 98:6 99:2 100:8 104:4 118:15 137:6 158:14 159:2 160:13 256:14"
       ],
       [
        32,
        0,
        "100 0:82 1:39 2:7 3:77 4:74 6:9 8:13 10:1 12:17 18:16 21:6 24:5 30:3 35:15 38:14 45:41 54:25 56:12 57:8 58:7 59:20 60:30 64:11 69:9 76:61 79:2 80:24 96:6 98:8 99:17 118:11 127:23 158:7 192:25 241:12 256:1"
       ]
      ]
     ],
     [
      31,
      0,
      [
       [
        4,
        0,
        "100 0:79 3:39 4:50 8:60 11:20 13:49 18:2 20:16 21:7 31:2 32:4 34:16 38:30 40:7 53:16 54:25 58:12 59:13 61:1 64:12 71:18 73:26 76:41 79:28 89:2 97:3 99:24 100:1 101:10 106:1 108:31 118:10 120:16 123:23 135:1 180:5 185:6 241:8"
       ],
       [
        11,
        0,
        "100 1:20 2:14 3:74 4:69 5:3 6:9 8:16 11:25 12:56 13:27 18:26 32:10 33:20 34:7 37:14 40:29 45:38 49:18 58:43 59:10 62:10 73:1 76:41 79:8 89:27 98:17 99:12 105:18 130:2 137:5 138:2 156:4 159:3 160:10 193:10 207:5"
       ],
       [
        30,
        0,
        "100 0:95 1:32 2:19 3:89 8:6 10:24 12:2 13:28 18:28 32:9 37:2 41:7 45:23 51:19 54:55 59:11 61:14 62:39 67:9 73:1 74:1 76:84 78:4 82:3 89:3 99:29 100:3 104:4 106:1 123:8 138:2 141:15 142:34 177:7 192:5 198:4 201:13"
       ],
       [
        19,
        0,
        "100 0:90 1:31 2:30 3:91 4:27 8:7 11:8 13:48 31:3 33:26 38:34 40:5 45:16 49:2 54:40 59:17 71:16 73:8 76:75 79:4 97:1 98:6 99:42 101:16 120:6 128:6 142:15 155:18 165:22 180:9 197:8 201:8"
       ],
       [
        15,
        0,
        "100 0:66 1:32 2:28 3:74 4:74 10:4 11:12 13:4 18:33 28:1 34:3 40:7 41:23 45:29 58:31 59:20 61:26 65:8 67:12 71:7 76:58 79:18 96:8 99:24 118:2 128:15 142:21 156:5 176:12 186:20 192:2 197:10 218:12 237:15 256:12"
       ],
       [
        34,
        0,
        "100 0:93 1:40 2:10 3:78 4:35 6:8 8:8 10:4 11:2 12:4 13:40 18:3 21:4 34:17 40:30 41:8 45:26 51:45 58:6 59:20 62:19 64:18 66:14 75:5 76:56 82:1 83:2 98:1 99:28 104:1 108:20 119:2 120:21 134:4 156:18 192:23 201:23"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        4,
        0,
        "100 0:80 3:34 4:82 8:65 11:7 12:11 18:22 19:13 21:17 34:8 38:6 53:4 54:10 57:31 58:15 59:9 60:4 64:6 67:2 70:3 71:10 72:17 76:42 78:13 79:25 80:32 99:21 106:11 108:13 123:34 127:11 134:13 142:3 201:9 208:2 217:5 241:22"
       ],
       [
        11,
        0,
        "100 1:16 2:13 3:65 4:86 5:12 6:15 8:19 11:34 12:53 18:47 34:3 43:23 45:42 49:7 57:2 58:38 59:17 60:29 69:11 76:30 79:29 80:14 89:1 98:3 105:19 116:9 123:9 127:7 129:11 137:6 155:3 158:5 159:1 193:7 201:1 207:4 208:8 220:4"
       ],
       [
        30,
        0,
        "100 0:94 1:32 2:31 3:79 8:4 10:23 12:5 18:19 21:1 35:10 43:12 45:12 53:21 54:58 59:20 60:46 67:2 68:9 69:3 72:18 76:61 78:8 80:7 82:9 83:7 89:1 98:15 99:18 104:7 106:5 118:5 141:40 142:9 201:11 208:6 241:17"
       ],
       [
        19,
        0,
        "100 0:98 1:37 2:14 3:91 4:58 8:2 11:1 18:24 24:6 38:20 45:40 49:1 54:28 56:8 59:33 64:5 70:1 72:40 76:46 79:13 80:22 99:31 120:23 126:6 127:28 137:4 155:5 160:3 165:13 198:1 201:26 222:6"
       ],
       [
        15,
        0,
        "100 0:77 1:55 2:13 3:77 4:81 10:8 11:22 18:19 34:11 38:5 45:22 57:13 58:13 59:18 60:16 68:7 71:18 72:13 76:37 78:13 79:19 89:3 99:19 106:5 127:25 137:13 176:9 180:5 192:17 197:18 201:17 210:4 217:3 220:13 221:6 237:22"
       ],
       [
        34,
        0,
        "100 0:85 1:51 2:18 3:68 4:67 6:10 8:15 12:14 18:18 38:7 49:16 51:15 57:22 58:11 59:26 60:13 64:7 66:9 68:11 72:9 76:39 78:18 80:33 82:2 83:2 98:16 99:3 104:3 108:6 120:11 134:14 156:13 171:2 192:20 201:32 210:1 220:8 241:21"
       ]
      ]
     ]
    ]
   ],
   [
    34,
    [
     [
      42,
      0,
      [
       [
        16,
        0,
        "100 0:19 1:11 2:7 3:61 4:34 5:32 8:13 11:17 12:30 24:16 36:22 40:3 52:1 61:13 64:1 66:4 73:15 102:5 108:22 111:10 118:80 142:48 144:39 146:10 147:30 162:2 171:50 178:9 189:6 192:12 210:39 231:47"
       ],
       [
        17,
        0,
        "100 0:85 1:44 3:82 4:37 5:6 12:8 13:52 24:9 36:13 40:29 41:12 44:13 52:47 57:12 65:3 68:19 75:14 78:16 89:4 97:11 99:12 100:4 111:10 113:22 121:32 144:3 146:15 151:1 180:10 185:1 190:4 192:22 210:34 231:37 232:14"
       ],
       [
        1,
        0,
        "100 0:69 3:82 4:22 9:30 13:54 36:5 41:1 52:54 57:5 68:9 72:7 75:16 87:12 113:36 116:10 118:19 121:28 122:5 135:39 142:22 144:28 146:1 147:14 151:7 171:3 178:17 181:3 192:14 202:57 221:4 231:46 232:14"
       ],
       [
        15,
        0,
        "100 0:87 1:16 3:52 4:51 9:12 13:30 18:35 20:7 36:24 40:1 41:25 44:6 57:24 61:8 65:4 66:30 78:21 100:17 108:23 113:37 118:3 142:18 144:34 147:5 162:18 178:10 180:7 185:9 189:13 192:15 202:14 210:13 231:48 232:16 242:2"
       ],
       [
        31,
        0,
        "100 0:78 1:52 3:75 4:17 9:21 13:60 36:24 44:18 52:42 62:16 66:17 73:15 75:26 78:14 99:1 100:14 108:9 111:22 113:5 121:41 151:16 156:7 180:21 189:14 192:20 194:2 202:50 228:4 231:32 239:5 241:1"
       ],
       [
        32,
        0,
        "100 0:76 1:38 3:64 4:25 12:23 18:2 36:14 44:13 52:16 57:25 78:13 80:18 81:22 82:9 83:12 99:31 100:12 102:2 111:10 113:42 118:15 142:47 151:5 169:34 180:1 192:21 201:14 202:15 210:13 231:68 232:7 239:2 241:29"
       ]
      ]
     ],
     [
      16,
      0,
      [
       [
        42,
        0,
        "100 0:19 1:11 2:7 3:61 4:34 5:32 8:13 11:17 12:30 24:16 36:22 40:3 52:1 61:13 64:1 66:4 73:15 102:5 108:22 111:10 118:80 142:48 144:39 146:10 147:30 162:2 171:50 178:9 189:6 192:12 210:39 231:47"
       ],
       [
        4,
        0,
        "1000 0:915 3:681 4:497 12:1 14:82 15:509 24:11 36:29 40:290 57:111 60:76 64:233 70:33 72:183 74:12 75:29 76:143 88:62 89:12 99:193 111:285 118:22 121:239 122:228 142:171 170:285 178:116 180:26 189:201 192:258 202:236 210:367 228:362 233:206"
       ],
       [
        21,
        0,
        "100 0:66 3:49 4:71 9:8 11:4 12:19 15:39 18:15 36:23 62:19 64:17 72:23 73:15 103:17 104:14 108:13 113:13 118:22 121:8 142:28 144:42 147:33 151:10 162:20 170:28 189:21 190:15 192:8 194:15 202:1 210:26 221:7 233:6"
       ],
       [
        17,
        0,
        "100 0:65 1:1 3:78 4:51 5:11 9:1 12:21 15:37 18:14 36:15 40:44 52:23 61:30 64:6 76:43 99:7 111:25 118:29 122:17 144:72 146:2 147:18 151:5 162:6 169:6 170:19 190:14 192:14 193:16 208:7 210:2 221:9 231:19"
       ],
       [
        25,
        0,
        "100 0:55 2:3 3:42 4:55 5:19 12:24 15:17 36:39 40:22 57:7 62:21 64:4 72:14 76:41 108:38 111:24 113:2 116:5 118:44 122:26 142:20 143:22 144:48 146:16 162:13 170:40 171:4 189:18 192:3 193:12 202:3 208:6 231:14 233:4"
       ],
       [
        38,
        0,
        "100 0:52 2:8 3:44 4:46 5:21 7:24 9:5 12:15 14:5 15:20 24:15 40:5 57:14 76:33 88:1 108:31 111:10 113:8 118:45 122:16 142:43 144:24 146:10 147:47 162:17 169:7 170:44 189:15 194:17 210:34 228:12 231:20 233:8"
       ]
      ]
     ],
     [
      5,
      0,
      [
       [
        16,
        0,
        "100 0:58 1:5 3:83 4:77 5:16 9:24 15:34 19:7 24:15 36:13 46:3 61:4 62:39 64:7 72:20 76:45 82:2 83:1 88:19 97:2 99:2 108:14 118:19 121:32 142:22 144:44 146:4 147:41 157:1 202:42 221:8 228:18"
       ],
       [
        17,
        0,
        "100 0:68 1:17 3:99 4:74 5:6 9:15 12:9 13:20 18:14 24:12 34:8 40:15 44:11 76:69 80:34 88:4 89:20 99:22 100:4 104:17 111:4 113:32 118:14 121:12 128:26 135:25 144:15 147:10 151:12 210:25 221:20 242:7"
       ],
       [
        1,
        0,
        "100 0:64 3:95 4:71 7:2 9:35 13:28 31:9 34:22 36:2 41:14 44:25 49:18 72:39 73:2 76:48 80:15 89:28 113:14 116:6 118:5 121:41 128:33 134:9 135:1 144:15 151:19 202:32 204:2 210:11 220:4 221:4 241:4 242:9"
       ],
       [
        15,
        0,
        "100 0:94 3:80 4:89 9:5 13:4 15:14 18:40 20:17 36:13 41:36 44:11 49:10 61:8 62:4 72:24 76:75 78:14 81:1 83:6 89:4 99:2 100:5 108:19 113:22 118:5 128:15 135:8 142:6 144:44 156:10 202:27 210:8 241:1 243:22"
       ],
       [
        31,
        0,
        "100 0:58 3:64 4:59 9:18 12:22 13:31 15:38 24:16 36:24 44:28 49:33 62:9 73:8 76:27 83:4 86:6 89:31 97:10 99:10 108:20 111:3 113:15 118:7 121:37 128:9 130:4 142:5 151:22 202:41 219:9 228:30 241:35 242:4"
       ],
       [
        32,
        0,
        "100 0:78 1:23 3:64 4:78 5:6 12:14 18:7 24:17 36:28 44:14 49:24 68:3 72:18 76:63 78:5 80:33 82:3 83:2 99:10 100:12 108:20 113:11 116:10 118:17 121:28 130:14 137:11 142:21 147:11 151:4 202:15 204:10 210:33 241:35"
       ]
      ]
     ],
     [
      21,
      0,
      [
       [
        16,
        0,
        "100 0:66 3:49 4:71 9:8 11:4 12:19 15:39 18:15 36:23 62:19 64:17 72:23 73:15 103:17 104:14 108:13 113:13 118:22 121:8 142:28 144:42 147:33 151:10 162:20 170:28 189:21 190:15 192:8 194:15 202:1 210:26 221:7 233:6"
       ],
       [
        17,
        0,
        "100 0:86 3:64 4:59 9:6 12:7 13:40 15:45 36:12 40:18 52:40 57:4 62:6 68:20 71:27 98:4 103:28 104:20 113:35 118:1 121:18 128:13 137:3 144:38 147:13 151:12 163:1 190:30 192:21 210:12 211:21 221:23 241:7"
       ],
       [
        1,
        0,
        "100 0:63 3:79 4:51 9:27 12:9 13:32 40:12 41:3 44:15 52:9 57:1 62:7 68:42 71:7 72:40 81:16 113:50 118:10 121:2 122:36 134:21 136:5 137:13 142:15 144:10 147:19 151:3 163:20 167:23 170:15 189:1 190:18 192:9 202:25 210:4 241:4"
       ],
       [
        15,
        0,
        "100 0:79 3:34 4:90 9:20 13:9 15:53 20:12 21:12 44:38 57:19 61:7 62:21 65:32 66:9 72:44 103:14 108:8 113:19 118:2 128:21 134:4 144:11 147:20 156:9 162:4 163:27 189:19 190:24 192:3 202:8 210:20 217:13 241:16 243:2"
       ],
       [
        31,
        0,
        "100 0:64 3:43 4:57 9:2 12:33 13:24 15:54 36:21 44:29 52:7 58:7 61:13 62:22 65:4 66:19 71:5 73:35 74:2 98:9 100:16 104:8 108:11 113:24 121:21 134:6 142:15 147:9 151:29 156:7 163:30 180:15 189:26 190:8 192:3 202:18 241:36"
       ],
       [
        32,
        0,
        "100 0:52 3:51 4:66 12:47 15:39 36:24 44:23 52:2 57:22 68:8 71:6 72:23 74:2 81:21 98:14 100:13 104:30 108:1 113:42 118:14 121:4 134:5 142:31 144:6 151:7 156:19 163:24 169:7 180:23 190:11 192:7 202:2 210:31 217:12 239:7 241:40"
       ]
      ]
     ],
     [
      26,
      0,
      [
       [
        16,
        0,
        "100 0:75 2:30 3:33 4:31 7:6 12:21 14:2 15:22 36:34 61:14 72:9 73:22 75:14 76:23 82:14 88:22 98:4 99:25 108:15 111:32 122:46 142:36 144:10 146:34 147:24 162:7 170:31 189:39 191:6 192:15 208:6 210:7 218:1 231:6"
       ],
       [
        17,
        0,
        "100 0:76 3:70 4:50 5:9 12:13 13:41 15:36 24:16 36:29 41:33 52:41 61:5 75:16 76:51 80:8 97:7 99:22 111:7 113:36 116:10 122:16 144:25 146:18 147:5 157:3 180:7 182:3 183:8 185:3 190:22 192:12 203:7 210:21 221:15 228:3"
       ],
       [
        1,
        0,
        "100 0:87 3:71 4:44 9:12 13:31 30:3 34:9 36:28 41:33 49:17 52:31 72:10 73:10 75:10 76:49 78:6 80:8 81:8 88:5 113:41 122:45 134:2 142:23 144:37 170:14 180:3 183:1 185:3 189:13 191:15 192:17 202:25 209:2 221:19 241:7"
       ],
       [
        15,
        0,
        "100 0:84 3:47 4:72 11:12 13:18 14:2 15:61 36:10 41:16 49:15 65:19 66:18 72:18 76:16 78:21 82:3 88:5 99:24 108:13 113:37 142:9 144:20 146:9 147:15 162:16 185:9 189:3 190:35 192:21 202:8 210:43 231:27 241:1 242:13"
       ],
       [
        31,
        0,
        "100 0:86 1:4 3:55 4:27 9:6 12:6 13:34 15:17 36:21 41:18 45:25 49:4 51:2 52:31 64:3 65:11 73:1 75:19 76:47 77:13 78:10 82:7 99:40 108:30 111:7 113:52 122:25 142:30 147:13 162:3 170:31 189:8 190:5 192:17 202:25 231:11"
       ],
       [
        32,
        0,
        "100 0:80 1:17 3:34 4:45 7:8 11:16 12:2 15:22 24:32 36:26 49:23 52:19 70:8 71:10 72:3 76:54 78:22 80:30 82:30 99:27 113:48 122:11 142:25 146:3 147:6 171:3 189:30 191:29 210:17 217:5 221:15 239:14 241:22"
       ]
      ]
     ]
    ]
   ],
   [
    32,
    [
     [
      42,
      0,
      [
       [
        30,
        0,
        "100 0:73 3:68 5:15 12:11 18:23 36:19 43:12 44:55 52:32 54:46 67:2 69:11 74:13 78:23 89:1 96:3 99:11 100:6 106:2 108:26 113:44 118:22 121:9 126:9 127:3 142:54 177:17 190:2 192:1 210:21 232:61 237:2 241:18 253:10"
       ],
       [
        4,
        0,
        "100 0:86 3:31 4:61 7:18 12:13 18:26 20:3 24:8 36:35 52:23 54:6 57:14 58:13 67:8 71:14 75:13 78:36 80:21 100:1 108:29 118:13 121:25 142:14 188:33 190:7 209:15 210:29 230:29 231:1 232:18 237:14 241:27 261:7 262:23"
       ],
       [
        21,
        0,
        "100 0:82 1:19 3:49 4:51 12:17 20:14 24:20 36:17 44:41 52:6 54:22 57:8 58:5 67:19 68:11 69:3 71:27 72:10 74:6 80:14 84:7 98:5 99:25 108:14 113:36 118:10 121:19 127:32 142:30 147:2 190:28 192:29 210:12 220:2 237:25 241:16"
       ],
       [
        17,
        0,
        "100 0:67 1:29 3:75 4:68 5:1 12:30 18:21 36:24 44:51 52:3 54:25 56:2 68:12 69:3 74:3 75:27 78:23 80:23 96:5 100:17 111:24 113:15 118:22 121:11 127:45 151:3 169:2 190:19 192:20 193:25 208:2 210:11 230:22 241:2"
       ],
       [
        13,
        0,
        "100 0:87 1:5 3:61 4:34 12:12 18:42 20:8 21:2 24:9 36:26 44:48 52:7 54:46 58:5 68:17 80:10 81:7 106:5 108:14 111:11 113:32 124:8 126:7 127:14 142:46 151:12 178:11 188:14 192:15 209:19 231:42 232:27 237:4 241:27"
       ],
       [
        34,
        0,
        "100 0:76 1:38 3:64 4:25 12:23 18:2 36:14 44:13 52:16 57:25 78:13 80:18 81:22 82:9 83:12 99:31 100:12 102:2 111:10 113:42 118:15 142:47 151:5 169:34 180:1 192:21 201:14 202:15 210:13 231:68 232:7 239:2 241:29"
       ]
      ]
     ],
     [
      16,
      0,
      [
       [
        42,
        0,
        "100 0:55 1:20 2:2 3:59 4:47 5:27 12:17 24:6 36:21 54:25 57:6 64:14 67:4 99:21 108:23 113:20 118:43 121:10 122:2 127:5 142:52 144:28 147:26 151:1 160:9 169:10 171:12 190:6 192:24 193:6 208:4 210:45 230:35 231:27 237:19"
       ],
       [
        4,
        0,
        "100 0:92 3:76 4:56 5:7 15:42 19:17 24:2 36:8 54:34 57:4 64:29 67:1 72:19 76:40 77:2 79:16 98:14 99:2 108:7 111:4 118:4 121:33 127:9 142:39 160:23 180:7 192:29 202:15 208:10 210:55 231:8 237:14"
       ],
       [
        21,
        0,
        "100 0:79 3:50 4:61 12:20 15:40 18:3 36:2 52:8 57:15 64:26 67:30 72:2 74:8 98:20 100:7 103:19 104:9 113:40 118:2 121:13 127:21 134:5 142:30 144:24 147:11 151:12 159:10 163:9 190:21 192:45 204:12 210:22 220:8 221:5 237:37"
       ],
       [
        17,
        0,
        "100 0:57 3:72 4:78 5:18 12:23 15:49 35:1 36:27 52:12 64:7 69:7 74:10 75:7 76:28 96:17 98:5 99:7 111:1 113:8 118:18 121:21 127:22 144:28 146:13 147:24 151:6 159:19 160:26 169:8 190:13 192:37 204:13 210:27 230:14"
       ],
       [
        25,
        0,
        "100 0:71 2:10 3:49 4:66 5:17 12:10 15:25 24:18 36:48 46:25 67:18 68:9 69:7 76:44 79:27 96:13 103:2 108:22 113:24 121:40 142:26 144:21 146:3 151:15 160:10 169:15 188:28 190:12 192:12 193:20 202:1 208:15 221:8 237:1"
       ],
       [
        38,
        0,
        "100 0:71 2:9 3:60 4:31 5:12 7:13 11:3 12:12 15:29 19:1 24:16 52:11 54:10 57:15 67:4 74:11 76:70 98:31 108:7 113:22 118:8 122:28 142:57 146:30 147:16 151:20 160:16 177:42 205:1 208:14 210:38 231:1 237:26"
       ]
      ]
     ],
     [
      5,
      0,
      [
       [
        42,
        0,
        "100 0:79 3:69 4:52 9:20 18:36 24:13 36:30 43:28 44:34 67:23 74:13 78:42 80:19 81:1 89:5 96:2 99:19 100:4 108:1 110:8 111:13 113:30 121:27 123:5 142:19 151:18 158:16 204:20 210:18 214:18 230:4 232:14 241:1 258:23"
       ],
       [
        4,
        0,
        "100 0:92 3:64 4:82 9:7 15:11 18:33 24:17 36:34 43:12 67:17 68:12 72:4 76:64 78:23 79:11 80:39 81:6 99:11 101:10 108:10 118:7 121:22 123:20 137:12 142:16 202:10 204:24 210:30 241:17 261:4"
       ],
       [
        21,
        0,
        "100 0:86 3:64 4:78 9:8 12:4 15:22 18:6 43:9 44:30 60:16 67:11 68:5 71:21 72:25 74:4 80:6 83:1 89:4 99:28 100:1 104:39 107:2 113:43 121:28 127:20 130:4 137:17 142:16 147:4 159:21 203:19 217:13 220:15 237:33 241:24"
       ],
       [
        17,
        0,
        "100 0:68 1:8 3:74 4:82 9:21 12:10 15:7 18:9 24:17 36:25 44:19 74:3 76:65 78:7 80:46 89:3 96:1 99:1 100:40 111:13 113:23 116:21 118:29 127:20 130:13 137:2 147:2 159:25 204:25 210:4 221:7 230:1 241:24 258:12"
       ],
       [
        25,
        0,
        "100 0:87 3:64 4:67 5:12 15:13 24:28 36:35 43:11 44:26 68:26 72:13 76:40 78:22 79:15 96:12 104:6 106:15 108:1 111:9 113:32 116:12 121:41 130:15 141:11 142:11 155:4 159:23 202:12 204:2 208:16 214:16 220:2 241:35"
       ],
       [
        38,
        0,
        "100 0:73 3:79 4:44 5:10 9:15 15:6 18:17 24:34 34:4 43:3 44:34 76:59 78:16 79:5 80:8 89:14 96:5 98:7 104:2 107:12 111:2 113:33 116:2 121:34 126:14 137:20 142:37 147:9 151:20 204:8 210:44 214:40 237:5 241:20"
       ]
      ]
     ],
     [
      21,
      0,
      [
       [
        30,
        0,
        "1000 0:844 3:541 12:155 15:298 18:57 44:398 52:284 53:196 60:146 67:26 68:287 72:177 80:6 83:57 89:155 100:229 104:356 106:56 113:601 118:42 127:167 130:65 137:130 138:125 142:212 163:213 190:204 192:101 203:84 214:214 216:113 222:25 237:187 241:407"
       ],
       [
        4,
        0,
        "100 0:72 3:46 4:80 12:27 15:70 36:12 54:19 68:13 69:3 71:19 72:15 74:2 80:19 81:21 100:26 104:2 121:29 126:8 127:6 137:1 163:11 189:14 190:22 192:31 197:27 209:31 210:13 222:4 223:11 237:21 241:37"
       ],
       [
        17,
        0,
        "100 0:69 3:65 4:76 12:30 15:37 18:4 36:15 44:29 53:10 54:12 57:9 64:1 68:14 69:10 71:21 74:13 80:16 96:5 98:9 100:27 104:15 113:37 118:20 127:46 144:12 147:7 159:12 163:18 190:19 192:28 217:4 223:2 241:31"
       ],
       [
        13,
        0,
        "100 0:79 3:69 4:70 11:7 12:12 15:21 18:26 36:6 44:40 51:4 54:21 64:20 68:40 71:1 72:12 74:8 80:5 81:11 104:24 106:18 108:8 113:52 127:41 134:9 141:16 142:4 151:7 163:24 164:3 188:18 192:19 217:3 241:22"
       ],
       [
        26,
        0,
        "100 0:73 3:62 4:64 12:26 15:53 44:32 48:10 54:32 58:3 60:35 67:2 71:15 72:21 81:23 98:3 99:18 104:19 108:4 113:36 122:9 126:9 127:8 134:1 142:25 144:19 159:1 163:23 188:11 190:23 192:5 197:9 217:4 221:14 223:9 241:24 257:3"
       ],
       [
        34,
        0,
        "100 0:52 3:51 4:66 12:47 15:39 36:24 44:23 52:2 57:22 68:8 71:6 72:23 74:2 81:21 98:14 100:13 104:30 108:1 113:42 118:14 121:4 134:5 142:31 144:6 151:7 156:19 163:24 169:7 180:23 190:11 192:7 202:2 210:31 217:12 239:7 241:40"
       ]
      ]
     ],
     [
      26,
      0,
      [
       [
        42,
        0,
        "100 0:87 1:37 3:74 4:36 9:2 12:7 14:1 36:2 44:20 52:21 54:8 60:10 67:25 78:25 80:41 81:12 96:12 99:29 107:7 108:5 111:7 113:42 122:20 126:21 127:1 142:34 177:8 188:15 190:12 192:33 210:21 231:43 232:22"
       ],
       [
        4,
        0,
        "100 0:77 3:67 4:63 11:2 12:14 15:58 36:19 53:18 64:1 67:18 72:4 75:13 76:40 78:25 80:44 81:22 99:24 111:10 117:5 122:21 124:3 125:3 126:11 142:3 188:24 190:18 192:36 197:17 209:12 210:39 223:4 230:1 241:6 257:1 262:6"
       ],
       [
        21,
        0,
        "100 0:73 3:62 4:64 12:26 15:53 44:32 48:10 54:32 58:3 60:35 67:2 71:15 72:21 81:23 98:3 99:18 104:19 108:4 113:36 122:9 126:9 127:8 134:1 142:25 144:19 159:1 163:23 188:11 190:23 192:5 197:9 217:4 221:14 223:9 241:24 257:3"
       ],
       [
        17,
        0,
        "100 0:90 3:72 4:57 12:9 15:39 30:9 36:10 44:41 52:16 54:25 60:2 70:3 71:10 75:13 76:45 78:14 79:4 80:19 96:9 99:28 111:21 113:33 122:18 126:16 127:33 147:6 159:10 190:2 191:24 192:30 210:3 221:16 241:14"
       ],
       [
        25,
        0,
        "100 0:92 3:46 4:55 5:3 14:4 15:25 24:16 36:49 43:9 44:39 54:16 67:23 72:10 76:47 78:21 80:9 96:7 103:1 104:11 108:7 111:27 113:46 122:27 142:15 159:13 171:4 188:30 191:45 193:3 202:3 221:18 241:28"
       ],
       [
        38,
        0,
        "100 0:68 1:22 3:43 4:46 8:17 12:10 14:20 15:23 24:23 48:2 52:9 54:38 76:76 80:7 81:29 82:5 84:5 96:17 98:12 111:1 113:47 122:7 142:36 144:4 147:2 153:20 188:13 190:10 191:27 210:33 217:5 241:56 257:6"
       ]
      ]
     ]
    ]
   ],
   [
    38,
    [
     [
      42,
      0,
      [
       [
        16,
        0,
        "100 0:73 1:5 2:25 3:67 5:23 12:2 19:6 24:24 32:6 40:12 52:31 57:14 67:24 74:5 98:18 108:8 111:10 118:26 121:16 122:13 126:24 142:57 144:49 147:20 160:3 162:5 169:4 177:39 194:5 208:9 210:22 231:62 237:2 253:1"
       ],
       [
        17,
        0,
        "100 0:85 1:51 3:81 4:29 5:13 13:51 24:8 40:28 44:30 52:20 53:10 54:11 57:18 69:4 75:33 78:12 89:2 94:1 96:7 98:2 111:14 113:4 116:1 121:41 127:19 147:5 151:6 162:13 177:26 210:47 212:5 220:11 223:18 231:20 258:4"
       ],
       [
        1,
        0,
        "100 0:81 3:91 4:6 9:10 12:8 13:49 32:10 40:18 41:15 43:12 44:25 52:39 54:13 57:7 67:1 75:26 78:5 86:1 89:10 113:35 116:8 118:18 121:27 142:43 144:15 155:15 177:17 178:8 188:12 210:46 212:3 214:1 230:7 231:51 237:3"
       ],
       [
        15,
        0,
        "100 0:86 1:49 3:43 4:81 5:13 13:5 18:6 28:11 40:16 41:10 44:12 57:39 67:16 75:14 78:14 89:2 98:9 108:8 113:30 118:13 127:9 142:13 144:7 162:24 188:27 190:7 210:43 212:8 223:3 228:22 231:4 237:22 241:37 258:30"
       ],
       [
        31,
        0,
        "100 0:68 1:34 3:86 4:12 9:30 13:56 24:7 28:4 40:8 41:26 44:12 52:67 67:6 74:17 89:9 96:31 102:2 108:9 111:9 113:40 121:25 155:12 160:17 177:3 188:7 190:3 194:3 202:46 230:3 231:67 237:12"
       ],
       [
        32,
        0,
        "100 0:97 1:14 3:69 12:1 18:22 21:2 24:32 44:48 52:22 54:3 57:21 67:10 69:2 71:8 78:28 98:10 111:14 113:34 121:25 126:20 127:4 142:60 151:2 169:11 177:30 190:8 210:40 214:20 231:56 237:8 241:14 253:2"
       ]
      ]
     ],
     [
      16,
      0,
      [
       [
        30,
        0,
        "100 0:68 2:20 3:55 5:10 12:19 14:1 15:1 32:11 40:24 43:1 52:32 57:10 67:7 76:70 79:1 86:13 94:11 98:27 103:3 108:17 111:17 113:9 118:31 121:13 126:21 142:50 144:49 147:20 170:23 177:34 208:3 210:19 214:3 237:8 253:11"
       ],
       [
        4,
        0,
        "100 0:93 3:71 4:41 11:4 12:1 15:37 18:19 24:34 40:6 54:8 76:20 79:17 94:6 111:2 118:6 121:7 122:23 142:55 160:23 162:9 170:24 177:17 189:8 190:3 194:18 202:5 208:24 210:45 214:7 220:16 228:35 237:18"
       ],
       [
        21,
        0,
        "100 0:68 3:35 4:64 9:6 12:25 15:42 24:20 32:10 40:6 73:24 74:3 96:6 103:30 113:33 118:11 121:1 127:13 142:31 144:22 146:2 147:27 151:13 162:17 170:26 177:8 188:11 190:35 194:14 208:3 210:28 220:28 223:3 237:46"
       ],
       [
        17,
        0,
        "100 0:38 3:64 4:57 9:45 12:15 15:8 18:1 24:25 40:24 46:11 52:3 69:9 74:1 76:53 86:5 94:16 96:30 98:2 111:14 113:29 118:29 122:14 126:16 127:5 144:23 147:33 151:1 160:31 162:13 167:14 170:24 190:12 208:16 210:7 220:19"
       ],
       [
        13,
        0,
        "100 0:80 2:22 3:58 4:48 9:14 12:4 15:25 18:27 24:5 32:18 40:22 54:16 73:11 75:2 76:44 108:7 111:33 113:5 127:19 142:17 144:21 146:11 147:19 151:19 162:17 169:5 170:29 188:20 189:10 205:5 208:17 210:6 220:17 231:18 237:24"
       ],
       [
        34,
        0,
        "100 0:52 2:8 3:44 4:46 5:21 7:24 9:5 12:15 14:5 15:20 24:15 40:5 57:14 76:33 88:1 108:31 111:10 113:8 118:45 122:16 142:43 144:24 146:10 147:47 162:17 169:7 170:44 189:15 194:17 210:34 228:12 231:20 233:8"
       ]
      ]
     ],
     [
      5,
      0,
      [
       [
        16,
        0,
        "100 0:68 3:71 4:63 5:19 9:11 15:17 24:23 32:39 40:27 76:57 79:15 82:6 86:12 88:3 89:3 98:28 103:1 104:5 111:4 113:9 118:15 121:18 126:3 127:10 142:29 144:40 146:8 147:28 151:13 194:17 208:10 210:20 213:18 214:5 237:7"
       ],
       [
        17,
        0,
        "100 0:49 1:15 3:97 4:47 5:5 9:21 12:23 13:47 15:17 18:12 24:25 40:9 41:18 73:2 76:72 80:5 88:2 89:47 94:2 96:17 111:4 113:29 118:3 121:19 127:8 130:2 137:8 144:28 151:26 210:53 212:2 241:2 242:15"
       ],
       [
        1,
        0,
        "100 0:52 3:92 4:45 7:3 9:36 12:10 13:54 29:5 30:2 32:16 33:10 34:10 42:16 43:12 75:6 76:64 80:1 89:38 113:24 118:8 121:22 130:4 137:25 144:21 147:8 151:38 202:31 204:7 210:33 212:3 214:12 220:3 242:13"
       ],
       [
        15,
        0,
        "100 0:88 3:81 4:86 5:6 9:5 13:13 18:54 28:11 40:4 41:59 42:11 67:12 73:1 76:84 79:9 96:6 98:5 103:1 108:13 113:40 118:4 127:14 136:1 137:2 144:46 155:13 202:18 204:3 210:18 223:1 237:18 241:3 243:8"
       ],
       [
        31,
        0,
        "100 0:41 3:79 4:48 9:56 12:1 13:34 15:8 24:18 28:9 32:19 40:18 41:5 44:19 67:17 73:6 76:72 79:8 81:14 89:34 96:25 98:20 104:2 111:15 113:46 121:24 137:7 142:2 151:32 202:19 204:14 212:2 237:16 241:2 242:3"
       ],
       [
        32,
        0,
        "100 0:73 3:79 4:44 5:10 9:15 15:6 18:17 24:34 34:4 43:3 44:34 76:59 78:16 79:5 80:8 89:14 96:5 98:7 104:2 107:12 111:2 113:33 116:2 121:34 126:14 137:20 142:37 147:9 151:20 204:8 210:44 214:40 237:5 241:20"
       ]
      ]
     ],
     [
      21,
      0,
      [
       [
        16,
        0,
        "100 0:68 3:35 4:64 9:6 12:25 15:42 24:20 32:10 40:6 73:24 74:3 96:6 103:30 113:33 118:11 121:1 127:13 142:31 144:22 146:2 147:27 151:13 162:17 170:26 177:8 188:11 190:35 194:14 208:3 210:28 220:28 223:3 237:46"
       ],
       [
        17,
        0,
        "100 0:67 3:64 4:55 9:12 12:19 13:44 15:54 18:3 40:23 44:24 53:22 57:23 71:21 73:2 89:5 96:8 103:18 104:14 113:22 121:19 127:9 144:3 147:26 151:23 162:15 163:12 177:16 190:10 194:6 210:37 212:8 220:25 223:16 241:1"
       ],
       [
        1,
        0,
        "100 0:75 3:60 4:44 9:9 12:14 13:23 40:8 43:26 44:20 54:5 57:3 67:4 71:28 73:20 113:46 118:14 121:21 122:17 127:3 136:16 137:2 142:32 147:24 151:9 163:15 167:14 170:16 177:14 188:13 190:14 210:41 220:24 223:8 237:23 241:9"
       ],
       [
        15,
        0,
        "100 0:84 3:20 4:84 9:15 13:11 15:30 21:7 40:32 43:11 44:9 56:10 57:12 66:11 71:15 73:10 103:39 108:23 113:50 118:12 136:6 142:3 144:20 146:3 147:15 163:23 177:3 188:29 189:1 190:18 210:17 212:36 217:3 220:21 237:18 241:17 243:2"
       ],
       [
        31,
        0,
        "100 0:77 3:53 4:58 7:3 9:22 13:14 15:39 32:5 40:16 44:34 52:18 67:17 71:9 73:21 74:9 81:4 89:4 98:21 104:39 113:40 121:4 122:10 142:17 147:3 151:21 163:20 188:35 190:25 194:33 202:5 212:8 237:14 241:29"
       ],
       [
        32,
        0,
        "100 0:79 3:48 4:48 12:20 15:38 44:26 52:15 54:12 57:28 67:14 69:1 71:31 74:6 98:16 104:44 113:41 118:14 121:4 126:8 127:16 134:1 142:35 147:12 151:3 155:5 156:10 163:14 177:5 188:5 190:18 210:34 214:4 220:16 237:24 241:36 257:4"
       ]
      ]
     ],
     [
      26,
      0,
      [
       [
        16,
        0,
        "100 0:84 2:16 3:50 4:10 7:7 12:9 14:5 15:25 24:11 48:7 52:5 67:1 70:2 73:16 79:37 98:25 108:15 111:20 113:29 122:28 126:5 142:60 144:23 146:9 147:13 162:30 170:36 177:25 188:2 208:9 210:30 214:20 218:8 231:41"
       ],
       [
        17,
        0,
        "100 0:63 3:82 4:31 5:20 9:4 12:8 13:50 14:3 15:36 24:11 41:40 44:4 48:7 52:22 53:27 54:2 70:17 75:25 76:47 79:2 96:25 98:4 113:42 116:2 122:18 127:19 144:26 147:15 162:4 163:9 177:14 183:3 191:13 205:4 210:33"
       ],
       [
        1,
        0,
        "100 0:81 3:94 4:15 7:1 9:18 13:48 34:3 41:31 43:8 48:10 52:23 54:11 71:14 75:24 76:48 79:16 81:4 88:6 89:10 113:60 122:35 127:2 142:36 144:26 147:3 163:3 164:7 167:6 170:5 188:37 191:5 210:35 214:13 243:1"
       ],
       [
        15,
        0,
        "100 0:87 1:1 3:42 4:80 5:5 13:10 14:6 15:52 41:15 65:15 66:6 67:7 73:14 75:3 76:43 78:26 96:3 98:14 108:22 113:46 127:22 142:8 144:11 146:12 147:12 153:15 162:34 177:5 183:4 188:39 191:16 210:30 218:4 223:4 241:26"
       ],
       [
        31,
        0,
        "100 0:77 3:54 4:26 7:23 9:22 13:43 15:35 24:14 28:6 41:8 44:12 48:22 52:35 54:7 65:8 67:20 73:17 75:8 76:45 79:15 89:7 98:17 108:5 111:20 113:47 122:17 142:10 147:7 153:10 162:13 170:3 188:18 190:22 202:28 241:21"
       ],
       [
        32,
        0,
        "100 0:68 1:22 3:43 4:46 8:17 12:10 14:20 15:23 24:23 48:2 52:9 54:38 76:76 80:7 81:29 82:5 84:5 96:17 98:12 111:1 113:47 122:7 142:36 144:4 147:2 153:20 188:13 190:10 191:27 210:33 217:5 241:56 257:6"
       ]
      ]
     ]
    ]
   ],
   [
    23,
    [
     [
      42,
      0,
      [
       [
        16,
        0,
        "100 0:73 1:27 3:58 4:54 12:25 19:4 32:42 36:41 52:29 57:3 61:8 67:13 72:3 99:10 108:18 111:15 118:26 127:17 128:13 144:48 147:24 160:27 171:1 189:22 192:14 208:19 228:5 231:45 232:6 253:24"
       ],
       [
        17,
        0,
        "100 0:85 1:61 3:94 4:28 12:13 13:67 36:3 41:4 44:6 53:62 54:8 56:1 57:4 62:15 68:8 78:20 100:35 111:3 113:6 116:14 118:8 121:9 127:19 128:10 144:5 151:5 192:23 210:43 225:5 231:65 232:1 258:4"
       ],
       [
        1,
        0,
        "100 0:82 3:92 4:34 9:17 13:45 32:9 36:7 43:11 44:3 52:45 54:5 57:2 67:7 68:27 72:5 78:25 113:52 118:9 121:28 128:18 135:26 138:19 144:11 147:14 151:8 153:9 169:2 178:4 188:36 193:2 209:4 210:16 231:47 232:13"
       ],
       [
        15,
        0,
        "100 0:91 1:43 3:62 4:60 9:8 13:39 20:4 28:1 36:4 43:12 44:4 57:22 62:10 66:24 78:23 94:6 98:1 100:27 110:14 113:44 127:14 135:15 144:7 177:5 178:9 185:8 188:24 189:9 192:19 210:26 212:7 228:10 231:39 237:26 258:17"
       ],
       [
        31,
        0,
        "100 0:86 1:16 3:70 4:21 9:13 13:47 24:5 32:8 36:28 41:2 44:32 52:44 54:18 62:12 67:15 74:2 78:4 100:30 108:29 111:18 113:39 118:12 121:22 128:19 135:9 138:9 147:11 188:37 223:5 230:4 231:72 239:1 241:2"
       ],
       [
        32,
        0,
        "100 0:72 1:28 3:58 4:57 9:10 12:16 24:9 36:28 43:2 44:28 52:16 54:23 56:21 57:1 72:15 74:3 78:15 81:23 100:23 108:18 111:20 113:32 118:16 121:21 126:13 127:11 138:5 151:10 169:1 188:34 210:13 230:8 231:22 232:33 241:32"
       ]
      ]
     ],
     [
      16,
      0,
      [
       [
        42,
        0,
        "100 0:73 1:27 3:58 4:54 12:25 19:4 32:42 36:41 52:29 57:3 61:8 67:13 72:3 99:10 108:18 111:15 118:26 127:17 128:13 144:48 147:24 160:27 171:1 189:22 192:14 208:19 228:5 231:45 232:6 253:24"
       ],
       [
        4,
        0,
        "100 0:88 3:76 4:67 12:11 15:60 24:20 32:6 43:11 52:10 61:26 70:3 72:20 73:2 76:17 77:5 79:7 111:19 118:4 121:22 122:6 127:6 128:21 160:28 170:14 171:7 188:16 189:21 208:19 210:25 218:1 221:16 228:26 237:22"
       ],
       [
        21,
        0,
        "100 0:61 1:3 2:6 3:58 4:79 12:38 15:61 43:6 52:6 61:33 62:17 69:6 70:6 72:9 73:16 103:18 104:6 108:5 113:13 121:14 126:3 127:24 144:55 151:20 170:13 188:27 189:12 192:13 193:25 218:18 220:3 237:37 253:3"
       ],
       [
        17,
        0,
        "100 0:71 2:15 3:85 4:68 9:6 12:21 15:51 52:22 54:7 61:2 62:20 76:46 79:1 94:11 98:14 99:13 111:8 113:2 121:15 122:3 126:14 127:20 128:6 144:37 147:16 151:28 160:28 177:1 192:39 204:4 208:10 210:3 221:17 230:14"
       ],
       [
        25,
        0,
        "100 0:66 1:9 2:19 3:66 4:69 12:33 15:18 24:7 32:4 36:33 43:23 56:3 62:32 70:6 72:2 76:53 79:4 94:9 108:29 111:23 118:24 122:13 128:14 144:60 151:9 160:15 170:23 171:7 188:39 193:9 230:2"
       ],
       [
        38,
        0,
        "100 0:70 1:30 2:14 3:62 4:55 9:26 12:3 24:27 31:12 32:11 43:6 52:9 56:1 57:14 70:3 76:62 79:2 98:8 108:1 111:31 118:29 126:9 127:26 144:28 147:26 170:34 188:15 189:24 194:26 208:20 210:1 231:3 237:28"
       ]
      ]
     ],
     [
      5,
      0,
      [
       [
        16,
        0,
        "100 0:76 3:82 4:78 9:11 12:11 15:21 24:19 32:34 36:3 43:14 49:8 61:15 62:11 72:3 76:63 79:6 98:12 99:19 108:4 111:21 113:8 118:21 121:13 127:9 128:38 144:56 147:23 151:2 208:12 213:17 214:4 237:13"
       ],
       [
        17,
        0,
        "100 0:58 1:3 3:71 4:62 9:30 12:10 13:37 24:33 36:26 44:21 68:24 76:51 88:24 94:9 98:28 100:8 104:4 110:12 113:39 116:8 121:40 127:4 128:12 135:14 137:7 147:24 151:4 208:16 212:2 225:11 241:17 251:13"
       ],
       [
        1,
        0,
        "100 0:84 3:89 4:91 9:14 12:1 13:8 32:23 33:6 36:10 42:8 43:2 44:35 49:19 67:8 72:31 73:3 76:47 79:10 113:17 118:9 121:43 128:23 133:4 135:14 137:21 144:10 147:15 151:1 204:6 210:42 220:5 230:1 242:19"
       ],
       [
        15,
        0,
        "100 0:99 3:66 4:95 13:4 15:15 21:10 41:10 43:45 49:10 61:1 68:13 72:3 73:9 76:41 79:17 83:2 99:22 100:28 108:18 110:4 113:74 128:13 136:14 137:1 144:10 155:4 210:11 212:15 214:1 220:14 237:14 241:22 242:30"
       ],
       [
        31,
        0,
        "100 0:81 3:57 4:73 9:18 13:13 24:21 28:6 32:35 36:37 44:46 49:19 67:26 73:10 76:62 79:2 81:1 98:38 104:4 107:4 110:13 111:12 113:17 118:13 121:33 128:30 137:12 138:1 147:11 151:5 204:14 237:5 241:16 242:3"
       ],
       [
        32,
        0,
        "100 0:80 3:69 4:64 9:9 12:9 15:8 24:32 36:29 44:30 49:23 68:12 76:43 78:12 79:3 100:16 104:7 106:11 111:17 113:20 118:16 121:36 123:11 127:13 137:15 138:17 144:3 147:19 151:2 204:1 208:17 210:18 214:35 241:30 261:6"
       ]
      ]
     ],
     [
      21,
      0,
      [
       [
        16,
        0,
        "100 0:61 1:3 2:6 3:58 4:79 12:38 15:61 43:6 52:6 61:33 62:17 69:6 70:6 72:9 73:16 103:18 104:6 108:5 113:13 121:14 126:3 127:24 144:55 151:20 170:13 188:27 189:12 192:13 193:25 218:18 220:3 237:37 253:3"
       ],
       [
        17,
        0,
        "100 0:87 3:71 4:64 12:9 13:35 15:50 36:1 44:37 53:23 54:6 56:15 62:6 63:3 68:32 73:8 98:11 103:23 104:14 113:26 121:7 122:15 127:37 128:10 144:13 147:10 151:12 164:5 192:47 194:11 195:1 205:3 212:26 223:5"
       ],
       [
        1,
        0,
        "100 0:77 3:74 4:51 9:8 12:13 13:48 36:13 43:41 44:21 56:5 58:4 61:9 62:7 67:10 68:43 73:12 81:5 113:59 122:40 127:5 134:7 136:2 137:21 147:11 151:7 164:26 167:8 170:2 188:17 189:12 192:21 210:4 218:7 223:12 237:12"
       ],
       [
        15,
        0,
        "100 0:89 3:43 4:94 11:10 13:5 15:61 43:3 44:39 56:7 57:14 62:38 67:5 68:10 72:17 73:15 91:4 103:26 108:7 110:1 113:34 127:27 137:7 144:14 147:10 188:3 189:31 192:32 212:36 217:10 223:4 237:19 241:10"
       ],
       [
        31,
        0,
        "100 0:47 3:64 4:72 12:52 13:27 15:55 36:16 44:36 52:12 53:5 58:37 62:43 67:9 73:16 81:10 98:16 100:2 103:9 104:3 106:6 108:6 113:36 121:8 134:28 151:17 155:9 188:44 195:4 212:6 218:6 223:4 237:13 241:12"
       ],
       [
        32,
        0,
        "100 0:56 3:52 4:82 12:43 15:45 36:10 44:38 52:5 54:9 56:13 57:11 58:25 60:27 67:1 68:14 69:10 72:21 81:6 98:12 103:13 104:13 106:13 113:43 121:10 126:6 127:11 134:25 151:17 164:1 188:27 189:6 237:22 241:32 257:8"
       ]
      ]
     ],
     [
      26,
      0,
      [
       [
        16,
        0,
        "100 0:88 1:23 2:16 3:62 4:53 12:11 15:17 32:4 36:27 43:8 52:9 61:30 72:28 73:7 76:23 79:23 98:8 108:16 111:35 122:37 126:9 127:12 138:1 144:48 147:11 170:36 188:39 189:1 192:13 208:2 218:11 228:9 230:1 231:8"
       ],
       [
        17,
        0,
        "100 0:80 1:23 3:90 4:51 12:19 13:31 15:22 24:6 27:10 36:7 44:22 52:8 53:23 54:16 61:10 70:9 76:40 79:22 94:7 99:22 111:6 113:30 122:15 127:28 135:18 144:22 183:14 192:35 193:1 209:5 210:18 212:2 218:4 220:5 221:3 231:15"
       ],
       [
        1,
        0,
        "100 0:71 3:79 4:57 9:14 12:13 13:39 32:3 36:20 42:23 43:4 49:15 52:15 54:16 67:2 70:2 72:4 76:53 79:18 81:11 113:52 116:1 122:42 135:36 144:30 170:7 181:7 183:4 188:29 189:4 193:13 209:4 210:22 217:15 221:9"
       ],
       [
        15,
        0,
        "100 0:80 1:17 3:72 4:87 11:3 13:12 14:15 15:45 28:4 58:2 60:2 61:35 66:2 72:10 73:1 76:54 78:28 81:12 98:5 108:18 110:8 113:36 127:25 135:9 144:45 177:10 185:19 188:44 189:3 192:12 212:12 223:2 228:4 231:12"
       ],
       [
        31,
        0,
        "100 0:85 3:72 4:34 9:2 11:2 12:8 13:39 15:37 24:16 36:27 44:39 49:4 52:24 53:15 54:9 61:32 67:16 70:2 73:7 76:56 77:6 79:2 99:8 108:17 111:20 113:36 122:26 133:8 135:20 138:3 147:12 153:7 188:45 189:2 204:3 231:9"
       ],
       [
        32,
        0,
        "100 0:87 3:79 4:51 9:8 12:3 15:46 23:2 24:5 36:16 44:27 45:26 48:12 49:5 52:20 54:27 60:27 70:8 72:40 76:47 78:27 81:3 98:2 99:6 108:17 111:18 113:25 122:27 126:4 127:24 144:2 188:31 192:3 208:2 241:11"
       ]
      ]
     ]
    ]
   ],
   [
    36,
    [
     [
      15,
      0,
      [
       [
        14,
        0,
        "100 0:58 4:54 5:40 9:1 13:19 15:40 30:35 34:15 36:22 49:16 57:26 61:11 62:3 65:28 67:4 79:26 87:2 110:19 118:8 128:9 142:26 146:25 155:22 180:41 185:32 203:28 205:23 212:19 221:47 237:27"
       ],
       [
        7,
        0,
        "100 0:70 4:72 5:29 15:29 20:2 28:1 30:17 34:50 40:24 59:19 62:29 86:85 96:9 99:28 135:18 142:27 146:60 155:22 162:14 180:27 185:19 188:18 202:30 203:9 205:4 243:39"
       ],
       [
        13,
        0,
        "100 0:63 4:63 5:28 9:6 11:2 13:16 15:28 18:23 20:4 30:2 34:32 40:45 49:31 65:14 71:33 76:8 86:45 110:16 113:10 142:19 146:55 162:13 180:36 185:35 188:12 197:1 202:5 203:34 205:3 221:44 237:27"
       ],
       [
        27,
        0,
        "100 0:62 4:52 5:31 9:6 13:27 15:31 40:5 44:16 49:13 61:7 68:48 71:13 73:11 79:46 86:61 91:6 96:3 110:27 113:43 118:18 127:34 142:20 155:27 162:13 177:9 180:37 183:8 188:31 197:7 211:25 243:9"
       ],
       [
        20,
        0,
        "100 0:45 9:32 11:16 13:58 14:2 15:28 30:8 34:2 35:41 40:24 57:5 61:23 65:36 67:24 75:31 76:7 86:56 88:17 91:18 96:32 100:19 127:13 146:41 155:49 162:5 179:3 180:54 185:5 188:9 203:38"
       ]
      ]
     ],
     [
      13,
      0,
      [
       [
        21,
        0,
        "100 0:78 4:58 9:10 11:10 12:1 15:27 18:49 20:20 40:13 64:26 65:11 67:19 68:16 71:13 73:4 86:39 91:2 127:7 142:41 146:27 159:72 162:42 180:21 185:21 188:3 202:24 203:55 211:7 243:46"
       ],
       [
        14,
        0,
        "100 0:46 4:42 5:50 12:3 15:10 18:35 30:11 33:2 34:38 36:23 40:2 59:7 64:37 65:37 68:5 87:32 88:3 96:2 127:13 142:50 146:31 151:16 159:39 180:53 185:24 188:14 203:61 221:15 243:30 247:6"
       ],
       [
        7,
        0,
        "100 0:57 4:57 5:28 9:14 20:28 29:14 33:28 34:28 40:42 59:28 80:14 86:71 96:42 142:42 146:28 158:14 159:42 162:28 180:42 202:28 203:28 243:57"
       ],
       [
        28,
        0,
        "100 0:60 4:54 5:15 9:23 13:22 18:25 28:3 29:15 33:2 34:20 36:21 40:31 53:22 59:30 64:25 65:10 67:18 68:12 73:15 75:17 86:67 94:35 96:19 142:23 146:40 159:44 170:5 185:20 188:21 202:30 203:17 243:11"
       ],
       [
        42,
        0,
        "100 0:48 4:39 5:49 9:1 13:8 18:27 29:21 30:13 32:31 40:37 53:8 64:22 65:9 68:28 86:60 96:22 113:4 127:8 142:51 146:21 158:37 162:10 180:51 185:28 202:9 203:39 211:11 228:14 230:13 237:6 243:41"
       ]
      ]
     ],
     [
      2,
      0,
      [
       [
        14,
        0,
        "100 0:56 4:59 5:43 13:3 40:26 49:10 57:23 59:3 61:12 64:32 65:48 70:2 79:27 87:46 96:19 99:34 110:3 127:38 142:34 146:21 158:8 159:59 180:40 185:24 188:8 203:22 221:16 242:15 249:4"
       ],
       [
        7,
        0,
        "100 0:65 4:54 5:34 40:17 49:2 54:11 59:25 62:11 79:28 86:100 96:5 99:14 100:37 101:8 127:37 142:45 146:8 158:45 159:42 180:34 185:11 188:17 197:17 202:17 242:8 243:54"
       ],
       [
        13,
        0,
        "100 0:55 4:66 5:44 13:13 28:10 40:46 59:23 64:30 68:14 73:5 77:3 86:61 87:15 96:32 110:13 127:32 142:20 146:30 157:33 159:36 163:1 180:33 185:9 188:32 202:20 211:17 228:28 230:3 243:22 249:4"
       ],
       [
        27,
        0,
        "100 0:55 4:55 5:44 40:43 49:12 57:20 61:17 64:27 73:9 75:4 79:15 86:46 96:30 100:24 127:1 135:10 142:44 144:3 155:11 159:71 162:17 180:44 188:16 197:14 203:24 211:36 232:22 243:52"
       ],
       [
        20,
        0,
        "100 0:62 5:36 13:54 14:1 27:3 40:25 57:15 65:14 67:52 68:4 75:28 79:33 86:71 87:12 88:1 96:21 101:37 127:62 135:7 137:4 146:11 158:35 159:52 170:8 180:37 185:14 188:23 201:11 203:1"
       ]
      ]
     ],
     [
      26,
      0,
      [
       [
        14,
        0,
        "100 0:43 4:32 5:44 13:8 14:12 15:11 30:28 33:11 34:13 35:4 36:21 49:4 61:25 64:25 65:53 79:32 96:31 110:13 122:29 127:13 142:53 146:33 159:32 174:34 180:22 185:24 188:19 203:19 208:20 214:10 221:9 249:13"
       ],
       [
        7,
        0,
        "100 0:53 4:49 5:46 15:9 24:6 29:12 30:7 33:4 34:27 36:16 61:7 79:14 86:83 96:7 99:30 122:39 127:14 135:8 142:50 146:34 157:2 159:43 170:3 180:46 185:39 192:10 202:45 203:16 243:51"
       ],
       [
        13,
        0,
        "100 0:45 4:52 5:47 11:7 13:4 15:16 30:33 33:6 34:30 36:12 64:40 65:19 73:8 86:65 94:6 96:24 110:4 113:5 127:28 142:42 146:8 159:52 162:2 180:47 185:29 188:12 192:1 202:31 203:21 221:10 230:22 243:46"
       ],
       [
        27,
        0,
        "100 0:50 1:15 4:43 5:33 12:16 15:16 33:8 34:2 61:51 64:18 73:12 79:19 86:67 88:7 91:9 96:24 113:26 122:19 127:1 135:9 142:56 144:19 159:36 180:49 183:16 188:34 203:20 211:32 232:20 243:40"
       ],
       [
        20,
        0,
        "100 0:70 5:29 13:41 15:47 33:5 35:17 49:5 54:17 61:23 65:29 67:41 73:5 75:23 79:11 86:70 88:11 99:23 122:29 127:41 135:11 144:5 146:41 158:41 159:5 180:29 185:17 188:35 201:11 203:23"
       ]
      ]
     ],
     [
      28,
      0,
      [
       [
        14,
        0,
        "100 0:54 4:46 5:45 13:33 15:5 29:6 30:14 33:17 34:44 36:42 40:25 57:54 59:3 64:35 65:14 67:19 87:14 89:33 94:11 96:31 99:3 100:1 135:6 142:19 146:31 159:46 185:13 188:28 203:31 211:29 221:2"
       ],
       [
        7,
        0,
        "100 0:64 4:52 5:35 13:20 29:5 33:47 34:32 40:61 54:11 59:26 61:11 62:11 86:100 89:20 94:14 96:5 99:44 135:11 142:26 144:17 146:50 159:26 170:14 185:29 188:17 202:8 210:5 243:11"
       ],
       [
        13,
        0,
        "100 0:60 4:54 5:15 9:23 13:22 18:25 28:3 29:15 33:2 34:20 36:21 40:31 53:22 59:30 64:25 65:10 67:18 68:12 73:15 75:17 86:67 94:35 96:19 142:23 146:40 159:44 170:5 185:20 188:21 202:30 203:17 243:11"
       ],
       [
        27,
        0,
        "100 0:57 4:46 5:42 13:15 15:21 33:7 40:33 44:18 49:11 52:2 54:23 57:10 59:20 61:46 64:35 68:13 73:14 75:10 86:74 88:14 89:13 94:29 96:6 113:20 118:21 135:7 142:38 144:18 159:32 188:43 211:25 243:13"
       ],
       [
        20,
        0,
        "100 0:90 13:69 14:9 15:39 30:10 33:10 35:30 36:28 40:27 49:9 54:39 57:27 59:16 61:8 65:2 67:57 75:40 86:59 88:2 94:9 99:22 100:28 135:4 144:5 146:24 158:49 185:7 188:7 202:14 209:12 210:7"
       ]
      ]
     ],
     [
      39,
      0,
      [
       [
        14,
        0,
        "100 0:27 4:38 5:64 13:6 14:8 15:13 18:11 30:18 36:10 46:13 59:8 64:35 79:27 87:15 89:6 94:10 118:35 122:9 127:20 142:55 155:12 158:4 159:50 180:55 185:36 203:53 208:15 211:33 221:30 237:16 249:15"
       ],
       [
        7,
        0,
        "100 0:51 4:45 5:48 13:40 15:3 20:8 29:1 30:13 33:18 34:18 40:34 43:9 44:3 46:41 59:27 79:4 86:90 89:40 96:19 100:19 122:35 127:38 142:13 159:39 170:5 180:7 185:28 188:29 202:17 208:9 237:9"
       ],
       [
        13,
        0,
        "100 0:49 4:54 5:50 13:14 15:1 18:23 30:37 33:21 40:23 42:4 44:13 59:17 64:23 67:5 76:26 86:64 94:15 96:8 127:39 142:30 159:49 167:5 180:34 185:41 202:1 203:35 221:39 225:4 237:35 241:10 242:1"
       ],
       [
        27,
        0,
        "100 0:44 4:41 5:39 12:15 15:5 18:14 40:12 44:52 59:26 61:48 64:37 68:4 79:10 86:84 88:3 91:21 94:16 96:2 118:41 127:23 142:58 159:47 162:2 180:38 183:7 188:24 203:15 211:12 214:16 232:12"
       ],
       [
        20,
        0,
        "100 0:43 5:33 13:67 14:23 15:29 29:10 30:15 33:33 35:4 40:27 61:5 64:6 67:41 68:28 75:23 79:26 86:76 88:1 96:15 100:22 118:7 127:43 155:14 158:23 159:37 180:56 185:32 188:10 203:20 209:3"
       ]
      ]
     ]
    ]
   ],
   [
    39,
    [
     [
      14,
      0,
      [
       [
        8,
        0,
        "100 0:59 3:58 4:67 5:41 25:4 28:6 29:22 30:9 40:52 49:1 59:36 94:19 96:18 99:12 116:5 118:12 122:33 127:14 135:1 142:33 159:63 180:11 185:11 190:42 202:34 212:42 214:22 221:36"
       ],
       [
        21,
        0,
        "100 0:74 3:39 4:63 10:9 12:3 13:26 14:22 15:32 18:46 21:3 40:29 44:12 46:10 64:29 67:20 68:8 89:16 91:7 94:9 127:27 142:10 159:67 185:25 188:13 190:60 202:42 211:25 221:13 237:12"
       ],
       [
        13,
        0,
        "100 0:38 2:12 3:68 4:46 5:52 12:9 13:30 15:6 30:22 33:31 34:6 40:34 44:16 59:37 64:10 91:11 94:8 96:21 127:34 142:23 159:48 180:53 185:8 202:17 211:4 218:31 221:45 237:27 242:3"
       ],
       [
        29,
        0,
        "100 0:52 2:28 3:67 4:34 5:38 13:30 14:9 15:7 18:20 29:2 33:27 36:19 44:14 49:20 59:38 61:13 64:26 67:17 68:39 89:30 96:33 118:2 122:11 127:38 142:34 159:34 180:17 185:12 190:32 211:4 221:12"
       ],
       [
        42,
        0,
        "100 0:14 3:54 4:26 5:85 13:37 29:4 30:20 32:17 36:15 40:13 44:11 52:8 64:29 68:38 89:28 96:14 116:20 118:37 127:35 142:35 158:43 180:35 185:21 190:28 191:4 202:35 211:19 218:12 237:11 242:10"
       ]
      ]
     ],
     [
      7,
      0,
      [
       [
        8,
        0,
        "100 0:58 3:43 4:70 5:41 18:27 29:17 40:19 43:37 59:40 86:53 89:18 96:1 99:29 116:22 118:1 122:29 127:11 135:20 142:11 159:59 162:3 169:11 185:39 192:5 202:51 208:3 210:13"
       ],
       [
        21,
        0,
        "100 0:94 3:51 4:72 13:27 14:5 15:17 18:42 30:12 33:21 40:38 43:43 44:42 61:23 86:6 89:5 91:4 97:3 100:16 103:5 104:10 122:1 159:44 162:33 167:22 185:2 191:41 202:32 210:4 237:2 241:27"
       ],
       [
        13,
        0,
        "100 0:64 3:50 4:57 5:35 13:42 18:10 20:15 24:1 30:9 33:41 34:24 40:46 42:32 43:14 44:17 46:25 59:28 86:20 97:35 104:2 127:6 147:3 159:45 162:29 165:10 180:32 202:11 203:13 209:16 210:5 242:11"
       ],
       [
        29,
        0,
        "100 0:66 2:17 3:58 4:42 5:33 13:57 15:1 29:20 33:33 34:19 36:8 42:50 43:16 44:21 59:21 62:36 77:3 86:16 89:7 96:29 100:35 122:7 127:24 159:40 162:16 170:18 178:6 180:25 190:8 191:3 206:12"
       ],
       [
        42,
        0,
        "100 0:63 3:34 4:43 5:36 13:56 29:31 30:9 32:20 33:22 40:59 42:2 43:31 44:12 46:12 52:1 62:4 86:34 89:31 94:5 96:24 100:33 124:10 127:6 158:34 162:31 166:20 178:2 185:12 190:31 202:12 210:17 242:18"
       ]
      ]
     ],
     [
      13,
      0,
      [
       [
        21,
        0,
        "100 0:68 2:8 3:60 4:55 12:17 13:44 15:25 18:55 20:4 38:1 40:14 42:39 44:15 46:13 64:17 68:23 71:21 91:5 106:7 108:1 127:18 159:62 162:39 167:2 179:9 180:31 185:11 187:5 202:46 203:9 218:20"
       ],
       [
        14,
        0,
        "100 0:38 2:12 3:68 4:46 5:52 12:9 13:30 15:6 30:22 33:31 34:6 40:34 44:16 59:37 64:10 91:11 94:8 96:21 127:34 142:23 159:48 180:53 185:8 202:17 211:4 218:31 221:45 237:27 242:3"
       ],
       [
        7,
        0,
        "100 0:64 3:50 4:57 5:35 13:42 18:10 20:15 24:1 30:9 33:41 34:24 40:46 42:32 43:14 44:17 46:25 59:28 86:20 97:35 104:2 127:6 147:3 159:45 162:29 165:10 180:32 202:11 203:13 209:16 210:5 242:11"
       ],
       [
        28,
        0,
        "100 0:69 2:8 3:57 4:49 5:30 13:31 15:22 18:15 30:2 34:19 40:58 44:34 49:11 52:31 59:2 64:25 67:8 68:13 72:27 75:25 86:42 94:30 142:18 159:43 178:9 185:30 189:19 192:5 202:13 210:18"
       ],
       [
        42,
        0,
        "100 0:53 2:3 3:65 4:41 5:46 13:36 18:38 30:14 32:26 40:61 42:16 44:44 52:14 64:15 72:3 75:4 86:13 94:8 96:6 124:8 142:22 158:37 162:20 166:5 180:38 185:19 192:1 202:23 210:11 218:20 221:14 232:40"
       ]
      ]
     ],
     [
      27,
      0,
      [
       [
        21,
        0,
        "100 0:71 4:70 12:28 13:29 15:39 18:38 40:28 42:5 43:6 44:39 61:15 68:1 71:22 72:3 86:21 89:24 91:6 94:4 97:10 123:10 127:20 159:60 162:39 190:26 191:33 202:36 211:8 214:5 218:17 221:11 237:31"
       ],
       [
        14,
        0,
        "100 0:49 4:57 5:50 13:20 18:19 33:27 34:17 36:22 40:44 44:23 59:3 64:15 88:21 89:12 94:9 96:21 116:26 127:10 142:22 159:49 167:7 180:1 190:87 202:17 203:5 211:44 218:7 220:5 221:26 237:32 242:7"
       ],
       [
        7,
        0,
        "100 0:70 4:67 5:28 13:21 18:28 33:32 34:22 40:40 43:10 44:37 59:3 86:46 88:10 89:21 94:7 96:17 100:16 123:4 124:2 127:31 135:6 142:10 159:62 162:43 190:14 191:38 202:28 237:10 242:31"
       ],
       [
        28,
        0,
        "100 0:80 4:54 5:5 12:13 13:27 15:27 18:35 32:12 36:18 40:35 44:45 52:19 61:17 72:11 75:45 79:17 86:43 89:7 94:11 96:13 97:5 124:13 142:18 159:54 178:18 189:5 191:56 202:28 211:27 221:1 237:10"
       ],
       [
        42,
        0,
        "100 0:42 4:50 5:29 12:28 13:24 18:26 32:16 33:18 36:10 40:57 44:55 52:5 61:24 86:39 89:19 96:33 97:10 116:6 118:4 124:28 127:7 142:24 147:7 158:30 162:18 180:24 190:7 191:44 211:19 218:8 232:42 237:12"
       ]
      ]
     ],
     [
      20,
      0,
      [
       [
        21,
        0,
        "100 0:71 3:1 13:86 14:11 15:40 30:22 33:10 40:41 64:9 67:54 68:12 71:13 77:4 86:59 91:12 97:13 100:33 122:14 127:17 155:11 158:22 159:42 162:26 179:16 180:28 191:28 201:13 202:9 210:17 218:9"
       ],
       [
        14,
        0,
        "100 0:52 3:48 5:29 13:78 14:16 15:28 30:23 33:18 35:20 36:12 40:48 49:24 64:21 67:27 68:29 88:25 96:21 100:20 122:9 126:1 127:9 155:1 158:48 159:1 180:47 190:33 191:18 202:28 211:21"
       ],
       [
        7,
        0,
        "100 0:68 3:42 5:14 13:94 15:30 29:17 30:11 33:14 34:6 35:5 40:33 43:35 61:14 79:5 86:46 88:27 98:5 100:42 103:6 122:14 158:71 162:11 178:23 179:17 180:31 185:4 191:11 202:49 210:2"
       ],
       [
        28,
        0,
        "100 0:88 3:18 9:11 13:92 15:40 30:31 33:11 35:7 36:39 40:6 61:4 67:39 68:1 75:57 79:4 86:41 88:6 94:9 100:49 147:2 158:30 159:36 169:16 170:5 177:7 178:24 185:5 191:40 202:48"
       ],
       [
        42,
        0,
        "100 0:57 3:19 5:42 13:64 30:48 33:26 36:2 40:40 43:16 44:17 61:22 64:17 67:32 68:13 75:8 86:47 96:35 100:21 122:13 123:8 124:3 126:23 135:17 158:34 162:7 178:24 180:42 191:25 201:11 218:7 232:20"
       ]
      ]
     ]
    ]
   ],
   [
    25,
    [
     [
      15,
      0,
      [
       [
        14,
        0,
        "100 0:71 3:54 4:68 5:28 13:8 15:42 21:1 28:2 40:35 44:3 46:19 59:22 65:32 67:5 79:35 91:3 96:13 110:8 113:44 124:8 142:22 146:3 155:28 180:26 185:15 190:36 202:19 221:62 237:13 242:4 243:10"
       ],
       [
        7,
        0,
        "100 0:73 3:87 4:86 5:26 13:12 15:35 21:11 40:2 43:43 44:8 58:12 59:40 62:30 79:23 86:9 89:12 96:26 113:43 124:9 135:16 142:1 144:34 155:13 162:2 180:1 188:8 190:2 192:30 202:22 243:22"
       ],
       [
        13,
        0,
        "100 0:79 3:63 4:78 5:20 13:4 15:32 40:50 44:19 46:24 59:14 65:2 68:27 71:16 76:53 83:1 86:8 91:4 96:14 107:23 110:4 113:49 124:12 142:16 146:6 162:16 180:20 185:5 188:38 192:5 237:8 243:37"
       ],
       [
        27,
        0,
        "100 0:79 4:95 5:20 15:41 40:53 44:28 62:14 65:34 68:4 71:4 76:33 86:26 94:3 96:20 107:13 113:21 116:13 124:20 142:4 144:12 154:25 162:12 180:4 190:49 191:10 192:22 202:10 220:5 221:17 237:26 243:32"
       ],
       [
        20,
        0,
        "100 0:63 3:45 5:35 13:46 14:1 15:43 35:48 40:37 62:5 67:14 71:53 75:8 83:13 86:18 88:8 96:21 113:8 130:18 144:13 146:39 155:20 156:17 162:19 177:8 180:36 190:23 191:12 197:1 198:5 202:40 221:23"
       ]
      ]
     ],
     [
      13,
      0,
      [
       [
        21,
        0,
        "100 0:75 3:43 4:52 11:19 12:4 13:19 15:29 21:31 33:2 40:34 43:8 44:13 64:23 67:3 68:34 71:21 72:13 86:20 96:23 107:15 113:36 142:27 159:50 162:35 167:19 180:24 185:1 202:9 203:19 243:43"
       ],
       [
        14,
        0,
        "100 0:51 3:89 4:44 5:37 12:11 15:19 33:2 40:24 59:28 64:38 65:4 68:41 88:4 91:14 96:28 113:52 124:10 142:55 159:47 180:48 185:10 188:12 197:5 202:6 203:10 214:2 237:5 242:19 243:36"
       ],
       [
        7,
        0,
        "100 0:61 3:83 4:70 5:38 13:21 15:4 21:14 33:29 35:8 40:56 43:39 44:8 53:12 58:38 59:29 86:14 96:38 104:5 113:27 124:16 144:29 159:34 162:2 167:17 202:14 203:2 241:2 242:7 243:30"
       ],
       [
        28,
        0,
        "100 0:70 3:44 4:47 5:29 13:35 15:32 32:5 40:51 44:7 53:31 59:17 64:12 67:16 68:31 75:39 86:55 94:25 96:12 113:24 124:12 142:16 146:21 159:45 167:4 185:17 189:24 193:4 202:24 243:21"
       ],
       [
        42,
        0,
        "100 0:39 3:49 4:34 5:55 12:5 13:22 32:23 33:34 40:57 44:18 53:1 64:7 68:42 86:43 94:1 96:21 97:16 110:5 113:41 142:42 146:16 158:23 162:7 166:3 180:59 185:23 192:4 203:1 225:11 232:1 243:34 258:31"
       ]
      ]
     ],
     [
      2,
      0,
      [
       [
        14,
        0,
        "100 0:48 3:67 4:53 5:51 27:7 40:58 59:13 62:13 64:25 65:32 70:5 79:17 80:15 96:40 142:41 146:18 154:17 155:6 156:6 159:51 180:45 185:7 190:32 197:3 202:23 221:35 243:23"
       ],
       [
        7,
        0,
        "100 0:53 3:68 4:58 5:46 13:34 40:39 43:48 59:38 62:14 79:15 80:25 86:6 89:35 96:44 102:1 103:7 130:6 142:5 144:4 146:20 158:36 159:38 162:25 185:1 188:4 190:18 193:10 202:40 206:5"
       ],
       [
        13,
        0,
        "100 0:49 3:69 4:40 5:49 11:1 13:15 40:55 53:3 59:12 64:13 68:17 71:30 75:15 76:17 80:7 86:16 96:38 110:12 142:44 146:29 159:70 162:14 169:6 180:50 188:12 197:12 202:29 203:2 232:5 243:34"
       ],
       [
        27,
        0,
        "100 0:54 4:55 5:41 13:10 14:4 24:3 28:9 40:58 62:6 64:5 65:32 68:6 75:35 76:9 79:3 80:3 86:33 89:10 96:20 97:25 130:8 142:33 144:12 159:87 162:7 180:25 190:46 191:19 202:35 232:10 237:21 243:43"
       ],
       [
        20,
        0,
        "100 0:31 3:67 5:50 13:54 14:18 40:47 43:29 62:8 64:28 65:1 67:7 68:10 71:23 75:30 79:8 86:12 88:11 96:45 102:3 103:1 130:12 135:9 146:9 156:18 159:71 180:68 185:11 191:19 201:42 202:1"
       ]
      ]
     ],
     [
      26,
      0,
      [
       [
        14,
        0,
        "100 0:46 3:57 4:47 5:53 15:10 36:21 64:24 65:21 67:12 79:34 88:3 91:3 94:5 96:18 113:35 116:13 122:23 135:7 142:52 159:51 180:35 185:29 190:34 197:2 202:32 203:8 221:40 242:8 243:32 261:8"
       ],
       [
        7,
        0,
        "100 0:39 3:52 4:60 5:60 13:20 35:13 36:20 42:4 43:41 79:26 86:23 89:28 96:13 113:19 122:39 142:6 144:20 159:59 162:3 180:10 185:46 188:6 190:3 192:6 193:20 202:40 203:19 243:32 261:26"
       ],
       [
        13,
        0,
        "100 0:60 3:74 4:59 5:33 12:6 15:42 32:12 36:7 44:14 64:25 75:15 76:2 86:4 96:13 113:29 124:5 142:39 159:55 162:13 180:39 185:25 192:19 202:42 203:21 221:6 232:33 243:58 258:10 261:10"
       ],
       [
        27,
        0,
        "100 0:57 4:65 5:20 12:21 13:11 15:29 36:22 44:8 64:20 65:17 75:13 79:13 86:41 89:11 96:42 113:27 116:7 124:26 135:16 142:23 159:56 162:18 180:23 190:32 191:26 202:49 232:19 243:46 258:6 261:8"
       ],
       [
        20,
        0,
        "100 0:51 3:48 5:8 13:69 14:39 15:30 35:16 36:3 43:12 54:28 67:21 71:5 75:73 86:8 88:1 91:1 96:30 113:10 122:12 135:25 146:30 158:7 159:51 180:48 190:8 191:14 197:1 198:14 202:50 203:19 261:28"
       ]
      ]
     ],
     [
      28,
      0,
      [
       [
        14,
        0,
        "100 0:59 3:71 4:55 5:40 13:19 15:5 32:7 33:18 36:8 40:43 54:3 59:25 64:26 65:20 67:21 68:22 79:25 89:19 94:20 96:33 113:48 135:17 142:25 144:8 159:43 160:8 185:6 188:27 191:28 221:8 243:11"
       ],
       [
        7,
        0,
        "100 0:45 3:41 4:44 5:44 13:29 14:10 33:55 35:18 40:52 42:16 59:29 62:7 79:7 86:47 89:38 96:35 102:7 113:12 130:3 135:14 144:37 146:18 159:31 170:12 185:19 191:10 192:12 193:15 202:27 243:7 261:13"
       ],
       [
        13,
        0,
        "100 0:70 3:44 4:47 5:29 13:35 15:32 32:5 40:51 44:7 53:31 59:17 64:12 67:16 68:31 75:39 86:55 94:25 96:12 113:24 124:12 142:16 146:21 159:45 167:4 185:17 189:24 193:4 202:24 243:21"
       ],
       [
        27,
        0,
        "100 0:69 4:44 5:30 13:50 15:30 32:11 40:44 44:6 53:9 54:2 59:4 65:32 68:12 75:55 86:42 89:30 96:17 113:16 118:12 124:8 142:4 144:11 159:65 166:11 178:1 188:11 191:57 192:2 202:39 237:24 243:5 261:21"
       ],
       [
        20,
        0,
        "100 0:69 3:40 5:22 13:78 14:7 15:38 33:6 35:13 36:14 40:11 54:30 62:17 67:19 68:17 75:62 86:37 94:30 96:8 113:11 130:36 144:16 146:5 155:16 158:15 159:35 170:12 185:21 188:12 191:21 201:7 202:37"
       ]
      ]
     ],
     [
      39,
      0,
      [
       [
        14,
        0,
        "100 0:39 2:2 3:53 4:64 5:54 12:6 13:9 15:5 33:9 36:35 40:32 44:29 59:24 64:26 67:17 79:12 89:9 94:40 116:9 118:32 142:26 159:57 180:1 185:28 190:46 202:28 214:7 221:42 237:10 242:9"
       ],
       [
        7,
        0,
        "100 0:42 3:75 4:67 5:57 13:32 33:9 40:40 42:32 43:27 44:44 58:3 59:10 62:19 79:22 94:27 96:14 118:30 122:22 124:9 159:55 162:24 170:11 180:20 185:12 190:1 191:3 192:6 193:6 202:20 203:10 208:9"
       ],
       [
        13,
        0,
        "100 0:50 2:24 3:67 4:50 5:49 13:49 15:26 33:35 38:36 40:24 42:12 44:16 59:1 64:6 68:33 72:15 76:13 86:29 91:7 97:16 124:6 159:58 180:49 185:32 188:16 202:10 203:3 220:1 232:29 237:3"
       ],
       [
        27,
        0,
        "100 0:55 2:3 4:71 5:17 10:8 12:26 13:28 15:23 33:12 36:27 40:48 44:26 59:14 71:16 72:3 86:29 89:20 94:23 96:35 118:8 124:28 159:61 162:15 190:50 191:19 202:20 214:8 221:10 232:34 237:27 242:4"
       ],
       [
        20,
        0,
        "100 0:64 3:37 5:24 13:73 14:10 15:33 35:18 40:59 43:6 44:26 62:5 67:54 68:11 75:34 86:24 88:9 94:6 96:14 97:12 116:5 122:35 155:3 158:26 159:38 162:26 178:12 180:23 191:37 202:35 253:7"
       ]
      ]
     ]
    ]
   ],
   [
    42,
    [
     [
      15,
      0,
      [
       [
        14,
        0,
        "100 0:42 3:17 4:61 5:52 9:5 29:33 30:27 40:55 44:7 61:20 65:49 68:1 77:21 94:18 96:28 113:6 124:14 142:38 144:8 155:16 180:38 190:61 202:3 203:14 211:5 218:7 221:35 237:26 243:35"
       ],
       [
        7,
        0,
        "100 0:60 3:31 4:84 5:36 9:2 18:3 20:2 29:24 30:23 40:54 43:7 44:7 58:23 61:19 86:43 96:29 100:24 113:3 124:38 135:14 142:15 144:16 146:8 155:15 162:25 180:15 185:9 190:25 202:21 243:67 261:4"
       ],
       [
        13,
        0,
        "100 0:47 3:48 4:51 5:36 9:15 13:7 18:21 30:35 40:43 44:27 46:2 68:34 71:1 75:46 86:9 96:16 107:17 110:7 113:25 124:16 142:40 146:3 147:3 162:42 180:48 185:9 197:9 202:16 210:5 218:17 243:53"
       ],
       [
        27,
        0,
        "100 0:51 4:50 5:48 18:23 40:50 44:7 61:35 65:4 68:2 71:35 75:12 83:12 86:39 96:28 113:14 116:16 118:10 124:35 142:49 144:60 155:1 177:5 180:31 188:1 190:52 192:8 211:32 218:8 237:11 243:20 258:4"
       ],
       [
        20,
        0,
        "100 0:33 3:34 5:36 9:28 13:77 14:1 30:41 36:13 57:11 61:23 65:4 67:9 68:34 75:52 86:47 91:17 96:22 113:6 124:10 127:6 130:24 135:3 144:22 155:29 180:66 185:15 191:6 197:6 198:2 199:19 202:21 261:23"
       ]
      ]
     ],
     [
      13,
      0,
      [
       [
        21,
        0,
        "100 0:46 3:33 4:46 9:16 12:36 13:17 18:54 32:27 40:26 44:17 64:3 68:19 71:31 73:2 80:13 86:39 96:27 110:17 113:17 127:19 142:35 146:46 158:18 162:27 180:53 185:19 202:36 218:7 243:1 261:1"
       ],
       [
        14,
        0,
        "100 0:45 3:66 4:26 5:54 13:18 18:37 30:15 33:8 40:25 53:18 64:21 65:17 68:37 80:8 84:4 96:8 113:17 124:20 127:24 142:49 144:24 158:42 180:54 185:17 188:9 197:11 203:20 211:11 218:12 242:24 243:1"
       ],
       [
        7,
        0,
        "100 0:62 3:50 4:52 5:37 13:19 18:33 20:12 29:27 30:3 40:42 43:14 44:14 53:19 58:20 80:32 86:29 96:16 124:23 133:14 142:28 144:6 158:47 162:20 178:11 180:16 185:6 188:4 202:29 203:20 210:8 243:26"
       ],
       [
        27,
        0,
        "100 0:50 4:34 5:49 13:18 18:27 33:16 40:49 44:7 52:18 68:23 75:1 80:16 86:45 94:2 96:1 97:15 113:22 124:28 142:47 144:21 158:48 162:32 180:47 188:1 202:6 203:21 211:21 218:32 243:35 258:20 261:3"
       ],
       [
        20,
        0,
        "100 0:50 3:30 5:39 9:10 13:76 30:21 33:41 40:41 54:3 67:17 68:29 73:8 75:3 86:57 96:23 127:11 144:7 146:15 158:54 162:3 178:29 180:49 185:14 198:7 202:33 210:5 211:9 218:3 228:27 261:36"
       ]
      ]
     ],
     [
      2,
      0,
      [
       [
        14,
        0,
        "100 0:30 3:66 4:23 5:61 12:8 13:1 40:17 53:1 54:9 61:41 64:6 65:33 68:31 69:3 80:4 96:4 99:33 127:11 142:70 146:30 151:46 158:23 180:65 185:3 190:20 197:2 202:26 218:13 221:3 242:38 243:18"
       ],
       [
        7,
        0,
        "100 0:48 3:62 4:18 5:51 13:53 43:21 53:16 54:2 58:10 62:10 86:33 89:37 101:48 127:38 133:12 142:27 146:18 151:20 158:61 162:4 178:21 180:4 185:18 190:4 192:18 202:51 242:27"
       ],
       [
        13,
        0,
        "100 0:43 3:50 4:28 5:56 13:32 28:16 40:60 44:2 52:31 68:31 71:2 72:4 73:1 86:31 96:27 142:39 146:28 158:68 162:17 180:40 185:11 202:39 218:17 225:1 228:34 230:8 237:1 243:35"
       ],
       [
        27,
        0,
        "100 0:44 4:17 5:55 13:32 40:49 54:12 61:19 65:18 86:42 89:32 96:20 100:24 142:50 144:17 155:1 158:80 162:20 169:7 178:7 180:23 188:7 190:19 191:2 202:30 211:9 218:35 228:11 232:25 237:9 243:40"
       ],
       [
        20,
        0,
        "100 0:64 3:67 5:35 13:75 28:2 36:6 40:48 43:45 54:34 61:31 65:18 67:24 68:3 75:24 86:7 96:21 100:40 144:20 146:4 152:10 158:65 178:7 180:32 185:3 188:2 191:18 199:3 201:11 218:6 228:22"
       ]
      ]
     ],
     [
      26,
      0,
      [
       [
        14,
        0,
        "100 0:39 3:58 4:31 5:60 30:36 32:15 36:9 54:7 61:32 64:26 65:32 78:11 80:8 96:39 113:25 122:22 127:15 135:6 142:68 144:18 158:19 180:60 185:5 190:1 191:24 202:16 218:15 221:25 242:27 243:7"
       ],
       [
        7,
        0,
        "100 0:47 3:33 4:35 5:52 13:19 29:32 30:8 33:1 43:8 54:12 61:37 80:22 86:64 89:19 96:28 122:35 124:2 127:20 135:5 142:45 144:30 158:28 162:2 180:33 185:24 191:2 192:25 202:41 242:12 243:15 261:19"
       ],
       [
        13,
        0,
        "100 0:40 3:34 4:26 5:53 9:6 13:16 30:35 32:16 36:9 44:3 52:13 64:29 75:8 80:6 86:53 96:24 113:26 127:5 142:56 158:35 180:59 185:26 202:26 203:3 210:28 211:2 218:8 221:13 225:2 243:45 258:34 261:22"
       ],
       [
        27,
        0,
        "100 0:47 4:45 5:22 9:1 12:27 32:17 33:28 36:9 44:19 54:4 61:58 75:3 86:56 96:50 113:25 116:2 127:7 142:54 144:30 158:22 162:3 180:50 190:2 191:39 211:30 218:2 232:7 242:37 243:12 258:29 261:27"
       ],
       [
        20,
        0,
        "100 0:55 3:41 5:38 13:64 14:4 30:36 33:37 36:22 43:12 54:34 61:41 65:4 67:21 75:34 86:25 96:33 99:2 127:7 135:30 144:35 158:27 180:44 190:8 191:12 201:9 202:18 218:10 232:26 262:25"
       ]
      ]
     ],
     [
      28,
      0,
      [
       [
        14,
        0,
        "100 0:37 3:47 4:30 5:62 13:45 18:13 29:26 32:10 33:28 36:24 40:48 54:19 61:24 64:5 65:28 67:4 68:26 89:45 94:17 96:6 113:2 135:2 142:24 144:35 158:35 160:10 185:20 188:31 191:17 218:35 243:3"
       ],
       [
        7,
        0,
        "100 0:60 3:29 4:27 5:39 13:33 29:37 33:42 40:41 54:14 61:21 62:10 80:13 86:70 89:33 94:2 96:6 98:9 100:23 130:1 142:38 144:32 158:29 178:22 185:32 192:26 193:3 202:18 210:8 243:19 261:18"
       ],
       [
        13,
        0,
        "100 0:71 3:60 4:16 5:28 13:44 18:27 28:5 40:52 44:10 52:44 54:19 67:17 68:18 73:7 75:48 86:32 94:22 96:6 113:19 124:21 142:38 144:35 158:35 178:1 185:22 192:11 202:16 210:12 211:7 243:9 261:9"
       ],
       [
        27,
        0,
        "100 0:67 4:23 5:32 13:34 18:28 32:3 40:54 44:20 52:6 54:39 61:22 68:7 75:49 86:50 89:28 94:3 96:31 113:19 123:22 124:18 142:41 144:34 158:26 169:2 189:2 191:49 202:3 211:42 237:7 243:2 261:4"
       ],
       [
        20,
        0,
        "100 0:88 3:5 5:4 9:7 13:80 29:33 33:16 36:3 40:25 54:36 61:20 65:9 67:40 68:12 72:1 75:36 86:62 94:11 96:10 100:38 124:3 126:19 135:8 146:19 158:47 178:23 185:1 188:7 191:31 202:31 261:35"
       ]
      ]
     ],
     [
      39,
      0,
      [
       [
        14,
        0,
        "100 0:14 3:54 4:26 5:85 13:37 29:4 30:20 32:17 36:15 40:13 44:11 52:8 64:29 68:38 89:28 96:14 116:20 118:37 127:35 142:35 158:43 180:35 185:21 190:28 191:4 202:35 211:19 218:12 237:11 242:10"
       ],
       [
        7,
        0,
        "100 0:63 3:34 4:43 5:36 13:56 29:31 30:9 32:20 33:22 40:59 42:2 43:31 44:12 46:12 52:1 62:4 86:34 89:31 94:5 96:24 100:33 124:10 127:6 158:34 162:31 166:20 178:2 185:12 190:31 202:12 210:17 242:18"
       ],
       [
        13,
        0,
        "100 0:53 2:3 3:65 4:41 5:46 13:36 18:38 30:14 32:26 40:61 42:16 44:44 52:14 64:15 72:3 75:4 86:13 94:8 96:6 124:8 142:22 158:37 162:20 166:5 180:38 185:19 192:1 202:23 210:11 218:20 221:14 232:40"
       ],
       [
        27,
        0,
        "100 0:42 4:50 5:29 12:28 13:24 18:26 32:16 33:18 36:10 40:57 44:55 52:5 61:24 86:39 89:19 96:33 97:10 116:6 118:4 124:28 127:7 142:24 147:7 158:30 162:18 180:24 190:7 191:44 211:19 218:8 232:42 237:12"
       ],
       [
        20,
        0,
        "100 0:57 3:19 5:42 13:64 30:48 33:26 36:2 40:40 43:16 44:17 61:22 64:17 67:32 68:13 75:8 86:47 96:35 100:21 122:13 123:8 124:3 126:23 135:17 158:34 162:7 178:24 180:42 191:25 201:11 218:7 232:20"
       ]
      ]
     ]
    ]
   ],
   [
    28,
    [
     [
      17,
      0,
      [
       [
        8,
        0,
        "100 0:100 3:50 4:50 30:50 34:50 36:50 40:50 52:50 59:50 71:50 73:50 98:100 159:50"
       ],
       [
        7,
        0,
        "100 0:82 3:24 4:74 9:15 13:25 24:25 29:32 30:12 34:46 36:20 40:61 53:25 59:20 61:4 80:38 86:55 98:57 101:17 113:8 132:2 144:20 146:15 159:10 185:15 191:20 193:17 210:4"
       ],
       [
        15,
        0,
        "100 0:97 3:34 4:97 13:2 15:36 18:10 30:21 34:28 36:31 40:31 59:55 61:28 65:34 73:60 75:2 79:13 94:2 98:47 101:2 144:42 146:36 179:2 185:2 191:5 192:34 210:7 223:2 243:5"
       ],
       [
        30,
        0,
        "100 0:82 3:14 5:4 9:1 13:54 14:11 15:24 30:28 34:47 40:48 52:60 54:14 59:25 65:20 73:65 84:8 86:20 88:8 89:17 98:45 100:25 126:25 144:2 146:42 159:25 210:25 225:14"
       ]
      ]
     ],
     [
      2,
      0,
      [
       [
        8,
        0,
        "100 0:100 3:60 4:60 24:20 40:60 49:60 59:40 61:20 65:40 71:20 73:40 98:80 142:40 159:40 170:40 192:20 210:20"
       ],
       [
        7,
        0,
        "100 0:83 3:56 4:55 9:16 24:44 40:38 49:53 54:5 59:38 61:49 79:7 81:1 86:43 96:11 98:20 100:22 142:44 144:32 147:2 159:10 170:38 185:4 193:11 210:11 243:55"
       ],
       [
        15,
        0,
        "100 0:58 3:36 4:83 5:13 9:28 28:18 36:31 40:23 49:26 59:28 61:44 65:26 73:56 75:16 88:15 96:19 100:48 142:16 146:56 147:17 185:5 188:31 191:6 192:27 236:5 243:21"
       ],
       [
        30,
        0,
        "100 0:73 3:42 5:26 13:43 36:4 40:39 49:40 53:18 54:58 61:30 65:37 72:2 73:41 86:15 88:14 89:6 96:11 99:1 100:60 142:56 146:37 159:21 170:1 192:2 193:19 210:26 225:18 243:19"
       ]
      ]
     ],
     [
      15,
      0,
      [
       [
        14,
        0,
        "100 0:61 3:46 4:100 11:38 15:45 18:9 34:39 40:54 49:33 59:26 61:45 65:46 81:1 94:4 99:30 100:9 144:26 146:14 147:26 188:19 191:14 218:38 220:14 236:6 243:25"
       ],
       [
        7,
        0,
        "100 0:86 3:13 4:97 9:6 11:6 15:57 30:11 34:31 49:33 59:35 61:48 86:86 98:11 100:31 128:24 130:2 136:6 142:2 146:55 185:13 188:31 193:13 202:26 243:44"
       ],
       [
        13,
        0,
        "100 0:77 3:33 4:100 9:16 11:6 15:55 18:23 34:21 36:17 40:11 49:28 59:50 65:33 73:66 96:21 146:57 147:13 185:1 188:7 192:24 193:9 202:43 210:28 234:14 243:13"
       ],
       [
        20,
        0,
        "100 0:100 3:84 13:31 15:75 18:15 30:6 40:3 49:37 61:56 71:68 73:3 75:28 100:9 113:3 130:21 144:43 146:9 176:43 178:34 188:9 191:12 201:37 234:15"
       ],
       [
        27,
        0,
        "100 0:96 4:100 5:4 15:64 18:16 34:16 40:36 49:48 59:24 61:64 65:52 73:48 79:8 86:32 94:4 96:4 100:8 144:52 188:36 191:20 192:20 234:16 243:24"
       ]
      ]
     ],
     [
      30,
      0,
      [
       [
        14,
        0,
        "100 0:62 3:60 12:23 13:43 18:21 34:46 40:43 49:43 52:32 54:32 59:9 61:35 65:39 89:11 94:26 99:26 100:25 113:5 142:56 144:32 146:16 159:2 170:8 179:14 191:1 210:15 218:37 243:7"
       ],
       [
        7,
        0,
        "100 0:85 5:14 13:44 15:3 30:46 34:38 40:40 49:44 52:40 54:12 61:30 80:4 86:100 88:3 89:3 94:11 96:4 98:6 100:59 142:55 146:6 159:2 170:39 185:6 210:29 243:44"
       ],
       [
        13,
        0,
        "100 0:70 3:2 5:30 13:31 18:50 28:2 30:14 34:35 40:31 52:28 54:4 59:18 65:45 67:5 73:45 86:51 88:12 96:17 142:68 144:14 146:25 147:27 159:18 170:48 202:22 210:45 225:2 243:1"
       ],
       [
        20,
        0,
        "100 0:100 3:18 13:67 15:41 30:7 34:50 40:28 49:48 54:44 61:13 65:32 72:32 73:35 79:1 86:32 100:58 126:16 130:13 146:31 159:13 170:42 191:13 202:19 210:22"
       ],
       [
        27,
        0,
        "100 0:88 5:7 13:30 14:3 18:30 34:45 36:8 40:28 49:37 52:30 54:64 59:4 61:45 65:40 73:59 84:6 86:40 88:4 94:11 98:14 100:35 113:12 142:62 144:45 159:4 210:4 243:24"
       ]
      ]
     ]
    ]
   ],
   [
    26,
    [
     [
      17,
      0,
      [
       [
        8,
        0,
        "100 0:59 3:40 4:63 5:9 9:9 12:22 15:4 30:54 34:36 52:13 54:4 65:22 70:4 71:36 76:13 86:36 98:86 116:4 127:86 159:40 168:18 183:40 191:9 193:13 203:13"
       ],
       [
        7,
        0,
        "100 0:72 3:21 4:84 5:6 9:21 13:15 15:27 24:15 29:45 30:7 34:18 36:7 52:1 79:27 80:36 86:21 89:13 98:50 127:42 159:46 162:49 183:2 185:25 190:7 193:13 203:49 243:20"
       ],
       [
        15,
        0,
        "100 0:56 4:99 5:20 9:22 15:2 30:25 34:72 36:26 61:1 65:38 73:60 79:5 98:77 127:48 146:32 147:42 162:35 185:42 190:15 192:3 203:22 243:19"
       ],
       [
        30,
        0,
        "100 0:73 3:37 5:24 9:2 13:55 15:18 30:53 35:27 36:7 52:60 54:12 61:3 65:36 73:53 76:10 79:25 89:26 98:44 111:12 127:53 133:18 144:19 159:26 162:18 185:8 203:8 210:26"
       ]
      ]
     ],
     [
      2,
      0,
      [
       [
        8,
        0,
        "100 0:78 3:78 4:52 5:15 12:5 27:10 28:7 49:49 54:33 61:7 65:21 71:37 76:21 89:14 98:66 127:65 135:1 142:33 159:50 185:21 188:5 191:11 192:27 202:3 203:10 210:13 258:12"
       ],
       [
        7,
        0,
        "100 0:57 3:55 4:73 5:17 9:25 13:1 24:26 36:5 49:60 58:22 61:18 79:22 80:26 86:15 89:1 98:56 127:31 133:12 142:24 147:7 159:32 162:22 170:14 180:10 185:30 202:15 203:28 243:41"
       ],
       [
        15,
        0,
        "100 0:38 3:40 4:100 5:13 9:47 28:29 49:39 61:35 65:31 73:53 76:14 79:32 96:30 98:26 127:52 146:28 147:32 162:27 185:31 188:31 190:5 192:4 210:12 243:7"
       ],
       [
        30,
        0,
        "100 0:44 3:60 5:55 13:29 49:7 54:51 61:41 65:24 73:39 76:36 84:5 89:29 96:14 99:29 127:20 133:14 142:64 144:17 146:19 147:7 159:48 162:9 180:18 185:20 202:27 210:10 243:26"
       ]
      ]
     ],
     [
      15,
      0,
      [
       [
        14,
        0,
        "100 0:44 3:33 4:100 5:11 9:11 11:33 15:33 34:66 49:22 61:22 65:66 96:11 99:44 127:55 146:22 147:55 185:11 188:22 190:33 202:22 218:33 243:22"
       ],
       [
        7,
        0,
        "100 0:64 3:29 4:100 5:8 9:26 15:45 30:24 34:29 44:3 49:49 58:22 61:21 79:12 86:49 98:38 103:7 127:28 144:7 146:3 147:12 162:21 185:35 190:21 202:50 243:61"
       ],
       [
        13,
        0,
        "100 0:33 3:36 4:85 5:13 9:19 11:33 13:10 15:22 30:9 34:61 49:24 65:31 71:14 73:53 96:53 110:10 113:6 127:53 142:4 146:7 147:52 162:31 180:14 185:13 188:6 202:31 210:8 243:29"
       ],
       [
        20,
        0,
        "100 0:46 3:58 9:42 13:66 14:12 15:58 30:26 49:42 61:52 67:8 71:34 73:12 75:24 79:2 88:32 91:16 99:26 144:24 146:8 162:30 176:6 180:54 188:2 191:8 202:48 218:22"
       ],
       [
        27,
        0,
        "100 0:75 4:100 5:4 9:20 15:62 34:37 49:58 61:37 65:41 73:37 96:4 99:29 127:16 144:16 147:25 162:58 188:4 190:25 191:8 192:4 202:37 203:8 217:20 243:58"
       ]
      ]
     ],
     [
      30,
      0,
      [
       [
        14,
        0,
        "100 0:43 3:58 5:37 12:18 13:34 30:41 34:48 49:5 52:32 54:18 61:33 65:41 79:8 80:12 89:2 94:8 99:53 113:1 127:34 142:65 144:33 159:17 180:46 190:2 197:16 202:12 218:39 243:11"
       ],
       [
        7,
        0,
        "100 0:50 3:29 5:49 13:38 30:65 34:29 49:5 52:34 61:39 80:44 86:63 88:15 89:3 98:49 104:1 113:4 127:10 133:28 142:61 144:4 159:19 162:7 180:45 185:4 190:7 202:33 210:12 243:11"
       ],
       [
        13,
        0,
        "100 0:63 3:28 5:36 13:53 15:16 30:31 34:50 52:50 54:8 65:36 67:3 73:46 76:13 86:25 94:2 96:36 104:8 127:36 142:46 146:36 159:32 162:6 180:34 202:49 210:14 243:10 245:2"
       ],
       [
        20,
        0,
        "100 0:95 3:48 13:59 14:4 15:40 30:6 34:37 35:15 43:12 49:45 54:68 61:32 65:33 67:15 73:49 76:1 80:6 98:40 103:18 127:41 133:4 144:33 159:13 162:13 170:11 180:4 190:2 201:25"
       ],
       [
        27,
        0,
        "100 0:63 5:34 13:24 14:2 34:62 49:1 54:59 61:14 65:44 73:29 79:2 83:3 86:32 89:24 98:44 104:21 113:37 127:24 142:75 144:42 159:18 162:16 180:11 190:11 197:10 202:12 218:25 243:30"
       ]
      ]
     ]
    ]
   ],
   [
    29,
    [
     [
      17,
      0,
      [
       [
        8,
        0,
        "100 0:100 3:46 4:82 15:26 18:8 29:17 34:6 36:5 59:71 65:10 71:17 73:27 86:26 98:65 113:20 121:20 127:68 159:61 162:10 170:17 210:5 220:26 223:13 225:4"
       ],
       [
        7,
        0,
        "100 0:87 3:23 4:56 9:12 13:43 15:13 29:25 34:41 36:17 53:42 59:32 80:11 86:44 89:1 98:1 100:67 103:17 113:7 122:12 127:43 133:12 146:32 159:34 163:13 193:11 205:31 243:12"
       ],
       [
        15,
        0,
        "100 0:65 3:74 4:75 9:34 13:24 15:24 18:45 34:5 58:9 59:54 61:50 65:18 73:8 75:24 76:15 98:29 113:24 127:24 133:16 144:70 146:5 162:7 180:24 185:2 190:1 218:14 223:17"
       ],
       [
        30,
        0,
        "100 0:86 3:59 9:13 13:67 15:8 18:10 34:46 52:67 59:12 65:20 73:40 76:20 89:13 96:12 98:9 100:58 113:33 127:59 130:18 144:12 146:20 159:32 162:20 210:6 225:19"
       ]
      ]
     ],
     [
      2,
      0,
      [
       [
        8,
        0,
        "100 0:87 3:73 4:78 11:11 28:5 36:15 49:10 59:70 61:5 65:3 67:3 71:21 72:34 73:18 76:18 86:6 98:65 100:29 127:61 142:21 159:89 170:10 180:7 197:12 210:4"
       ],
       [
        7,
        0,
        "100 0:64 3:54 4:61 5:35 13:5 49:40 58:6 59:23 61:30 80:16 81:11 86:6 89:5 100:61 103:2 127:31 133:35 142:33 146:8 159:50 162:23 170:33 193:12 205:38 234:14 243:43"
       ],
       [
        15,
        0,
        "100 0:59 3:39 4:66 9:35 11:4 13:12 49:43 59:44 61:48 65:18 71:25 73:44 76:12 96:40 99:31 100:19 110:8 127:43 141:4 142:15 146:56 162:11 180:33 193:7 205:7 234:31"
       ],
       [
        30,
        0,
        "100 0:79 3:53 5:20 13:55 36:17 49:28 52:47 59:18 61:27 67:27 73:40 76:31 86:5 88:1 89:8 96:19 100:60 127:34 130:3 141:17 142:26 146:19 159:52 162:22 180:11 210:20 243:25"
       ]
      ]
     ],
     [
      15,
      0,
      [
       [
        14,
        0,
        "100 0:61 3:10 4:61 5:2 9:14 11:20 15:5 18:38 20:1 34:55 36:4 45:14 49:23 59:18 61:25 65:66 77:5 98:28 100:23 127:37 142:38 146:62 180:38 190:22 205:33 218:33 234:18"
       ],
       [
        7,
        0,
        "100 0:52 3:68 4:86 5:5 9:10 11:31 15:15 18:14 34:32 49:41 58:13 59:21 61:35 81:13 86:18 100:64 113:37 127:12 133:47 142:13 144:21 162:13 180:13 193:7 205:13 210:1 243:65"
       ],
       [
        13,
        0,
        "100 0:32 3:62 4:68 9:60 11:6 13:2 18:56 34:8 49:2 59:43 65:18 73:35 75:31 76:14 81:35 96:40 110:2 113:35 127:9 142:29 144:30 146:31 162:18 180:31 197:26 210:28"
       ],
       [
        20,
        0,
        "100 0:73 3:52 11:10 13:67 15:36 18:32 34:29 49:67 61:32 67:20 71:32 73:20 75:1 88:1 100:30 113:1 127:27 130:35 144:30 162:45 179:16 180:26 191:1 210:38 218:25 234:1"
       ],
       [
        27,
        0,
        "100 0:74 4:74 9:25 15:26 18:22 34:32 36:9 49:56 59:11 61:35 65:23 71:8 73:42 99:2 100:48 113:18 127:11 142:25 144:25 162:49 180:25 190:13 205:17 210:6 218:25 234:17 243:57"
       ]
      ]
     ],
     [
      30,
      0,
      [
       [
        2,
        0,
        "100 0:79 3:53 5:20 13:55 36:17 49:28 52:47 59:18 61:27 67:27 73:40 76:31 86:5 88:1 89:8 96:19 100:60 127:34 130:3 141:17 142:26 146:19 159:52 162:22 180:11 210:20 243:25"
       ],
       [
        13,
        0,
        "100 0:70 3:68 5:29 13:35 15:6 18:64 36:2 44:20 49:4 52:35 59:18 65:11 67:14 73:30 76:43 80:14 88:4 113:29 127:2 134:24 142:64 144:12 159:33 170:17 180:29 210:66 234:17"
       ],
       [
        15,
        0,
        "100 0:51 3:52 5:9 13:31 18:49 34:27 49:27 59:9 61:54 65:39 73:47 76:12 89:4 101:41 113:23 133:31 142:68 144:40 146:8 162:8 179:38 180:43 197:4 210:18 243:19 251:12"
       ],
       [
        26,
        0,
        "100 0:77 3:47 5:22 13:35 34:58 49:13 52:35 61:22 65:31 67:15 73:52 80:30 88:5 98:62 103:15 113:41 127:24 133:11 142:64 144:31 159:12 162:20 170:21 180:22 197:6 210:6 243:2"
       ],
       [
        28,
        0,
        "100 0:97 3:2 13:35 14:2 18:23 34:52 36:35 49:35 52:29 59:5 61:17 65:29 73:67 86:29 88:2 89:2 99:11 100:64 113:23 142:64 146:35 159:5 169:5 170:58 210:23 225:2 243:29"
       ]
      ]
     ]
    ]
   ],
   [
    24,
    [
     [
      17,
      0,
      [
       [
        8,
        0,
        "100 0:99 3:35 4:75 15:31 24:11 30:38 34:29 54:24 59:46 65:38 71:13 76:23 86:19 100:53 104:3 127:68 159:61 162:5 191:22 203:22 210:9 223:23"
       ],
       [
        7,
        0,
        "100 0:86 3:32 4:100 9:13 15:43 29:25 30:19 34:11 58:13 59:39 61:19 79:23 80:60 86:19 100:50 103:6 127:19 128:10 133:13 146:15 159:39 162:47 203:46 209:1 210:2"
       ],
       [
        15,
        0,
        "100 0:67 4:100 5:9 9:23 15:20 20:3 21:3 30:11 34:62 40:12 59:17 61:14 65:50 73:50 79:11 86:10 100:64 127:43 144:6 146:50 147:32 162:39 185:32 190:10 203:29"
       ],
       [
        30,
        0,
        "100 0:50 3:50 30:50 34:50 52:50 61:50 65:50 73:50 80:50 100:50 112:50 128:50 133:50 144:50 180:50"
       ]
      ]
     ],
     [
      2,
      0,
      [
       [
        8,
        0,
        "100 0:82 3:76 4:55 5:10 9:2 11:5 40:20 49:50 54:27 59:13 61:13 65:23 71:45 73:5 76:26 100:66 103:1 104:22 127:32 142:45 159:50 180:17 185:17 191:18 210:33"
       ],
       [
        7,
        0,
        "100 0:53 3:77 4:82 5:21 9:25 24:17 40:4 49:31 58:4 59:46 61:38 80:53 86:5 100:48 104:7 107:4 127:5 133:46 142:17 146:22 147:24 159:21 162:17 180:17 191:12 202:45 210:5"
       ],
       [
        15,
        0,
        "100 0:34 3:35 4:100 5:16 9:49 28:39 40:4 49:25 59:30 61:29 65:12 68:20 73:31 79:25 100:44 127:31 133:14 146:47 147:26 162:52 185:17 202:34 218:33 258:1"
       ],
       [
        30,
        0,
        "100 0:76 3:48 5:23 40:19 44:23 52:14 54:29 59:32 61:51 65:28 73:46 76:25 80:16 83:18 86:5 88:14 100:48 104:23 111:4 142:80 144:8 146:51 159:16 180:23 198:9 202:9 210:9"
       ]
      ]
     ],
     [
      15,
      0,
      [
       [
        14,
        0,
        "100 0:55 3:25 4:84 5:5 9:29 11:10 15:30 20:1 34:52 49:8 59:34 61:12 65:65 91:15 100:47 127:16 128:8 142:15 146:62 147:29 180:15 190:40 197:10 202:46 210:5 218:34 234:8"
       ],
       [
        7,
        0,
        "100 0:82 3:11 4:100 9:17 15:24 30:14 34:60 59:36 61:21 79:2 81:8 86:39 100:41 106:34 127:24 133:14 136:18 144:4 146:71 147:9 162:45 185:2 190:15 202:54 234:3"
       ],
       [
        13,
        0,
        "100 0:49 3:17 4:100 5:9 9:41 15:17 20:29 28:41 34:52 59:37 65:19 73:33 106:1 127:3 128:33 133:3 144:37 146:52 147:9 162:62 202:56 210:5 218:47"
       ],
       [
        20,
        0,
        "100 0:36 3:63 5:23 9:39 15:36 30:24 35:28 40:15 49:10 59:8 61:31 71:91 73:8 88:28 91:8 100:31 113:1 130:8 144:50 146:12 180:63 190:28 199:34 201:17 234:36"
       ],
       [
        27,
        0,
        "100 0:80 4:100 5:5 9:13 15:46 34:39 40:22 43:17 49:18 59:36 61:47 65:48 73:51 94:11 100:20 106:15 113:2 144:71 147:7 162:31 190:32 197:19 202:8 234:20"
       ]
      ]
     ],
     [
      30,
      0,
      [
       [
        2,
        0,
        "100 0:76 3:48 5:23 40:19 44:23 52:14 54:29 59:32 61:51 65:28 73:46 76:25 80:16 83:18 86:5 88:14 100:48 104:23 111:4 142:80 144:8 146:51 159:16 180:23 198:9 202:9 210:9"
       ],
       [
        13,
        0,
        "100 0:68 3:5 5:31 20:55 34:44 40:39 44:24 52:32 54:26 65:47 73:52 80:18 86:41 88:9 111:13 133:5 142:54 144:22 146:30 159:22 180:31 185:8 198:7 201:25 202:8 210:19 234:4"
       ],
       [
        15,
        0,
        "100 0:51 5:21 15:20 20:48 30:23 34:7 40:6 44:24 59:35 61:77 65:29 73:70 79:13 81:10 83:14 84:26 86:29 88:21 100:9 142:73 144:50 146:2 179:26 180:37 202:15"
       ],
       [
        26,
        0,
        "100 0:50 3:45 5:46 15:10 30:15 34:20 35:33 52:12 54:37 61:46 65:52 73:35 80:35 89:20 95:2 103:26 104:13 113:20 133:22 142:66 144:64 162:1 180:29 185:11 190:6 202:33 218:12"
       ],
       [
        28,
        0,
        "100 0:77 5:22 34:68 44:2 52:13 54:56 61:16 65:48 67:3 73:48 80:18 81:11 86:51 88:4 89:11 100:71 111:4 113:29 128:28 142:70 146:67 170:11 185:18 201:15 210:10 262:1"
       ]
      ]
     ]
    ]
   ],
   [
    27,
    [
     [
      20,
      0,
      [
       [
        4,
        0,
        "100 0:79 5:16 12:4 13:83 18:29 27:16 33:70 40:87 68:45 75:12 76:33 79:16 83:54 86:45 88:20 98:29 104:8 127:12 180:20 188:25 190:54 214:4"
       ],
       [
        21,
        0,
        "100 0:100 13:100 18:100 40:100 54:100 68:100 86:100 155:100"
       ],
       [
        17,
        0,
        "100 0:48 12:18 13:81 14:33 18:77 34:3 35:18 40:74 59:18 68:37 75:44 83:11 86:55 98:22 130:25 144:14 147:3 151:51 158:3 159:25 178:14 180:48 190:18 203:25"
       ]
      ]
     ],
     [
      33,
      0,
      [
       [
        4,
        0,
        "100 4:100 9:14 12:48 14:36 18:29 34:58 40:68 59:19 61:14 79:21 86:48 97:31 104:39 121:12 137:16 188:68 192:12 197:17 217:51 234:14 243:63"
       ],
       [
        21,
        0,
        "100 4:100 9:13 12:41 14:4 18:72 40:76 65:4 73:16 86:45 97:1 98:26 119:27 134:10 148:41 159:58 188:72 192:27 197:23 217:37 234:4 243:95"
       ],
       [
        17,
        0,
        "100 4:100 9:35 12:35 14:21 18:63 40:64 59:49 76:29 79:21 86:24 97:27 98:8 119:36 144:27 148:7 159:64 163:46 190:4 203:35 217:35 243:50"
       ]
      ]
     ],
     [
      7,
      0,
      [
       [
        4,
        0,
        "100 0:95 4:74 5:4 27:25 34:70 40:82 59:4 79:16 83:25 84:4 86:54 98:20 104:45 111:3 121:29 142:17 188:61 190:33 202:6 203:11 234:9 236:4 243:69"
       ],
       [
        21,
        0,
        "100 0:88 4:85 13:11 14:11 18:77 40:92 62:3 86:88 89:11 98:22 119:7 121:14 130:3 142:3 155:14 159:85 188:77 190:11 192:11 197:3 243:88"
       ],
       [
        17,
        0,
        "100 0:100 4:100 18:43 34:43 40:100 59:50 79:6 86:75 98:56 121:12 144:43 159:56 162:25 190:25 243:50"
       ]
      ]
     ],
     [
      13,
      0,
      [
       [
        4,
        0,
        "100 0:65 4:95 5:8 12:26 13:4 18:43 27:4 34:56 40:100 59:34 68:39 86:60 104:39 110:4 180:4 188:60 217:34 234:39 243:56"
       ],
       [
        21,
        0,
        "100 0:75 4:100 12:25 18:100 40:100 65:25 68:12 72:12 86:75 147:25 159:75 188:87 192:12 217:25 243:75"
       ],
       [
        17,
        0,
        "100 0:66 4:84 12:33 13:6 18:82 34:17 40:95 51:6 54:8 59:82 64:15 68:46 84:8 86:91 97:15 104:2 134:4 144:33 147:33 159:33 192:2 203:4 217:4 243:11"
       ]
      ]
     ],
     [
      40,
      0,
      [
       [
        4,
        0,
        "100 0:66 12:33 18:40 24:13 33:20 34:6 40:100 59:20 68:6 76:40 79:20 83:33 86:46 89:33 99:13 110:33 122:33 188:80 217:20 243:80 244:20 250:13"
       ],
       [
        21,
        0,
        "100 0:63 12:36 18:89 40:100 71:13 73:50 86:31 89:36 98:10 119:10 144:13 151:26 155:23 158:36 162:5 188:76 190:18 243:86 245:63"
       ],
       [
        17,
        0,
        "100 0:82 12:17 18:89 40:79 45:5 51:20 59:38 64:7 68:12 75:12 76:48 86:38 89:17 98:10 121:10 136:20 144:51 151:17 159:25 190:41 203:20 243:35 244:61"
       ]
      ]
     ]
    ]
   ],
   [
    31,
    [
     [
      20,
      0,
      [
       [
        4,
        0,
        "100 0:100 3:100 13:100 33:100 40:100 76:100 99:100 176:100"
       ],
       [
        21,
        0,
        "100 0:78 3:42 12:21 13:100 18:36 24:15 30:36 40:100 67:21 73:57 83:57 98:47 122:26 151:21 155:26 158:10 159:5 180:21 188:52 192:26"
       ],
       [
        17,
        0,
        "100 0:71 3:50 9:17 12:10 13:100 18:25 30:50 34:21 40:75 54:35 75:78 83:28 98:75 122:3 130:7 151:17 159:32 162:21 180:28 190:14 203:25 217:10"
       ]
      ]
     ],
     [
      33,
      0,
      [
       [
        4,
        0,
        "100 3:100 4:100 12:100 18:100 62:100 134:100 188:100 242:100"
       ],
       [
        21,
        0,
        "100 3:63 4:100 9:10 12:89 18:59 30:30 40:37 45:58 73:10 97:11 98:28 119:9 134:15 136:36 159:10 188:1 190:25 192:73 197:62 234:36 241:5"
       ],
       [
        17,
        0,
        "100 3:34 4:100 9:10 12:78 18:10 30:66 40:90 65:22 79:22 86:28 97:76 98:14 119:24 148:12 159:22 163:4 190:28 192:68 203:10 242:78"
       ]
      ]
     ],
     [
      7,
      0,
      [
       [
        4,
        0,
        "100 0:95 3:90 4:90 9:4 13:9 18:27 33:9 34:22 40:68 79:22 81:4 83:9 98:13 104:50 110:9 121:40 134:4 136:22 188:54 192:45 202:31 241:9 242:54"
       ],
       [
        21,
        0,
        "100 0:100 3:45 4:100 18:51 30:29 40:61 45:35 86:16 99:3 104:45 121:19 136:38 159:35 188:22 190:38 192:38 202:38 234:38 241:25"
       ],
       [
        17,
        0,
        "100 0:76 3:63 4:100 9:23 18:18 30:36 40:65 59:23 97:13 98:52 104:15 121:44 134:10 147:23 159:39 162:36 190:2 192:36 203:34 242:76"
       ]
      ]
     ],
     [
      13,
      0,
      [
       [
        4,
        0,
        "100 0:90 3:72 4:81 12:9 13:18 18:45 32:9 34:45 40:100 51:9 64:18 65:18 73:18 76:18 104:54 188:90 217:9 219:9 241:27 242:36 245:9"
       ],
       [
        21,
        0,
        "100 0:78 3:60 4:82 10:14 12:21 13:17 18:89 30:10 38:3 40:78 54:17 65:21 71:17 73:39 97:3 104:7 134:17 147:21 159:53 188:64 192:17 202:17 234:17 241:28"
       ],
       [
        17,
        0,
        "100 0:61 3:80 4:90 12:38 13:9 18:80 30:19 40:87 52:9 59:30 64:9 65:17 76:27 97:19 134:12 143:38 159:41 162:1 192:58 203:12 217:6 242:41"
       ]
      ]
     ],
     [
      40,
      0,
      [
       [
        4,
        0,
        "100 0:36 3:94 9:15 12:47 18:47 33:52 40:78 71:42 73:5 76:5 77:5 79:36 89:63 97:52 134:5 176:31 188:26 192:42 202:21 242:57 245:5"
       ],
       [
        21,
        0,
        "100 0:50 3:66 10:33 12:50 18:100 38:16 40:50 71:33 73:16 89:50 130:33 151:50 156:16 176:16 188:33 192:50 202:16 203:16 234:33 241:33"
       ],
       [
        17,
        0,
        "100 0:82 3:80 9:7 10:34 12:10 18:42 30:19 34:38 40:92 51:56 64:5 71:65 76:19 79:42 86:11 98:57 147:17 151:17 159:10 163:3 176:39 205:7 244:3"
       ]
      ]
     ]
    ]
   ],
   [
    40,
    [
     [
      4,
      0,
      [
       [
        14,
        0,
        "100 0:42 3:78 12:58 18:62 27:2 33:37 40:93 59:49 64:2 68:35 77:21 79:35 83:1 88:16 89:58 97:13 110:21 136:7 188:51 197:7 214:4 243:41 244:20"
       ],
       [
        21,
        0,
        "100 0:14 3:92 9:7 12:78 18:78 33:21 40:50 62:14 68:7 71:7 77:7 89:85 97:21 134:42 176:7 188:42 192:50 197:7 202:28 217:7 243:92 245:7"
       ],
       [
        7,
        0,
        "100 0:40 3:100 9:18 18:13 34:59 40:56 50:20 89:59 98:13 104:52 112:20 122:27 134:25 188:56 192:22 197:13 202:29 243:100 252:20"
       ]
      ]
     ],
     [
      21,
      0,
      [
       [
        4,
        0,
        "100 0:14 3:92 9:7 12:78 18:78 33:21 40:50 62:14 68:7 71:7 77:7 89:85 97:21 134:42 176:7 188:42 192:50 197:7 202:28 217:7 243:92 245:7"
       ],
       [
        19,
        0,
        "100 0:25 3:34 12:61 18:59 30:40 38:13 40:82 66:11 73:26 86:38 89:75 97:36 104:3 134:3 151:34 155:25 162:26 179:13 188:59 202:3 243:100"
       ],
       [
        15,
        0,
        "100 0:100 3:28 18:57 30:42 38:23 40:76 65:4 71:9 73:71 98:42 146:14 155:42 162:4 176:38 188:57 223:14 243:85 244:47 245:14"
       ]
      ]
     ],
     [
      17,
      0,
      [
       [
        4,
        0,
        "100 0:50 3:100 12:50 18:33 34:50 40:100 50:50 76:50 89:50 97:33 98:33 119:16 192:50 243:100"
       ],
       [
        19,
        0,
        "100 0:66 3:66 12:33 18:66 30:33 40:66 51:33 59:33 76:66 89:33 98:33 130:33 144:33 151:33 162:33 205:33 243:66"
       ],
       [
        15,
        0,
        "100 0:100 3:33 18:33 30:66 38:33 40:66 59:33 73:33 76:66 98:66 144:33 176:33 190:33 243:66 245:66"
       ]
      ]
     ]
    ]
   ],
   [
    13,
    [
     [
      4,
      0,
      [
       [
        14,
        0,
        "100 0:78 3:100 4:66 12:22 18:64 28:16 34:36 40:86 54:26 59:18 64:34 68:44 80:18 88:8 111:20 142:14 188:56 197:14 242:18 243:30"
       ],
       [
        21,
        0,
        "100 0:78 3:89 4:71 12:21 13:28 18:65 32:16 33:17 38:21 40:60 64:10 65:10 66:7 68:41 73:7 104:34 134:18 180:21 188:39 192:39 202:18 217:2 241:3 243:58"
       ],
       [
        7,
        0,
        "100 0:100 3:100 4:100 34:100 40:100 104:100 188:100 243:100"
       ]
      ]
     ],
     [
      21,
      0,
      [
       [
        4,
        0,
        "100 0:78 3:89 4:71 12:21 13:28 18:65 32:16 33:17 38:21 40:60 64:10 65:10 66:7 68:41 73:7 104:34 134:18 180:21 188:39 192:39 202:18 217:2 241:3 243:58"
       ],
       [
        19,
        0,
        "100 0:66 3:50 4:91 12:33 18:41 30:50 40:100 54:8 65:25 72:8 73:25 84:8 86:16 97:8 104:50 116:8 147:25 151:8 188:91 217:8 243:75"
       ],
       [
        15,
        0,
        "100 0:72 3:60 4:100 9:28 18:72 30:28 40:72 65:40 68:8 72:20 73:24 97:20 107:8 146:12 147:28 188:44 192:56 202:28 217:8 243:60"
       ]
      ]
     ],
     [
      17,
      0,
      [
       [
        4,
        0,
        "100 0:100 3:100 4:66 18:66 35:33 38:33 54:33 59:33 64:33 68:33 76:33 104:33 128:66 192:33 243:66"
       ],
       [
        19,
        0,
        "100 0:63 3:81 4:81 12:36 13:18 18:45 30:18 40:90 51:18 59:63 64:18 73:9 76:36 97:27 104:27 116:36 134:9 144:45 162:18 203:9 243:18"
       ],
       [
        15,
        0,
        "100 0:71 3:68 4:100 5:15 9:13 18:65 30:31 34:2 40:86 59:44 65:23 68:28 76:36 86:7 97:18 144:39 147:28 192:55 203:13 217:10 243:31"
       ]
      ]
     ]
    ]
   ],
   [
    30,
    [
     [
      5,
      0,
      [
       [
        19,
        0,
        "100 0:33 3:33 13:66 14:66 49:66 70:66 88:33 98:33 102:66 121:100 130:66 136:33 146:33 197:33 203:66 222:33"
       ],
       [
        7,
        0,
        "100 0:22 3:33 9:11 13:66 14:66 43:33 49:44 60:33 79:33 88:22 89:77 99:33 102:66 118:55 121:44 136:33 141:22 157:55 203:66"
       ],
       [
        12,
        0,
        "100 0:20 3:20 13:60 14:80 49:80 60:100 70:20 79:20 89:60 102:100 121:100 130:40 136:40 141:20 146:20 216:80"
       ]
      ]
     ],
     [
      9,
      0,
      [
       [
        19,
        0,
        "100 0:66 12:33 13:100 30:33 49:66 56:100 88:33 89:33 98:66 103:33 121:66 127:66 130:33 201:33 222:66"
       ],
       [
        7,
        0,
        "100 0:37 9:37 13:62 30:37 49:25 56:50 60:50 79:37 88:37 89:62 102:100 121:62 136:37 141:25 150:25 157:12 188:50 203:50"
       ],
       [
        12,
        0,
        "100 0:20 12:80 13:60 49:80 56:100 60:100 70:20 79:20 89:60 102:100 118:80 121:20 130:40 136:40 141:20 146:20"
       ]
      ]
     ],
     [
      14,
      0,
      [
       [
        19,
        0,
        "100 12:7 13:50 14:92 30:7 49:42 56:100 65:7 67:14 70:71 88:57 89:28 98:100 121:92 127:57 136:42 146:50 197:42"
       ],
       [
        7,
        0,
        "100 0:7 3:7 13:23 14:92 49:38 56:92 60:53 79:61 89:84 98:100 118:46 121:53 130:7 136:76 141:15 146:15 157:46 180:7 197:46"
       ],
       [
        12,
        0,
        "100 14:100 18:40 25:60 49:20 56:100 60:80 70:100 79:40 88:40 118:40 121:20 130:60 136:40 146:60 157:20 197:20"
       ]
      ]
     ]
    ]
   ],
   [
    15,
    [
     [
      5,
      0,
      [
       [
        19,
        0,
        "100 0:33 3:33 4:33 13:33 14:66 30:33 67:33 70:33 76:33 79:66 89:33 98:33 102:66 118:66 127:33 136:66 155:66 203:66"
       ],
       [
        7,
        0,
        "100 0:100 3:100 4:100 13:50 30:75 34:25 43:50 49:25 60:50 79:50 99:50 102:50 136:50 200:25 201:25"
       ],
       [
        12,
        0,
        "100 0:66 3:77 4:55 5:11 13:11 14:22 18:11 30:55 60:100 67:44 70:33 73:22 79:88 102:77 118:33 136:88 141:11 155:44"
       ]
      ]
     ],
     [
      9,
      0,
      [
       [
        19,
        0,
        "100 0:85 4:85 5:14 13:57 30:85 56:100 67:14 70:14 72:28 76:42 79:42 98:57 102:28 118:14 127:57 136:42 155:14 201:42"
       ],
       [
        7,
        0,
        "100 0:100 4:100 13:50 30:75 34:25 43:50 49:25 56:75 60:75 79:50 98:50 103:50 136:50 188:25 203:25"
       ],
       [
        12,
        0,
        "100 0:60 4:60 5:20 9:10 13:20 30:60 39:10 56:100 60:90 67:40 70:40 72:20 79:80 102:80 118:40 136:80 155:40"
       ]
      ]
     ],
     [
      14,
      0,
      [
       [
        19,
        0,
        "100 0:50 3:50 4:50 13:50 14:50 30:50 56:50 59:50 67:50 70:50 79:50 98:100 118:50 127:100 155:50"
       ],
       [
        7,
        0,
        "100 14:100 56:100 60:100 79:100 89:100 98:100 118:100 136:100 155:100"
       ],
       [
        12,
        0,
        "100 0:14 13:42 14:85 18:100 56:85 60:100 70:85 79:57 84:14 88:42 130:57 136:42 155:100 185:14 216:14"
       ]
      ]
     ]
    ]
   ],
   [
    33,
    [
     [
      5,
      0,
      [
       [
        19,
        0,
        "100 4:100 14:100 49:33 72:16 76:33 79:33 98:50 103:50 121:100 136:100 146:66 197:50 203:50 216:50"
       ],
       [
        7,
        0,
        "100 4:85 13:44 14:100 23:7 43:37 49:29 60:18 79:55 88:14 99:18 102:55 107:18 118:77 121:22 136:48 141:14 151:7 157:62 203:81"
       ],
       [
        12,
        0,
        "100 4:80 13:40 14:100 49:60 60:100 79:40 102:100 121:100 130:20 136:60 141:20 146:20 155:20 216:100"
       ]
      ]
     ],
     [
      9,
      0,
      [
       [
        19,
        0,
        "100 4:100 12:87 30:12 49:25 56:87 59:12 76:12 79:50 98:12 103:87 118:87 127:12 136:87 146:50 150:12 201:75 203:12"
       ],
       [
        7,
        0,
        "100 4:100 9:50 13:50 49:50 56:50 60:50 79:50 102:100 118:50 121:50 136:50 150:50 188:50 203:50"
       ],
       [
        12,
        0,
        "100 4:80 12:100 13:40 49:60 56:100 60:100 79:40 102:100 118:100 130:20 136:60 141:20 146:20 155:20"
       ]
      ]
     ],
     [
      14,
      0,
      [
       [
        19,
        0,
        "100 4:100 12:50 14:50 49:50 56:100 65:50 79:50 98:100 118:50 121:50 127:50 137:50 146:50 197:50"
       ],
       [
        7,
        0,
        "100 4:80 13:20 14:100 49:20 56:100 60:60 79:60 88:20 98:100 118:40 121:60 136:80 141:20 146:20 155:20 157:40 197:40"
       ],
       [
        12,
        0,
        "100 3:7 4:30 12:76 14:23 18:92 25:7 54:7 56:92 60:100 67:23 79:69 84:69 88:30 121:7 130:7 136:92 146:30 155:69"
       ]
      ]
     ]
    ]
   ],
   [
    11,
    [
     [
      5,
      0,
      [
       [
        19,
        0,
        "100 3:25 5:25 13:75 14:75 73:50 76:50 79:25 89:100 98:75 121:100 127:75 136:25 155:100 203:25"
       ],
       [
        7,
        0,
        "100 3:33 4:11 9:33 13:22 14:66 26:11 34:22 79:77 89:88 102:88 121:77 136:66 155:88 157:11 200:33 203:66"
       ],
       [
        12,
        0,
        "100 3:50 12:50 14:50 18:50 60:100 73:50 79:100 89:100 102:50 121:50 136:100 155:100"
       ]
      ]
     ],
     [
      9,
      0,
      [
       [
        19,
        0,
        "100 13:100 39:100 56:100 76:100 89:100 98:100 121:100 155:100"
       ],
       [
        7,
        0,
        "100 56:50 60:50 79:100 89:100 98:50 103:50 121:100 136:100 156:100 192:50 203:50"
       ],
       [
        12,
        0,
        "100 4:16 5:16 12:50 13:16 30:33 56:100 60:100 70:16 72:33 79:83 89:66 92:16 102:66 121:50 130:16 136:83 155:66"
       ]
      ]
     ],
     [
      14,
      0,
      [
       [
        19,
        0,
        "100 3:41 4:25 5:16 12:25 13:50 14:58 30:25 56:41 59:33 67:25 70:50 79:50 89:25 98:83 121:75 127:83 136:16 155:75 180:25 203:16"
       ],
       [
        7,
        0,
        "100 14:100 56:100 60:100 79:100 89:100 98:100 121:100 136:100 155:100"
       ],
       [
        12,
        0,
        "100 13:50 14:100 18:50 27:50 49:50 56:100 60:100 70:100 79:50 121:50 130:100 155:50"
       ]
      ]
     ]
    ]
   ],
   [
    0,
    "100 0:100 3:100 69:100 77:100 88:100 96:100 118:100 133:100 151:100 185:100 197:100"
   ]
  ]
 ],
 [
  4,
  12,
  3,
  [
   [
    39,
    [
     [
      6,
      0,
      [
       [
        21,
        0,
        "1000 0:501 1:395 3:769 4:687 5:105 10:3 11:33 12:44 13:240 14:312 15:20 29:336 33:30 42:116 43:268 45:19 46:93 66:585 69:98 71:176 74:174 75:137 77:267 78:146 81:236 83:192 91:73 93:174 107:53 109:192 115:148 119:84 134:86 138:76 153:74 154:124 173:154 182:230 205:25 206:154 244:192 249:54 256:132"
       ],
       [
        14,
        0,
        "1000 0:487 1:221 3:806 4:763 5:57 10:177 11:151 13:512 14:125 15:249 18:226 43:338 47:219 48:199 49:193 51:30 66:440 69:215 75:236 77:218 78:7 80:336 83:12 98:111 118:113 119:132 130:10 134:185 136:100 138:6 159:190 162:7 173:55 174:19 175:44 182:193 209:187 243:269 244:123 249:3 289:47"
       ],
       [
        7,
        0,
        "1000 0:667 1:219 3:830 4:793 5:60 10:176 13:332 14:94 15:60 18:90 29:200 31:114 42:402 43:317 45:90 47:206 49:77 51:55 57:55 63:6 66:444 80:141 81:162 83:336 86:51 87:77 90:59 91:333 93:146 95:46 109:242 113:41 115:223 126:62 134:201 138:114 168:6 175:144 182:67 209:249 275:63"
       ],
       [
        34,
        0,
        "1000 0:309 1:484 3:779 4:810 10:439 11:250 13:588 19:73 28:10 29:82 39:278 46:223 47:16 48:36 57:45 63:52 64:3 66:210 69:25 73:574 79:4 81:453 82:173 91:190 93:110 95:22 100:101 109:321 112:120 134:132 138:216 151:54 155:9 159:94 161:78 174:145 182:152 209:96 237:5 243:105 244:39 273:92 287:4 290:80"
       ],
       [
        27,
        0,
        "1000 0:593 1:561 3:913 4:801 10:368 14:37 26:174 27:71 31:98 42:214 43:181 46:96 49:72 57:86 66:293 69:243 73:365 75:58 77:78 78:5 80:262 81:387 87:86 91:319 92:126 93:139 100:53 109:134 118:58 130:29 134:293 138:16 154:42 165:169 173:70 209:251 239:68 240:39 244:176 264:47"
       ],
       [
        41,
        0,
        "1000 0:483 1:394 3:745 4:842 5:4 10:512 13:448 18:279 24:94 28:29 29:91 31:78 39:296 42:242 44:55 46:192 47:43 49:107 57:34 73:520 75:68 77:111 81:567 91:236 92:99 93:89 109:226 138:125 159:10 173:129 174:10 182:125 185:95 208:138 209:94 237:89 239:68 244:97 247:18 249:136 273:85 289:14"
       ]
      ]
     ],
     [
      19,
      0,
      [
       [
        21,
        0,
        "10000 0:6789 2:6196 3:6918 4:8341 5:447 11:2762 13:3106 15:1682 18:875 24:906 29:923 42:1565 46:247 60:728 64:1658 66:3492 67:51 69:1725 71:694 74:103 75:1555 77:317 81:2879 82:358 91:589 92:2390 93:103 109:2962 112:643 115:2239 119:243 129:322 145:3429 153:1697 155:1624 173:2309 177:1767 182:2353 247:288 248:282 249:1815 252:771"
       ],
       [
        14,
        0,
        "1000 0:583 1:291 2:204 3:791 4:794 5:78 8:157 11:280 13:416 14:57 15:100 18:5 19:188 22:115 24:106 38:186 48:165 49:165 58:42 64:58 66:371 67:42 69:348 75:205 78:77 80:299 81:252 98:49 109:103 119:9 136:208 145:263 176:172 182:165 208:39 209:322 213:39 222:105 248:90 249:74"
       ],
       [
        7,
        0,
        "1000 0:706 2:315 3:849 4:794 5:78 8:68 12:7 13:293 14:165 15:125 18:231 22:169 29:98 42:390 46:58 47:20 48:141 49:230 54:139 60:11 64:39 66:328 78:3 80:172 81:235 89:205 91:215 92:202 112:36 113:106 115:251 129:36 134:42 136:39 138:110 147:416 162:3 176:94 209:481 222:134 223:29 280:41 290:11"
       ],
       [
        34,
        0,
        "1000 0:394 1:213 2:433 3:776 4:619 5:160 8:230 11:294 13:488 14:150 29:115 44:176 46:43 47:33 57:40 60:183 64:230 66:347 67:18 73:480 74:117 75:101 81:204 82:157 87:38 90:123 91:91 93:27 109:233 112:159 116:129 118:103 134:13 136:7 138:216 145:191 147:26 154:139 155:21 176:160 209:198 222:98 248:6 273:127"
       ],
       [
        27,
        0,
        "1000 0:756 1:287 2:377 3:709 4:801 5:92 8:25 14:150 15:45 27:241 37:19 42:287 44:20 54:76 57:80 60:132 66:372 67:62 69:459 73:227 75:83 78:42 80:189 81:305 86:46 87:115 91:125 92:69 93:115 109:135 115:197 129:167 136:40 138:81 145:264 154:48 173:168 209:336 222:83 239:1 247:66 264:161 273:84"
       ],
       [
        41,
        0,
        "1000 0:631 1:104 2:530 3:733 4:529 5:319 13:368 14:48 15:136 19:132 22:6 24:120 36:14 37:77 38:227 42:207 47:83 49:108 56:5 57:32 60:227 62:1 64:421 67:22 73:583 75:262 80:13 81:371 87:90 91:208 92:48 93:208 109:179 136:41 138:53 145:38 154:192 173:172 194:101 209:210 222:88 247:153 290:75"
       ]
      ]
     ],
     [
      13,
      0,
      [
       [
        21,
        0,
        "1000 0:729 1:203 2:279 3:924 4:557 5:137 11:133 13:195 15:122 18:86 24:242 29:66 38:52 42:203 43:20 52:151 64:253 66:314 67:32 69:178 71:75 75:328 77:274 81:274 83:171 91:89 92:133 93:113 100:56 101:57 107:18 115:189 129:222 142:14 145:382 169:75 182:75 205:48 206:308 224:14 244:256 257:28"
       ],
       [
        14,
        0,
        "10000 0:4218 1:2161 2:2674 3:8069 4:5901 5:2462 8:136 10:1589 11:1729 13:5781 15:1291 19:734 22:1719 31:1789 38:2632 47:1494 51:246 52:187 63:63 66:2759 69:953 75:2890 78:948 81:300 83:3046 86:721 93:1208 95:559 98:2754 104:420 126:1208 129:779 138:147 146:1208 147:2569 176:2456 182:1370 208:405 209:3811 233:1536 243:2427 245:463 289:250"
       ],
       [
        7,
        0,
        "1000 0:615 1:87 2:296 3:927 4:871 5:113 6:87 10:251 12:19 13:384 18:375 31:145 38:40 42:443 43:150 45:4 47:128 50:1 51:72 63:54 66:278 78:23 81:286 83:239 91:320 93:128 95:17 115:235 119:114 126:72 129:93 146:14 147:175 168:56 175:258 209:415 223:208 224:83 282:54"
       ],
       [
        34,
        0,
        "1000 0:469 1:452 2:289 3:856 4:714 5:98 8:106 10:205 11:226 13:511 18:117 37:119 43:10 57:143 63:148 64:20 66:238 67:74 73:274 75:85 81:201 82:158 83:350 91:267 93:113 100:18 101:57 115:263 118:67 138:140 147:225 161:85 168:37 170:2 176:218 209:243 222:110 223:25 224:49 244:238 257:59 261:9 264:106"
       ],
       [
        27,
        0,
        "100 0:69 1:13 2:41 3:93 4:85 5:10 10:19 15:27 26:30 31:11 38:5 42:22 43:6 47:6 50:20 66:30 69:35 73:28 75:10 78:25 81:23 86:6 91:13 92:15 93:4 101:4 115:17 129:5 138:1 145:11 147:13 165:4 170:4 174:4 182:6 209:43 222:13 223:5 224:4 244:7 264:17"
       ],
       [
        41,
        0,
        "100 0:47 1:23 2:35 3:87 4:75 5:22 8:4 10:29 13:52 15:6 18:17 24:25 31:14 37:4 38:17 42:16 43:11 44:5 46:9 47:8 51:10 57:4 64:24 67:12 73:53 75:24 78:15 81:32 91:22 119:3 138:2 145:9 174:9 176:3 182:8 205:7 209:25 222:16 244:14 245:8 289:3 290:2"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        21,
        0,
        "1000 0:407 1:349 2:333 3:757 4:455 8:92 11:332 13:355 14:260 15:69 18:82 24:111 29:17 38:109 42:35 51:127 57:26 60:186 66:263 67:242 71:215 75:317 77:110 81:227 83:328 89:35 92:141 93:128 98:92 100:191 107:15 109:258 115:50 129:132 153:343 173:39 177:135 190:29 206:358 226:26 227:62 243:122 252:11 302:63"
       ],
       [
        14,
        0,
        "1000 0:270 1:448 2:108 3:709 4:750 5:227 7:166 8:104 11:269 13:563 14:232 21:97 26:99 38:280 49:97 50:110 51:40 54:101 58:74 60:86 66:314 67:175 75:249 77:97 80:284 82:66 83:436 86:17 92:22 107:66 109:9 134:185 136:93 176:194 209:423 226:164 233:7 244:284 247:97 281:10 282:17 302:51"
       ],
       [
        7,
        0,
        "1000 0:448 1:202 2:317 3:938 4:669 5:43 7:150 10:219 13:502 14:287 15:90 18:119 19:19 26:38 34:181 38:35 41:30 42:407 49:212 50:158 51:61 66:218 80:32 81:293 82:265 83:91 89:235 92:63 94:31 100:11 112:61 114:6 115:418 134:68 156:84 174:47 205:65 209:495 223:158 224:137 226:104 227:95 282:30 289:18"
       ],
       [
        34,
        0,
        "1000 0:202 1:573 2:171 3:797 4:794 5:55 6:123 8:171 10:314 11:417 13:601 14:9 26:57 52:74 57:202 66:104 67:160 73:388 81:321 83:281 89:31 93:71 100:138 101:35 109:231 112:41 115:37 134:254 153:102 155:27 170:21 176:159 205:169 209:209 216:106 222:111 223:53 227:102 252:177 264:16 273:225 301:2"
       ],
       [
        27,
        0,
        "1000 0:393 1:56 2:392 3:783 4:831 6:57 8:282 10:266 11:334 14:6 15:267 26:322 42:218 44:3 50:171 51:136 57:120 60:8 66:222 67:100 73:548 74:89 75:4 81:274 82:23 86:92 89:60 92:410 96:87 101:13 107:62 109:266 117:23 129:87 134:133 153:113 165:99 170:56 177:96 200:43 209:242 227:79 256:23 273:209"
       ],
       [
        41,
        0,
        "100 0:38 1:31 2:34 3:71 4:82 5:2 8:25 10:41 13:56 14:17 18:27 23:1 24:21 26:2 38:5 42:20 44:2 49:23 50:1 52:1 57:25 67:22 73:48 75:17 80:4 81:50 83:10 92:14 96:2 109:12 136:4 153:13 173:7 206:9 209:22 224:10 243:7 244:4 252:15 257:5 289:3"
       ]
      ]
     ],
     [
      25,
      0,
      [
       [
        6,
        0,
        "100 0:50 1:58 3:87 4:84 10:16 11:18 13:49 14:15 19:5 24:5 42:12 43:28 46:11 48:7 49:19 60:4 66:41 71:7 73:21 75:15 78:10 80:37 81:13 83:19 91:36 112:5 115:10 118:14 130:3 134:20 138:12 182:8 197:7 209:21 243:5 244:24 248:1 257:5 290:3"
       ],
       [
        19,
        0,
        "1000 0:635 1:318 2:316 3:794 4:719 8:179 11:254 13:364 14:110 19:115 24:213 25:75 42:120 44:82 46:5 48:37 49:96 60:205 64:170 66:242 73:235 75:238 78:149 80:131 81:359 90:34 91:270 112:82 114:106 115:36 119:44 127:7 129:134 136:115 145:189 154:109 173:90 208:138 209:241 223:179 249:123 264:148"
       ],
       [
        26,
        0,
        "100 0:47 1:25 2:21 3:96 4:71 8:40 10:35 11:17 13:41 15:6 24:25 25:14 31:10 39:27 49:16 52:8 60:3 64:28 66:15 71:3 73:34 75:25 80:26 81:51 90:2 91:15 114:17 118:4 120:5 129:28 136:3 140:3 197:2 198:5 206:9 223:6 226:3 264:18"
       ],
       [
        13,
        0,
        "100 0:63 1:31 2:32 3:97 4:90 8:6 10:27 11:9 13:36 15:8 19:5 24:13 25:9 31:4 37:9 42:14 50:16 52:4 64:9 66:21 72:17 73:41 75:9 78:24 81:33 83:8 91:13 115:12 118:19 129:15 138:2 147:27 159:2 182:2 208:3 209:36 223:9 244:20 264:1 289:18"
       ],
       [
        32,
        0,
        "100 0:31 1:36 2:35 3:82 4:84 7:16 8:18 10:37 11:15 13:55 14:15 15:4 24:32 26:3 42:21 44:3 49:1 50:8 51:11 60:1 66:8 67:17 71:14 72:2 73:31 75:13 78:1 81:40 83:3 89:1 96:2 97:6 114:23 134:23 173:6 205:6 209:45 226:12 243:22 273:18 282:6"
       ],
       [
        45,
        0,
        "100 0:57 1:18 2:55 3:84 4:87 8:25 10:9 11:33 19:15 26:1 27:33 37:8 39:37 43:6 49:6 50:2 51:4 60:12 64:12 66:10 67:7 72:28 73:12 75:6 80:10 81:34 87:6 91:27 93:6 114:6 115:25 134:10 147:2 173:11 182:3 198:8 209:42 243:16 249:2 289:20 290:13"
       ],
       [
        38,
        0,
        "100 0:33 1:10 2:49 3:81 4:64 8:48 10:35 11:7 13:41 14:23 21:11 24:10 25:6 26:12 37:2 39:3 42:24 44:11 48:4 52:18 62:3 66:31 71:6 72:13 73:27 75:27 80:23 83:11 91:10 95:5 96:8 98:7 118:31 119:11 127:5 134:29 162:11 173:6 201:3 208:24 256:18 275:1"
       ]
      ]
     ],
     [
      45,
      0,
      [
       [
        21,
        0,
        "1000 0:526 1:243 2:395 3:820 4:531 8:224 11:353 14:119 18:25 19:84 21:70 27:152 29:61 33:21 38:33 39:156 43:131 52:190 64:174 66:163 67:136 69:29 71:179 74:110 75:255 77:106 81:389 83:109 91:119 92:398 93:121 100:24 101:78 109:248 112:42 114:133 134:98 145:209 173:108 182:179 201:92 206:390 239:71"
       ],
       [
        14,
        0,
        "1000 0:482 1:216 2:135 3:838 4:807 5:17 8:436 10:212 11:183 14:103 18:205 21:131 26:211 27:216 31:56 34:38 38:126 48:89 49:317 52:240 60:45 66:226 69:387 75:192 80:229 81:387 83:157 92:54 134:172 135:29 140:14 145:220 182:115 208:130 209:269 222:80 240:89 248:147 289:107 290:13"
       ],
       [
        7,
        0,
        "1000 0:717 1:285 2:214 3:932 4:714 8:149 10:282 26:146 29:152 31:93 34:122 38:265 39:62 49:227 51:67 57:13 60:38 66:211 80:231 81:262 82:17 83:267 91:341 92:107 93:285 100:135 101:149 112:67 114:273 115:40 118:177 119:9 134:130 147:238 176:52 182:15 205:58 206:20 209:359 222:133 275:6 287:61 290:54"
       ],
       [
        34,
        0,
        "1000 0:447 1:283 2:318 3:890 4:550 5:28 8:343 10:183 11:339 22:84 26:205 29:93 34:69 37:137 39:236 47:174 52:73 60:109 64:264 66:99 73:358 74:127 75:128 81:433 82:72 87:53 91:130 93:199 100:130 101:9 109:129 112:56 114:169 120:42 134:125 135:109 176:55 209:342 222:79 228:120 239:45 287:26 289:137 290:109"
       ],
       [
        27,
        0,
        "100 0:48 1:33 2:38 3:91 4:89 8:15 10:31 11:19 26:27 27:3 31:8 38:19 39:16 41:7 49:19 51:3 60:1 66:21 69:26 73:26 74:9 80:15 81:45 91:33 92:16 93:6 109:19 115:13 118:1 134:19 145:6 173:5 182:5 207:8 209:30 222:2 223:13 227:3 239:9 257:8"
       ],
       [
        41,
        0,
        "100 0:69 1:23 2:30 3:75 4:50 7:12 8:17 10:30 18:37 22:3 23:21 26:15 29:6 31:1 34:1 37:15 38:2 39:15 41:13 49:9 51:1 52:5 57:1 60:5 62:11 64:26 73:57 75:16 80:12 81:56 87:13 91:21 92:14 93:12 101:8 173:23 182:5 209:19 227:21 239:15 248:3 257:7 289:3 290:5"
       ]
      ]
     ],
     [
      38,
      0,
      [
       [
        21,
        0,
        "1000 0:520 1:193 2:556 3:690 4:631 5:57 10:98 11:145 13:400 14:178 18:199 21:13 22:2 24:32 26:79 37:105 39:140 42:312 48:72 53:69 64:48 66:487 69:183 71:121 75:229 77:213 83:156 89:137 91:65 98:141 115:241 117:1 119:178 138:36 153:248 173:178 182:239 206:57 224:276 226:61 232:1 247:117 252:8 257:191"
       ],
       [
        14,
        0,
        "1000 0:407 1:397 2:157 3:879 4:573 8:139 10:349 11:243 13:570 15:112 18:123 22:335 26:22 31:11 38:146 39:173 44:29 48:193 52:71 63:112 66:407 67:29 69:239 75:426 78:51 83:41 95:79 98:90 119:7 129:19 134:57 136:120 174:161 182:41 209:90 213:144 224:330 226:33 247:90 275:556"
       ],
       [
        7,
        0,
        "1000 0:503 1:159 2:369 3:917 4:788 5:189 6:96 10:125 13:494 14:182 18:66 26:2 31:239 37:36 38:97 39:135 42:473 47:211 57:44 66:426 80:91 83:283 89:171 91:198 93:38 112:82 114:72 115:172 118:16 119:198 126:38 127:2 134:165 170:29 171:53 174:176 182:38 208:136 209:229 223:38 224:214 226:147 275:44"
       ],
       [
        34,
        0,
        "1000 0:405 1:309 2:363 3:646 4:862 5:10 6:87 8:134 10:340 11:208 13:411 14:35 18:79 39:173 44:174 47:116 48:74 52:52 57:179 64:8 66:371 67:42 69:57 73:517 82:20 83:62 91:171 93:137 95:13 96:102 112:311 118:289 134:31 138:216 153:120 174:84 182:58 207:41 224:371 232:137 239:69 240:10 272:111 273:113"
       ],
       [
        27,
        0,
        "1000 0:661 1:358 2:341 3:745 4:679 5:81 8:77 10:126 14:130 26:304 37:66 38:52 39:121 42:234 44:39 47:30 57:205 66:480 67:44 69:286 73:324 75:202 78:155 80:439 86:9 87:14 91:254 92:82 93:117 96:34 101:103 118:107 119:147 129:156 136:142 153:48 170:76 173:35 182:15 207:172 224:260 256:186 273:32"
       ],
       [
        41,
        0,
        "1000 0:505 1:219 2:431 3:648 4:679 5:194 6:65 8:24 10:300 13:424 18:280 22:45 37:84 39:322 42:266 48:14 52:183 57:265 63:167 64:7 67:136 73:473 75:206 78:212 80:222 87:26 91:112 93:43 98:145 118:143 119:116 136:69 153:17 173:152 185:85 201:70 207:103 222:258 232:86 247:85 252:43 256:103 273:32 289:90"
       ]
      ]
     ]
    ]
   ],
   [
    37,
    [
     [
      6,
      0,
      [
       [
        8,
        0,
        "1000 0:518 1:188 3:854 4:854 5:71 10:267 11:141 13:481 15:152 29:188 34:161 42:234 43:292 49:52 50:272 52:92 60:145 65:23 66:186 68:137 69:69 72:51 73:388 86:68 88:121 93:121 98:76 110:237 115:116 118:54 119:102 125:75 133:193 134:115 154:132 173:145 174:60 197:166 207:210 249:1 254:210"
       ],
       [
        9,
        0,
        "1000 0:796 1:53 3:879 4:834 5:43 10:51 11:108 15:365 19:138 26:188 29:188 42:85 43:257 49:62 50:381 57:120 64:165 65:150 66:404 72:58 73:300 74:14 80:294 81:169 82:165 83:8 110:16 112:120 116:14 118:58 133:56 134:85 138:112 153:238 163:75 166:170 172:8 174:59 207:107 244:112 254:406 274:116"
       ],
       [
        34,
        0,
        "1000 0:456 1:498 3:666 4:785 5:50 10:401 11:90 13:529 28:65 39:229 44:129 46:197 57:63 65:162 66:240 69:98 73:615 81:513 82:213 85:163 86:94 88:33 93:47 95:106 100:13 110:224 112:208 118:4 125:12 133:131 138:286 140:18 151:125 155:12 161:4 163:75 172:47 174:115 207:131 244:45 254:149 290:33"
       ],
       [
        42,
        0,
        "1000 0:591 1:408 3:836 4:808 10:408 13:319 15:29 19:227 28:37 29:5 31:28 34:19 39:165 42:342 43:53 47:60 49:300 50:20 57:131 66:460 69:337 72:122 81:294 83:267 85:32 86:32 88:191 93:84 98:70 110:148 116:106 118:79 133:78 138:163 163:166 239:88 243:4 244:18 254:46 260:124 261:131 264:126 274:114 276:96"
       ],
       [
        17,
        0,
        "1000 0:564 1:416 3:991 4:867 5:56 10:379 13:435 15:153 18:32 29:248 39:30 43:289 50:135 51:8 57:8 66:228 69:339 72:280 73:227 80:41 81:451 88:132 92:92 98:127 110:90 112:2 115:225 119:22 133:149 150:4 154:106 163:192 202:132 206:132 207:119 244:25 254:111 260:16 274:171 275:143"
       ],
       [
        25,
        0,
        "1000 0:566 1:470 3:773 4:966 10:316 11:116 13:433 15:46 19:16 22:6 25:25 31:144 42:92 43:182 49:167 52:10 64:33 66:483 68:145 71:217 72:31 73:390 78:77 80:224 81:319 83:23 85:226 88:33 93:33 111:224 118:109 119:99 134:109 138:212 153:207 163:337 172:13 207:166 243:88 244:7 257:1 274:18 288:41 290:8"
       ]
      ]
     ],
     [
      19,
      0,
      [
       [
        21,
        0,
        "1000 0:823 1:121 2:539 3:717 4:717 5:137 11:38 13:176 15:30 18:10 24:99 29:170 42:399 60:282 64:172 65:53 66:388 69:366 76:205 77:101 81:268 88:228 93:126 110:106 114:112 115:381 129:62 138:63 145:264 147:26 153:156 163:70 166:20 170:3 173:10 202:102 215:106 249:282 255:106"
       ],
       [
        14,
        0,
        "1000 0:650 1:191 2:117 3:709 4:848 5:104 6:152 11:245 13:346 15:211 18:139 24:155 38:56 54:139 60:151 64:10 65:64 66:354 67:109 68:287 69:198 80:405 81:16 88:14 110:42 119:113 127:42 133:62 134:73 136:205 145:387 163:87 166:287 175:122 176:194 202:44 207:235 215:108 223:66 233:85 237:29 240:2 249:151"
       ],
       [
        7,
        0,
        "1000 0:756 2:453 3:849 4:714 5:208 8:78 12:34 13:243 22:84 34:198 35:69 38:10 42:397 47:63 49:115 59:75 60:75 64:199 66:364 80:6 81:158 88:285 92:244 93:72 104:63 110:18 111:116 114:118 115:286 117:67 119:35 133:132 138:83 147:383 150:12 154:116 163:145 166:49 176:173 207:285 215:73 274:88 290:75"
       ],
       [
        34,
        0,
        "1000 0:559 1:413 2:291 3:836 4:642 5:279 8:188 11:160 13:440 15:11 22:31 47:34 57:56 58:39 60:67 64:357 65:133 66:104 67:163 73:430 81:451 82:222 88:223 93:79 110:102 115:138 116:21 129:90 133:31 134:123 138:37 147:115 153:73 154:196 172:126 174:36 176:6 202:122 207:116 223:149 254:34 260:225 264:149 290:67"
       ],
       [
        27,
        0,
        "100 0:91 1:18 2:43 3:70 4:82 5:8 8:1 15:24 22:3 24:4 27:8 42:21 49:16 57:15 60:13 66:32 67:15 68:11 69:31 73:37 80:9 81:27 86:13 88:17 92:22 93:2 110:7 115:26 129:5 138:8 147:30 153:4 172:16 202:15 207:22 215:3 233:4 254:14 274:14"
       ],
       [
        41,
        0,
        "100 0:64 1:26 2:37 3:78 4:66 5:35 8:15 13:35 19:16 38:10 42:13 47:2 49:23 57:5 60:16 64:33 65:12 67:19 68:3 73:60 76:2 77:2 80:8 81:38 88:12 92:30 115:9 119:10 138:18 145:17 153:14 154:2 163:9 193:8 202:21 207:2 246:14 249:2 255:13 264:3"
       ]
      ]
     ],
     [
      13,
      0,
      [
       [
        18,
        0,
        "1000 0:944 2:255 3:588 4:815 5:8 10:46 15:384 18:256 34:102 37:94 42:243 48:24 50:5 51:341 52:96 54:183 57:50 60:27 64:30 65:158 67:234 68:226 69:371 72:45 73:357 78:280 81:153 83:53 85:121 100:26 115:145 117:26 125:177 147:277 166:232 170:44 181:22 190:6 205:73 206:83 207:317 215:83 226:55"
       ],
       [
        16,
        0,
        "1000 0:548 1:400 3:743 4:766 5:133 8:82 10:277 11:39 13:451 15:84 18:112 31:136 37:134 38:66 51:150 57:117 60:3 65:233 66:234 67:80 72:84 73:383 77:242 78:223 81:416 95:135 104:60 115:69 125:139 129:197 138:7 145:231 166:117 170:98 175:35 206:132 223:205 243:2 244:160 254:107 260:184 261:37"
       ],
       [
        1,
        0,
        "1000 0:687 2:199 3:841 4:793 8:151 10:206 11:74 12:30 13:312 29:196 31:237 38:52 42:4 43:214 44:78 45:80 50:1 52:67 57:80 60:3 65:201 66:341 72:222 73:442 78:177 81:287 85:69 92:289 129:244 138:121 145:343 150:155 170:37 174:173 180:5 207:160 215:8 237:5 245:80 255:51 256:111 257:11 276:224"
       ],
       [
        34,
        0,
        "1000 0:566 1:216 2:331 3:742 4:735 5:22 8:201 10:381 11:29 13:433 15:89 18:287 22:150 37:52 43:220 44:92 45:12 52:13 57:23 65:228 66:89 67:143 69:96 73:488 81:476 82:113 83:37 85:233 93:35 118:92 125:114 126:26 129:72 138:2 155:125 163:28 170:255 176:69 207:276 211:9 223:80 226:109 254:361 260:24"
       ],
       [
        17,
        0,
        "1000 0:585 2:469 3:935 4:905 5:102 6:134 10:311 13:414 15:260 18:175 37:86 38:75 43:159 45:11 50:245 51:35 66:238 69:259 72:306 73:208 79:28 81:252 85:35 92:148 98:65 104:94 115:302 125:64 145:217 161:65 163:133 166:103 180:28 207:421 223:16 244:52 255:173 288:8"
       ],
       [
        35,
        0,
        "1000 0:642 1:160 2:293 3:861 4:803 8:226 10:208 11:127 12:21 13:357 15:259 18:85 19:60 22:8 31:140 37:283 44:21 45:102 50:71 51:138 52:106 65:147 66:186 69:151 72:243 78:63 81:324 82:188 85:138 92:62 115:308 123:57 124:59 160:49 175:83 176:44 207:457 215:196 244:29 254:335 264:54 265:58 276:7"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        21,
        0,
        "1000 0:637 1:225 2:417 3:572 4:665 10:84 11:278 13:278 15:124 18:34 24:178 29:86 38:1 42:148 51:159 57:228 60:198 66:343 67:95 71:74 76:268 77:214 81:116 83:251 88:308 92:46 93:84 98:52 100:16 111:140 115:296 129:112 143:67 150:188 152:94 153:150 192:9 205:79 206:55 226:124 227:182 241:67 244:186 249:123"
       ],
       [
        14,
        0,
        "1000 0:396 1:597 2:2 3:601 4:880 5:228 6:113 10:161 11:213 13:603 24:61 38:224 51:67 57:167 58:109 60:119 66:185 67:277 76:295 77:96 80:410 83:376 88:115 90:4 124:101 133:267 134:119 136:12 143:64 163:101 176:231 207:256 215:119 223:148 227:50 233:12 244:241 249:19 281:2 302:10"
       ],
       [
        7,
        0,
        "1000 0:506 1:120 2:398 3:844 4:811 5:188 7:171 10:305 13:493 15:42 24:185 34:121 38:10 42:379 44:6 49:191 51:70 56:41 60:82 66:184 81:212 82:23 83:309 85:31 88:188 92:105 110:6 111:33 112:15 114:25 115:190 117:84 125:106 133:317 143:9 150:188 152:71 176:219 205:82 207:304 223:30 226:285 227:93 274:56"
       ],
       [
        34,
        0,
        "1000 0:204 1:408 2:225 3:740 4:916 5:8 6:75 8:312 10:514 11:271 13:588 26:147 34:74 57:170 58:65 66:175 67:175 73:481 76:132 81:203 82:83 83:258 88:23 94:23 100:59 110:319 112:70 114:8 117:18 129:57 133:205 134:14 140:13 153:203 172:89 176:218 207:74 223:88 227:65 264:113 276:228 301:18"
       ],
       [
        27,
        0,
        "1000 0:614 1:289 2:299 3:636 4:789 8:200 10:325 11:60 15:43 26:289 42:261 49:93 50:30 57:233 58:31 66:246 67:82 73:499 76:227 77:31 78:14 80:143 81:399 82:110 85:98 86:14 88:210 92:368 110:184 115:30 117:78 125:84 129:229 133:138 143:60 153:144 170:57 198:13 207:149 215:55 227:71 241:82 256:100 264:28"
       ],
       [
        41,
        0,
        "100 0:41 1:13 2:42 3:64 4:94 8:26 10:58 13:53 15:13 18:17 24:23 26:3 29:2 34:3 38:4 42:20 49:24 51:5 52:8 57:35 67:18 73:65 76:18 81:36 83:5 87:2 88:2 92:14 110:20 111:9 136:7 152:21 172:4 202:2 207:3 215:5 227:2 243:10 257:5 274:2 276:13"
       ]
      ]
     ],
     [
      25,
      0,
      [
       [
        6,
        0,
        "1000 0:566 1:470 3:773 4:966 10:316 11:116 13:433 15:46 19:16 22:6 25:25 31:144 42:92 43:182 49:167 52:10 64:33 66:483 68:145 71:217 72:31 73:390 78:77 80:224 81:319 83:23 85:226 88:33 93:33 111:224 118:109 119:99 134:109 138:212 153:207 163:337 172:13 207:166 243:88 244:7 257:1 274:18 288:41 290:8"
       ],
       [
        19,
        0,
        "1000 0:824 1:49 2:394 3:864 4:797 6:18 8:141 11:175 13:175 15:290 22:58 24:149 42:70 44:3 49:248 60:135 64:149 65:9 66:398 67:13 68:300 72:296 73:180 78:34 80:108 81:284 88:193 93:51 111:83 115:368 129:130 138:135 145:248 152:31 153:36 154:108 163:14 166:162 202:141 207:165 215:52 246:9 249:37 290:84"
       ],
       [
        26,
        0,
        "100 0:53 1:23 2:28 3:78 4:85 8:23 10:39 11:7 13:44 15:6 27:2 31:13 39:20 42:25 49:21 60:14 64:11 65:14 66:17 67:2 68:25 71:2 73:49 76:14 80:28 81:36 85:6 114:21 118:6 119:21 123:18 129:20 135:7 147:1 163:2 166:3 197:1 215:3 223:16 226:3"
       ],
       [
        13,
        0,
        "100 0:62 1:34 2:31 3:94 4:86 8:4 10:29 11:4 12:3 13:37 15:10 22:13 24:3 31:5 37:6 42:7 43:22 50:8 52:13 64:2 65:10 66:29 68:10 72:33 73:36 78:34 81:31 85:5 93:3 115:21 119:14 123:1 129:12 138:5 145:13 207:28 211:3 215:7 223:19 244:13 265:1 290:3"
       ],
       [
        32,
        0,
        "100 0:41 1:20 2:32 3:75 4:97 8:39 10:41 11:17 13:49 15:11 24:24 26:8 42:15 49:19 50:12 58:15 66:15 67:9 71:5 72:3 73:40 76:22 80:3 81:34 83:18 85:9 88:2 111:13 114:8 115:12 125:1 129:12 133:23 152:13 170:2 197:4 202:2 207:21 226:5 244:8 246:2 274:10"
       ],
       [
        45,
        0,
        "100 0:64 1:19 2:46 3:79 4:88 8:35 10:25 11:10 23:1 26:9 27:20 31:16 33:5 37:9 43:23 52:9 60:10 64:11 66:28 67:8 68:14 72:35 73:38 78:6 80:6 81:29 85:10 87:7 88:3 111:4 114:13 115:7 119:24 134:11 152:12 166:4 172:20 202:11 207:12 274:7 290:20"
       ],
       [
        38,
        0,
        "100 0:49 1:54 2:22 3:91 4:86 6:2 8:16 10:39 11:10 13:45 22:11 31:8 42:22 44:3 52:17 59:3 64:13 66:27 67:8 68:2 72:20 73:56 76:8 78:19 80:23 83:3 88:13 93:1 96:4 115:1 118:11 119:21 134:14 153:1 163:5 197:6 202:8 223:16 226:2 231:30 246:1 276:25"
       ]
      ]
     ],
     [
      45,
      0,
      [
       [
        21,
        0,
        "1000 0:763 1:336 2:349 3:750 4:654 8:96 10:113 11:122 19:137 24:60 27:49 31:97 33:79 38:221 43:229 51:59 52:165 57:72 60:149 64:238 66:86 67:191 69:223 71:177 76:101 77:164 81:454 83:31 85:27 88:344 93:143 114:249 115:166 152:115 173:89 202:201 206:137 223:140 239:106 254:210 257:57"
       ],
       [
        14,
        0,
        "1000 0:526 1:233 2:131 3:798 4:795 5:16 6:21 8:374 10:206 11:251 18:244 26:268 34:90 38:172 51:194 52:90 60:201 65:123 66:282 67:19 68:402 76:7 80:479 81:92 83:190 88:81 92:23 93:77 118:15 119:174 123:46 133:232 134:67 145:109 147:88 166:106 176:243 207:186 223:77 228:4 240:204 248:3 249:131 290:19"
       ],
       [
        7,
        0,
        "1000 0:836 1:108 2:394 3:831 4:829 8:163 10:163 26:163 31:109 34:318 38:57 39:91 40:108 43:37 49:81 51:94 52:15 57:43 64:95 65:33 66:260 81:277 82:13 85:124 88:137 92:337 93:108 111:151 114:153 115:225 118:180 125:16 133:69 147:358 150:74 166:103 172:74 174:127 202:1 206:157 207:244 227:26 274:211 287:127"
       ],
       [
        34,
        0,
        "1000 0:615 1:231 2:362 3:796 4:844 5:11 6:96 8:288 10:293 11:78 26:296 29:14 34:163 36:29 37:113 39:203 47:61 60:94 64:67 65:97 66:158 67:67 69:250 73:360 81:484 83:91 85:109 93:31 100:28 111:112 112:23 114:224 118:98 133:226 143:20 147:16 172:203 174:59 176:66 207:288 227:5 239:60 254:250 290:203"
       ],
       [
        27,
        0,
        "100 0:62 1:36 2:32 3:84 4:89 5:5 8:29 10:31 24:8 26:15 27:17 31:5 39:7 40:9 44:5 49:15 51:5 57:1 66:20 67:15 69:41 73:25 78:2 80:9 81:43 85:13 88:6 92:5 96:1 98:6 100:3 115:17 133:25 147:11 172:9 206:10 207:36 227:10 254:26 255:6 274:12"
       ],
       [
        41,
        0,
        "100 0:69 1:26 2:32 3:80 4:72 8:30 10:30 18:18 19:5 22:3 26:10 31:2 32:12 34:1 37:10 38:21 39:10 49:22 52:18 57:4 60:11 64:20 65:6 67:5 73:42 76:19 80:24 81:43 85:1 88:20 92:16 93:15 96:1 111:14 118:21 202:5 205:5 206:6 207:8 239:6 254:20 255:10 290:14"
       ]
      ]
     ],
     [
      38,
      0,
      [
       [
        6,
        0,
        "1000 0:539 1:443 3:839 4:827 10:404 11:56 13:460 15:29 18:223 21:12 34:89 39:174 42:300 44:17 47:12 52:226 54:80 57:62 66:296 69:244 73:298 77:12 78:37 80:445 88:138 93:106 95:17 98:79 118:290 133:56 134:113 138:31 161:34 163:202 170:75 172:40 197:124 202:31 254:104 256:101 257:58 260:136 276:290"
       ],
       [
        19,
        0,
        "100 0:65 1:17 2:34 3:78 4:83 5:33 6:16 13:34 15:12 22:16 29:5 37:11 38:5 42:20 54:12 57:9 64:15 66:27 67:21 69:15 72:16 73:51 76:4 78:10 80:26 88:16 92:6 119:20 129:6 133:14 138:9 153:17 166:27 172:7 197:13 202:16 207:4 223:3 254:11"
       ],
       [
        26,
        0,
        "1000 0:562 1:343 2:301 3:604 4:876 5:76 6:118 8:160 10:245 11:115 13:364 22:3 24:193 31:36 38:35 39:71 42:269 52:223 57:280 65:28 66:214 67:178 69:261 73:200 76:76 80:379 83:187 87:38 90:56 95:76 113:63 118:127 119:77 125:114 136:318 166:131 180:38 198:72 206:120 215:46 226:158 254:116 260:229"
       ],
       [
        13,
        0,
        "100 0:55 1:46 2:18 3:89 4:89 5:5 6:7 10:27 11:11 13:44 15:2 18:6 24:11 31:25 36:2 37:15 38:19 42:5 52:18 56:8 65:8 66:24 69:12 73:29 77:5 78:30 82:2 83:17 115:18 119:7 125:2 166:5 170:10 180:2 207:29 223:19 226:16 256:8 260:39 276:19"
       ],
       [
        32,
        0,
        "1000 0:402 1:223 2:286 3:578 4:885 5:188 8:421 10:240 11:168 13:311 15:12 18:17 26:277 29:112 38:73 42:268 45:131 52:131 54:300 57:88 66:144 67:217 72:120 73:336 76:260 80:281 83:227 88:114 92:151 94:23 98:44 111:80 115:79 125:8 133:348 170:47 174:67 181:8 202:114 207:102 256:114 274:59 276:13 302:113"
       ],
       [
        45,
        0,
        "100 0:58 1:19 2:29 3:88 4:86 6:5 8:35 10:40 11:1 22:8 26:30 29:20 34:7 37:12 38:10 39:10 44:2 52:19 57:8 64:11 66:25 67:6 69:2 72:36 73:40 77:20 78:11 80:15 82:5 88:13 92:5 93:5 96:2 111:5 119:36 133:23 152:3 172:11 198:6 202:8 239:1 254:17 276:17"
       ],
       [
        39,
        0,
        "100 0:60 1:8 2:48 3:65 4:79 5:3 8:26 10:26 11:9 13:22 18:20 26:14 34:14 37:19 39:9 42:31 52:18 54:34 66:36 69:24 72:7 73:34 80:39 83:11 87:9 89:9 93:7 98:6 112:4 117:1 118:22 119:24 127:1 136:8 153:4 170:9 173:14 207:2 223:6 238:2 256:20"
       ]
      ]
     ]
    ]
   ],
   [
    47,
    [
     [
      6,
      0,
      [
       [
        8,
        0,
        "1000 0:425 1:228 3:930 4:674 10:300 11:179 13:562 14:93 27:11 31:70 34:239 42:437 43:286 49:208 50:27 52:197 60:59 63:65 66:299 69:276 73:144 75:285 76:23 88:39 91:34 92:86 95:9 98:157 110:349 115:360 125:49 131:265 133:136 134:58 152:27 159:20 172:46 174:25 202:39 208:234 243:67 260:22"
       ],
       [
        9,
        0,
        "1000 0:763 1:305 3:969 4:675 10:92 11:94 14:48 18:117 19:84 22:8 26:236 34:41 42:433 43:171 49:44 50:49 52:163 60:30 63:47 64:228 66:404 72:101 73:117 75:324 76:13 80:305 81:309 83:263 109:66 110:169 122:11 131:162 133:276 140:11 153:71 159:19 165:122 172:17 175:65 176:69 208:196 254:347"
       ],
       [
        34,
        0,
        "1000 0:454 1:562 3:916 4:597 10:432 11:112 13:545 28:41 29:31 34:60 39:160 52:63 63:327 65:123 66:115 73:405 75:148 81:484 82:269 83:133 85:21 88:130 91:171 93:130 95:62 109:104 110:200 115:111 122:21 131:39 133:223 135:19 140:21 154:90 155:123 159:62 162:94 169:12 172:51 174:104 244:146 254:187 272:18"
       ],
       [
        42,
        0,
        "100 0:55 1:43 3:96 4:66 10:38 11:1 13:42 14:4 19:10 22:5 26:2 31:8 34:1 42:49 43:5 47:22 49:16 50:1 63:21 66:39 68:13 69:14 75:25 78:3 81:28 83:39 85:3 88:7 91:6 93:7 98:7 109:33 110:3 125:1 131:6 133:30 159:1 166:6 172:3 254:7 260:16 264:7 266:12"
       ],
       [
        17,
        0,
        "1000 0:643 1:527 3:965 4:771 10:356 13:349 18:110 39:123 43:178 50:71 51:34 52:8 54:23 66:301 69:227 72:295 73:99 75:130 80:346 81:417 83:75 88:98 91:142 92:180 98:58 104:7 109:181 115:161 125:11 131:198 133:156 150:170 166:159 180:5 190:6 202:93 208:213 244:116 254:42 255:31 256:23 260:32"
       ],
       [
        25,
        0,
        "1000 0:538 1:602 3:941 4:764 10:189 11:169 13:461 14:102 22:38 24:142 31:11 42:240 43:141 49:134 60:32 64:132 65:18 66:308 68:90 72:38 73:207 75:188 78:8 80:333 81:244 83:210 85:25 88:28 91:356 93:28 115:157 122:58 133:326 140:58 152:15 162:65 166:138 172:58 197:90 208:228 243:73 244:133 245:98"
       ]
      ]
     ],
     [
      19,
      0,
      [
       [
        21,
        0,
        "1000 0:721 1:176 2:525 3:784 4:522 13:259 14:278 18:86 25:93 38:22 42:337 60:215 64:144 65:165 66:434 67:112 69:325 71:215 75:181 76:179 77:111 81:268 88:130 91:4 92:78 93:90 107:19 109:278 111:34 115:310 131:168 134:24 145:217 146:68 153:61 154:115 166:94 172:35 202:40 215:53 254:97"
       ],
       [
        14,
        0,
        "1000 0:578 1:363 2:114 3:757 4:736 6:117 7:1 11:305 13:421 14:116 18:203 24:210 34:50 38:139 44:57 58:89 60:153 66:319 67:150 68:200 69:132 75:263 76:17 77:50 80:357 81:152 98:34 110:221 131:30 136:224 142:75 147:228 159:16 166:324 175:94 176:60 208:437 215:112 222:47 246:79 315:12"
       ],
       [
        7,
        0,
        "1000 0:710 1:128 2:388 3:933 4:710 6:83 13:289 14:289 19:41 22:72 29:44 30:35 34:216 38:114 42:366 49:173 59:7 60:58 65:133 66:321 67:66 80:37 81:253 82:105 88:96 91:141 92:307 93:81 110:205 114:65 115:360 117:66 126:58 131:11 133:96 147:307 165:5 166:174 208:478 273:35 315:39"
       ],
       [
        34,
        0,
        "1000 0:483 1:457 2:300 3:790 4:730 6:151 11:268 13:516 14:247 22:29 29:61 34:65 44:40 54:117 58:51 60:40 64:22 65:202 66:187 67:209 69:59 73:280 76:89 81:242 82:199 88:66 91:165 93:40 110:260 115:246 117:5 133:49 136:65 147:234 153:115 166:131 172:49 202:20 208:357 222:104 254:131 264:170 273:126"
       ],
       [
        27,
        0,
        "1000 0:843 1:636 2:161 3:745 4:726 11:68 14:87 27:90 42:168 58:153 60:100 66:230 67:254 69:235 73:268 75:26 77:164 80:108 81:336 88:247 91:77 92:268 93:7 107:14 109:23 115:90 117:144 131:20 133:97 147:195 165:51 172:60 198:51 202:94 208:368 215:186 222:133 233:49 246:100 254:123 264:126 273:127 315:68"
       ],
       [
        41,
        0,
        "1000 0:644 1:454 2:345 3:833 4:466 6:7 13:355 14:355 19:70 20:102 21:4 22:101 25:20 30:22 37:130 38:154 42:148 47:54 49:63 60:166 64:141 65:308 67:166 68:36 73:575 75:155 77:26 80:61 81:511 91:154 92:420 110:188 115:56 145:69 154:35 172:59 193:69 202:69 208:244 215:36 222:89 246:166 254:65"
       ]
      ]
     ],
     [
      13,
      0,
      [
       [
        21,
        0,
        "1000 0:767 1:85 2:405 3:826 4:649 10:215 11:17 13:219 18:193 24:257 38:80 42:387 52:221 59:91 60:81 64:119 65:63 66:327 69:358 75:182 76:82 77:226 81:185 83:182 91:81 93:12 101:104 107:12 115:262 122:81 131:97 145:339 169:91 177:100 215:35 224:40 244:191 255:100 256:66 311:107 315:98"
       ],
       [
        14,
        0,
        "10000 0:6599 1:4456 2:891 3:7546 4:4553 6:699 10:2505 11:895 13:3400 18:2061 22:623 31:611 34:546 38:1664 52:546 60:478 66:3373 67:303 68:46 75:4089 76:1851 77:2478 78:258 81:2324 83:1749 92:2087 93:952 95:1975 101:570 125:2072 126:381 127:405 131:1258 142:77 147:3102 166:1695 176:976 208:3642 215:2900 222:186 233:602 245:2515 315:174"
       ],
       [
        7,
        0,
        "1000 0:761 2:365 3:808 4:864 6:130 10:206 13:238 17:14 18:263 24:189 34:238 36:53 38:21 42:444 43:80 50:66 51:151 66:306 77:92 81:198 82:82 83:110 85:191 91:189 92:33 93:124 101:12 115:329 117:11 125:191 131:40 147:243 150:24 166:133 168:69 170:28 176:66 208:486 222:107 277:16 315:77"
       ],
       [
        34,
        0,
        "1000 0:473 1:487 2:259 3:769 4:670 6:78 10:278 11:248 13:526 18:233 43:246 44:111 45:76 54:30 63:52 65:208 66:97 67:211 69:52 73:536 81:423 82:208 83:30 85:200 91:95 93:46 101:120 115:115 117:74 122:69 125:19 147:59 155:16 170:156 208:331 216:60 222:157 224:154 254:101 260:60 315:19"
       ],
       [
        27,
        0,
        "1000 0:752 1:447 2:401 3:797 4:746 10:247 21:11 27:196 32:50 35:76 38:7 42:329 51:72 54:5 60:11 66:370 67:126 69:378 73:482 75:65 76:33 77:23 78:139 81:393 82:41 85:185 92:180 93:91 101:187 115:128 117:19 122:121 125:75 131:12 145:149 147:66 170:65 208:365 224:247 254:39 315:1"
       ],
       [
        41,
        0,
        "100 0:59 1:45 2:17 3:91 4:71 6:15 10:40 13:40 18:28 22:4 24:14 37:4 42:21 47:6 50:11 56:2 65:13 67:8 73:44 75:15 76:8 77:6 81:51 83:10 85:6 91:12 92:17 98:2 122:6 131:7 145:13 166:6 174:3 208:43 215:26 224:13 245:9 254:11 255:8"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        21,
        0,
        "1000 0:531 1:266 2:454 3:629 4:652 10:55 11:172 13:426 14:241 18:48 24:104 38:61 42:269 51:124 56:180 60:186 66:397 67:230 71:189 75:183 76:188 77:152 81:3 82:54 83:334 85:3 88:164 92:55 93:16 107:42 109:37 110:145 115:263 131:59 150:47 152:263 169:58 177:180 224:67 227:148 244:218 256:48 311:91 315:37"
       ],
       [
        14,
        0,
        "1000 0:469 1:377 2:178 3:593 4:577 6:185 10:55 11:208 13:450 14:267 18:235 38:212 52:23 58:73 60:306 66:379 67:121 75:251 76:372 77:80 80:233 81:103 83:290 88:112 93:170 101:10 107:54 125:285 126:47 131:105 134:33 136:14 153:224 169:19 175:294 186:26 215:124 224:177 244:167 272:95 273:17"
       ],
       [
        7,
        0,
        "10000 0:7583 2:4209 3:6572 4:7284 6:1138 10:1652 13:2416 14:764 19:1030 24:2505 34:3001 38:1900 42:4508 58:279 60:2408 66:3484 81:1338 83:2530 85:740 88:2677 92:536 93:315 112:1020 115:818 117:1422 122:740 124:1171 125:1235 131:307 133:589 152:1676 153:737 156:38 169:1951 175:548 176:2121 177:2175 224:913 225:364 227:612 272:1921 301:53 315:860"
       ],
       [
        34,
        0,
        "1000 0:477 1:582 2:261 3:586 4:574 6:103 10:259 11:89 13:522 14:173 34:93 54:78 58:223 65:194 66:228 67:162 73:579 76:209 81:274 82:337 85:111 88:119 93:127 101:88 110:25 112:188 115:28 117:15 122:111 127:16 140:62 152:220 153:73 155:19 169:90 170:65 177:15 211:7 222:9 224:383 227:71 264:120 273:127 301:31"
       ],
       [
        27,
        0,
        "1000 0:695 1:358 2:397 3:518 4:749 6:101 10:173 11:131 35:5 42:319 54:170 60:176 66:336 67:237 73:569 75:13 76:218 77:189 81:170 85:96 88:230 92:322 93:31 101:6 107:168 109:51 117:19 120:90 122:137 125:172 133:70 142:3 153:216 169:109 170:134 177:23 181:28 186:9 198:8 202:73 224:152 227:107 256:67 273:242"
       ],
       [
        41,
        0,
        "100 0:45 1:33 2:40 3:67 4:69 6:10 10:41 13:53 14:13 18:24 24:11 42:31 49:15 50:10 56:10 59:9 60:12 65:9 67:22 73:63 76:32 77:7 80:3 81:29 83:8 88:3 92:15 101:16 109:19 122:4 124:6 146:3 152:20 177:5 202:10 224:22 244:2 246:1 273:11 289:3"
       ]
      ]
     ],
     [
      25,
      0,
      [
       [
        6,
        0,
        "1000 0:538 1:602 3:941 4:764 10:189 11:169 13:461 14:102 22:38 24:142 31:11 42:240 43:141 49:134 60:32 64:132 65:18 66:308 68:90 72:38 73:207 75:188 78:8 80:333 81:244 83:210 85:25 88:28 91:356 93:28 115:157 122:58 133:326 140:58 152:15 162:65 166:138 172:58 197:90 208:228 243:73 244:133 245:98"
       ],
       [
        19,
        0,
        "1000 0:633 1:377 2:207 3:793 4:747 7:221 11:104 13:366 14:150 19:114 24:263 42:131 49:35 60:206 64:76 65:95 66:222 67:101 68:221 71:206 73:166 75:120 78:84 80:253 81:384 88:36 91:69 111:104 115:140 131:12 133:101 136:47 147:193 154:75 162:33 166:37 172:158 202:36 208:363 215:25 220:111 264:180 315:138"
       ],
       [
        26,
        0,
        "1000 0:682 1:294 2:251 3:659 4:678 6:178 7:93 10:97 11:219 13:317 24:37 25:2 31:257 42:197 43:132 45:44 51:62 60:318 63:214 64:85 65:4 66:279 67:280 68:89 73:206 75:121 76:217 80:407 83:109 87:24 90:166 91:128 95:21 114:296 117:24 122:340 127:4 136:36 146:35 154:68 166:187 264:146 315:160"
       ],
       [
        13,
        0,
        "100 0:62 1:33 2:29 3:89 4:93 6:16 7:3 10:20 11:17 13:37 19:9 22:3 24:15 25:1 31:9 37:5 42:18 43:10 50:5 66:28 67:10 72:25 73:23 75:6 76:10 78:17 81:32 83:7 85:10 91:7 115:25 122:10 131:1 147:11 166:12 208:51 215:6 244:17 289:7 315:16"
       ],
       [
        32,
        0,
        "1000 0:562 1:273 2:435 3:675 4:835 6:101 7:168 10:372 11:65 13:422 21:71 24:335 42:166 49:149 52:57 58:82 60:164 66:53 67:172 72:258 73:350 76:178 81:369 83:184 85:62 88:98 114:77 122:24 125:151 126:66 133:89 134:119 152:128 153:162 169:73 177:147 186:15 202:164 215:91 216:20 244:147 272:9 315:10"
       ],
       [
        45,
        0,
        "100 0:67 1:24 2:40 3:77 4:77 6:29 11:32 21:9 26:6 27:18 30:6 31:3 33:5 37:3 43:8 49:9 51:2 52:5 60:16 64:22 66:23 67:11 68:6 72:31 73:21 75:4 80:17 81:18 83:22 85:6 88:17 91:30 115:16 120:1 122:22 134:8 146:10 147:4 152:18 172:10 202:17 208:20 243:3 289:9"
       ],
       [
        38,
        0,
        "100 0:63 1:48 2:18 3:90 4:60 6:28 11:36 13:33 19:1 21:1 22:1 23:7 31:3 32:2 42:22 52:9 63:26 66:45 67:9 72:14 73:15 75:24 76:8 78:14 80:25 83:40 88:12 91:11 94:3 98:8 101:1 115:36 127:1 131:22 202:13 208:13 231:42 296:5"
       ]
      ]
     ],
     [
      45,
      0,
      [
       [
        21,
        0,
        "1000 0:735 1:242 2:428 3:745 4:581 6:27 11:133 14:130 19:176 26:239 29:20 38:151 43:277 51:200 52:1 60:254 64:230 66:294 67:219 69:110 71:254 75:206 76:53 77:367 81:177 83:26 88:154 91:204 93:39 101:57 107:25 111:34 114:206 115:75 131:106 152:300 177:47 202:172 222:30 224:142 243:63 254:176 289:47"
       ],
       [
        14,
        0,
        "1000 0:706 1:255 2:132 3:748 4:652 6:214 11:216 14:76 18:209 26:283 34:132 38:345 49:45 51:59 52:155 60:251 64:250 66:268 67:121 68:122 69:277 75:222 76:73 77:22 80:525 81:125 83:46 88:115 93:124 101:9 122:251 131:85 133:84 134:32 140:67 142:63 147:120 166:146 172:118 208:228 222:2 238:10 243:77 289:59"
       ],
       [
        7,
        0,
        "1000 0:703 1:147 2:280 3:840 4:819 6:155 10:296 24:49 26:296 29:27 34:229 38:223 40:100 41:59 49:118 51:159 63:136 65:82 66:156 80:90 81:290 82:109 83:74 85:147 88:77 91:264 92:198 93:97 95:12 101:20 111:134 114:235 115:134 131:50 133:239 140:24 147:199 150:10 152:103 166:154 176:60 208:327 222:141 287:60"
       ],
       [
        34,
        0,
        "1000 0:629 1:260 2:250 3:848 4:770 6:370 10:207 11:162 29:265 34:138 37:171 54:42 60:108 63:229 65:17 66:106 67:105 69:203 73:469 75:7 81:368 82:121 83:260 88:204 91:101 93:11 114:256 115:16 120:357 122:108 133:75 134:10 142:46 147:53 152:97 172:151 174:72 198:9 202:190 208:87 227:3 254:153 262:2 289:62"
       ],
       [
        27,
        0,
        "100 0:69 1:45 2:34 3:75 4:81 10:13 11:17 26:29 37:1 38:8 41:20 51:19 60:16 63:18 66:20 67:21 69:26 73:40 76:4 78:8 80:22 81:33 82:1 85:8 88:18 91:18 92:20 109:4 110:3 115:10 122:1 125:3 133:19 147:10 152:13 202:16 208:14 224:22 227:1 254:9 260:1"
       ],
       [
        41,
        0,
        "100 0:72 1:29 2:28 3:78 4:67 6:21 10:21 14:5 18:11 22:9 23:3 26:11 29:22 31:7 37:13 38:18 41:16 49:14 52:4 60:17 64:24 67:12 68:4 73:50 75:7 76:21 77:9 80:18 81:34 83:8 85:3 88:22 91:8 92:11 101:1 109:5 111:8 120:15 122:4 202:19 208:16 227:4 254:15 289:18"
       ]
      ]
     ],
     [
      38,
      0,
      [
       [
        6,
        0,
        "1000 0:727 1:475 3:780 4:428 10:272 13:272 18:105 21:61 22:170 34:127 39:126 42:398 47:24 52:149 54:69 63:7 66:367 69:247 73:236 75:329 77:297 80:89 83:232 88:41 91:140 95:149 98:214 101:200 115:37 125:149 131:37 133:167 136:25 162:58 165:10 166:111 172:132 202:241 208:40 254:117 256:69 273:175"
       ],
       [
        19,
        0,
        "100 0:69 1:38 2:25 3:73 4:71 6:1 7:9 11:2 13:30 14:28 18:16 22:26 37:11 38:2 42:34 54:26 66:36 67:24 69:23 72:20 73:17 75:11 76:21 77:8 80:33 88:16 91:5 93:2 115:12 117:5 131:1 133:14 142:1 166:32 202:7 208:29 222:19 254:3 315:2"
       ],
       [
        26,
        0,
        "100 0:49 1:47 2:38 3:85 4:66 6:3 10:17 13:48 14:33 22:32 31:6 34:6 38:1 39:14 42:34 48:3 52:5 54:9 62:1 65:16 66:51 67:9 69:33 72:7 73:32 75:9 76:14 80:47 83:5 90:5 91:8 104:1 115:14 125:4 166:5 180:1 181:1 224:47 260:1"
       ],
       [
        13,
        0,
        "1000 0:658 1:257 2:363 3:775 4:622 6:109 7:30 10:188 11:153 13:341 18:78 19:45 24:181 31:48 34:74 37:245 38:52 42:304 52:58 56:2 66:402 67:2 69:147 73:206 75:131 76:148 77:235 83:287 91:61 93:74 95:49 98:6 101:245 115:215 125:221 131:131 166:113 170:75 180:171 208:234 224:195 260:212"
       ],
       [
        32,
        0,
        "1000 0:511 1:629 2:169 3:565 4:534 6:58 10:193 11:186 13:453 14:108 18:84 24:90 35:5 38:62 42:229 52:119 56:69 59:329 66:238 67:279 72:72 73:426 76:279 77:31 78:27 80:323 82:154 83:185 88:188 92:162 101:276 112:84 117:74 125:35 133:110 153:20 170:80 177:77 186:27 190:8 202:55 224:430 256:34 273:107"
       ],
       [
        45,
        0,
        "100 0:61 1:33 2:25 3:88 4:69 6:25 10:20 11:17 18:9 22:17 26:38 29:9 38:24 52:13 54:11 63:13 64:3 66:22 67:11 69:7 72:29 73:19 75:9 76:8 77:10 80:30 83:19 88:7 91:42 92:5 101:12 115:1 133:22 152:17 166:14 172:3 202:19 208:7 222:5 224:7 254:7"
       ],
       [
        39,
        0,
        "100 0:46 1:29 2:46 3:81 4:62 6:3 10:25 11:16 13:48 14:11 18:15 22:34 34:8 37:8 39:24 42:31 44:3 48:3 52:9 54:9 56:5 66:43 67:3 69:14 73:40 75:27 78:14 80:35 89:8 91:5 92:6 96:3 98:11 101:1 112:14 170:12 201:1 208:14 224:39 256:1 301:6"
       ]
      ]
     ]
    ]
   ],
   [
    43,
    [
     [
      6,
      0,
      [
       [
        8,
        0,
        "1000 0:521 1:246 3:779 4:787 5:179 11:86 13:478 14:212 29:309 31:154 39:69 42:381 43:170 50:206 51:81 52:24 66:466 69:113 72:41 73:391 75:174 85:191 88:38 91:123 93:38 110:344 118:13 119:129 125:85 131:78 133:72 138:138 152:130 154:1 174:52 182:28 197:134 209:370 248:129 257:4 265:57 289:11 290:4"
       ],
       [
        9,
        0,
        "10000 0:8065 1:3064 3:7817 4:6827 11:166 14:1768 18:339 19:747 26:568 27:415 29:3791 42:2868 43:4066 45:181 50:1109 51:12 52:1601 63:363 65:679 66:5431 71:658 73:3181 75:2492 76:323 80:1691 81:1533 82:3023 110:636 111:2182 118:522 122:1524 133:300 138:1756 165:148 170:89 182:2182 209:1343 239:951 244:1117 255:1109 273:176 274:3244"
       ],
       [
        34,
        0,
        "1000 0:682 1:503 3:621 4:621 5:119 11:197 13:317 29:83 39:376 45:42 47:54 52:118 57:115 63:59 65:229 66:301 73:467 75:25 79:72 81:384 82:81 85:223 86:146 88:31 91:76 93:123 109:146 111:171 118:22 122:36 133:106 138:306 150:81 155:38 165:197 182:39 206:3 209:250 237:20 244:127 255:119 257:40 273:167 290:80"
       ],
       [
        42,
        0,
        "1000 0:642 1:536 3:914 4:412 5:15 13:357 14:342 18:205 29:117 31:55 39:33 42:247 43:181 45:22 47:138 48:50 50:134 63:67 65:65 66:495 69:100 72:154 75:374 81:35 82:149 85:85 86:79 88:146 91:83 93:146 98:48 110:58 118:177 125:5 138:85 197:72 205:299 244:155 260:214 271:48 273:131 274:286 276:136"
       ],
       [
        17,
        0,
        "1000 0:674 1:341 3:764 4:628 5:159 12:23 13:325 14:142 15:177 18:264 29:79 43:432 45:131 51:235 57:50 66:329 69:74 72:304 73:133 75:163 80:404 81:125 86:179 87:12 88:195 91:186 110:52 125:4 131:96 133:40 150:48 165:115 180:55 182:129 202:151 206:144 209:139 244:141 255:154 256:14 264:12 276:199 289:26"
       ],
       [
        25,
        0,
        "1000 0:512 1:523 3:828 4:742 11:247 13:487 14:239 19:109 22:11 30:30 31:190 42:112 43:243 45:218 48:89 51:68 52:31 65:32 66:338 68:100 73:368 75:204 80:140 81:252 85:121 86:17 88:20 91:187 111:153 118:113 122:88 131:37 133:5 138:103 152:120 182:50 197:189 202:20 205:81 206:96 209:191 244:78 274:298 290:65"
       ]
      ]
     ],
     [
      19,
      0,
      [
       [
        16,
        0,
        "1000 0:408 1:262 2:385 3:719 4:642 5:260 6:43 8:82 11:192 13:591 14:138 38:145 42:124 49:11 65:181 66:388 71:42 72:83 73:433 75:116 80:162 81:218 86:149 91:132 101:59 109:31 110:304 111:100 117:39 131:118 138:233 145:245 146:30 147:64 165:91 170:7 175:123 182:280 197:129 202:20 215:2 246:88 260:42 274:142"
       ],
       [
        1,
        0,
        "1000 0:675 2:310 3:792 4:764 6:97 8:114 12:109 13:324 14:214 28:163 29:148 38:106 42:379 49:259 65:138 66:249 67:4 69:142 72:16 73:320 75:35 76:156 77:61 81:305 82:118 88:61 91:83 131:58 133:302 138:15 145:232 154:68 165:57 180:61 182:146 209:403 215:21 223:112 233:35 249:93 255:199 290:114"
       ],
       [
        33,
        0,
        "1000 0:621 1:147 2:688 3:957 5:255 13:340 14:123 18:91 19:15 42:253 49:111 63:120 65:251 66:264 69:194 72:172 75:458 80:75 81:228 88:198 90:11 91:10 93:202 95:42 98:240 100:37 110:106 114:129 119:255 133:15 138:42 147:192 150:263 154:143 175:51 202:76 209:287 215:87 223:31 237:42 264:132 275:7 284:42"
       ],
       [
        32,
        0,
        "1000 0:404 1:253 2:515 3:758 4:709 5:236 6:141 8:28 11:88 13:595 14:270 23:14 24:79 29:57 38:135 42:321 49:29 57:124 66:173 67:140 72:109 73:449 75:173 76:178 81:271 82:132 88:117 110:233 111:7 113:93 114:18 131:63 133:109 152:120 165:80 180:117 197:173 209:411 215:20 223:19 290:117 302:62"
       ],
       [
        15,
        0,
        "1000 0:550 1:109 2:552 3:951 4:782 5:69 11:172 13:428 14:206 15:129 19:25 24:125 25:150 29:161 38:117 42:141 48:109 62:15 65:177 66:364 68:106 69:32 73:192 76:48 77:107 80:162 88:24 91:300 107:21 110:368 145:37 147:282 152:182 165:67 197:81 202:6 209:355 215:10 235:33 249:48 255:75 264:290"
       ],
       [
        17,
        0,
        "1000 0:647 1:272 2:501 3:719 4:646 5:138 8:7 12:113 13:352 14:99 15:14 29:4 38:342 63:18 66:357 69:195 72:284 73:215 76:52 80:54 81:316 88:222 91:30 98:104 101:131 110:224 111:78 117:227 119:44 131:208 147:131 154:231 165:14 180:126 182:154 209:343 223:17 249:88 255:80 264:83 290:192"
       ]
      ]
     ],
     [
      13,
      0,
      [
       [
        18,
        0,
        "1000 0:950 2:254 3:587 4:603 6:40 11:49 15:314 18:141 19:194 22:18 31:4 32:25 38:99 42:241 48:347 51:242 52:79 53:6 56:18 57:169 63:66 65:222 67:74 69:393 73:268 75:85 76:74 77:136 81:211 85:217 91:212 101:88 106:24 117:88 125:217 131:40 147:304 165:35 206:69 209:446 215:226 244:9 256:119 271:14"
       ],
       [
        16,
        0,
        "100000 0:63810 2:38809 3:60510 4:63292 5:32968 8:18195 11:3221 13:36189 15:10551 19:9616 21:11123 29:10534 31:5939 37:9077 42:31723 47:8866 51:18999 65:16323 66:46393 67:3332 72:13287 73:32667 75:10840 77:30049 81:8227 85:2405 86:3750 93:9409 101:9542 122:8007 125:27731 131:13424 145:30451 169:9366 182:37083 206:199 225:133 244:17861 256:3673 257:1001 260:17447 271:14047"
       ],
       [
        1,
        0,
        "1000 0:814 2:441 3:754 4:730 6:11 8:48 11:132 12:52 13:185 29:345 34:41 37:102 38:102 42:202 43:481 50:115 57:143 66:391 67:44 71:55 72:171 73:255 75:171 77:266 81:215 85:102 91:88 93:98 101:98 138:170 145:13 147:25 150:11 165:23 170:74 209:465 215:85 223:125 256:148 260:64 289:152 290:46"
       ],
       [
        34,
        0,
        "1000 0:522 1:218 2:405 3:678 4:633 5:212 6:181 11:265 13:463 15:12 18:259 21:59 26:14 37:5 43:429 57:44 63:127 65:276 66:90 67:220 73:387 81:335 84:151 85:99 91:102 93:1 101:90 117:69 118:26 122:24 125:101 138:43 155:152 165:226 170:149 182:26 206:50 209:383 223:167 225:18 244:109 255:237 276:32"
       ],
       [
        17,
        0,
        "10000 0:5657 1:2000 2:3131 3:5754 4:7257 5:2761 6:723 12:1580 13:4342 15:2483 18:1038 29:909 38:3768 43:1024 45:413 48:771 51:2267 66:2230 69:403 71:2938 73:2768 75:1141 79:914 81:3119 85:3247 86:654 91:628 98:487 101:685 117:1062 125:653 131:437 165:68 180:538 182:459 206:193 208:4852 209:1724 223:2376 244:340 255:1049 256:1357"
       ],
       [
        35,
        0,
        "100 0:69 1:5 2:50 3:66 4:78 5:14 8:18 11:8 12:7 13:30 19:32 22:13 37:6 38:11 42:36 45:1 47:8 51:21 52:10 63:3 65:4 66:31 67:10 69:22 72:21 75:17 77:5 81:26 85:23 122:18 125:15 138:10 150:15 155:6 182:10 208:4 209:46 215:3 244:10 255:20"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        21,
        0,
        "10000 0:5657 1:536 2:5137 3:6507 4:4447 11:683 13:3992 14:3659 15:2367 24:3951 29:1237 38:1722 42:532 50:65 51:1401 52:727 57:2257 65:797 66:2056 67:1444 71:1225 75:3443 76:1539 77:750 81:1866 82:1841 85:1225 88:1311 107:350 110:745 112:2019 131:342 143:1207 150:1341 152:2263 169:551 177:1511 179:8 206:3368 225:103 226:385 244:3107 276:404 311:28"
       ],
       [
        14,
        0,
        "1000 0:411 1:425 2:215 3:633 4:609 5:97 6:89 8:152 11:196 13:541 14:294 15:22 18:96 24:65 26:46 38:309 49:26 51:124 52:163 57:151 65:119 66:323 67:113 75:270 76:177 80:377 81:120 82:282 85:215 110:46 124:136 131:28 133:175 140:37 176:15 209:405 215:95 223:22 244:276 248:79 276:4 302:64"
       ],
       [
        7,
        0,
        "1000 0:699 1:195 2:365 3:733 4:600 6:72 13:300 14:300 15:40 18:19 24:146 29:102 34:143 35:10 38:199 42:380 50:200 52:103 56:7 57:61 65:75 66:185 67:86 80:73 81:270 82:278 85:197 88:309 114:134 117:266 122:17 124:141 125:37 133:122 150:98 156:13 174:32 205:111 206:9 209:548 223:228 227:47 273:12 289:119"
       ],
       [
        34,
        0,
        "1000 0:422 1:450 2:287 3:680 4:531 5:72 6:254 8:45 11:233 13:408 14:271 26:83 29:134 34:56 52:57 57:180 65:155 66:215 67:186 73:445 76:145 79:4 81:266 82:258 85:139 88:98 100:84 101:57 111:133 117:119 122:139 133:70 152:117 155:63 161:67 170:49 174:19 205:152 209:296 223:100 227:125 244:176 273:182 289:52"
       ],
       [
        27,
        0,
        "1000 0:740 1:191 2:449 3:679 4:572 5:65 6:235 11:31 14:162 15:202 24:168 42:370 50:199 51:40 56:46 57:21 66:429 67:94 73:344 75:122 76:110 77:133 80:86 81:32 82:201 85:252 86:72 87:4 88:300 109:23 117:84 122:138 125:41 131:23 133:133 165:95 198:67 209:434 227:220 239:191 256:107 264:92 302:84"
       ],
       [
        41,
        0,
        "100 0:57 1:30 2:40 3:56 4:70 5:13 6:19 13:39 14:29 18:14 24:20 26:2 29:12 34:2 38:9 42:30 50:2 51:13 57:33 65:13 67:29 73:40 75:6 76:29 77:3 80:19 81:21 85:9 87:1 88:7 110:9 122:7 123:1 152:10 202:8 205:18 209:26 227:1 244:13 256:4 257:6 273:12 276:2 289:17"
       ]
      ]
     ],
     [
      25,
      0,
      [
       [
        6,
        0,
        "1000 0:512 1:523 3:828 4:742 11:247 13:487 14:239 19:109 22:11 30:30 31:190 42:112 43:243 45:218 48:89 51:68 52:31 65:32 66:338 68:100 73:368 75:204 80:140 81:252 85:121 86:17 88:20 91:187 111:153 118:113 122:88 131:37 133:5 138:103 152:120 182:50 197:189 202:20 205:81 206:96 209:191 244:78 274:298 290:65"
       ],
       [
        19,
        0,
        "1000 0:660 1:289 2:446 3:811 4:656 8:169 11:134 13:339 14:204 15:4 19:137 25:274 42:216 45:48 49:146 66:325 68:99 72:146 73:343 75:175 76:90 80:26 81:449 88:167 91:35 111:188 117:60 119:43 131:38 133:44 138:37 145:26 147:179 154:114 162:29 182:188 197:51 202:107 209:327 215:138 223:40 264:10 290:188"
       ],
       [
        26,
        0,
        "100 0:57 1:3 2:44 3:84 4:58 6:9 8:14 11:26 13:42 14:16 15:28 22:5 31:3 39:11 42:23 43:8 50:21 51:10 63:25 65:26 66:24 67:12 68:22 72:1 73:26 75:15 76:5 80:39 81:12 85:10 113:2 114:27 119:16 122:15 131:18 182:5 205:17 223:17 264:2 273:3"
       ],
       [
        13,
        0,
        "1000 0:560 1:28 2:481 3:667 4:886 6:75 8:111 11:317 12:122 13:439 15:172 19:307 22:35 24:144 31:9 37:193 42:238 43:179 48:157 51:312 63:34 65:25 66:203 68:21 71:69 73:433 75:84 81:220 85:162 91:184 93:4 101:4 119:48 122:126 125:136 170:20 182:170 197:170 209:396 215:55 223:81 256:73 276:18"
       ],
       [
        32,
        0,
        "100 0:51 1:30 2:44 3:74 4:64 6:6 8:21 11:16 13:43 14:31 15:2 19:10 24:29 26:4 42:26 51:15 52:9 59:5 65:6 66:19 67:12 72:20 73:15 75:20 76:9 80:3 81:39 85:19 88:8 114:10 125:12 133:11 146:1 152:11 202:2 205:14 206:13 207:2 209:34 215:4 226:10 244:10 246:7 273:12"
       ],
       [
        45,
        0,
        "100 0:68 1:16 2:48 3:75 4:79 8:31 11:21 14:9 19:18 26:23 27:4 30:6 41:6 43:16 51:24 63:10 65:4 66:28 67:14 68:15 71:7 72:33 73:21 80:21 81:29 85:4 88:15 91:12 111:8 118:21 120:3 122:3 131:4 133:5 146:1 147:3 152:23 182:19 202:15 205:9 209:12 289:15 290:5"
       ],
       [
        38,
        0,
        "100 0:52 1:60 2:27 3:97 4:73 6:12 11:24 13:44 14:23 19:7 22:5 24:9 26:3 31:5 37:11 39:5 42:10 48:11 63:1 66:19 67:2 72:20 73:34 75:20 80:20 84:2 88:5 91:13 93:5 119:13 169:1 197:34 206:21 209:23 231:45 276:41 289:16"
       ]
      ]
     ],
     [
      45,
      0,
      [
       [
        21,
        0,
        "1000 0:624 2:517 3:675 4:730 8:276 11:166 14:209 19:134 24:42 26:164 27:109 29:317 38:153 43:284 51:165 66:394 67:43 68:33 69:115 71:284 75:164 76:158 77:244 81:237 85:18 88:105 91:131 93:75 109:90 111:264 118:95 120:57 122:39 133:30 150:16 152:269 182:305 202:29 205:105 206:164 223:8 239:28 241:15 255:33"
       ],
       [
        14,
        0,
        "1000 0:616 1:129 2:227 3:723 4:797 6:207 8:171 11:291 14:91 18:331 19:59 26:352 27:30 29:234 38:180 43:187 49:122 51:170 52:99 63:111 65:13 66:351 67:90 68:75 69:249 75:91 76:105 80:377 81:277 85:23 88:98 93:98 110:4 122:90 131:16 145:16 147:106 182:253 209:270 248:186 274:118 289:75"
       ],
       [
        7,
        0,
        "1000 0:809 1:150 2:362 3:777 4:705 6:91 14:190 22:23 24:23 26:190 29:193 31:10 34:151 38:322 41:93 43:114 51:222 57:35 65:166 66:229 80:326 81:188 82:122 85:186 88:128 91:198 93:128 111:191 114:31 118:168 119:126 122:62 125:30 133:131 147:124 150:103 174:70 176:1 205:101 206:47 209:420 223:99 287:232 289:34"
       ],
       [
        34,
        0,
        "1000 0:514 1:96 2:348 3:888 4:696 5:102 6:223 8:262 11:258 14:124 20:48 22:41 26:281 29:294 37:123 39:231 47:159 52:45 63:88 65:236 66:178 69:145 73:320 75:24 81:446 82:1 85:111 88:42 91:103 111:111 114:140 120:177 133:211 152:62 169:52 174:2 205:100 209:395 228:42 239:27 255:223 269:10 272:33 290:111"
       ],
       [
        27,
        0,
        "100 0:71 1:49 2:28 3:77 4:71 5:3 6:1 8:5 11:10 14:15 26:24 31:10 37:5 38:21 41:14 51:21 57:2 63:2 66:17 67:22 69:40 73:30 75:4 80:30 81:28 82:6 85:20 88:14 91:17 100:4 101:4 110:6 118:10 122:5 133:10 150:1 202:23 205:17 209:35 223:15 255:13 276:5"
       ],
       [
        41,
        0,
        "1000 0:727 1:239 2:288 3:764 4:709 6:155 8:117 14:272 19:103 22:35 24:117 26:272 29:243 31:125 37:228 38:192 39:66 49:175 51:45 52:7 57:129 62:72 63:18 65:72 68:180 73:271 75:126 76:190 77:185 80:158 81:367 85:33 87:19 91:25 111:216 118:15 202:75 205:255 207:68 209:307 227:16 255:231 289:177 290:106"
       ]
      ]
     ],
     [
      38,
      0,
      [
       [
        6,
        0,
        "1000 0:697 1:420 3:787 4:571 5:164 11:43 13:302 14:93 15:57 18:274 29:17 31:97 39:184 42:337 52:260 57:101 63:248 66:187 69:142 73:392 75:158 79:39 80:300 84:65 86:6 88:230 91:8 93:98 118:44 125:39 138:133 162:56 165:205 169:37 170:2 182:45 197:245 202:171 255:95 256:110 257:56 274:18 276:379 289:145"
       ],
       [
        19,
        0,
        "1000 0:556 1:257 2:362 3:926 4:614 5:165 6:209 13:443 14:277 18:134 22:188 29:77 37:72 38:38 42:422 48:179 65:136 66:309 67:45 69:212 73:265 75:159 76:47 77:29 80:281 88:88 91:16 111:28 117:26 119:199 131:23 133:143 165:99 180:3 182:70 197:69 202:59 209:352 215:107 226:165 246:73 255:188 260:52 274:47"
       ],
       [
        26,
        0,
        "1000 0:367 1:303 2:355 3:906 4:534 5:224 6:277 11:59 13:514 14:348 21:6 22:8 26:117 29:119 31:110 38:25 39:160 42:232 52:116 65:142 66:367 69:203 72:68 73:174 75:192 76:86 80:316 82:81 84:4 113:4 114:33 119:212 125:88 131:104 182:88 193:130 206:270 215:116 225:130 226:93 260:215 273:136 276:110"
       ],
       [
        13,
        0,
        "1000 0:653 2:395 3:786 4:645 5:234 6:284 11:112 13:321 15:108 19:257 24:99 26:25 31:237 37:68 38:189 42:348 48:177 52:218 63:183 65:23 66:299 69:97 73:252 75:181 77:79 79:148 82:12 84:155 93:61 117:43 119:171 125:58 165:186 170:22 180:44 182:13 208:26 209:408 223:62 255:129 256:155 260:70"
       ],
       [
        32,
        0,
        "1000 0:564 1:390 2:281 3:571 4:597 6:164 11:185 13:314 14:250 15:90 18:121 19:9 24:53 26:121 29:78 38:112 42:242 52:97 57:268 65:4 66:341 67:170 72:141 73:227 75:126 76:206 80:293 82:223 84:154 88:271 111:138 117:70 125:5 133:28 167:151 180:5 206:64 209:316 223:75 225:196 256:113 273:16 276:184 289:94"
       ],
       [
        45,
        0,
        "100 0:63 1:17 2:34 3:96 4:62 6:20 8:15 11:6 14:30 19:20 22:10 26:36 29:20 31:7 37:7 38:17 39:13 52:16 63:3 66:37 67:3 69:5 72:39 73:1 75:20 77:22 80:9 84:3 88:17 91:11 118:13 119:1 152:7 165:7 169:3 202:17 206:20 209:21 255:5 260:20 274:4 276:22 289:2"
       ],
       [
        39,
        0,
        "100 0:45 1:2 2:59 3:85 4:48 5:25 8:25 11:13 13:39 14:15 18:25 19:4 22:15 26:15 29:8 37:1 39:37 42:34 52:14 57:14 63:7 66:42 69:11 72:7 73:24 75:28 80:39 89:5 91:16 93:3 101:17 119:11 170:10 171:2 197:15 206:3 207:17 225:14 256:14"
       ]
      ]
     ]
    ]
   ],
   [
    38,
    [
     [
      6,
      0,
      [
       [
        16,
        0,
        "10000 0:2470 3:4278 4:5618 5:2042 10:2260 11:3226 13:7200 15:2616 21:3027 29:553 42:183 52:255 66:36 72:997 73:415 75:1089 84:172 86:953 91:680 98:3088 115:1614 125:699 131:2055 134:1747 150:11 159:3896 161:3292 163:4441 172:2521 173:172 182:5548 206:2154 238:329 254:1440 257:172 260:2329 274:5558 289:993"
       ],
       [
        9,
        0,
        "1000 0:776 3:610 4:772 5:212 11:10 15:154 18:20 19:215 34:73 42:592 52:147 66:405 73:35 75:227 76:117 80:23 83:404 98:3 118:60 125:335 131:212 133:248 136:74 151:111 152:34 154:66 159:39 163:219 166:123 172:46 173:151 174:98 182:389 209:204 238:223 248:14 254:371 274:228"
       ],
       [
        23,
        0,
        "1000 0:593 1:22 3:771 4:805 10:283 11:123 13:259 15:457 26:147 29:117 39:127 42:282 69:259 73:51 75:194 77:10 82:82 83:22 86:85 92:79 115:215 118:43 125:113 131:83 133:298 135:20 150:109 163:303 166:264 173:208 182:228 197:103 209:385 248:29 254:208 260:133 274:316 289:305"
       ],
       [
        7,
        0,
        "1000 0:544 3:698 4:948 5:187 10:268 13:408 15:83 18:8 21:148 26:47 29:91 31:80 34:189 39:194 42:458 66:274 82:50 83:83 91:321 92:269 95:30 115:198 118:52 125:274 133:348 138:49 150:21 152:163 159:27 161:51 163:455 166:219 172:103 174:130 182:271 209:185 274:190"
       ],
       [
        32,
        0,
        "1000 0:228 1:66 3:591 4:674 5:98 10:293 11:379 13:426 15:408 21:56 34:166 42:165 57:111 72:100 73:176 75:64 80:57 84:135 88:4 90:47 92:230 97:128 98:141 111:151 115:208 125:9 133:254 135:47 159:151 161:208 163:629 173:304 187:32 202:4 206:101 209:456 238:183 257:96 276:313 289:154"
       ]
      ]
     ],
     [
      23,
      0,
      [
       [
        16,
        0,
        "1000 0:482 3:518 4:922 8:119 10:470 11:47 13:395 15:462 19:1 21:57 27:94 38:138 41:76 65:48 71:47 73:252 75:28 78:283 80:87 115:104 125:279 129:92 133:288 135:97 142:201 166:506 172:227 173:99 174:74 182:481 215:49 223:147 224:250 238:28 246:77 254:335 260:173 265:10 274:122"
       ],
       [
        26,
        0,
        "100 0:23 1:24 3:60 4:79 10:37 11:21 13:51 14:18 15:24 27:6 38:7 41:19 64:2 65:20 73:18 80:20 82:17 83:16 92:23 114:1 115:7 119:28 125:7 129:24 131:3 135:24 142:24 163:33 173:15 179:5 182:34 222:2 223:3 224:37 249:7 254:12 262:18 265:22 272:12"
       ],
       [
        21,
        0,
        "100 0:64 3:75 4:77 10:24 11:11 13:13 15:40 27:17 38:11 64:12 69:19 74:4 75:9 77:1 78:24 83:33 88:8 115:29 119:12 129:34 133:24 142:24 152:22 163:8 166:32 173:24 179:16 182:7 197:9 202:13 206:16 215:10 224:18 246:6 254:48 289:7"
       ],
       [
        5,
        0,
        "100 0:65 1:13 3:88 4:98 8:15 11:34 13:34 15:23 31:15 38:16 39:8 42:1 72:7 73:23 75:1 78:7 83:38 84:11 92:14 115:34 119:28 129:26 131:1 134:18 142:11 152:10 163:2 166:13 169:1 172:9 174:31 223:11 224:5 231:14 254:33 274:37 289:6"
       ],
       [
        42,
        0,
        "100 0:34 3:72 4:94 8:15 10:64 13:32 15:39 24:17 27:6 38:8 39:1 41:1 42:6 54:24 64:5 65:4 69:7 72:16 82:5 83:12 84:2 88:1 92:12 118:31 119:5 129:21 133:38 142:27 163:22 166:27 172:27 190:1 223:7 224:18 254:22 262:24 265:25 268:1 274:30"
       ]
      ]
     ],
     [
      46,
      0,
      [
       [
        16,
        0,
        "100 0:21 1:42 3:40 4:95 5:27 10:40 11:9 13:70 21:15 38:3 42:6 71:6 72:5 73:33 75:4 78:26 86:2 115:7 125:6 129:12 131:1 135:28 146:3 159:42 163:9 166:18 169:1 172:12 173:1 182:59 224:38 226:29 231:10 254:29 257:2 267:8 274:46"
       ],
       [
        9,
        0,
        "1000 0:592 1:292 3:662 4:919 5:153 10:253 19:222 26:311 38:218 72:337 73:86 75:80 80:93 83:232 115:20 129:208 133:151 136:125 151:37 153:54 155:59 159:337 162:80 166:207 173:211 182:337 198:61 209:347 215:80 222:166 226:161 231:164 254:461 262:35 273:41 274:58 276:286"
       ],
       [
        23,
        0,
        "100 0:40 1:38 3:91 4:79 8:38 10:51 13:42 14:7 25:4 27:17 38:4 42:18 65:6 69:19 73:24 75:14 80:18 82:14 83:11 115:15 118:16 125:7 129:15 131:1 133:42 138:2 166:38 173:6 182:8 209:32 215:12 224:20 231:7 249:1 254:40 274:16"
       ],
       [
        7,
        0,
        "1000 0:550 1:107 3:718 4:650 5:234 8:45 10:215 13:326 26:123 36:5 37:145 38:7 42:23 63:349 65:143 82:22 83:259 88:78 92:328 93:18 115:448 116:65 118:20 129:390 131:326 135:174 155:259 159:281 160:38 161:83 166:68 172:106 182:281 209:10 224:278 226:125 274:640 276:9 287:203"
       ],
       [
        32,
        0,
        "100 1:45 3:83 4:67 5:32 8:25 10:36 11:9 13:65 14:21 26:4 27:6 42:13 65:3 72:10 73:26 74:15 75:14 77:1 82:10 83:5 92:8 115:11 129:17 133:36 159:15 163:20 173:16 206:22 209:38 215:2 222:7 224:32 226:14 235:15 238:7 274:24 276:37"
       ]
      ]
     ],
     [
      40,
      0,
      [
       [
        16,
        0,
        "1000 0:113 2:23 4:961 5:250 8:234 10:394 11:242 13:477 15:197 21:177 26:37 27:205 44:568 66:33 71:3 72:59 73:208 75:19 78:7 79:19 80:86 84:132 91:147 115:132 129:325 135:276 163:235 165:38 166:164 173:212 182:571 224:416 238:19 254:227 260:49 263:19 265:3 267:147 274:424 297:295"
       ],
       [
        9,
        0,
        "1000 0:771 1:52 4:828 5:78 10:149 15:302 21:73 26:208 27:3 38:264 44:334 66:259 72:111 73:75 75:171 76:102 80:7 83:369 94:165 115:280 129:363 131:171 136:35 152:46 166:71 173:340 179:52 182:334 209:203 224:128 226:99 231:143 238:6 254:521 262:10 273:154 274:272 276:124 297:447"
       ],
       [
        23,
        0,
        "1000 0:617 2:92 4:971 8:127 10:326 11:27 13:284 14:28 15:531 38:340 69:53 73:233 78:163 80:11 82:28 83:257 84:370 115:81 119:358 126:28 129:184 135:191 166:200 172:284 173:237 179:344 181:24 190:3 209:301 223:209 224:44 254:505 260:27 263:28 265:54 267:69 274:246 297:257"
       ],
       [
        7,
        0,
        "1000 0:506 4:874 5:113 10:379 13:208 15:135 21:35 26:279 38:289 39:168 42:28 44:257 47:14 66:24 83:52 91:556 92:235 94:120 100:5 115:404 117:5 119:5 129:458 131:111 135:246 138:11 161:120 163:240 166:117 172:7 173:49 182:257 209:338 222:222 223:30 273:130 274:396 276:48 297:622 302:20"
       ],
       [
        32,
        0,
        "1000 0:294 1:294 4:965 5:115 8:151 10:399 11:156 13:426 14:34 15:257 26:38 41:234 42:21 44:5 54:206 66:102 73:450 76:393 78:60 82:34 83:42 84:118 92:243 96:205 115:293 129:294 135:153 161:34 166:244 172:166 179:147 181:22 190:12 209:108 223:188 224:365 274:440 276:177 297:286"
       ]
      ]
     ],
     [
      17,
      0,
      [
       [
        16,
        0,
        "100 0:28 1:27 3:58 4:82 5:25 10:45 13:61 15:21 21:8 44:24 66:12 73:39 75:17 80:12 91:27 106:9 115:6 129:11 131:3 135:16 142:10 146:15 163:14 166:23 169:17 182:41 224:48 226:8 231:5 246:2 249:14 254:25 274:48"
       ],
       [
        9,
        0,
        "100 0:76 1:4 3:90 4:80 5:7 10:16 15:41 38:22 39:26 52:27 54:6 64:6 66:31 72:24 75:19 83:5 106:10 111:2 115:32 125:1 129:25 131:8 136:9 146:4 165:1 166:32 182:2 209:37 222:7 223:7 226:9 231:23 238:13 249:1 254:40 274:36 276:24"
       ],
       [
        23,
        0,
        "100 0:45 1:12 3:78 4:89 10:47 13:39 14:7 15:27 38:17 39:12 69:15 71:18 72:1 73:16 75:10 92:7 106:5 115:29 119:24 129:32 131:1 135:19 142:21 152:8 163:26 166:24 169:1 182:14 190:7 209:31 223:3 224:24 238:1 246:2 254:32 260:1 274:48 289:15"
       ],
       [
        7,
        0,
        "100 0:59 1:5 3:77 4:84 5:9 10:30 13:35 15:17 34:13 38:5 39:34 44:14 64:5 66:16 83:7 91:37 92:26 100:3 101:2 115:52 117:6 125:7 129:40 131:10 135:11 146:14 161:9 165:1 166:37 169:3 182:22 209:25 222:20 224:10 226:8 274:53"
       ],
       [
        32,
        0,
        "100 0:22 1:32 3:75 4:71 5:24 10:24 13:60 14:28 15:15 38:2 44:7 66:22 71:8 72:19 73:20 74:9 75:14 76:24 83:6 92:16 115:27 129:23 131:14 133:14 142:22 152:14 161:4 163:25 166:4 179:8 180:9 181:5 190:1 206:11 209:16 224:51 257:2 274:42 276:20"
       ]
      ]
     ],
     [
      29,
      0,
      [
       [
        16,
        0,
        "100 0:49 1:30 3:43 4:90 5:31 8:1 11:9 13:37 14:9 15:17 26:6 32:6 41:1 44:14 65:7 66:33 71:2 72:12 73:43 78:27 91:10 125:13 129:10 135:18 136:4 138:12 142:23 159:10 166:39 173:19 179:14 182:41 202:2 224:48 231:15 232:2 254:19 257:9 274:30"
       ],
       [
        9,
        0,
        "100 0:79 3:63 4:88 5:12 14:7 15:50 22:7 26:20 38:14 52:15 57:2 65:11 66:25 72:24 73:24 83:32 119:8 129:33 133:15 146:14 159:20 166:14 172:20 173:15 179:12 182:21 206:1 209:24 215:3 222:4 224:16 231:12 248:1 254:49 274:26 276:25"
       ],
       [
        23,
        0,
        "100 0:63 1:14 3:57 4:85 8:6 11:22 13:32 14:13 15:27 26:4 38:19 42:5 54:15 65:12 73:25 78:21 83:35 88:1 114:2 119:32 125:16 129:33 133:15 135:7 142:25 163:14 166:3 172:4 173:28 179:10 182:16 206:14 209:30 224:15 254:50 268:1 274:25 289:13"
       ],
       [
        7,
        0,
        "100 0:59 1:8 3:58 4:91 5:35 13:17 14:4 15:1 22:8 26:22 34:5 38:8 41:21 42:18 66:11 83:37 91:47 92:3 119:2 125:20 129:37 133:25 135:4 136:17 142:20 150:3 155:7 160:8 163:6 166:27 173:19 182:41 209:46 222:33 274:27 289:10"
       ],
       [
        32,
        0,
        "100 0:51 1:25 3:49 4:83 5:24 8:3 11:12 13:35 14:11 15:37 26:8 41:1 42:2 57:4 59:3 65:11 66:32 72:18 73:51 78:9 83:28 92:21 100:4 111:4 129:24 133:12 142:27 159:2 172:26 173:23 179:38 209:9 224:44 235:1 257:16 274:20 276:40 308:2"
       ]
      ]
     ]
    ]
   ],
   [
    41,
    [
     [
      6,
      0,
      [
       [
        16,
        0,
        "1000 0:439 3:403 4:844 10:560 13:560 15:383 18:140 21:193 29:61 31:17 35:3 42:44 51:134 73:419 75:134 81:230 86:50 88:21 91:140 93:16 98:79 109:282 131:155 136:10 137:33 150:25 159:545 163:122 166:185 173:223 175:5 176:111 182:438 243:77 254:369 274:460 282:158 289:51"
       ],
       [
        9,
        0,
        "1000 0:700 3:715 4:894 10:299 15:415 19:128 27:269 29:152 42:130 43:36 49:285 50:93 52:150 75:105 81:249 83:300 96:30 98:105 109:85 115:83 119:17 131:19 136:284 151:11 152:84 154:37 159:284 166:268 174:31 182:166 188:86 209:446 243:108 254:730 264:54 273:66 274:115"
       ],
       [
        23,
        0,
        "1000 0:815 3:563 4:656 10:124 13:36 14:59 15:588 27:23 33:124 42:70 43:290 60:212 65:125 73:7 75:218 77:1 78:134 86:284 92:106 109:72 115:226 118:88 131:33 136:254 155:50 163:111 166:473 173:182 174:145 176:52 205:23 209:514 248:74 249:77 254:621 274:278 282:224 289:212"
       ],
       [
        7,
        0,
        "1000 0:484 3:760 4:916 5:6 10:436 13:324 14:71 15:67 18:287 19:35 27:3 29:100 34:251 42:269 43:331 49:190 81:239 87:71 91:318 92:285 96:15 100:11 109:6 115:306 119:56 120:159 122:71 131:83 136:174 154:70 155:93 159:167 163:509 172:64 174:50 182:223 202:83 209:256 274:250"
       ],
       [
        32,
        0,
        "100 0:46 3:54 4:77 10:42 13:30 14:10 15:59 18:1 29:17 33:7 34:14 42:10 52:5 60:22 65:10 73:54 74:6 75:5 81:20 83:2 92:47 109:7 111:6 115:19 122:6 150:3 159:27 163:32 172:33 173:11 202:6 209:18 238:8 243:13 249:10 274:13 276:31 282:22"
       ]
      ]
     ],
     [
      23,
      0,
      [
       [
        16,
        0,
        "1000 0:651 3:443 4:787 10:348 13:204 15:417 19:103 21:45 33:143 38:99 49:10 58:109 60:81 65:70 73:427 75:142 78:69 86:73 109:111 115:117 122:204 131:105 136:33 138:149 142:483 163:14 166:452 172:252 173:74 176:90 182:364 205:24 215:139 224:223 229:54 254:421 265:8 274:463 290:169"
       ],
       [
        26,
        0,
        "100 0:83 2:10 3:48 4:63 10:16 13:12 15:39 33:3 38:9 58:24 60:9 64:27 65:22 73:35 75:14 77:2 80:28 83:14 85:5 92:16 115:14 118:18 119:1 122:27 131:26 136:14 138:4 142:51 166:22 173:32 176:8 215:8 224:16 229:3 254:44 264:6 272:11 273:10 282:11"
       ],
       [
        21,
        0,
        "1000 0:852 2:169 3:722 4:426 10:147 13:66 15:481 21:18 33:80 64:178 65:131 75:276 77:72 78:117 83:206 88:166 92:299 115:316 119:74 122:109 131:193 136:56 142:277 152:241 163:16 166:417 172:168 173:34 182:276 202:53 205:119 206:93 215:395 224:44 227:112 243:85 246:167 254:470"
       ],
       [
        5,
        0,
        "1000 0:845 2:182 3:568 4:718 8:20 13:154 14:154 15:176 19:148 30:12 31:28 42:75 49:35 51:29 73:127 75:281 83:308 92:165 115:247 119:230 122:196 131:268 138:182 142:431 152:295 166:140 175:169 176:160 215:126 222:56 224:36 231:145 243:41 254:412 264:137 274:368 282:212 290:15 297:219"
       ],
       [
        42,
        0,
        "100 0:81 2:1 3:52 4:54 10:18 13:6 15:42 19:18 38:9 49:13 58:30 60:10 63:22 65:9 75:22 83:38 85:6 88:13 92:21 116:13 118:6 119:6 122:12 131:25 138:11 142:47 166:22 172:36 205:9 215:22 222:3 224:14 254:50 262:11 264:11 265:3 273:4 274:32 290:4"
       ]
      ]
     ],
     [
      46,
      0,
      [
       [
        16,
        0,
        "100 0:14 2:23 3:42 4:98 5:34 8:38 10:49 13:55 14:1 19:13 21:4 29:2 37:1 49:4 50:6 73:32 75:1 85:6 107:30 115:17 131:1 136:15 138:8 145:3 159:57 163:2 166:28 172:17 173:12 182:50 222:11 224:17 230:3 243:15 254:32 264:17 274:45"
       ],
       [
        9,
        0,
        "1000 0:772 1:352 2:13 3:621 4:621 5:84 14:143 20:85 28:159 37:166 42:163 50:78 60:241 65:114 73:105 75:264 80:222 83:322 107:133 111:22 115:77 120:93 122:150 136:192 140:62 146:64 152:11 154:13 159:228 166:295 173:101 188:137 209:506 215:235 222:227 231:292 254:528 264:102 276:146"
       ],
       [
        23,
        0,
        "100 0:65 1:37 3:69 4:59 8:30 10:5 13:21 14:28 19:1 21:3 33:13 38:13 49:9 60:12 65:16 73:1 75:23 78:31 83:16 85:17 115:33 118:3 122:18 124:2 131:17 136:12 138:13 146:18 166:34 209:64 215:11 224:4 229:22 248:9 254:60 264:4 273:14 274:2"
       ],
       [
        7,
        0,
        "100 0:48 2:37 3:72 4:65 5:34 10:5 13:50 14:11 28:7 37:5 38:1 42:18 43:46 49:5 50:10 63:7 64:14 65:26 85:15 88:7 92:1 115:57 116:7 131:31 136:5 138:17 159:27 163:3 173:4 177:13 205:2 209:28 222:47 229:7 274:58 282:11"
       ],
       [
        32,
        0,
        "100 0:25 1:21 2:41 3:54 4:55 5:42 8:10 13:58 14:32 19:12 28:1 42:25 60:17 73:28 74:1 75:42 83:21 85:27 92:4 107:11 109:1 115:11 136:11 150:4 159:38 163:4 173:31 205:26 209:55 215:4 222:34 224:9 238:3 243:14 249:6 251:1 274:15 276:16"
       ]
      ]
     ],
     [
      40,
      0,
      [
       [
        16,
        0,
        "100 0:47 2:25 4:76 5:23 8:17 10:19 13:45 14:8 15:21 21:29 38:1 44:57 49:1 58:9 60:23 65:13 73:54 75:10 80:11 81:6 85:23 91:10 107:7 122:18 138:15 145:2 166:26 172:11 173:34 182:33 215:14 224:35 229:3 254:32 260:2 274:28 290:4 297:9"
       ],
       [
        9,
        0,
        "1000 0:791 2:197 4:787 5:23 10:169 14:15 15:295 28:94 34:132 35:39 37:80 38:147 42:173 43:161 44:61 58:166 73:188 74:39 75:172 76:244 81:57 83:141 96:168 115:243 122:437 131:115 136:125 145:79 166:297 173:295 182:234 188:96 209:333 215:197 222:208 231:89 254:354 273:119 274:186 297:334"
       ],
       [
        23,
        0,
        "100 0:67 2:33 4:90 7:3 10:22 13:32 14:9 15:42 38:33 41:7 58:26 73:32 75:5 78:16 80:9 83:12 85:37 88:4 115:7 119:35 122:13 136:23 145:12 163:15 166:12 172:6 173:32 209:50 222:3 224:9 227:4 246:9 254:44 260:4 265:2 290:6 297:36"
       ],
       [
        7,
        0,
        "1000 0:634 2:269 4:856 5:140 10:191 13:268 14:32 15:111 24:147 34:35 35:132 36:21 38:234 42:122 43:144 44:203 58:135 60:17 83:123 85:154 91:476 100:96 115:304 122:285 127:10 131:125 136:325 145:162 163:66 166:197 173:299 174:40 182:217 209:437 211:14 222:298 273:146 274:195 282:100 297:374"
       ],
       [
        32,
        0,
        "100 0:50 2:34 4:72 5:22 10:5 13:46 14:21 15:32 19:5 33:3 38:9 41:36 44:18 54:18 58:6 60:18 65:18 73:41 75:8 76:49 83:5 85:53 115:21 122:17 131:8 136:15 152:3 166:22 172:15 173:17 209:31 215:6 222:36 224:13 274:25 276:10 297:1"
       ]
      ]
     ],
     [
      17,
      0,
      [
       [
        16,
        0,
        "100 0:26 1:29 2:16 3:63 4:99 5:9 10:63 13:64 15:12 21:11 29:9 34:4 37:11 38:13 44:14 50:3 51:19 73:63 81:33 91:23 107:9 109:26 136:6 142:12 145:3 146:1 163:21 182:36 222:25 231:14 249:22 254:10 264:3 274:29"
       ],
       [
        9,
        0,
        "1000 0:758 2:63 3:585 4:779 10:43 14:197 15:413 28:85 34:116 44:65 50:211 52:197 58:136 60:102 62:40 64:22 74:127 75:52 76:207 80:162 83:128 107:113 115:121 116:149 122:201 136:207 145:117 146:403 163:44 166:399 180:18 188:117 209:518 222:197 231:218 249:11 254:601 273:123 274:79"
       ],
       [
        23,
        0,
        "100 0:83 2:12 3:61 4:73 8:3 10:3 13:4 14:13 15:48 38:19 51:14 58:3 60:7 64:13 75:23 80:11 85:27 88:3 92:24 107:11 115:26 122:13 131:4 136:23 142:28 163:4 166:63 205:10 209:61 222:5 224:3 227:3 231:23 246:3 249:9 254:43 265:19 274:7 290:7"
       ],
       [
        7,
        0,
        "100 0:63 1:7 2:20 3:83 4:86 10:22 13:30 14:13 15:24 34:24 38:9 43:20 44:7 50:24 60:7 62:8 80:2 88:3 91:43 92:22 107:5 115:50 116:1 122:9 136:16 145:9 146:16 152:3 163:11 166:36 202:12 205:5 209:43 222:25 229:17 273:10 274:19"
       ],
       [
        32,
        0,
        "100 0:43 1:8 2:28 3:75 4:53 5:9 8:6 10:1 13:49 14:46 15:50 28:9 38:10 44:17 50:22 60:7 73:21 74:5 75:40 76:24 80:6 81:6 85:17 92:22 107:1 111:11 115:18 146:6 163:7 166:22 177:4 205:38 209:48 222:28 224:14 227:5 249:7 274:23 276:4"
       ]
      ]
     ],
     [
      29,
      0,
      [
       [
        16,
        0,
        "100 0:45 1:24 2:13 3:48 4:65 5:39 13:49 14:14 15:6 18:4 33:2 34:1 44:21 51:4 65:34 73:47 81:21 91:8 107:3 122:22 131:18 136:12 138:11 140:2 142:40 159:7 163:5 166:10 173:21 182:49 205:15 215:19 224:24 229:1 243:24 254:28 274:48 282:1"
       ],
       [
        9,
        0,
        "100 0:84 1:14 2:12 3:69 4:72 5:2 14:13 15:40 18:13 27:8 38:4 44:10 49:23 50:4 52:21 60:27 65:27 73:34 76:1 81:25 83:29 107:6 111:1 122:11 136:12 146:20 159:8 166:6 173:16 182:2 209:41 215:14 222:15 231:32 254:64 276:26"
       ],
       [
        23,
        0,
        "100 0:88 2:23 3:43 4:84 13:11 14:11 15:35 18:8 31:4 38:8 42:14 49:4 51:5 58:11 60:15 65:11 73:30 78:18 83:18 88:4 92:3 118:11 119:14 122:29 136:27 142:41 166:35 172:5 173:17 176:8 182:8 209:52 215:4 224:11 227:4 231:6 249:14 254:54 274:4 282:19"
       ],
       [
        7,
        0,
        "100 0:66 1:4 2:19 3:44 4:81 5:30 13:17 14:2 15:19 18:4 34:5 41:13 42:9 49:24 60:17 83:51 88:2 91:57 93:18 100:14 101:1 111:3 122:36 136:45 146:46 159:5 163:6 166:17 172:9 176:17 182:34 209:47 222:26 231:6 274:4 282:3"
       ],
       [
        32,
        0,
        "100 0:60 1:9 2:39 3:49 4:58 5:6 13:39 14:32 15:51 38:9 42:3 44:4 50:15 60:28 65:41 73:66 76:14 78:1 81:23 92:41 111:13 122:19 142:4 146:1 150:3 159:11 172:33 173:2 179:9 209:20 215:5 224:38 249:5 257:13 274:12 276:22 282:12"
       ]
      ]
     ]
    ]
   ],
   [
    35,
    [
     [
      6,
      0,
      [
       [
        16,
        0,
        "10000 0:4985 1:1814 3:4986 4:7850 5:1027 10:2576 11:1410 13:5014 15:2884 29:2382 52:125 65:1343 66:2236 72:159 75:806 77:375 80:204 81:1322 91:2680 115:1868 125:1646 135:1423 138:735 150:1934 159:2607 162:747 165:1401 173:2638 175:889 182:3843 243:4266 254:1989 264:617 265:750 269:215 274:5733 282:1169 290:759 311:759"
       ],
       [
        30,
        0,
        "10000 0:5952 4:9142 5:703 11:2456 12:887 13:2632 15:3842 29:3258 33:329 42:2164 45:17 46:4029 49:717 52:697 66:2406 74:134 81:1214 85:3467 86:134 91:841 96:226 100:723 113:37 115:1205 116:857 119:771 122:925 125:1656 133:2568 154:82 159:3910 165:857 175:421 182:3381 209:4211 249:3373 254:4035 274:2993 282:2923"
       ],
       [
        23,
        0,
        "1000 0:553 1:198 3:763 4:691 10:330 11:116 13:446 15:252 41:52 42:250 46:247 64:190 65:130 69:89 71:58 75:178 77:31 80:131 86:79 115:68 119:303 122:20 133:228 135:164 150:38 155:51 165:186 173:72 176:295 182:57 205:122 209:169 243:199 254:358 274:403 282:179 289:148 290:25 311:157"
       ],
       [
        7,
        0,
        "1000 0:825 1:149 3:600 4:831 5:132 10:41 13:174 29:330 42:402 46:161 49:56 64:165 66:255 81:266 85:146 91:264 92:138 109:12 113:160 115:169 122:263 125:56 133:105 135:31 138:280 140:48 150:2 154:142 159:80 161:168 165:168 172:88 176:44 182:146 209:390 274:402 282:107 289:168 311:54"
       ],
       [
        46,
        0,
        "1000 0:482 1:228 3:465 4:890 5:266 10:251 13:517 21:98 29:161 42:221 46:271 50:89 64:109 65:109 68:88 69:84 72:56 80:153 85:58 114:44 115:152 122:104 134:110 135:197 138:99 154:15 159:429 165:109 173:139 182:225 209:304 243:246 254:377 264:146 274:339 276:126 282:250 311:104"
       ]
      ]
     ],
     [
      23,
      0,
      [
       [
        16,
        0,
        "1000 0:612 1:158 3:523 4:718 10:118 11:268 13:367 15:295 29:68 33:19 38:165 41:14 58:25 65:281 78:27 80:67 86:110 115:348 122:196 129:282 134:52 135:85 138:36 142:365 165:157 172:107 173:93 176:132 182:450 205:123 215:17 224:168 243:218 254:306 265:205 269:153 274:593 290:129"
       ],
       [
        26,
        0,
        "1000 0:571 1:168 2:112 3:651 4:650 10:135 11:293 13:428 15:242 38:89 41:75 42:29 46:191 49:85 58:51 64:302 65:155 72:112 75:193 77:11 80:476 82:118 92:36 115:105 119:261 122:222 129:210 135:265 142:348 150:46 173:83 176:147 182:123 205:230 224:237 254:312 264:89 272:89 282:173"
       ],
       [
        21,
        0,
        "1000 0:514 2:117 3:716 4:733 10:283 11:201 13:388 15:268 38:190 46:285 60:87 64:172 65:170 71:44 74:96 77:199 78:239 85:1 114:76 115:241 119:229 122:184 129:343 133:270 142:146 146:82 152:312 165:64 173:189 182:170 205:115 224:22 227:96 243:176 249:54 254:165 255:261 270:94 282:23"
       ],
       [
        5,
        0,
        "1000 0:704 2:195 3:647 4:913 11:295 13:295 15:123 18:30 29:136 31:16 38:31 41:68 46:195 51:1 72:298 75:86 82:86 115:313 119:294 122:236 129:208 133:27 138:259 142:211 146:140 152:424 176:262 215:2 224:100 229:31 231:77 254:319 269:83 274:439 282:344 289:107 290:39 297:7"
       ],
       [
        42,
        0,
        "1000 0:679 1:150 2:12 3:602 4:524 10:320 13:215 15:179 29:118 38:95 42:176 46:89 49:20 51:19 60:139 64:416 65:123 72:125 75:293 78:128 82:280 85:107 100:58 116:58 119:213 122:397 129:263 134:167 135:108 142:397 165:55 172:270 222:226 224:4 254:160 262:46 264:164 265:209 274:433 282:150"
       ]
      ]
     ],
     [
      46,
      0,
      [
       [
        16,
        0,
        "1000 0:415 1:82 2:160 3:235 4:891 5:256 8:172 10:253 11:74 13:584 21:308 29:41 50:3 65:9 72:227 75:76 80:7 114:28 115:204 122:56 124:41 126:22 129:331 135:75 143:22 146:79 159:643 165:108 172:206 173:66 177:96 182:640 224:234 243:178 254:359 264:84 269:108 274:615 282:124"
       ],
       [
        9,
        0,
        "1000 0:807 1:94 3:470 4:832 5:119 10:72 18:20 19:254 20:58 38:191 50:147 60:87 64:6 65:167 72:275 80:175 114:52 120:192 122:208 129:507 136:64 146:208 152:106 154:4 155:72 159:321 165:2 172:246 182:365 188:77 209:222 224:66 231:24 243:125 254:599 269:161 273:325 276:334"
       ],
       [
        23,
        0,
        "100 0:55 1:43 2:15 3:77 4:66 8:18 11:44 13:44 42:18 46:8 49:2 51:10 64:33 65:10 75:22 77:3 80:9 82:9 85:8 115:36 118:4 122:11 129:7 134:13 135:7 138:4 140:2 146:15 165:12 205:11 209:44 224:17 229:24 254:33 274:41 282:13 290:11 311:3"
       ],
       [
        7,
        0,
        "1000 0:797 1:167 2:185 3:515 4:780 5:176 10:24 12:2 13:202 29:105 37:24 42:269 49:47 63:28 64:191 65:163 85:250 92:18 115:384 122:238 129:153 135:210 138:144 146:203 159:245 161:56 165:210 172:52 173:76 182:42 205:9 209:540 222:202 229:229 274:382 276:217 282:191 287:336 311:32"
       ],
       [
        32,
        0,
        "100 0:40 1:26 2:33 3:57 4:61 5:30 8:8 10:16 11:11 13:50 42:9 60:7 72:23 75:38 82:7 85:34 92:6 109:5 114:26 122:7 129:17 135:10 136:9 150:17 159:35 173:22 205:23 209:51 215:13 222:27 238:5 241:3 243:17 274:24 276:34 311:3"
       ]
      ]
     ],
     [
      40,
      0,
      [
       [
        16,
        0,
        "1000 0:454 1:34 4:891 5:164 8:303 10:182 11:198 13:351 15:124 20:164 21:179 44:440 58:44 65:108 66:21 71:23 72:179 77:91 80:209 81:310 91:61 122:331 129:454 135:41 150:96 165:69 172:252 173:189 182:602 205:39 224:242 254:295 260:39 262:194 264:69 269:11 274:307 282:192 297:160"
       ],
       [
        9,
        0,
        "1000 0:835 1:100 4:871 10:164 15:162 19:153 20:10 37:47 38:206 42:82 49:104 52:83 60:17 64:128 66:167 72:47 76:273 81:312 82:83 115:149 122:423 129:572 152:257 155:14 161:128 172:15 173:123 182:406 205:27 209:88 224:164 229:9 254:408 262:164 264:105 273:52 274:436 276:115 297:576"
       ],
       [
        23,
        0,
        "1000 0:622 2:149 4:889 8:102 10:214 11:163 13:320 15:397 36:27 38:272 41:59 46:149 58:241 71:187 74:57 75:25 78:58 80:317 85:144 115:83 119:365 122:154 129:236 135:216 143:85 152:8 155:45 165:110 172:353 182:68 209:476 224:125 254:463 265:102 270:110 274:103 282:227 289:23 290:37 297:319"
       ],
       [
        7,
        0,
        "1000 0:830 1:198 4:839 10:169 13:169 20:65 34:79 37:36 38:315 42:200 51:43 62:43 64:116 66:76 81:281 82:71 85:96 91:525 92:108 115:185 116:43 119:31 122:474 129:477 135:168 138:10 150:44 152:86 161:116 165:89 172:186 176:4 182:234 209:358 222:169 272:85 273:141 274:331 282:99 297:525"
       ],
       [
        32,
        0,
        "100 0:48 1:32 2:6 4:83 5:4 10:20 11:27 13:51 15:5 29:3 41:33 44:11 54:17 58:10 60:10 65:16 72:4 76:66 80:7 81:15 85:20 114:9 115:34 122:13 129:41 135:10 150:16 165:6 172:9 209:23 222:34 224:17 264:1 272:7 274:54 276:1 282:27 297:12"
       ]
      ]
     ],
     [
      17,
      0,
      [
       [
        16,
        0,
        "1000 0:523 1:275 3:600 4:916 5:63 8:114 10:412 13:476 20:123 21:84 37:9 38:261 44:152 52:148 66:79 72:98 75:66 80:200 81:323 91:113 110:126 114:106 115:19 124:183 126:16 129:408 135:107 142:169 143:16 165:83 169:83 177:109 182:399 229:20 243:235 249:46 254:444 264:95 265:13 274:393"
       ],
       [
        9,
        0,
        "1000 0:943 1:78 3:740 4:689 5:40 10:15 15:229 20:149 21:83 38:62 51:23 52:369 60:241 64:303 66:187 72:175 74:51 75:154 81:214 115:145 116:14 122:259 129:459 146:254 152:270 161:105 165:69 182:18 202:37 209:196 224:56 229:155 231:11 241:4 254:510 264:102 269:2 273:40 274:483 276:188"
       ],
       [
        23,
        0,
        "1000 0:611 1:33 2:122 3:640 4:870 10:388 13:368 15:256 29:119 38:227 46:196 51:130 58:47 64:30 69:15 71:119 74:19 75:108 80:118 114:247 119:354 122:107 129:268 135:198 142:359 143:20 150:68 152:31 165:129 182:161 209:372 243:192 254:438 264:105 270:29 274:403 282:150 290:84"
       ],
       [
        7,
        0,
        "1000 0:741 1:223 3:787 4:761 5:80 10:130 12:47 13:258 15:17 20:34 29:132 34:46 38:168 51:128 60:132 64:238 66:29 81:360 85:80 91:420 92:54 113:87 114:16 115:326 119:2 122:212 129:495 135:50 146:77 152:46 154:228 161:238 165:20 205:86 209:382 222:258 274:571 287:62 289:123"
       ],
       [
        32,
        0,
        "100 0:56 1:50 3:69 4:73 5:6 8:2 10:36 13:42 60:9 66:13 71:9 72:9 75:26 76:30 81:47 85:10 92:24 111:6 114:16 115:13 122:5 129:47 133:1 142:8 150:26 152:11 165:1 205:7 209:31 222:12 224:28 248:8 249:6 264:9 274:49 276:2 282:10"
       ]
      ]
     ],
     [
      29,
      0,
      [
       [
        16,
        0,
        "1000 0:504 1:227 3:495 4:826 5:277 8:68 11:218 13:495 15:35 18:109 38:29 52:54 65:173 66:38 72:132 77:61 81:324 91:1 122:304 124:6 129:417 135:119 138:51 142:263 150:140 159:194 172:104 173:196 177:108 182:504 205:84 206:89 224:220 243:206 254:161 265:280 269:33 274:580 311:40"
       ],
       [
        9,
        0,
        "1000 0:915 1:122 3:620 4:725 11:84 15:403 38:59 46:33 49:110 52:327 60:218 65:246 66:21 72:89 76:73 81:77 82:56 114:151 120:84 122:237 129:289 133:180 135:4 146:300 155:6 159:79 160:28 172:116 182:99 209:415 215:151 224:50 229:148 254:656 265:96 269:122 274:288 276:420 297:62"
       ],
       [
        23,
        0,
        "100 0:59 1:6 2:27 3:59 4:80 11:40 13:40 15:32 38:6 41:11 46:18 51:29 64:13 65:19 71:3 77:5 82:9 114:19 119:19 122:21 129:4 133:22 136:6 142:36 150:6 173:4 176:8 182:22 205:6 209:38 224:21 229:3 248:3 254:38 264:12 265:1 274:38 282:18"
       ],
       [
        7,
        0,
        "100 0:83 1:21 3:58 4:74 5:13 12:3 13:16 34:8 38:6 42:20 49:14 51:6 60:1 64:9 65:16 81:18 82:24 91:39 111:12 114:10 122:41 129:44 135:11 138:12 142:7 146:18 150:16 161:8 172:11 182:29 209:43 222:16 229:6 274:33 276:20 282:10 289:25"
       ],
       [
        32,
        0,
        "1000 0:660 1:152 2:54 3:369 4:645 5:158 11:181 13:339 15:196 46:56 60:147 65:340 66:65 72:206 76:346 77:59 87:14 92:48 111:113 122:378 129:365 133:181 140:48 142:296 150:354 173:275 176:95 177:11 179:251 202:4 206:48 209:130 222:149 224:134 257:158 263:9 264:98 274:411 276:418 282:231"
       ]
      ]
     ]
    ]
   ],
   [
    42,
    [
     [
      6,
      0,
      [
       [
        16,
        0,
        "1000 0:566 1:143 3:339 4:733 5:50 10:383 13:384 15:225 21:128 42:106 60:257 66:321 75:149 85:208 86:92 88:37 91:119 98:63 107:21 109:306 125:123 131:8 133:154 137:32 138:283 159:445 161:79 163:15 166:615 169:83 173:132 180:37 240:27 243:48 254:266 260:270 266:237 274:368 282:157"
       ],
       [
        9,
        0,
        "10000 0:7817 3:8075 4:6942 5:1269 10:912 15:2534 19:2256 27:740 34:1230 42:4804 43:1856 44:207 49:1573 50:1805 60:1767 63:2509 64:78 66:4732 75:3057 83:3028 96:157 107:814 109:904 118:359 125:1119 131:153 134:3010 159:597 165:1136 166:3405 172:1924 238:262 241:207 243:1277 254:4057 260:1138 273:2166 274:261"
       ],
       [
        23,
        0,
        "1000 0:619 3:663 4:657 10:259 11:120 13:254 15:518 42:189 43:214 60:197 63:264 65:21 72:7 75:265 78:85 82:100 85:138 88:55 92:420 109:89 113:19 116:55 124:259 125:57 134:415 135:66 149:77 163:77 166:652 172:269 197:213 205:43 254:279 260:31 262:47 264:37 265:210 274:84 289:26 290:19"
       ],
       [
        7,
        0,
        "1000 0:749 1:37 3:718 4:657 5:105 10:145 13:225 15:105 19:9 29:114 34:271 42:502 43:354 49:30 60:63 63:280 65:84 66:426 81:83 85:217 88:196 91:113 92:247 100:25 101:37 111:100 116:258 118:101 122:100 124:148 125:32 131:5 134:304 138:150 163:250 165:236 166:193 172:130 273:16 274:219"
       ],
       [
        32,
        0,
        "1000 0:452 3:533 4:787 10:465 11:22 13:134 14:58 15:606 24:16 29:87 34:47 42:90 60:212 65:85 66:235 72:353 75:77 81:109 83:140 85:253 86:47 92:539 93:24 100:49 109:231 116:24 120:4 125:116 134:257 159:302 163:295 166:150 169:13 172:452 238:43 243:19 264:168 267:314 276:304"
       ]
      ]
     ],
     [
      23,
      0,
      [
       [
        26,
        0,
        "1000 0:415 3:589 4:652 10:345 11:53 13:246 14:185 15:287 38:129 41:150 49:183 60:236 63:95 65:322 69:71 72:154 75:25 82:111 83:27 85:172 92:144 107:124 118:112 119:215 122:259 129:177 135:410 142:363 146:46 147:22 163:390 166:249 215:67 224:193 254:349 262:212 265:133 273:221"
       ],
       [
        6,
        0,
        "1000 0:619 3:663 4:657 10:259 11:120 13:254 15:518 42:189 43:214 60:197 63:264 65:21 72:7 75:265 78:85 82:100 85:138 88:55 92:420 109:89 113:19 116:55 124:259 125:57 134:415 135:66 149:77 163:77 166:652 172:269 197:213 205:43 254:279 260:31 262:47 264:37 265:210 274:84 289:26 290:19"
       ],
       [
        19,
        0,
        "1000 0:875 3:621 4:439 11:49 14:74 15:437 19:74 21:53 24:20 38:107 58:89 60:288 63:370 65:221 71:25 74:54 75:140 82:239 88:143 92:223 107:69 116:197 119:146 129:228 134:136 142:378 147:76 165:23 166:423 172:324 197:29 215:114 223:94 246:8 254:406 264:219 266:96 274:313 290:255"
       ],
       [
        13,
        0,
        "1000 0:667 3:711 4:472 10:332 13:62 15:344 18:56 19:195 33:65 42:180 43:146 60:288 63:163 65:201 75:250 78:365 82:150 83:111 92:389 93:18 101:75 116:57 119:39 120:18 122:165 124:64 125:59 129:338 142:165 147:163 166:372 169:288 205:13 222:310 224:22 254:36 260:35 264:74 265:416 267:186"
       ],
       [
        32,
        0,
        "1000 0:430 3:431 4:729 10:332 11:227 13:37 14:9 15:582 21:3 58:342 60:226 65:98 72:193 75:39 82:43 83:454 86:44 92:501 100:133 107:72 109:26 116:133 122:75 124:44 125:63 129:92 134:249 142:417 163:126 166:215 169:9 172:556 215:74 222:265 223:121 224:30 262:326 264:213 274:158"
       ],
       [
        45,
        0,
        "100 0:70 1:15 2:6 3:46 4:69 10:14 11:14 19:2 21:15 38:17 41:13 58:6 60:24 63:30 65:23 72:11 74:4 75:2 78:3 82:6 83:28 85:23 92:19 107:12 116:4 119:15 122:34 133:47 142:53 163:6 166:33 172:31 173:6 222:2 223:19 254:24 260:30 262:12 274:15"
       ]
      ]
     ],
     [
      46,
      0,
      [
       [
        16,
        0,
        "1000 0:287 1:171 3:394 4:724 5:329 8:380 10:383 13:295 21:100 42:56 58:50 60:275 65:218 72:11 75:56 86:44 107:214 125:184 129:66 133:209 138:237 146:50 147:13 159:326 163:21 166:473 169:169 173:98 198:70 215:62 224:37 226:273 231:115 254:633 262:127 264:166 267:3 274:505 282:279"
       ],
       [
        9,
        0,
        "1000 0:642 1:105 3:612 4:612 5:233 10:124 19:238 27:93 38:109 42:207 43:114 50:62 60:387 63:243 64:144 65:48 72:52 75:207 83:348 120:131 122:142 127:55 129:389 134:153 136:112 146:142 159:244 161:76 166:168 172:274 198:51 222:82 226:275 254:498 262:81 264:161 273:73 274:333 276:76"
       ],
       [
        23,
        0,
        "1000 0:443 1:324 3:823 4:640 8:354 10:520 11:35 13:326 42:103 49:8 60:176 63:188 65:114 72:51 75:156 78:8 82:183 83:207 88:88 92:221 107:135 109:76 116:88 118:198 122:28 124:147 129:161 134:379 146:28 147:188 163:29 166:300 172:176 215:171 224:95 254:423 262:44 264:237 267:49 274:270"
       ],
       [
        7,
        0,
        "1000 0:514 1:229 3:740 4:480 5:357 10:128 13:386 36:61 42:151 43:161 49:89 62:8 63:329 65:200 83:97 85:178 88:59 92:206 100:99 101:89 116:318 118:66 125:27 129:288 131:95 134:212 138:173 147:164 159:232 166:210 172:85 205:333 222:274 223:36 226:174 274:552 276:138 282:73 287:96"
       ],
       [
        32,
        0,
        "100 0:8 1:45 3:73 4:73 5:16 8:16 10:62 11:1 13:34 14:11 42:5 60:26 65:11 72:24 74:3 75:7 78:11 83:29 92:30 100:3 107:6 109:23 120:8 129:22 134:26 143:7 159:26 163:6 172:26 215:10 222:25 223:1 226:17 262:7 264:28 267:27 274:12 276:40"
       ]
      ]
     ],
     [
      40,
      0,
      [
       [
        16,
        0,
        "1000 0:436 1:137 4:850 5:186 8:172 10:239 11:137 13:269 15:289 21:167 44:200 57:224 58:167 60:149 66:218 72:129 75:149 78:4 85:139 91:291 107:8 122:211 129:109 135:82 138:206 147:200 166:406 169:19 172:186 173:142 215:126 224:288 226:102 240:4 254:297 267:281 274:589 282:122 297:195"
       ],
       [
        9,
        0,
        "1000 0:616 4:627 5:229 10:23 14:131 15:157 19:78 21:171 34:8 42:216 43:380 44:246 57:18 58:96 60:372 63:133 66:355 75:296 76:73 83:270 96:23 100:76 116:76 119:136 122:150 129:581 136:2 166:155 172:80 173:183 215:31 222:147 224:172 226:63 231:3 254:346 262:283 273:6 274:567 297:487"
       ],
       [
        23,
        0,
        "1000 0:610 4:952 8:197 10:227 11:162 13:278 15:383 21:287 38:174 41:112 57:133 58:593 63:46 72:71 78:25 82:47 83:446 85:163 88:46 92:259 100:1 116:47 119:165 122:81 129:303 135:25 147:131 166:124 172:572 223:141 224:50 254:240 260:92 265:324 267:109 274:356 282:30 297:79 302:34"
       ],
       [
        7,
        0,
        "1000 0:805 4:604 5:101 10:93 13:132 15:121 21:19 34:93 36:233 38:16 42:234 44:121 51:23 57:165 60:158 63:333 66:249 83:337 85:254 88:63 91:344 92:205 100:62 116:359 122:291 127:36 129:356 131:237 135:121 138:49 147:272 163:73 166:14 172:294 222:121 274:520 276:53 297:421 302:69"
       ],
       [
        32,
        0,
        "1000 0:376 4:905 5:225 8:172 10:307 11:58 13:149 14:30 15:514 21:81 34:23 38:40 41:154 44:118 58:542 60:11 66:138 72:277 76:189 81:16 82:82 83:262 85:345 88:94 92:238 116:94 122:84 129:272 133:20 135:87 166:186 172:540 215:63 222:389 226:61 262:109 267:364 274:225 276:226 297:100"
       ]
      ]
     ],
     [
      17,
      0,
      [
       [
        16,
        0,
        "1000 0:226 1:346 3:717 4:755 5:252 8:65 10:460 13:543 14:60 15:137 18:52 44:58 58:37 60:244 66:256 72:59 75:244 81:41 91:391 107:159 110:5 124:45 129:55 133:149 136:98 146:96 147:294 163:208 166:204 169:183 224:487 243:6 249:140 254:199 260:2 264:163 265:111 267:71 274:544"
       ],
       [
        9,
        0,
        "1000 0:612 3:755 4:737 5:159 10:202 14:26 15:266 29:72 38:149 43:406 44:171 50:178 60:244 64:206 66:347 72:70 75:232 76:53 83:114 100:11 101:18 107:66 111:244 116:30 119:75 122:72 129:457 134:30 136:105 147:5 166:291 222:273 224:25 226:88 254:307 262:309 264:26 273:58 274:534 302:84"
       ],
       [
        23,
        0,
        "100 0:53 3:87 4:59 8:3 10:37 13:21 14:8 15:43 38:9 43:9 60:12 63:4 64:16 72:12 75:28 83:5 88:12 92:37 109:16 119:27 122:12 129:35 134:19 135:2 142:12 143:11 147:9 163:8 166:45 169:10 205:28 222:10 224:7 254:17 260:1 262:25 265:14 274:40"
       ],
       [
        7,
        0,
        "1000 0:651 1:30 3:814 4:616 5:85 10:263 13:303 15:253 29:134 34:140 38:105 43:321 44:133 51:161 60:157 63:256 66:178 85:27 88:228 91:263 92:176 100:45 101:81 113:164 116:383 119:30 122:31 125:21 129:417 135:24 147:128 156:27 166:256 205:143 222:309 224:2 226:37 273:25 274:556 276:161"
       ],
       [
        32,
        0,
        "100 0:37 1:43 3:67 4:60 10:42 13:34 14:20 15:6 44:22 60:32 66:15 72:16 75:17 76:29 83:20 88:2 92:38 100:19 107:2 109:16 116:20 122:3 124:6 129:27 134:16 135:2 142:24 146:1 166:28 202:2 205:6 222:5 224:20 226:20 264:31 267:5 274:40 276:10"
       ]
      ]
     ],
     [
      29,
      0,
      [
       [
        16,
        0,
        "1000 0:409 1:118 3:496 4:738 5:256 8:267 11:190 13:205 14:143 15:299 38:14 51:203 58:128 60:254 65:261 66:348 72:61 78:55 91:223 107:122 124:123 125:79 129:94 133:177 138:187 142:128 159:171 166:471 169:48 172:63 205:6 215:69 224:282 231:142 243:40 254:446 267:262 274:473 282:120"
       ],
       [
        9,
        0,
        "1000 0:696 3:672 4:672 5:228 14:74 15:397 24:2 27:10 43:204 44:104 49:49 50:117 60:327 63:125 65:327 66:220 72:177 76:13 81:81 83:362 111:33 119:182 120:46 122:98 129:420 134:181 146:169 159:124 166:99 172:313 215:127 222:133 224:149 243:19 254:487 264:54 267:246 274:347 276:109"
       ],
       [
        23,
        0,
        "100 0:88 3:45 4:66 11:2 13:8 14:8 15:38 38:18 42:4 51:2 58:13 60:32 63:24 65:28 69:1 78:22 83:37 88:4 92:15 119:20 122:25 125:15 129:31 134:19 135:10 142:38 166:24 172:38 173:3 224:11 254:50 260:2 264:17 266:17 267:2 268:4 274:14 282:8"
       ],
       [
        7,
        0,
        "1000 0:611 1:56 3:743 4:608 5:388 13:225 18:53 24:5 34:28 38:173 42:332 43:166 49:129 51:46 60:256 63:228 65:208 66:170 81:8 83:395 91:369 93:148 100:148 118:37 119:166 122:256 127:34 129:376 133:379 135:72 138:31 142:256 149:14 163:195 166:88 172:105 205:135 222:193 274:312"
       ],
       [
        32,
        0,
        "100 0:50 1:19 3:55 4:57 5:19 13:13 14:30 15:34 44:3 50:2 58:5 60:38 65:31 66:24 72:29 76:5 78:17 83:24 92:34 100:9 101:1 122:26 129:29 134:16 142:32 159:9 163:7 172:39 224:36 243:5 257:2 264:20 267:26 268:10 274:13 276:35"
       ]
      ]
     ]
    ]
   ],
   [
    45,
    [
     [
      14,
      0,
      [
       [
        20,
        0,
        "100 0:54 4:64 5:16 11:10 14:19 27:13 34:1 60:35 66:18 75:16 76:64 83:6 88:18 92:6 93:18 107:27 109:19 135:24 140:22 147:76 166:65 175:34 182:23 209:23 222:21 223:1 241:4 243:2 269:10 274:17 282:41 289:16 311:23"
       ],
       [
        1,
        0,
        "100 0:64 3:70 4:65 11:17 14:18 33:19 34:10 51:1 60:22 66:51 69:9 75:9 76:13 81:24 83:34 88:25 92:16 131:11 133:26 135:14 140:15 143:25 147:74 163:14 166:25 175:46 209:26 240:15 243:21 249:13 282:7 290:15"
       ],
       [
        18,
        0,
        "100 0:45 3:36 4:89 5:9 10:9 11:35 18:1 51:4 52:20 58:9 60:3 65:10 69:23 76:9 77:16 81:32 107:54 109:24 124:9 135:43 142:9 147:76 159:14 163:14 166:31 169:5 176:23 209:67 226:14 248:6 249:24 271:4 282:50"
       ],
       [
        19,
        0,
        "100 0:60 3:63 4:69 11:18 14:20 18:11 27:30 60:30 66:37 69:48 75:1 76:19 77:4 80:5 81:16 88:9 93:5 98:9 107:8 126:19 133:33 135:17 142:2 143:17 147:51 166:64 175:21 176:13 209:31 223:13 226:15 235:5 249:5 274:8 290:12 311:29"
       ]
      ]
     ],
     [
      5,
      0,
      [
       [
        7,
        0,
        "100 0:68 3:90 4:56 5:1 14:29 27:16 34:24 43:11 52:7 81:24 83:45 88:3 91:35 92:8 93:43 100:3 107:11 114:22 115:38 126:9 131:36 134:20 146:9 147:52 156:26 169:9 175:31 176:8 222:21 223:9 274:22 276:7 282:8 314:6"
       ],
       [
        14,
        0,
        "100 0:74 3:46 4:76 5:6 11:12 14:6 27:24 34:19 43:1 51:1 69:15 75:4 76:51 81:23 83:15 88:10 92:10 93:14 95:8 101:8 107:1 119:6 122:24 124:12 133:55 143:4 147:69 166:49 175:48 223:25 248:14 249:1 274:11 282:44 311:24"
       ],
       [
        19,
        0,
        "100 0:70 3:78 4:68 14:29 22:17 24:20 34:11 44:9 72:7 73:56 76:9 81:33 82:1 88:29 91:3 92:41 93:17 96:3 101:2 107:25 115:11 119:2 133:31 143:8 147:54 152:6 163:1 166:63 176:25 226:27 235:5 254:20 297:11 311:21 314:9"
       ],
       [
        33,
        0,
        "100 0:30 3:95 5:10 14:58 24:12 34:2 43:18 52:9 73:63 75:36 81:11 83:39 88:9 91:27 92:5 93:49 98:19 100:8 107:61 118:6 126:4 133:27 135:3 137:1 143:3 147:45 156:17 161:10 166:48 168:12 176:29 222:32 226:17 282:4 311:4"
       ],
       [
        26,
        0,
        "100 0:51 3:70 4:57 8:3 11:5 14:42 22:2 27:32 43:18 50:4 69:7 72:22 73:19 75:21 81:41 83:47 90:6 91:13 92:24 107:15 114:21 126:14 131:36 135:29 143:14 147:35 159:15 163:1 166:9 176:44 223:19 226:23 254:23 282:29 311:14 314:4"
       ],
       [
        40,
        0,
        "100 0:44 2:4 4:67 5:28 14:27 35:1 43:20 44:17 51:19 73:84 81:42 83:25 85:15 88:30 92:32 93:12 96:9 107:46 119:16 122:8 131:32 134:15 143:8 147:47 152:5 161:1 163:24 169:5 176:12 223:30 227:8 254:15 274:1 297:74"
       ]
      ]
     ],
     [
      19,
      0,
      [
       [
        18,
        0,
        "100 0:63 3:70 4:60 11:3 14:32 38:7 60:13 65:21 67:7 69:21 71:20 73:24 76:29 77:31 81:20 88:17 91:11 98:3 107:36 109:9 114:15 115:25 131:25 133:24 143:17 147:50 150:2 159:9 163:5 166:42 176:26 182:16 209:48 226:17 311:13"
       ],
       [
        23,
        0,
        "100 0:49 3:65 4:67 11:24 14:25 27:2 58:15 60:19 65:11 71:13 73:35 77:4 82:12 88:20 92:25 93:20 107:47 109:5 114:7 115:11 119:13 133:5 135:34 142:22 147:59 150:6 163:20 166:61 176:17 197:5 209:47 223:17 254:27 290:5 311:11"
       ],
       [
        5,
        0,
        "100 0:70 3:78 4:68 14:29 22:17 24:20 34:11 44:9 72:7 73:56 76:9 81:33 82:1 88:29 91:3 92:41 93:17 96:3 101:2 107:25 115:11 119:2 133:31 143:8 147:54 152:6 163:1 166:63 176:25 226:27 235:5 254:20 297:11 311:21 314:9"
       ],
       [
        28,
        0,
        "100 0:48 3:59 4:48 14:51 41:10 60:36 65:9 71:9 72:12 75:10 76:15 81:36 82:11 88:31 91:16 92:4 93:3 107:51 118:7 131:3 137:4 143:27 147:20 166:47 172:9 173:6 176:32 209:54 223:24 226:27 254:51 276:4 290:16 297:4 311:40"
       ],
       [
        46,
        0,
        "100 0:40 3:56 4:59 5:17 8:3 11:6 14:36 24:1 60:37 65:13 69:2 73:54 82:3 88:27 92:37 93:22 107:59 115:9 118:8 135:36 143:4 147:47 159:40 163:12 166:83 169:4 182:3 209:45 222:1 226:42 254:36 297:2 311:3"
       ]
      ]
     ],
     [
      28,
      0,
      [
       [
        7,
        0,
        "100 0:45 3:57 4:34 5:13 14:41 34:6 41:13 51:8 60:42 81:34 83:42 88:2 90:15 91:44 93:18 100:23 107:31 109:2 111:18 122:18 131:23 137:14 140:7 143:7 147:40 161:23 166:22 173:18 175:13 176:13 209:57 222:3 223:48 290:10 311:16"
       ],
       [
        14,
        0,
        "100 0:53 3:34 4:51 14:46 34:11 51:11 60:37 69:12 75:1 76:54 77:18 81:22 88:30 93:26 107:43 122:36 140:25 143:4 147:59 161:17 166:59 175:17 176:12 182:28 198:1 209:33 222:7 223:17 226:10 238:1 243:9 248:11 249:9 290:8 311:19"
       ],
       [
        19,
        0,
        "100 0:48 3:59 4:48 14:51 41:10 60:36 65:9 71:9 72:12 75:10 76:15 81:36 82:11 88:31 91:16 92:4 93:3 107:51 118:7 131:3 137:4 143:27 147:20 166:47 172:9 173:6 176:32 209:54 223:24 226:27 254:51 276:4 290:16 297:4 311:40"
       ],
       [
        33,
        0,
        "100 0:21 3:70 11:3 14:74 33:4 41:7 43:32 51:5 58:9 65:40 71:1 72:14 75:20 76:7 81:47 83:4 85:20 88:25 91:15 93:8 100:8 107:65 122:10 140:5 143:30 156:5 163:9 166:38 169:16 176:29 209:50 223:29 224:10 226:29 254:51 311:23"
       ],
       [
        26,
        0,
        "100 0:44 3:42 4:14 10:7 14:47 51:6 60:57 63:10 65:24 72:35 76:35 81:24 82:9 83:22 86:4 90:37 91:12 92:10 100:23 107:31 122:37 124:3 131:18 140:22 143:23 147:49 163:27 166:4 173:14 176:27 223:10 226:16 254:28 276:11 290:12 311:27"
       ],
       [
        40,
        0,
        "100 0:37 4:32 5:1 14:61 41:15 43:4 51:9 60:24 65:14 72:17 75:8 76:17 81:56 83:16 85:26 88:30 91:4 100:5 107:56 109:7 122:33 131:43 143:36 147:34 161:8 163:25 176:20 209:61 223:9 226:19 254:55 290:1 297:48"
       ]
      ]
     ],
     [
      33,
      0,
      [
       [
        20,
        0,
        "100 0:32 5:1 14:66 35:2 51:2 67:38 73:55 76:45 83:10 88:20 91:6 92:11 93:36 95:7 98:6 100:18 107:48 111:8 115:11 137:18 146:7 147:1 161:61 163:8 166:81 169:1 173:5 176:1 182:66 209:33 222:3 223:48 282:26 311:30"
       ],
       [
        1,
        0,
        "100 0:36 3:100 14:63 29:4 33:62 34:9 43:18 65:27 66:26 73:37 75:38 81:23 88:12 91:24 92:28 93:3 98:8 100:1 133:23 143:29 147:33 150:12 156:6 163:17 166:58 168:13 176:6 209:46 223:17 224:13 226:6 254:23"
       ],
       [
        18,
        0,
        "100 0:17 3:89 5:1 11:13 14:67 43:28 44:8 51:1 52:16 65:50 67:8 69:15 73:36 75:34 77:13 81:21 83:5 86:1 88:15 91:27 98:2 107:82 115:15 133:17 143:15 147:27 150:19 163:31 166:26 169:8 176:13 209:49 224:36 226:12 282:10"
       ],
       [
        19,
        0,
        "100 0:29 3:78 5:1 14:68 44:8 58:9 65:50 66:7 73:60 75:14 76:21 81:20 88:10 91:12 92:42 93:33 100:13 107:57 119:14 126:4 133:20 143:1 147:57 150:11 163:29 166:49 168:6 176:14 182:12 209:20 222:13 226:27 254:2 311:21"
       ]
      ]
     ]
    ]
   ],
   [
    40,
    [
     [
      14,
      0,
      [
       [
        20,
        0,
        "100 0:19 4:81 5:23 11:39 13:44 14:18 15:22 51:1 60:18 66:16 76:48 77:1 81:9 83:15 107:35 109:17 135:30 138:10 147:59 161:17 163:10 166:39 172:8 175:36 176:3 182:29 209:35 223:37 226:2 243:12 274:24 282:52"
       ],
       [
        1,
        0,
        "1000 0:603 4:926 11:391 13:327 14:4 34:38 44:440 58:341 66:286 69:7 75:18 76:234 80:467 83:160 85:4 92:317 129:340 131:73 135:371 138:176 147:503 161:55 163:116 166:255 175:214 182:93 209:279 229:156 238:5 240:62 243:279 282:342 297:218"
       ],
       [
        18,
        0,
        "1000 0:479 4:749 5:232 11:240 14:47 43:127 44:119 52:76 58:370 65:100 69:263 76:159 77:71 80:64 81:150 98:13 107:520 109:95 126:150 135:479 143:144 147:608 166:524 173:62 175:187 176:148 197:79 209:448 226:247 243:84 246:250 269:190 282:520 297:108"
       ],
       [
        19,
        0,
        "1000 0:228 4:801 5:257 11:405 13:446 14:107 21:113 38:208 58:127 60:20 66:221 69:33 76:487 80:171 81:32 92:210 93:11 94:90 107:324 109:105 126:198 131:105 133:456 143:187 147:604 163:666 166:44 176:184 182:362 209:268 246:73 274:85 290:110 297:398"
       ]
      ]
     ],
     [
      5,
      0,
      [
       [
        20,
        0,
        "1000 0:608 4:1000 5:391 13:126 15:311 24:134 42:37 43:149 51:53 72:308 73:621 76:37 81:364 83:261 85:343 92:337 96:206 107:58 109:23 129:129 133:186 138:315 147:502 166:303 172:513 222:213 223:154 254:33 274:70 282:192 302:80"
       ],
       [
        1,
        0,
        "1000 0:852 4:842 13:3 14:147 33:130 35:121 43:260 44:267 51:133 73:754 74:4 75:8 80:122 81:611 83:37 85:267 88:112 92:613 93:3 94:1 100:8 129:344 131:157 134:245 147:360 152:88 161:23 166:228 172:135 223:147 230:146 254:232 297:730"
       ],
       [
        18,
        0,
        "100 0:71 4:81 5:10 14:18 43:35 44:28 51:4 69:20 71:13 73:58 76:7 77:12 81:35 82:5 83:8 85:31 88:18 91:7 107:28 109:17 115:13 117:7 129:41 131:12 133:17 147:36 166:19 175:22 226:11 227:10 274:18 282:10 297:58 302:22"
       ],
       [
        19,
        0,
        "100 0:47 4:72 5:26 13:13 14:25 15:3 24:3 44:14 73:83 75:7 81:42 88:17 92:58 93:10 95:2 96:12 107:26 110:4 117:7 119:18 127:2 129:26 131:27 133:16 147:69 153:12 163:44 166:1 223:4 254:9 274:11 297:85 302:7"
       ]
      ]
     ],
     [
      19,
      0,
      [
       [
        18,
        0,
        "100 0:62 4:72 5:9 14:27 15:3 35:7 38:11 42:3 44:1 58:49 71:5 73:38 76:55 77:42 88:15 90:12 91:22 107:37 109:19 114:5 115:24 129:4 131:27 133:19 143:8 147:71 163:13 166:44 176:9 182:6 209:44 226:4 297:44"
       ],
       [
        23,
        0,
        "100 0:75 4:75 14:24 15:29 21:12 38:1 58:45 60:6 73:62 77:21 82:7 88:24 92:38 93:15 107:24 110:3 115:10 129:19 135:13 147:69 163:11 166:56 173:11 182:4 202:9 209:34 222:1 223:8 246:10 255:26 274:2 297:43 302:19"
       ],
       [
        5,
        0,
        "100 0:47 4:72 5:26 13:13 14:25 15:3 24:3 44:14 73:83 75:7 81:42 88:17 92:58 93:10 95:2 96:12 107:26 110:4 117:7 119:18 127:2 129:26 131:27 133:16 147:69 153:12 163:44 166:1 223:4 254:9 274:11 297:85 302:7"
       ],
       [
        28,
        0,
        "100 0:35 4:48 5:11 11:1 13:18 14:51 15:17 42:15 58:17 60:21 71:11 75:4 76:24 80:11 81:41 88:34 90:2 92:14 93:5 107:45 117:14 126:10 129:6 131:29 143:24 147:42 163:37 166:8 176:16 209:60 223:3 226:23 254:57 297:60"
       ],
       [
        46,
        0,
        "100 0:23 4:73 5:45 11:5 13:24 14:26 42:2 58:38 69:2 71:6 73:59 88:26 92:36 93:10 107:52 109:2 131:25 136:22 147:79 155:18 163:52 166:13 172:4 173:2 182:5 202:14 209:40 226:20 233:13 254:13 276:19 297:55"
       ]
      ]
     ],
     [
      28,
      0,
      [
       [
        20,
        0,
        "100 0:39 4:61 5:25 11:4 13:17 14:30 15:31 42:25 43:7 60:38 72:17 76:21 81:28 83:32 85:38 88:34 93:6 107:42 129:15 138:10 143:3 147:27 161:4 163:7 166:23 172:21 173:13 176:19 182:22 209:38 222:10 223:34 224:8 254:31 258:24 269:8"
       ],
       [
        1,
        0,
        "100 0:54 4:54 13:33 14:45 33:12 35:1 41:7 42:9 44:17 51:2 58:13 60:16 71:24 76:24 77:1 80:28 81:48 83:5 85:33 88:12 91:8 129:38 131:29 138:19 143:10 147:21 161:33 163:16 173:13 209:70 223:16 224:13 254:50 297:36"
       ],
       [
        18,
        0,
        "100 0:46 4:60 11:13 14:39 15:12 42:17 58:41 60:2 71:28 76:13 81:1 82:2 83:28 85:28 88:27 91:34 107:53 110:17 117:14 126:2 131:34 143:10 147:50 161:9 163:12 166:15 176:38 209:54 224:17 226:6 229:15 233:39 258:4 297:27"
       ],
       [
        19,
        0,
        "100 0:35 4:48 5:11 11:1 13:18 14:51 15:17 42:15 58:17 60:21 71:11 75:4 76:24 80:11 81:41 88:34 90:2 92:14 93:5 107:45 117:14 126:10 129:6 131:29 143:24 147:42 163:37 166:8 176:16 209:60 223:3 226:23 254:57 297:60"
       ]
      ]
     ],
     [
      33,
      0,
      [
       [
        20,
        0,
        "100 0:22 5:16 14:60 15:4 35:6 42:21 65:10 66:2 73:48 76:51 81:10 83:21 88:32 93:29 98:9 100:10 107:66 117:9 127:2 129:7 138:14 147:22 150:10 161:41 166:67 170:4 172:6 176:14 182:60 209:26 215:2 223:68 282:37 294:2"
       ],
       [
        1,
        0,
        "1000 0:504 14:495 33:237 43:34 44:247 51:36 66:250 71:208 73:343 75:257 79:74 80:15 81:361 85:144 90:216 92:359 95:31 98:140 100:257 129:417 136:126 138:218 147:525 161:192 163:298 166:247 202:142 209:606 223:56 254:190 274:3 282:279 297:544"
       ],
       [
        18,
        0,
        "1000 0:224 5:13 14:761 21:43 44:268 58:246 65:76 69:35 73:309 75:367 76:287 77:99 88:35 90:131 91:429 100:43 107:731 115:201 117:8 129:67 138:157 147:378 150:7 161:345 163:461 166:439 169:18 176:13 209:676 215:168 224:314 227:71 282:268 297:484"
       ],
       [
        19,
        0,
        "100 0:34 5:5 14:59 15:4 21:9 44:18 65:10 66:16 73:44 75:23 76:19 81:31 89:18 90:21 92:37 93:22 98:7 100:12 107:53 115:6 116:2 117:1 126:14 129:31 147:55 150:20 163:45 166:22 182:32 209:40 222:12 254:11 297:67 302:1"
       ]
      ]
     ]
    ]
   ],
   [
    25,
    [
     [
      14,
      0,
      [
       [
        20,
        0,
        "100 0:37 4:94 11:57 13:43 14:5 20:2 25:2 27:10 51:15 52:21 66:11 67:15 76:39 83:1 107:8 119:11 127:5 136:29 147:40 163:18 166:31 173:13 182:43 209:45 223:34 226:6 230:2 245:2 274:49 282:56 311:59"
       ],
       [
        1,
        0,
        "100 0:40 3:67 4:78 11:59 13:57 33:2 43:26 44:7 49:12 51:12 60:3 66:41 75:14 80:19 81:24 83:19 88:7 98:21 129:28 131:15 133:24 135:4 138:14 140:9 143:7 147:58 163:30 197:2 209:52 223:1 226:4 246:2 249:23 274:6 282:28"
       ],
       [
        18,
        0,
        "100 0:45 3:28 4:68 11:38 14:15 20:20 52:27 75:10 76:9 81:44 88:17 98:3 107:54 119:7 124:13 126:3 136:9 138:15 142:2 143:20 147:63 159:13 163:45 166:10 173:16 182:13 197:4 209:82 215:11 248:31 249:9 282:58"
       ],
       [
        19,
        0,
        "100 0:14 3:82 4:48 11:61 13:66 14:23 15:9 20:2 25:31 49:6 60:17 66:33 68:5 75:20 76:10 80:13 81:4 98:27 107:18 119:3 126:15 127:15 129:8 131:2 134:50 135:4 142:12 143:15 147:59 163:54 166:28 209:49 226:3 249:1 311:3"
       ]
      ]
     ],
     [
      5,
      0,
      [
       [
        7,
        0,
        "1000 0:799 3:932 4:759 13:200 14:200 15:18 24:433 42:196 43:245 52:253 81:227 83:265 88:116 91:309 93:198 95:26 101:13 115:381 126:67 127:42 129:373 131:226 133:309 135:11 140:59 146:8 147:418 155:112 166:145 223:33 226:167 274:361 282:40 289:135 302:55"
       ],
       [
        14,
        0,
        "1000 0:387 3:651 4:807 11:570 13:612 19:13 24:381 25:4 49:19 50:58 52:235 75:62 76:348 81:101 83:101 93:5 98:192 119:121 124:273 126:75 127:54 129:67 131:188 133:656 143:50 147:873 163:411 166:19 226:7 235:18 274:324 277:42 282:330 311:75"
       ],
       [
        19,
        0,
        "100 0:69 3:100 4:68 13:30 14:16 15:24 19:1 22:10 24:40 25:7 49:13 68:12 72:23 73:62 75:2 81:51 88:23 91:4 93:28 98:15 115:9 127:1 128:4 129:33 131:14 133:26 147:55 152:19 163:4 166:34 226:10 280:9"
       ],
       [
        33,
        0,
        "100 0:43 3:93 13:10 14:56 24:6 27:6 42:11 43:39 52:17 67:4 73:70 75:29 81:27 83:30 88:33 93:56 98:36 107:40 115:12 119:13 126:6 127:14 129:40 134:10 138:6 140:2 147:33 155:5 156:9 166:41 211:1 223:20 294:6"
       ],
       [
        26,
        0,
        "100 0:62 3:78 4:65 11:2 13:37 14:34 15:27 24:43 25:1 42:1 43:10 49:30 50:11 72:1 73:68 75:18 81:47 83:44 90:16 91:18 114:7 115:2 122:11 129:14 131:33 138:19 142:6 147:49 163:8 173:1 223:7 226:21 249:9 282:21 311:5"
       ],
       [
        40,
        0,
        "100 0:76 4:68 13:17 14:23 24:43 43:29 44:16 51:3 71:7 72:14 73:50 75:1 76:25 81:48 85:16 88:27 91:7 93:6 95:7 107:6 117:20 119:2 122:25 127:2 129:38 131:31 133:23 147:54 163:16 166:10 223:7 274:25 282:25 297:50"
       ]
      ]
     ],
     [
      19,
      0,
      [
       [
        18,
        0,
        "100 0:57 3:73 4:50 14:42 15:16 22:5 25:17 60:26 65:6 67:5 68:8 71:5 73:57 75:10 76:17 78:2 81:7 88:32 91:23 107:42 115:13 119:5 129:10 133:22 138:9 143:32 147:27 154:2 159:20 163:2 166:87 197:23 209:42 215:7 226:16"
       ],
       [
        23,
        0,
        "100 0:11 3:70 4:58 11:31 12:15 13:45 14:41 15:7 24:10 41:6 42:10 58:2 60:27 65:18 71:21 73:46 80:2 88:23 93:22 107:43 115:15 119:22 129:2 131:14 133:2 135:29 142:8 146:5 147:61 163:68 166:14 209:51 223:20"
       ],
       [
        5,
        0,
        "100 0:69 3:100 4:68 13:30 14:16 15:24 19:1 22:10 24:40 25:7 49:13 68:12 72:23 73:62 75:2 81:51 88:23 91:4 93:28 98:15 115:9 127:1 128:4 129:33 131:14 133:26 147:55 152:19 163:4 166:34 226:10 280:9"
       ],
       [
        28,
        0,
        "100 0:26 3:63 4:44 11:18 13:33 14:55 24:4 27:14 42:17 60:36 65:11 71:14 72:24 75:12 76:28 81:42 88:6 90:4 91:29 93:26 107:25 111:14 126:20 129:29 131:17 138:8 147:50 154:11 163:53 209:51 223:20 248:1 272:4 311:20"
       ],
       [
        46,
        0,
        "100 0:60 3:60 4:60 13:20 14:39 24:50 60:3 65:6 71:19 73:55 88:29 93:29 107:19 115:6 126:1 127:2 129:4 131:36 135:19 143:1 147:64 159:13 163:10 166:48 177:19 182:35 209:34 226:29 233:20 249:5 274:5 276:14 311:20"
       ]
      ]
     ],
     [
      28,
      0,
      [
       [
        7,
        0,
        "100 0:59 3:67 4:59 13:15 14:40 27:2 42:35 49:24 51:6 52:17 60:25 65:10 80:6 81:35 83:40 88:24 91:46 93:13 107:22 111:1 117:16 122:28 126:3 129:22 131:14 138:9 140:4 147:36 156:2 166:14 182:6 209:57 223:40 274:3 311:25"
       ],
       [
        14,
        0,
        "100 0:21 3:52 4:77 11:56 13:55 14:22 15:35 25:3 43:5 49:10 51:23 52:10 60:4 76:23 80:15 81:29 83:14 88:22 93:15 107:23 122:23 124:4 129:3 131:14 140:13 143:6 147:42 163:37 182:42 209:52 223:5 226:35 230:5 249:19 274:3 311:9"
       ],
       [
        19,
        0,
        "100 0:26 3:63 4:44 11:18 13:33 14:55 24:4 27:14 42:17 60:36 65:11 71:14 72:24 75:12 76:28 81:42 88:6 90:4 91:29 93:26 107:25 111:14 126:20 129:29 131:17 138:8 147:50 154:11 163:53 209:51 223:20 248:1 272:4 311:20"
       ],
       [
        33,
        0,
        "100 3:92 11:5 13:26 14:94 15:5 26:27 42:21 43:32 51:1 65:37 72:31 75:42 81:47 85:5 88:5 91:46 93:7 107:45 122:5 126:2 127:5 129:40 143:7 147:18 156:6 163:47 166:4 169:5 182:1 209:60 223:32 243:20 311:7"
       ],
       [
        26,
        0,
        "100 0:31 3:44 4:31 10:6 11:3 13:36 14:58 24:10 42:26 43:9 60:55 63:10 65:27 72:36 74:5 75:7 76:47 81:17 90:28 91:25 107:26 117:5 122:43 124:12 129:27 131:12 138:3 140:28 142:10 147:52 163:59 223:9 272:12 276:10 311:1"
       ],
       [
        40,
        0,
        "100 0:52 4:52 13:11 14:47 15:11 33:1 42:27 60:33 71:4 72:38 74:9 76:38 80:4 81:38 83:13 85:21 88:21 90:15 91:11 93:18 107:24 122:64 129:35 131:13 138:13 147:61 163:43 172:7 182:13 202:4 209:48 226:2 258:8 297:31"
       ]
      ]
     ],
     [
      33,
      0,
      [
       [
        20,
        0,
        "1000 0:477 14:522 42:169 51:206 65:301 66:198 67:72 73:568 76:431 79:79 81:118 83:233 88:331 93:436 95:247 96:67 98:111 107:455 117:262 129:262 147:299 156:248 163:45 166:464 172:20 182:413 209:86 223:365 274:58 282:232 294:39 311:282"
       ],
       [
        1,
        0,
        "100 0:39 3:91 13:28 14:60 33:32 42:24 43:36 51:1 65:17 66:28 71:1 73:52 75:46 79:6 81:24 83:15 88:11 90:9 91:20 93:24 98:24 129:46 133:19 141:2 147:34 156:2 163:16 166:34 182:8 209:45 223:18 271:2 286:6"
       ],
       [
        18,
        0,
        "100 0:28 3:84 11:1 14:69 43:45 44:3 52:20 58:1 65:49 67:8 71:3 73:53 75:19 76:2 81:35 85:14 86:7 88:30 91:17 98:3 107:71 115:22 119:6 129:14 138:13 143:30 147:16 155:3 163:37 166:26 197:2 209:46 215:20 226:8 243:19"
       ],
       [
        19,
        0,
        "100 0:34 3:95 13:26 14:65 15:17 24:11 42:15 64:3 65:35 66:25 71:4 73:67 75:28 81:1 88:32 91:6 93:33 98:29 107:39 115:5 119:18 127:1 129:34 138:3 147:63 163:34 166:29 168:1 182:4 209:31 223:1 276:34 311:4"
       ]
      ]
     ]
    ]
   ],
   [
    46,
    [
     [
      14,
      0,
      [
       [
        20,
        0,
        "1000 0:235 4:892 5:371 11:392 13:393 43:388 80:3 88:101 107:268 110:15 135:387 147:266 166:499 172:44 173:236 175:219 182:280 188:107 209:611 222:46 223:452 226:188 229:45 233:331 235:106 237:5 238:83 240:18 244:60 274:165 282:504 311:344"
       ],
       [
        1,
        0,
        "1000 0:215 3:641 4:831 10:305 11:479 13:616 38:225 43:412 50:9 68:42 69:97 77:28 80:55 92:110 129:239 131:82 133:359 135:214 140:104 147:5 159:187 160:114 161:54 163:255 166:212 175:200 182:272 188:86 209:335 226:529 233:144 240:168 249:66 274:304 290:104"
       ],
       [
        18,
        0,
        "100 0:45 3:32 4:70 5:20 11:10 14:23 51:9 60:15 65:14 69:31 75:13 77:14 88:1 107:54 109:9 124:15 134:1 136:43 143:1 147:59 159:39 166:72 169:1 175:16 182:1 209:68 215:4 226:27 229:7 233:12 243:16 245:1 248:12 282:50"
       ],
       [
        19,
        0,
        "100 3:60 4:85 5:41 11:51 13:76 14:6 24:16 38:21 69:20 75:8 80:12 93:1 94:2 95:3 107:23 109:2 126:5 131:4 133:28 135:15 136:17 147:51 159:16 163:70 166:10 175:13 182:23 188:9 202:4 209:62 226:26 233:6 249:12 284:1 311:9"
       ]
      ]
     ],
     [
      5,
      0,
      [
       [
        7,
        0,
        "100 0:50 3:91 4:76 5:33 13:39 14:15 42:12 43:50 83:31 88:12 93:22 95:2 100:2 107:7 115:50 126:8 129:28 131:23 133:23 135:4 138:4 140:8 147:20 150:3 155:13 166:9 175:38 222:18 224:1 226:29 229:2 274:41 276:17 282:5 287:19"
       ],
       [
        14,
        0,
        "1000 0:102 3:768 4:887 5:408 11:458 13:630 14:29 24:92 43:567 69:142 75:33 83:19 95:83 107:267 124:152 126:79 129:25 133:707 143:79 146:79 147:206 152:67 163:174 166:350 175:448 223:277 226:331 233:231 245:112 272:83 274:112 276:27 282:148"
       ],
       [
        19,
        0,
        "100 0:31 3:95 4:83 5:46 11:9 13:53 14:12 24:14 42:18 69:8 72:28 73:47 82:9 88:12 92:8 93:16 95:4 107:14 110:4 118:11 126:4 129:16 131:7 133:52 138:4 147:61 152:9 153:3 154:4 163:41 166:17 175:16 226:22 254:6 276:31 311:4"
       ],
       [
        33,
        0,
        "100 0:26 3:88 5:16 13:21 14:57 42:2 43:55 72:9 73:48 75:23 83:14 88:24 92:5 93:49 95:11 100:5 107:46 115:14 126:11 129:12 133:18 138:11 147:2 161:27 163:6 166:54 168:7 175:18 215:17 222:5 224:1 226:59 254:18 276:24 311:11"
       ],
       [
        26,
        0,
        "100 0:5 3:90 4:50 5:39 11:5 13:70 14:49 31:27 42:17 43:38 49:6 50:5 73:64 75:30 82:21 83:11 90:10 107:23 114:17 126:9 129:2 131:27 135:8 138:1 143:9 147:25 163:38 175:19 222:11 223:17 226:27 229:7 276:27 282:9 311:9"
       ],
       [
        40,
        0,
        "100 0:49 4:71 5:26 13:19 14:23 42:3 43:16 50:3 51:15 73:79 85:21 88:16 92:25 93:15 107:31 109:17 122:23 129:20 131:28 133:18 147:66 161:12 163:17 166:4 169:5 172:3 226:11 243:3 254:16 274:19 276:57 282:1 297:76"
       ]
      ]
     ],
     [
      19,
      0,
      [
       [
        18,
        0,
        "100 0:50 3:63 4:70 5:20 14:29 42:19 60:29 65:9 69:48 71:3 73:48 77:17 88:19 107:49 110:3 111:3 114:2 115:14 117:6 129:7 133:22 136:10 138:9 143:13 147:34 159:32 163:1 166:80 173:9 177:1 182:7 209:51 226:44"
       ],
       [
        7,
        0,
        "100 0:49 3:78 4:86 5:37 13:30 14:13 42:14 65:5 77:5 80:25 82:3 88:7 92:21 93:7 107:20 114:22 115:20 129:25 131:9 133:22 135:7 138:14 147:48 155:14 159:21 163:25 166:26 175:12 177:12 182:21 209:61 222:20 223:4 276:14 287:15"
       ],
       [
        14,
        0,
        "100 3:60 4:85 5:41 11:51 13:76 14:6 24:16 38:21 69:20 75:8 80:12 93:1 94:2 95:3 107:23 109:2 126:5 131:4 133:28 135:15 136:17 147:51 159:16 163:70 166:10 175:13 182:23 188:9 202:4 209:62 226:26 233:6 249:12 284:1 311:9"
       ],
       [
        32,
        0,
        "100 0:6 3:67 4:45 5:40 11:14 13:47 14:38 38:4 42:22 60:32 71:9 73:39 75:32 82:21 88:20 92:17 107:46 115:4 129:18 133:4 135:21 143:14 150:15 155:8 159:23 163:31 166:42 172:7 202:6 209:60 223:29 226:32 233:3 311:9"
       ],
       [
        25,
        0,
        "100 0:60 3:60 4:60 13:20 14:39 24:50 60:3 65:6 71:19 73:55 88:29 93:29 107:19 115:6 126:1 127:2 129:4 131:36 135:19 143:1 147:64 159:13 163:10 166:48 177:19 182:35 209:34 226:29 233:20 249:5 274:5 276:14 311:20"
       ]
      ]
     ],
     [
      28,
      0,
      [
       [
        7,
        0,
        "100 0:15 3:59 4:54 5:51 13:56 14:33 41:34 42:17 51:14 60:3 77:5 80:7 83:20 88:24 93:1 100:11 107:16 111:11 117:14 122:6 131:41 138:12 140:29 147:39 161:9 163:44 182:37 209:59 222:2 223:20 226:17 227:19 274:3 276:18 287:11"
       ],
       [
        14,
        0,
        "100 3:59 4:50 5:21 11:28 13:59 14:49 43:38 60:22 75:19 77:15 83:1 88:15 93:7 107:40 110:8 122:21 131:27 138:10 140:12 143:2 147:33 159:1 161:15 163:27 166:21 175:23 182:17 209:59 222:11 226:47 227:5 233:29 243:5 249:16 274:4 311:8"
       ],
       [
        19,
        0,
        "100 0:10 3:71 4:33 5:23 13:42 14:66 22:3 42:31 60:28 71:1 72:9 75:30 82:14 88:21 90:2 93:3 107:47 112:2 126:11 131:15 138:26 143:30 147:16 159:11 163:35 166:39 173:2 175:7 209:71 226:53 248:3 254:54 276:11 311:10"
       ],
       [
        33,
        0,
        "100 3:71 5:17 11:4 13:31 14:78 42:38 43:9 50:8 65:5 69:8 75:37 83:13 88:21 93:5 100:21 107:46 122:28 127:1 129:5 138:19 140:21 143:32 161:13 163:31 166:49 175:5 182:28 209:66 226:62 233:3 243:5 254:34 258:4 276:2 311:6"
       ],
       [
        26,
        0,
        "100 3:58 4:15 10:28 13:57 14:71 42:17 43:35 60:41 63:6 65:23 69:7 72:18 75:10 82:18 90:13 100:6 107:36 117:5 124:10 126:30 129:9 131:24 140:12 143:22 147:7 163:38 173:15 175:11 224:12 226:48 233:10 254:42 258:9 276:32 311:17"
       ],
       [
        40,
        0,
        "100 0:36 4:43 5:7 13:16 14:56 42:28 43:10 58:23 60:14 72:3 83:21 85:21 88:36 107:46 109:1 117:7 122:29 126:6 129:1 131:41 138:10 143:24 147:25 161:11 163:17 166:18 175:21 209:61 226:43 227:5 233:35 254:53 258:6 276:6 297:39"
       ]
      ]
     ],
     [
      33,
      0,
      [
       [
        20,
        0,
        "1000 0:98 5:110 11:124 13:24 14:667 73:765 75:24 83:213 92:289 93:603 95:75 100:205 107:672 136:94 138:15 146:37 147:41 156:334 161:368 166:762 172:237 182:841 209:158 211:18 223:24 226:877 232:15 233:8 237:32 251:3 254:25 282:82 311:217"
       ],
       [
        1,
        0,
        "100 0:30 3:81 13:33 14:69 33:35 42:5 43:12 65:9 73:32 75:30 78:3 88:6 92:11 93:8 95:10 129:21 133:24 137:17 138:1 146:7 147:13 158:8 161:51 163:21 166:56 177:25 182:8 209:56 215:9 226:47 254:36 276:18 284:8 286:1"
       ],
       [
        18,
        0,
        "100 0:22 3:72 5:23 14:53 43:57 50:6 65:39 69:6 73:63 75:15 77:33 86:13 88:14 89:7 100:16 107:60 115:16 129:13 133:12 138:13 143:19 150:3 159:13 161:6 163:6 166:60 169:13 182:22 209:36 226:55 227:11 243:15 282:4"
       ],
       [
        19,
        0,
        "100 0:10 3:82 5:25 13:27 14:63 38:10 42:4 64:18 65:23 73:46 75:37 88:22 90:4 92:22 93:23 107:62 127:11 129:14 133:9 138:13 147:34 150:14 155:18 159:16 163:50 166:31 170:3 182:17 209:41 222:11 226:27 254:15 276:18"
       ]
      ]
     ]
    ]
   ],
   [
    34,
    [
     [
      14,
      0,
      [
       [
        23,
        0,
        "100 0:14 3:80 4:64 10:7 11:60 13:84 14:17 15:63 18:1 69:3 75:35 82:12 86:4 109:9 119:10 122:14 133:15 136:19 142:7 147:28 163:50 165:22 176:26 182:19 209:73 224:25 229:38 271:13"
       ],
       [
        16,
        0,
        "100 0:49 3:65 4:60 10:15 11:30 13:45 14:4 15:27 18:23 21:19 35:20 66:47 75:17 81:32 88:14 110:18 124:10 136:8 142:39 147:32 163:15 165:14 176:69 182:34 202:1 229:27 232:7 240:4 243:16 246:24 271:30"
       ],
       [
        7,
        0,
        "100 0:55 3:94 4:80 10:30 13:44 14:14 15:30 18:15 21:1 35:7 66:51 67:7 81:33 82:10 83:40 85:5 86:5 88:11 90:8 93:4 109:20 119:31 131:9 133:30 138:3 142:20 147:49 163:15 176:74 209:18 224:8 229:15"
       ],
       [
        30,
        0,
        "100 0:64 4:64 13:11 14:35 15:51 18:15 35:16 54:35 66:34 67:23 69:47 75:18 81:25 82:2 83:45 88:7 109:2 122:20 126:9 133:15 147:43 154:4 166:26 176:73 182:4 190:24 222:23 223:10 246:33 282:33"
       ]
      ]
     ],
     [
      19,
      0,
      [
       [
        23,
        0,
        "100 0:49 3:80 4:56 11:23 13:50 14:27 15:38 65:19 73:37 75:9 82:43 86:16 88:10 90:1 109:17 115:32 119:8 126:2 129:31 133:10 136:18 142:20 147:41 163:26 166:29 176:12 182:19 202:13 209:47 222:6 254:29"
       ],
       [
        16,
        0,
        "100 0:61 3:83 4:45 11:4 13:33 14:33 15:32 18:23 60:11 65:42 66:29 67:10 73:35 81:60 86:16 88:11 109:38 115:5 129:22 131:2 133:6 138:11 142:38 147:28 165:39 169:4 176:30 190:4 202:11 254:25 260:34"
       ],
       [
        7,
        0,
        "100 0:61 3:100 4:66 12:4 13:38 14:33 15:48 65:20 66:21 81:29 82:33 88:4 90:8 91:48 111:3 114:7 115:40 129:21 133:30 147:42 153:4 154:4 163:2 166:30 176:46 202:4 209:53 222:27 223:8"
       ],
       [
        30,
        0,
        "100 0:55 4:64 12:13 13:18 14:31 15:46 18:13 35:29 44:22 54:74 66:10 67:26 69:43 73:32 82:35 86:1 88:29 90:5 96:10 113:14 115:25 129:10 147:19 150:3 152:8 166:51 176:38 190:14 222:26 223:17 254:24 290:1"
       ]
      ]
     ],
     [
      5,
      0,
      [
       [
        7,
        0,
        "100 0:52 3:100 4:49 5:29 13:34 14:18 15:4 18:9 35:32 43:36 81:27 82:14 83:48 88:36 91:11 93:17 100:13 111:8 115:48 131:26 133:24 140:3 145:3 147:36 150:18 165:9 176:64 222:46 223:1 229:11"
       ],
       [
        14,
        0,
        "100 0:34 3:95 4:87 5:53 11:8 13:55 14:2 15:44 35:2 69:36 75:6 76:4 81:39 83:44 88:4 110:1 133:53 147:45 152:7 160:2 165:8 176:91 222:20 223:14 227:1 229:17 238:10 243:29 246:4 272:6 282:4"
       ],
       [
        19,
        0,
        "100 0:74 3:100 4:87 5:5 12:7 13:25 14:12 15:24 18:27 34:3 35:12 67:27 69:27 73:23 81:51 82:12 88:12 113:15 115:11 119:14 129:10 133:21 142:35 147:1 152:38 166:28 176:60 222:4 223:20 254:49"
       ],
       [
        33,
        0,
        "100 0:45 3:100 13:17 14:54 15:8 18:59 35:12 43:3 67:10 69:64 73:9 81:77 83:19 88:6 93:12 100:35 109:8 115:22 129:18 147:8 150:8 152:13 161:58 166:3 176:77 223:44 224:2 227:17 238:1 254:24"
       ],
       [
        26,
        0,
        "100 0:63 3:96 4:63 13:36 14:36 15:55 35:2 43:25 67:29 69:34 73:36 75:9 81:65 82:9 83:25 90:11 91:2 113:23 115:21 129:15 131:23 135:3 154:2 156:2 161:13 176:61 223:36 229:18 248:3 255:15 282:3 289:11"
       ]
      ]
     ],
     [
      33,
      0,
      [
       [
        23,
        0,
        "100 0:24 3:100 10:38 12:8 13:39 14:27 15:65 65:19 69:29 73:27 75:30 93:24 100:35 115:13 119:20 133:34 142:7 147:16 155:10 163:50 166:18 176:31 209:41 211:13 222:24 227:25 229:12 254:12 271:23"
       ],
       [
        16,
        0,
        "100 0:60 3:90 10:16 13:3 14:22 15:56 18:8 65:9 66:64 73:7 75:49 81:22 86:9 88:14 91:13 93:32 100:26 109:25 115:9 129:15 133:10 138:9 142:27 147:15 166:35 176:49 190:9 224:14 227:9 229:18 260:43 271:41"
       ],
       [
        7,
        0,
        "100 0:60 3:100 13:5 14:39 15:42 29:6 35:5 65:15 66:42 81:19 83:35 88:3 90:27 91:31 93:32 100:34 115:34 119:23 129:22 133:22 147:38 161:19 163:7 166:10 176:52 209:41 223:19 224:11 229:6 271:26"
       ],
       [
        30,
        0,
        "100 0:45 14:54 15:39 18:26 35:19 44:26 54:56 55:2 66:21 67:32 69:13 73:25 75:25 83:65 86:7 90:35 93:17 100:38 109:10 119:16 122:8 129:15 147:34 163:26 166:8 176:50 190:15 209:4 222:17 254:35 282:26"
       ]
      ]
     ],
     [
      28,
      0,
      [
       [
        7,
        0,
        "100 0:46 3:81 4:50 10:23 13:35 14:30 15:54 43:21 54:18 65:13 81:63 82:13 83:19 88:9 91:36 93:13 100:18 111:30 117:14 129:5 131:36 138:3 142:5 147:10 161:7 163:3 176:55 209:44 223:50 229:28"
       ],
       [
        14,
        0,
        "100 0:19 3:81 4:75 10:28 11:27 13:80 14:24 15:77 44:10 52:3 65:1 67:17 69:19 75:22 76:14 81:54 83:14 109:22 129:5 131:12 138:4 147:11 163:30 176:48 182:18 209:51 223:19 229:45 243:4 245:3 246:8"
       ],
       [
        19,
        0,
        "100 0:41 3:94 4:35 13:53 14:58 15:50 60:5 65:27 67:44 75:32 81:46 82:15 86:1 91:9 100:5 109:17 111:15 117:5 119:11 129:8 131:40 142:35 147:8 154:5 163:38 176:12 209:67 223:2 248:3 254:43 260:20"
       ],
       [
        33,
        0,
        "100 0:26 3:100 10:19 13:43 14:54 15:71 29:4 43:17 64:5 65:18 67:24 69:6 75:50 81:49 83:13 91:26 93:14 100:30 110:28 129:24 142:9 147:1 163:21 166:6 176:43 209:56 224:23 227:16 254:42 271:9"
       ],
       [
        26,
        0,
        "100 0:30 3:57 4:42 10:40 13:42 14:29 15:85 54:25 60:16 65:17 69:11 75:2 76:28 81:41 82:15 83:23 90:9 91:30 100:27 129:6 131:7 142:6 154:7 163:19 176:66 223:50 227:27 229:9 248:16 254:7 260:33 302:14"
       ]
      ]
     ]
    ]
   ],
   [
    27,
    [
     [
      14,
      0,
      [
       [
        23,
        0,
        "100 0:62 3:71 4:60 10:22 11:9 14:5 15:55 38:44 69:24 75:30 77:45 88:9 92:7 107:2 119:1 122:28 133:25 135:15 163:14 165:39 176:45 182:13 202:9 209:54 222:21 229:34 238:7 240:26 243:1 282:14 302:12"
       ],
       [
        16,
        0,
        "100 0:54 3:85 4:55 5:2 10:12 11:1 14:28 15:23 21:10 51:3 66:72 75:38 77:23 81:25 88:5 93:5 104:17 107:31 122:7 125:7 133:17 142:64 147:11 165:27 169:1 176:68 182:14 229:23 240:14 243:45 274:24"
       ],
       [
        7,
        0,
        "100 0:59 3:91 4:84 10:25 14:14 15:16 21:8 43:21 66:46 77:19 81:52 88:15 92:37 93:8 107:40 109:12 119:13 122:7 133:34 142:9 146:2 147:49 163:12 165:15 176:71 209:28 224:15 227:6 229:15 282:8"
       ],
       [
        30,
        0,
        "100 0:19 4:62 11:30 12:12 14:37 15:7 35:4 43:5 44:31 54:32 66:34 69:12 75:32 80:4 81:29 82:12 85:7 88:4 92:14 107:80 123:11 131:1 133:5 147:46 154:8 163:41 176:57 209:33 222:39 229:14 246:24 282:60"
       ]
      ]
     ],
     [
      19,
      0,
      [
       [
        23,
        0,
        "100 0:64 3:80 4:50 11:1 14:34 15:27 36:6 38:36 54:4 69:12 75:21 77:28 82:28 86:14 88:16 90:4 107:35 115:35 119:1 129:14 133:2 135:19 142:23 147:6 163:22 165:20 176:41 182:14 202:22 209:58 222:12 254:64"
       ],
       [
        16,
        0,
        "100 0:65 3:96 4:55 11:1 14:33 15:21 38:7 66:56 73:12 75:18 77:43 81:43 88:17 101:8 107:34 109:19 115:23 129:21 131:21 142:38 147:32 163:1 165:11 169:3 176:40 182:3 197:13 202:26 246:3 254:16 260:47"
       ],
       [
        7,
        0,
        "100 0:62 3:95 4:71 12:10 14:27 15:17 41:4 42:16 66:36 77:6 81:32 82:21 88:18 90:8 91:31 92:27 100:1 107:36 115:46 129:22 131:6 133:13 135:4 142:7 147:53 163:20 176:50 182:4 202:19 209:40 222:16 274:8"
       ],
       [
        30,
        0,
        "100 0:27 4:66 5:25 11:1 12:18 14:27 15:22 38:1 44:27 54:66 67:42 73:65 81:4 82:22 86:6 90:33 92:59 107:38 109:11 115:1 131:10 133:27 147:48 163:53 176:34 190:33 222:7 254:32"
       ]
      ]
     ],
     [
      5,
      0,
      [
       [
        7,
        0,
        "100 0:66 3:100 4:61 5:11 12:16 14:5 15:14 35:28 43:16 81:58 88:30 92:66 93:2 107:33 115:40 131:13 140:9 145:2 150:32 155:25 161:7 165:24 176:61 223:31 224:2 230:63"
       ],
       [
        14,
        0,
        "100 0:52 3:92 4:73 5:37 11:6 14:3 15:30 69:25 75:3 76:7 81:55 82:10 88:4 92:56 93:1 107:25 123:7 129:3 133:41 142:5 147:46 160:18 165:15 176:81 223:12 227:3 229:28 238:22 243:34 274:18 282:7"
       ],
       [
        19,
        0,
        "100 0:59 3:100 4:86 5:16 11:8 12:2 14:13 15:5 67:7 69:13 73:51 81:75 82:5 88:13 92:59 93:13 107:40 109:32 115:5 129:34 133:19 147:57 152:20 155:16 163:8 165:8 176:48 254:26"
       ],
       [
        33,
        0,
        "100 0:12 3:100 5:8 12:8 14:70 35:13 43:29 67:28 73:51 75:11 81:49 88:21 92:41 93:36 100:29 107:58 115:12 119:20 129:22 133:5 145:3 147:29 161:37 163:42 176:35 223:14 230:2 243:30 254:6"
       ],
       [
        26,
        0,
        "100 0:73 3:91 4:66 14:26 15:54 43:3 67:36 69:14 73:51 75:14 81:61 86:2 92:74 98:1 107:23 115:15 122:5 131:13 135:7 154:8 155:15 161:19 163:18 165:19 176:48 224:5 229:57 238:2 254:16 282:8"
       ]
      ]
     ],
     [
      33,
      0,
      [
       [
        23,
        0,
        "100 0:11 3:96 10:38 11:1 14:47 15:7 21:3 69:12 75:30 77:49 86:3 90:1 93:7 100:26 107:50 115:8 119:29 129:7 133:31 142:26 147:8 150:15 161:41 163:50 176:41 190:3 209:58 222:37 227:19 238:6 254:49"
       ],
       [
        16,
        0,
        "100 0:18 3:93 10:39 11:3 14:38 15:10 66:46 75:31 81:53 86:3 88:44 93:39 107:81 110:2 115:2 126:2 129:7 142:12 147:22 150:33 161:21 163:46 169:6 176:39 182:6 202:7 215:18 224:32 229:6 254:6 260:58"
       ],
       [
        7,
        0,
        "100 0:5 3:100 10:10 12:21 14:62 35:7 66:36 77:5 81:31 90:11 91:24 92:26 93:30 100:37 107:57 115:34 119:8 129:9 133:25 147:45 155:3 161:50 163:40 176:49 197:9 209:43 222:5 224:38"
       ],
       [
        30,
        0,
        "1000 0:56 12:313 14:629 44:384 54:463 67:545 73:120 75:270 81:68 86:152 90:247 92:73 100:52 107:881 115:31 119:86 129:39 133:79 150:120 155:65 161:429 163:617 176:343 190:9 209:526 215:45 222:326 227:43 254:599 268:9 282:527"
       ]
      ]
     ],
     [
      28,
      0,
      [
       [
        7,
        0,
        "100 0:52 3:84 4:51 10:25 14:21 15:50 41:13 42:19 60:5 81:68 88:4 91:31 92:44 93:19 100:25 101:1 107:22 109:15 117:9 122:1 129:13 131:9 138:4 161:16 165:31 176:44 182:9 202:3 209:55 223:32 229:54"
       ],
       [
        14,
        0,
        "100 0:49 3:75 4:75 5:6 10:38 14:5 15:62 67:2 75:9 76:24 77:17 81:65 88:15 92:51 93:2 107:30 129:6 142:12 147:25 163:16 176:77 182:24 202:13 209:22 223:13 229:40 238:10 240:8 243:20 246:24"
       ],
       [
        19,
        0,
        "100 0:54 3:96 4:59 5:5 14:40 15:24 42:13 60:3 67:13 75:24 81:65 82:7 88:8 90:8 91:12 92:17 107:42 109:20 117:1 119:6 129:32 142:53 154:8 165:27 173:1 176:38 197:25 200:2 202:7 209:61 246:3 254:72"
       ],
       [
        33,
        0,
        "100 0:9 3:100 10:27 14:62 15:20 43:6 67:12 69:16 75:27 81:72 91:13 92:24 93:21 98:1 100:33 107:54 109:25 129:25 142:24 147:10 161:38 163:27 176:46 197:19 209:53 224:14 227:12 238:1 254:52"
       ],
       [
        26,
        0,
        "100 0:56 3:72 4:48 10:23 14:19 15:79 56:10 60:16 69:4 75:9 76:25 81:60 82:10 90:10 91:4 92:60 100:32 107:1 117:2 124:16 129:19 142:20 163:4 165:25 176:51 197:38 200:10 227:29 229:30 254:28 260:32"
       ]
      ]
     ]
    ]
   ],
   [
    44,
    [
     [
      14,
      0,
      [
       [
        23,
        0,
        "1000 0:602 3:718 10:95 11:171 13:188 14:130 15:547 18:34 38:452 60:34 69:336 82:168 88:171 101:368 107:208 119:69 122:28 126:110 135:208 165:428 166:107 176:463 182:246 197:197 209:426 222:200 229:347 232:72 237:278 249:142 271:223 289:304"
       ],
       [
        16,
        0,
        "1000 0:379 3:625 10:39 11:122 13:194 14:457 15:33 18:141 21:52 60:374 66:585 77:118 80:12 81:236 88:382 98:178 101:66 104:117 107:426 126:228 131:228 142:84 147:882 165:12 176:759 224:33 232:322 243:208 245:199 249:146 271:297 289:220"
       ],
       [
        7,
        0,
        "100 0:55 3:90 13:5 14:44 15:14 34:9 38:8 60:9 66:59 81:22 82:7 83:51 88:50 92:8 98:8 101:39 104:14 107:39 119:18 126:9 131:17 135:5 142:9 147:67 165:11 176:71 197:21 209:9 224:14 271:7 289:26 302:4"
       ],
       [
        30,
        0,
        "100 0:52 11:13 14:34 15:26 44:19 54:6 60:6 66:43 67:7 69:21 81:21 82:22 83:38 85:5 88:17 98:8 101:40 107:47 126:25 131:25 147:53 166:17 176:56 182:25 209:17 222:22 223:17 237:16 246:4 249:43 282:56"
       ]
      ]
     ],
     [
      19,
      0,
      [
       [
        23,
        0,
        "100 0:42 3:79 13:29 14:57 15:26 18:5 36:13 38:9 60:20 69:17 73:33 82:35 88:23 92:13 101:41 107:28 115:17 126:20 129:17 131:2 136:19 142:16 147:33 166:64 176:15 192:1 197:48 209:29 222:9 254:48 302:1"
       ],
       [
        16,
        0,
        "100 0:46 3:89 5:14 13:12 14:39 15:33 60:11 66:55 67:12 72:5 73:33 77:20 81:16 88:39 101:60 107:41 113:10 131:14 138:11 142:28 147:38 165:2 166:60 176:22 197:33 222:8 223:12 248:11 254:11 260:38"
       ],
       [
        7,
        0,
        "100 0:69 3:90 14:30 15:20 34:22 42:5 60:9 66:41 77:22 80:1 81:25 82:17 88:20 91:10 92:46 100:25 101:44 104:6 107:4 113:48 115:10 126:9 129:13 131:22 138:9 147:73 163:3 166:28 176:31 197:14 209:35 222:12"
       ],
       [
        30,
        0,
        "100 0:58 13:4 14:41 15:35 18:29 44:36 56:10 60:13 67:51 69:4 73:62 82:38 88:33 92:56 98:11 100:29 107:6 126:27 131:27 147:19 150:8 165:20 166:41 176:10 182:75 222:29 237:8 249:24"
       ]
      ]
     ],
     [
      5,
      0,
      [
       [
        7,
        0,
        "100 0:66 3:100 5:22 14:10 18:30 34:30 42:23 43:19 80:5 81:46 82:13 83:14 88:33 92:48 100:24 101:36 104:14 107:8 113:6 115:16 131:15 147:23 150:27 156:5 165:20 176:63 223:33 229:43 289:18"
       ],
       [
        14,
        0,
        "100 0:87 3:73 14:12 15:28 18:37 34:6 38:22 43:6 76:26 80:3 81:61 82:9 83:16 88:17 92:41 98:5 101:37 104:15 107:12 109:5 147:42 165:9 176:90 229:34 237:44 245:2 248:26 282:26 289:14"
       ],
       [
        19,
        0,
        "100 0:77 3:97 5:5 14:16 15:33 18:2 34:18 67:25 69:19 73:34 76:2 81:32 82:28 88:30 92:50 97:2 98:13 101:55 107:20 113:37 131:13 133:11 146:13 147:52 166:39 176:46 223:8 237:13 249:2 254:27"
       ],
       [
        33,
        0,
        "100 0:39 3:100 11:19 13:25 14:41 15:3 18:32 67:1 73:23 81:58 83:37 88:49 92:24 98:39 100:3 107:32 115:31 129:22 133:9 147:58 156:37 168:1 176:76 215:2 224:14 237:8 243:6 254:41 271:3"
       ],
       [
        26,
        0,
        "100 0:56 3:85 5:9 13:43 14:33 15:33 34:16 36:18 69:8 72:22 73:10 77:10 81:30 82:37 83:6 92:23 98:43 115:54 126:2 131:50 147:24 156:24 176:49 211:2 229:54 232:14 237:20 248:11 254:12 282:14"
       ]
      ]
     ],
     [
      33,
      0,
      [
       [
        23,
        0,
        "100 0:44 3:81 10:43 13:3 14:10 15:55 38:27 54:3 69:32 83:18 88:42 92:19 100:38 107:12 115:27 119:3 133:31 142:1 147:15 166:25 176:74 182:14 197:12 209:25 215:12 222:42 232:18 249:14 254:33 271:37"
       ],
       [
        16,
        0,
        "100 0:43 3:80 10:24 13:9 14:32 15:31 18:32 38:6 51:14 66:35 71:19 73:21 81:57 88:67 98:6 100:14 107:32 115:3 129:1 138:1 142:23 147:38 166:5 176:78 182:19 197:20 224:29 232:4 237:13 254:40 271:32"
       ],
       [
        7,
        0,
        "100 0:57 3:85 10:21 14:21 15:31 18:22 34:8 42:24 66:37 81:30 83:26 88:46 91:2 92:51 98:21 100:42 115:31 122:3 126:11 129:14 133:8 138:14 147:44 166:27 176:57 182:14 197:3 209:22 222:7 224:9 229:23 271:15"
       ],
       [
        30,
        0,
        "100 0:35 11:10 14:53 15:7 18:35 29:3 44:8 54:76 66:9 67:33 73:34 81:23 83:32 85:2 86:11 88:46 92:18 98:24 100:10 107:53 126:3 147:44 156:39 163:15 166:29 176:51 197:3 209:10 222:16 224:5 254:55 282:20"
       ]
      ]
     ],
     [
      28,
      0,
      [
       [
        7,
        0,
        "100 0:41 3:98 5:7 10:14 13:21 14:15 15:64 34:25 62:1 81:51 82:7 88:3 91:15 92:59 100:37 101:47 112:26 126:1 131:8 138:1 147:26 156:9 165:15 166:25 176:50 197:40 203:21 209:23 222:14 223:4 229:55"
       ],
       [
        14,
        0,
        "100 0:37 3:71 10:37 11:25 13:43 15:76 60:13 62:15 69:11 76:24 81:39 82:10 88:24 92:20 98:35 101:42 107:18 126:4 131:4 147:23 165:28 166:4 176:62 197:1 209:32 222:26 229:50 232:3 237:9 249:24 271:12"
       ],
       [
        19,
        0,
        "100 0:36 3:82 5:25 13:28 14:37 15:36 60:17 71:7 72:24 76:2 81:53 82:28 88:53 98:15 100:12 101:13 107:22 129:18 131:22 142:18 147:44 165:8 166:8 176:42 192:20 197:28 209:32 223:16 226:1 248:9 254:55 302:14"
       ],
       [
        33,
        0,
        "100 0:34 3:67 10:25 11:1 13:14 14:38 15:73 51:6 67:19 71:32 76:24 81:51 83:16 88:61 92:23 98:4 100:26 107:24 129:1 147:26 166:13 168:8 176:70 182:32 192:3 197:8 209:29 223:20 224:32 254:41 271:18 302:1"
       ],
       [
        26,
        0,
        "100 0:14 3:62 5:22 10:3 13:43 14:58 15:47 51:4 60:37 69:1 72:8 76:15 81:40 83:40 92:28 100:41 126:28 131:52 142:26 147:14 156:12 165:1 176:40 197:59 224:4 226:21 229:33 232:16 248:8 254:28 260:22 302:1"
       ]
      ]
     ]
    ]
   ],
   [
    26,
    [
     [
      14,
      0,
      [
       [
        23,
        0,
        "100 0:26 3:64 4:69 10:53 13:53 14:19 15:58 38:41 65:2 69:46 75:28 80:18 82:30 83:11 107:17 124:13 135:24 163:29 166:3 176:67 182:35 222:43 229:14 240:2 249:22 271:7 302:11"
       ],
       [
        16,
        0,
        "100 0:70 3:65 4:60 10:8 11:20 13:29 14:1 15:46 21:24 51:4 66:62 75:39 77:3 80:23 81:21 98:10 104:29 142:53 163:14 165:4 176:76 182:29 224:4 229:41 233:6 248:5 249:29 271:27 282:5 289:8"
       ],
       [
        7,
        0,
        "100 0:74 3:74 4:86 5:4 10:7 14:13 15:35 34:13 38:12 52:5 54:1 60:7 66:51 80:12 81:25 83:41 90:13 92:23 107:25 119:34 135:25 142:27 147:24 165:5 166:15 176:74 182:5 197:25 229:35 282:10 290:24"
       ],
       [
        30,
        0,
        "100 0:64 4:67 11:2 14:32 15:44 35:6 54:33 60:2 66:55 67:2 69:29 75:13 80:2 81:34 82:16 83:38 85:11 90:5 92:8 107:35 119:7 126:12 131:13 147:55 166:8 176:77 182:7 222:21 223:14 227:6 249:53 282:44"
       ]
      ]
     ],
     [
      19,
      0,
      [
       [
        23,
        0,
        "100 0:43 3:62 4:43 13:20 14:56 15:28 54:34 60:2 65:43 73:69 82:22 90:12 92:45 107:36 115:2 119:22 129:7 135:27 142:21 147:50 163:16 165:28 166:32 176:14 197:18 222:21 248:2 254:12 260:15 302:9"
       ],
       [
        16,
        0,
        "100 0:54 3:83 4:67 5:12 13:16 14:32 15:23 60:2 65:12 66:48 75:17 77:25 80:6 81:38 90:2 107:28 114:25 115:9 131:30 135:16 142:56 147:20 166:29 176:40 182:14 197:22 223:22 249:16 254:12 260:53"
       ],
       [
        7,
        0,
        "100 0:90 3:89 4:61 13:9 14:9 15:31 41:3 42:5 54:7 60:2 63:26 64:3 65:38 66:20 80:31 81:58 82:10 91:20 92:60 113:48 115:19 129:31 131:26 135:10 142:10 147:49 176:42 222:9"
       ],
       [
        30,
        0,
        "100 0:84 4:70 14:15 15:57 34:9 35:3 54:65 66:13 67:52 69:3 73:52 81:13 82:23 86:5 90:25 91:1 92:63 95:8 107:15 113:23 126:3 129:14 147:33 154:8 163:15 166:46 176:23 182:21 249:20 254:22 296:5"
       ]
      ]
     ],
     [
      5,
      0,
      [
       [
        23,
        0,
        "100 0:67 3:88 4:66 13:27 14:32 15:51 31:4 42:14 73:45 75:33 77:24 80:3 82:5 83:44 92:36 107:4 115:29 119:13 131:27 135:11 147:32 150:1 163:5 166:16 176:50 222:27 229:39 249:11 254:9 282:11"
       ],
       [
        16,
        0,
        "100 0:71 3:95 4:63 5:10 13:28 14:18 15:57 34:1 38:13 52:11 67:8 72:12 73:22 75:26 77:39 80:11 81:49 85:4 98:18 113:13 115:18 131:36 135:4 147:19 161:9 176:52 223:10 229:47 249:4 254:33 289:27"
       ],
       [
        7,
        0,
        "100 0:82 3:100 4:85 12:3 13:8 14:14 15:27 29:12 31:4 34:42 67:1 77:3 81:53 83:13 91:2 92:82 107:9 113:20 115:42 129:3 147:24 155:34 161:14 163:12 165:14 176:57 223:5 229:64 289:2"
       ],
       [
        30,
        0,
        "1000 0:763 4:700 14:236 15:276 34:78 35:109 41:43 71:48 75:63 81:572 82:59 83:368 85:82 92:368 94:1 100:62 107:173 114:11 115:306 119:57 126:173 129:362 147:401 154:145 155:132 176:637 222:236 249:366 254:395 282:548 296:240 306:127"
       ]
      ]
     ],
     [
      33,
      0,
      [
       [
        23,
        0,
        "100 0:15 3:74 10:30 13:18 14:54 15:21 54:10 65:43 69:9 73:57 75:22 77:13 83:29 86:14 92:34 100:14 107:51 119:26 129:1 135:25 142:9 147:32 150:16 161:19 163:48 166:7 176:42 182:14 222:36 227:14 229:5 254:11"
       ],
       [
        16,
        0,
        "100 0:17 3:91 13:35 14:82 15:27 65:20 66:57 73:8 75:37 77:29 81:19 86:2 91:11 98:10 107:46 115:25 129:16 135:8 142:14 147:16 161:42 163:13 166:32 176:37 182:8 197:12 224:45 229:8 260:54 271:4 290:6"
       ],
       [
        7,
        0,
        "100 0:54 3:90 10:14 14:30 15:32 34:6 35:34 64:8 65:44 66:20 81:36 83:11 86:3 90:15 91:1 92:79 100:27 107:17 115:43 126:6 135:9 147:35 150:26 161:5 163:22 166:24 176:52 182:9 197:2 224:19 229:44 271:3"
       ],
       [
        30,
        0,
        "100 0:46 14:53 15:15 29:6 35:18 54:73 65:8 66:17 67:47 69:11 73:22 75:14 83:53 90:38 92:22 98:16 107:53 119:12 126:18 129:6 147:31 150:29 155:3 161:20 163:22 166:23 176:40 222:14 249:7 254:44 282:26"
       ]
      ]
     ],
     [
      28,
      0,
      [
       [
        23,
        0,
        "100 0:58 3:56 4:62 10:16 13:28 14:25 15:56 54:32 60:10 65:3 71:10 75:13 77:10 80:32 83:48 90:7 92:9 100:12 117:1 129:16 131:26 142:43 166:8 176:48 197:36 222:4 227:10 229:24 254:57 260:18 302:41"
       ],
       [
        16,
        0,
        "100 0:26 3:88 4:76 5:9 10:45 13:50 14:18 15:71 51:5 60:11 72:37 81:78 90:18 91:1 100:4 107:14 117:4 129:12 131:1 142:28 163:21 173:1 176:57 197:41 200:2 224:1 226:8 229:47 248:11 254:46 260:4"
       ],
       [
        7,
        0,
        "100 0:62 3:69 4:49 10:20 13:1 14:16 15:57 34:21 41:18 60:30 64:10 65:15 80:11 81:38 83:24 91:27 92:59 100:23 117:30 126:11 131:20 142:11 147:6 154:4 166:24 176:54 197:10 200:12 222:11 223:15 227:4 229:50"
       ],
       [
        30,
        0,
        "100 0:76 4:73 5:5 10:8 14:10 15:94 54:68 60:14 67:47 80:8 81:16 83:32 85:15 90:9 91:13 92:61 100:16 131:5 154:5 165:5 166:37 176:52 200:7 224:14 226:9 227:16 229:11 249:29 254:30 260:39 296:1"
       ]
      ]
     ]
    ]
   ],
   [
    31,
    [
     [
      14,
      0,
      [
       [
        16,
        0,
        "100 0:56 3:45 4:69 5:31 10:11 13:43 18:68 34:31 51:50 60:14 65:21 66:31 75:9 78:10 93:25 98:4 142:20 145:79 163:22 169:4 175:23 182:20 235:19 245:16 249:54 271:21 274:45"
       ],
       [
        3,
        0,
        "100 0:76 3:57 4:84 5:20 12:2 13:23 18:79 34:3 51:41 52:8 66:20 67:45 69:39 75:15 76:1 78:3 83:19 93:33 129:16 165:15 175:17 182:42 209:36 223:23 228:14 249:42 271:15 274:42"
       ],
       [
        19,
        0,
        "100 0:47 3:53 4:78 5:51 12:1 13:52 18:48 44:11 60:7 65:5 66:11 75:16 76:25 77:7 82:13 93:35 129:11 133:39 142:4 145:83 163:52 169:21 175:14 182:14 209:60 235:23 249:34 274:25"
       ],
       [
        32,
        0,
        "100 0:68 3:21 4:80 5:12 13:31 14:19 18:87 44:51 51:67 65:11 66:12 67:11 75:7 76:11 83:31 92:1 93:22 129:12 142:44 153:4 165:19 180:24 209:51 223:31 235:53 249:27 274:48"
       ]
      ]
     ],
     [
      7,
      0,
      [
       [
        14,
        0,
        "100 0:63 3:71 4:89 5:31 13:36 14:5 18:52 44:28 51:28 52:26 65:10 67:12 83:38 93:63 109:16 129:5 133:42 145:71 163:20 165:10 175:8 180:5 182:23 209:61 215:5 228:5 274:30"
       ],
       [
        19,
        0,
        "100 0:75 3:79 4:73 5:3 12:20 13:24 18:2 34:42 44:20 60:10 65:26 66:32 77:28 82:16 92:42 111:62 116:30 129:26 133:27 142:3 145:69 150:6 163:24 169:20 175:27 182:10 209:19 274:9"
       ],
       [
        5,
        0,
        "100 0:57 3:100 4:57 5:28 13:42 18:14 34:28 52:14 82:14 83:71 91:28 92:14 93:14 101:28 111:42 116:14 133:57 145:71 150:14 161:14 163:14 175:71 221:14 223:14"
       ],
       [
        28,
        0,
        "100 0:91 3:50 4:85 13:8 14:8 34:56 44:43 51:31 65:14 83:64 93:85 111:83 117:16 129:43 145:56 163:8 165:14 169:2 180:6 182:43 209:35 271:4 274:8 290:6"
       ],
       [
        33,
        0,
        "100 0:100 3:85 18:23 34:41 44:14 51:14 52:17 65:69 66:13 83:10 91:13 92:86 111:48 116:27 129:19 133:16 145:72 150:10 161:2 168:27 175:21 182:14 209:2 215:8 271:53 274:35"
       ]
      ]
     ],
     [
      19,
      0,
      [
       [
        16,
        0,
        "100 0:54 3:66 4:58 5:41 13:45 14:3 18:38 34:10 44:14 60:26 65:41 66:25 72:73 77:32 93:22 98:8 111:19 129:14 133:36 145:85 163:37 165:14 169:29 172:4 182:7 249:19 254:7 274:16"
       ],
       [
        23,
        0,
        "100 0:95 3:47 4:42 12:4 13:4 18:80 60:30 65:55 71:52 72:4 75:1 82:4 92:76 111:19 129:4 133:15 142:19 145:76 150:4 163:4 165:21 169:52 175:16 209:14 235:22 254:19 274:64"
       ],
       [
        7,
        0,
        "100 0:75 3:79 4:73 5:3 12:20 13:24 18:2 34:42 44:20 60:10 65:26 66:32 77:28 82:16 92:42 111:62 116:30 129:26 133:27 142:3 145:69 150:6 163:24 169:20 175:27 182:10 209:19 274:9"
       ],
       [
        30,
        0,
        "100 0:56 4:100 5:16 12:26 13:43 18:43 44:46 66:11 67:25 71:53 72:6 92:45 111:35 116:5 129:21 133:35 143:11 145:41 163:43 175:35 180:28 182:31 209:28 235:40 274:30"
       ]
      ]
     ],
     [
      33,
      0,
      [
       [
        16,
        0,
        "100 0:30 3:76 5:38 13:69 14:30 18:53 51:15 52:34 65:76 71:23 72:69 75:7 93:23 98:26 116:7 129:7 133:38 142:7 145:76 161:15 163:34 169:7 182:23 223:7 271:34 274:30"
       ],
       [
        3,
        0,
        "100 0:39 3:75 12:20 13:60 14:40 18:83 52:31 65:48 67:12 71:24 72:24 75:51 83:49 91:36 92:2 98:19 111:15 129:16 163:5 169:24 175:23 182:24 209:27 215:16 223:36 228:19 274:25"
       ],
       [
        19,
        0,
        "100 0:16 3:79 5:33 12:43 13:83 14:6 18:28 44:20 65:60 67:3 72:39 75:39 92:16 98:41 111:38 129:31 133:40 145:56 150:22 163:41 169:20 175:6 209:39 215:8 235:20 274:14"
       ],
       [
        32,
        0,
        "100 0:54 3:66 13:45 14:45 18:66 44:33 65:46 66:25 67:22 72:63 75:31 83:78 92:17 98:19 111:34 129:27 133:6 142:37 150:2 153:4 161:22 163:12 169:33 175:26 180:28 223:12 235:4 274:9"
       ]
      ]
     ]
    ]
   ],
   [
    30,
    [
     [
      14,
      0,
      [
       [
        16,
        0,
        "100 0:58 4:82 5:26 10:14 13:41 18:73 34:26 44:34 52:12 60:12 75:14 93:46 145:48 146:14 161:2 166:48 175:39 180:21 182:51 224:36 235:14 245:4 249:65 271:17 274:34 289:12"
       ],
       [
        3,
        0,
        "100 0:88 4:87 5:11 13:11 18:77 34:22 52:18 60:12 67:18 75:12 81:29 83:12 92:22 119:11 166:57 175:24 180:1 182:31 209:53 215:12 223:9 224:1 228:57 235:44 249:42 282:9 290:57"
       ],
       [
        19,
        0,
        "100 0:88 4:100 5:11 13:11 18:80 34:14 44:27 67:20 81:25 92:72 93:11 109:7 129:2 133:1 142:3 145:51 146:17 166:57 175:40 180:24 182:48 209:27 223:3 235:27 249:72 274:17"
       ],
       [
        32,
        0,
        "100 0:72 4:100 5:27 13:27 15:19 18:48 34:31 44:9 52:21 81:9 83:70 92:20 93:31 109:4 142:20 146:51 166:20 175:58 180:90 209:9 222:10 223:9 224:3 227:5 235:9 249:90"
       ]
      ]
     ],
     [
      7,
      0,
      [
       [
        16,
        0,
        "100 0:100 4:93 18:27 34:72 41:27 44:11 56:37 67:15 93:40 111:59 116:6 122:6 145:37 146:16 161:6 166:83 175:16 180:23 182:32 205:6 228:30 271:6 274:10 282:6 289:35 290:16"
       ],
       [
        3,
        0,
        "1000 0:723 4:1000 12:276 18:461 29:46 34:323 52:76 56:476 67:323 83:523 91:276 92:200 111:430 115:107 133:169 166:200 175:676 182:246 190:276 222:276 227:200 228:200 290:523"
       ],
       [
        19,
        0,
        "100 0:98 4:94 12:1 18:40 35:43 41:38 44:5 56:38 62:5 67:41 91:1 92:85 95:5 96:1 111:58 116:1 133:16 145:41 146:14 166:80 175:20 182:43 209:12 223:1 274:18 290:12 296:5"
       ],
       [
        32,
        0,
        "100 0:100 4:100 18:6 29:9 34:57 41:6 44:19 52:10 56:41 66:6 67:6 83:83 92:16 93:44 111:93 129:20 133:6 146:73 166:16 175:42 180:52 282:6 290:32"
       ]
      ]
     ],
     [
      19,
      0,
      [
       [
        16,
        0,
        "100 0:77 4:91 5:14 13:22 14:8 18:57 34:30 44:26 60:8 66:7 71:53 72:18 88:8 93:69 111:28 129:3 133:7 145:46 146:27 166:72 175:23 180:30 182:53 226:21 235:7 249:20 274:27"
       ],
       [
        3,
        0,
        "100 0:89 4:89 5:4 12:6 13:6 18:72 67:82 71:53 72:28 88:10 92:64 95:10 96:3 111:10 113:7 119:4 129:7 133:19 166:74 175:17 182:75 208:2 209:21 222:10 249:18 274:19 290:17 296:10"
       ],
       [
        13,
        0,
        "100 0:100 4:100 18:100 41:12 44:37 56:37 67:50 71:12 72:75 81:12 92:87 93:12 145:50 166:87 175:12 182:50 209:12 235:12"
       ],
       [
        29,
        0,
        "100 0:93 4:96 12:6 13:6 18:51 44:51 65:3 71:31 81:36 82:3 91:12 92:56 93:20 109:6 111:41 129:48 142:3 146:44 166:18 175:32 182:63 208:1 209:31 215:3 235:36 249:17 254:15 274:34"
       ]
      ]
     ],
     [
      33,
      0,
      [
       [
        16,
        0,
        "100 0:39 5:6 13:60 14:54 18:93 34:6 65:3 67:51 71:80 72:19 81:3 88:16 93:3 95:3 98:32 146:6 147:14 161:79 166:58 175:41 180:14 182:81 222:16 224:11 271:9 274:28 290:19"
       ],
       [
        3,
        0,
        "100 0:68 13:16 14:31 18:87 34:12 52:15 62:25 65:20 67:19 71:85 75:14 81:34 83:28 88:13 92:67 95:24 98:18 100:14 126:12 166:36 175:48 180:50 209:3 215:12 223:13 227:4 228:50 290:2"
       ],
       [
        19,
        0,
        "100 0:72 14:28 18:68 34:32 44:56 62:4 65:14 67:4 71:44 75:30 88:20 92:80 98:8 100:28 111:28 119:4 145:44 166:76 175:24 180:22 182:44 209:16 215:32 222:20 235:26 274:24 294:4"
       ],
       [
        32,
        0,
        "100 0:66 5:2 13:33 14:31 18:45 34:46 44:36 71:55 75:22 83:31 88:12 92:46 98:14 111:44 126:7 129:7 143:6 161:57 166:68 175:23 180:77 209:22 215:54 222:19 227:11 235:22"
       ]
      ]
     ]
    ]
   ],
   [
    15,
    [
     [
      14,
      0,
      [
       [
        16,
        0,
        "100 0:7 3:87 4:42 5:22 10:16 11:16 13:79 14:36 18:77 34:22 52:12 65:50 66:20 88:6 98:21 142:13 145:83 146:2 166:54 175:32 190:12 243:13 245:57 249:12 274:45"
       ],
       [
        3,
        0,
        "100 0:62 3:75 4:100 5:12 10:25 13:37 18:62 19:25 34:12 66:12 67:12 69:12 76:25 93:50 166:87 174:12 209:62 226:25 228:62 235:25 243:12 249:25 274:12"
       ],
       [
        19,
        0,
        "100 0:78 3:59 4:85 5:10 11:2 13:21 14:8 18:74 34:25 66:10 76:31 78:2 88:14 93:61 98:6 109:14 145:100 166:91 172:8 188:14 202:6 209:68 235:25 249:40 274:6"
       ],
       [
        32,
        0,
        "100 0:51 3:72 4:82 10:31 13:48 14:17 15:22 18:70 34:6 38:29 52:32 67:32 76:27 93:32 109:6 142:18 153:12 161:17 166:67 197:6 202:1 209:60 223:17 227:1 235:27 245:17 249:27 274:32"
       ]
      ]
     ],
     [
      7,
      0,
      [
       [
        14,
        0,
        "100 0:95 3:100 4:95 5:5 13:5 18:90 34:5 52:75 67:10 77:30 83:15 88:5 93:60 98:5 104:5 145:70 146:10 154:20 166:25 202:35 207:15 209:50 227:10 274:30"
       ],
       [
        19,
        0,
        "100 0:100 3:100 4:83 18:41 29:13 34:29 42:5 65:16 66:35 82:11 91:35 92:17 93:47 111:58 129:11 131:4 145:64 146:7 153:21 166:68 175:2 209:48 215:16 274:19"
       ],
       [
        5,
        0,
        "100 0:100 3:100 4:100 18:41 34:58 52:25 67:16 83:33 92:66 93:16 111:58 145:58 155:41 166:50 174:25 228:25 274:16 289:16"
       ],
       [
        28,
        0,
        "100 0:85 3:100 4:84 10:12 14:2 15:8 29:5 34:48 42:5 52:26 65:15 83:48 91:17 93:79 98:7 107:14 111:76 129:7 131:15 142:3 145:82 166:45 202:20 209:51 224:7 271:5"
       ],
       [
        33,
        0,
        "100 0:65 3:100 13:4 14:34 18:42 29:7 34:49 42:12 52:3 65:61 67:12 83:23 92:38 98:34 100:30 111:57 145:79 161:7 166:76 175:12 207:3 208:12 209:22 228:7 289:57"
       ]
      ]
     ],
     [
      19,
      0,
      [
       [
        16,
        0,
        "100 0:62 3:87 4:75 5:12 13:37 14:25 18:50 34:25 65:25 66:50 72:75 77:37 91:12 109:25 111:12 131:25 142:12 145:87 166:62 172:12 197:12 202:12 235:12 249:12"
       ],
       [
        23,
        0,
        "100 0:87 3:82 4:85 13:12 14:12 18:80 71:14 72:33 77:37 89:14 92:21 93:14 111:19 129:13 131:6 145:68 146:17 150:1 153:11 165:7 166:54 172:17 197:12 202:20 209:66 235:17 249:3 254:31"
       ],
       [
        7,
        0,
        "100 0:100 3:100 4:83 18:41 29:13 34:29 42:5 65:16 66:35 82:11 91:35 92:17 93:47 111:58 129:11 131:4 145:64 146:7 153:21 166:68 175:2 209:48 215:16 274:19"
       ],
       [
        30,
        0,
        "100 0:75 4:75 14:25 18:75 35:25 44:12 62:25 71:75 92:50 93:50 96:25 111:25 145:75 146:12 166:87 175:12 188:12 197:12 209:50 226:12 235:25 274:12 296:12"
       ]
      ]
     ],
     [
      33,
      0,
      [
       [
        16,
        0,
        "100 0:60 3:100 5:2 10:1 13:40 14:35 18:97 34:2 52:42 65:65 66:2 67:9 72:89 89:24 91:10 93:25 98:30 145:89 161:10 166:57 202:30 227:1 243:10 271:34 274:7"
       ],
       [
        3,
        0,
        "100 0:60 3:100 10:14 13:26 14:25 18:71 19:28 52:15 64:10 65:54 67:45 72:79 83:15 88:4 90:15 92:53 98:39 100:12 166:84 209:20 228:54 237:12 254:7"
       ],
       [
        19,
        0,
        "100 0:56 3:87 13:25 14:43 18:89 34:10 44:7 65:79 67:10 72:64 76:12 88:15 91:2 92:56 96:12 98:43 100:5 111:10 145:79 146:2 153:10 166:97 175:2 209:20 215:7 249:5 254:17 274:2"
       ],
       [
        32,
        0,
        "100 0:32 3:90 10:7 13:67 14:60 18:81 29:16 52:18 65:63 67:27 71:9 72:72 76:9 83:36 92:7 98:40 111:18 129:1 142:25 146:18 153:20 161:36 166:63 202:1 209:27 223:23 226:4 235:9"
       ]
      ]
     ]
    ]
   ],
   [
    29,
    [
     [
      14,
      0,
      [
       [
        16,
        0,
        "100 0:52 3:47 4:64 5:47 13:35 15:16 18:36 34:37 51:37 65:35 66:12 93:32 98:3 137:10 142:32 146:51 166:40 175:22 182:52 222:8 228:7 240:12 245:35 249:52 271:20 274:40"
       ],
       [
        3,
        0,
        "100 0:74 3:62 4:97 5:18 13:25 18:81 34:6 51:33 52:2 65:2 66:16 69:27 77:11 81:52 93:34 129:11 166:31 175:21 182:9 209:72 215:2 221:7 222:16 228:62 233:4 235:27 245:2 249:37"
       ],
       [
        19,
        0,
        "100 0:73 3:23 4:100 5:15 13:26 15:1 18:62 24:12 44:30 76:53 92:10 93:32 109:8 129:13 138:23 142:30 146:37 166:54 175:31 182:76 209:23 221:10 222:7 249:46 274:45"
       ],
       [
        32,
        0,
        "100 0:82 3:33 4:100 5:17 13:17 18:76 44:35 51:65 52:7 66:3 76:1 81:34 83:27 92:4 93:33 109:5 129:23 142:45 146:19 166:4 202:29 209:66 222:11 235:66 249:31 274:33"
       ]
      ]
     ],
     [
      7,
      0,
      [
       [
        14,
        0,
        "100 0:87 3:54 4:100 5:12 13:12 15:14 18:60 34:14 44:45 51:25 81:27 83:22 92:22 93:64 109:12 129:8 138:2 146:39 166:33 172:18 175:14 182:45 209:54 228:52 274:16"
       ],
       [
        19,
        0,
        "100 0:80 3:65 4:95 12:20 13:20 18:20 34:5 44:35 60:5 65:5 66:15 81:30 91:15 92:35 93:30 111:80 129:40 138:35 146:60 150:5 163:20 166:10 175:30 182:30 209:45 274:20"
       ],
       [
        5,
        0,
        "100 0:66 3:100 4:100 12:3 13:33 18:33 34:25 43:57 81:41 83:37 91:33 92:1 93:30 111:66 129:17 133:23 146:42 166:12 175:69 221:30 222:3 228:5 274:5"
       ],
       [
        28,
        0,
        "100 0:71 3:50 4:100 5:8 13:28 17:16 34:41 41:1 42:23 44:47 51:25 81:1 83:49 93:42 111:74 129:17 138:24 142:27 166:49 175:8 182:49 209:50 221:2 222:25 228:25"
       ],
       [
        33,
        0,
        "100 0:85 3:82 12:14 13:11 18:44 34:34 44:17 65:16 81:32 91:14 92:20 93:53 100:3 111:55 129:12 137:7 146:6 150:26 161:48 166:46 168:31 169:10 182:17 209:65 215:21 222:14 228:44 271:6"
       ]
      ]
     ],
     [
      19,
      0,
      [
       [
        16,
        0,
        "100 0:75 3:52 4:85 5:24 13:24 18:34 44:16 60:13 65:14 66:38 72:52 81:5 93:20 98:14 104:1 109:9 111:30 129:16 138:47 142:55 146:27 166:65 175:18 182:34 249:30 254:17 274:29"
       ],
       [
        23,
        0,
        "100 0:100 3:63 4:85 15:8 18:52 65:14 71:8 82:14 92:25 93:21 111:39 129:8 133:8 138:21 142:52 146:39 166:60 169:14 175:15 182:25 209:59 235:10 249:28 254:52 274:24"
       ],
       [
        7,
        0,
        "100 0:80 3:65 4:95 12:20 13:20 18:20 34:5 44:35 60:5 65:5 66:15 81:30 91:15 92:35 93:30 111:80 129:40 138:35 146:60 150:5 163:20 166:10 175:30 182:30 209:45 274:20"
       ],
       [
        30,
        0,
        "100 0:93 4:96 12:6 13:6 18:51 44:51 65:3 71:31 81:36 82:3 91:12 92:56 93:20 109:6 111:41 129:48 142:3 146:44 166:18 175:32 182:63 208:1 209:31 215:3 235:36 249:17 254:15 274:34"
       ]
      ]
     ],
     [
      33,
      0,
      [
       [
        16,
        0,
        "100 0:58 3:63 5:8 13:41 14:33 18:91 38:8 44:33 51:6 65:63 71:2 72:86 81:26 93:36 98:31 129:8 142:21 161:36 166:55 169:30 182:36 222:10 228:52 254:11 271:4 274:13"
       ],
       [
        3,
        0,
        "100 0:68 3:89 5:1 12:3 13:31 14:26 18:85 34:1 52:17 65:82 71:10 72:89 81:48 83:9 92:68 98:31 119:12 129:12 166:39 168:17 169:10 175:3 182:10 209:6 215:14 228:73"
       ],
       [
        19,
        0,
        "100 0:55 3:55 12:33 13:33 14:11 18:44 44:44 65:77 72:55 81:11 88:22 92:44 98:44 107:11 111:22 119:22 129:44 146:55 166:11 169:44 182:22 235:22 254:22 274:44"
       ],
       [
        32,
        0,
        "100 0:50 3:66 13:50 14:50 18:62 44:29 51:33 65:58 66:4 72:62 81:37 83:45 92:16 93:8 98:29 111:37 129:29 133:8 142:25 146:25 161:20 166:16 168:20 209:37 222:20 235:33 249:4"
       ]
      ]
     ]
    ]
   ],
   [
    33,
    [
     [
      18,
      0,
      [
       [
        6,
        0,
        "100 0:100 15:12 44:25 51:100 72:25 75:75 80:25 81:75 86:75 88:25 95:25 117:18 133:43 137:43 152:6 155:56 180:68 182:6 208:25 302:68"
       ],
       [
        19,
        0,
        "100 0:100 3:62 38:62 69:12 72:25 75:62 81:100 86:37 88:37 117:75 133:37 137:62 142:12 145:25 169:62 172:25 174:12 180:37 207:62 302:25"
       ],
       [
        12,
        0,
        "100 3:60 11:20 14:60 34:10 38:80 51:100 75:70 81:80 86:40 88:30 91:10 117:80 133:10 137:80 142:20 180:40 207:60 265:10 277:20 302:20"
       ]
      ]
     ],
     [
      36,
      0,
      [
       [
        18,
        0,
        "100 3:82 12:58 14:41 34:47 38:52 51:82 75:100 80:29 81:11 86:17 91:17 98:23 117:82 133:29 137:23 142:47 169:17 197:76 207:23 281:17 302:17"
       ],
       [
        17,
        0,
        "100 3:37 10:37 12:50 14:12 29:37 34:25 51:62 75:100 80:50 92:37 95:12 98:75 117:100 133:37 145:37 146:62 180:50 207:12 290:62"
       ],
       [
        9,
        0,
        "100 3:100 10:28 11:14 12:14 14:42 15:14 34:14 51:57 75:85 81:85 117:42 119:42 133:42 138:28 145:14 150:57 161:14 174:42 197:14 202:14 207:42 222:85"
       ]
      ]
     ],
     [
      9,
      0,
      [
       [
        6,
        0,
        "100 0:100 3:100 72:100 81:100 137:100 160:100 169:100 202:100 302:100"
       ],
       [
        18,
        0,
        "100 0:60 3:100 14:40 38:76 42:12 51:84 64:12 75:100 80:24 81:72 98:28 117:88 133:24 137:76 145:12 169:16 197:12 207:76 227:12 269:4 302:12"
       ],
       [
        12,
        0,
        "100 3:100 14:100 38:100 51:100 75:100 81:100 117:100 137:100 207:100"
       ]
      ]
     ]
    ]
   ],
   [
    21,
    [
     [
      18,
      0,
      [
       [
        6,
        0,
        "100 0:100 51:100 60:50 75:100 81:100 86:100 117:50 133:50 137:50 152:50 155:50 182:50 302:50"
       ],
       [
        19,
        0,
        "100 0:100 38:100 60:100 71:100 81:100 88:100 137:100 169:100 302:100"
       ],
       [
        12,
        0,
        "100 3:16 4:50 10:16 11:33 12:16 14:33 30:16 38:83 51:83 71:66 81:83 86:16 88:50 91:16 117:16 133:16 137:66 142:16 180:83 302:83"
       ]
      ]
     ],
     [
      36,
      0,
      [
       [
        18,
        0,
        "100 3:100 4:57 10:21 11:10 12:26 14:42 30:42 38:52 51:57 69:36 75:42 81:73 91:26 117:73 133:47 137:10 142:36 152:10 197:78 224:10 243:10 302:26"
       ],
       [
        17,
        0,
        "100 3:100 10:100 75:100 81:50 92:100 98:50 117:100 133:100 145:100 162:50 169:50"
       ],
       [
        9,
        0,
        "100 3:100 4:40 10:40 11:6 14:26 30:20 42:53 51:46 66:26 75:60 81:73 117:26 133:73 138:6 145:46 169:33 197:33 222:53 245:13 254:20 279:26 302:73"
       ]
      ]
     ],
     [
      9,
      0,
      [
       [
        6,
        0,
        "100 0:100 3:100 51:100 75:100 81:100 137:100 150:100 202:100 302:100"
       ],
       [
        18,
        0,
        "100 0:100 3:15 4:90 38:70 51:80 64:10 71:60 75:10 76:5 81:95 82:5 117:35 133:25 137:75 145:15 152:15 172:20 180:85 205:5 227:15 249:25 302:65"
       ],
       [
        12,
        0,
        "100 3:90 4:80 10:38 11:23 14:19 29:42 38:76 42:23 51:57 67:19 71:9 75:19 81:80 117:19 133:23 137:33 180:9 201:52 227:4 254:47 279:19 302:80"
       ]
      ]
     ]
    ]
   ],
   [
    12,
    [
     [
      18,
      0,
      [
       [
        20,
        0,
        "100 4:50 11:28 12:21 14:50 18:21 29:7 34:7 38:78 51:85 60:50 72:71 81:78 85:14 88:50 91:14 117:14 137:64 143:21 174:7 180:35 207:14 302:64"
       ],
       [
        7,
        0,
        "100 3:100 4:60 10:10 14:40 38:80 51:90 78:20 81:80 88:40 91:20 102:10 117:80 133:20 137:70 142:20 174:10 207:90 302:10"
       ],
       [
        13,
        0,
        "100 3:100 4:75 10:100 29:25 38:25 75:25 81:75 91:25 137:75 142:75 165:25 169:25 174:25 262:75 302:100"
       ]
      ]
     ],
     [
      36,
      0,
      [
       [
        18,
        0,
        "100 3:77 5:11 11:55 12:11 14:22 34:22 38:22 51:100 60:22 75:44 78:44 81:44 86:22 91:22 101:55 117:77 133:77 142:11 145:66 207:77 302:11"
       ],
       [
        17,
        0,
        "100 3:40 4:80 5:40 10:40 12:20 29:20 38:20 51:60 60:20 72:80 75:20 80:20 81:60 92:40 117:20 133:80 145:80 169:20 180:40 290:60 302:40"
       ],
       [
        9,
        0,
        "100 3:100 4:66 11:33 14:33 34:33 38:100 51:100 72:33 75:33 81:66 117:66 137:66 202:66 207:33 279:33 302:33"
       ]
      ]
     ],
     [
      9,
      0,
      [
       [
        5,
        0,
        "100 3:100 4:93 11:56 14:6 34:12 42:3 51:93 67:25 72:28 81:62 117:53 133:78 137:9 145:75 152:15 160:6 174:6 265:15 277:37 302:46"
       ],
       [
        18,
        0,
        "100 3:100 4:100 11:100 51:100 81:100 117:100 133:100 145:100 207:100"
       ],
       [
        13,
        0,
        "100 3:100 4:73 10:23 11:34 12:34 27:11 30:23 34:23 38:88 51:76 66:11 75:26 81:65 117:88 137:53 145:11 207:65 238:26 259:7 261:3"
       ]
      ]
     ]
    ]
   ],
   [
    13,
    [
     [
      18,
      0,
      [
       [
        6,
        0,
        "100 0:100 3:19 15:19 30:17 34:5 42:26 47:13 51:53 60:69 75:65 81:86 86:80 91:7 117:11 137:57 150:19 160:34 174:15 207:30 265:34 281:11 302:69"
       ],
       [
        19,
        0,
        "100 0:100 3:57 30:42 38:100 60:28 75:100 78:28 81:71 86:42 91:28 95:14 117:71 137:57 169:42 174:14 207:71 302:28"
       ],
       [
        12,
        0,
        "100 3:100 4:75 10:100 29:25 38:25 75:25 81:75 91:25 137:75 142:75 165:25 169:25 174:25 262:75 302:100"
       ]
      ]
     ],
     [
      36,
      0,
      [
       [
        18,
        0,
        "100 3:50 12:100 34:100 38:100 51:50 75:100 85:50 86:50 117:100 169:50 197:100"
       ],
       [
        17,
        0,
        "100 3:60 4:94 5:10 10:60 17:10 29:44 34:44 38:52 75:5 81:39 92:60 117:44 145:47 163:55 180:39 243:39 259:7 265:47 279:5 290:39 300:5 302:34"
       ],
       [
        9,
        0,
        "100 3:91 4:76 11:26 12:54 15:39 18:13 34:10 38:34 44:8 51:84 66:34 72:34 75:23 81:45 95:8 117:47 137:36 155:17 169:15 196:19 207:45 222:65 245:15"
       ]
      ]
     ],
     [
      9,
      0,
      [
       [
        6,
        0,
        "100 0:87 3:74 4:53 10:12 15:10 18:44 43:17 44:16 51:49 75:46 81:83 117:15 124:8 137:44 155:55 165:16 169:33 182:25 207:62 240:12 243:12 261:29 302:20"
       ],
       [
        18,
        0,
        "100 0:75 3:100 4:50 10:25 38:100 51:50 75:50 81:100 117:75 137:100 169:50 207:75 245:25 261:25 302:25"
       ],
       [
        12,
        0,
        "100 3:100 4:73 10:23 11:34 12:34 27:11 30:23 34:23 38:88 51:76 66:11 75:26 81:65 117:88 137:53 145:11 207:65 238:26 259:7 261:3"
       ]
      ]
     ]
    ]
   ],
   [
    0,
    "100 0:100 3:100 51:100 72:100 80:100 88:100 98:100 109:100 133:100 154:100 197:100 222:100"
   ]
  ]
 ],
 [
  3,
  14,
  3,
  [
   [
    31,
    [
     [
      5,
      0,
      [
       [
        2,
        0,
        "1000 0:921 3:786 5:893 6:1000 7:671 28:244 29:372 45:482 47:63 50:18 51:419 55:3 57:491 58:504 59:24 62:78 63:249 64:78 68:59 69:430 73:431 81:63 82:149 91:47 94:76 95:258 143:106 145:18 147:328 155:321 158:192 177:98 178:28 181:86 201:78"
       ],
       [
        23,
        0,
        "100 0:89 1:13 2:19 3:66 5:75 6:98 7:89 8:41 9:3 29:29 45:52 47:14 51:40 52:10 53:1 55:8 57:27 58:57 59:16 62:10 67:12 69:27 74:4 76:20 82:13 86:6 95:46 112:1 135:10 144:21 150:1 158:46 166:12 177:5 179:17 188:6"
       ],
       [
        19,
        0,
        "1000 0:1000 1:163 2:242 3:483 4:75 5:691 6:924 7:874 8:402 10:140 29:518 45:363 47:331 52:125 53:75 56:125 57:284 58:589 59:308 67:46 69:246 77:190 81:8 82:265 88:79 91:135 96:26 143:167 145:11 147:125 155:399 158:313 163:75 176:117 181:196"
       ],
       [
        21,
        0,
        "100 0:100 1:63 2:8 3:31 4:15 5:80 6:79 7:100 8:24 28:2 43:5 45:52 47:14 51:33 53:8 57:24 58:75 59:19 70:10 71:1 77:4 88:5 91:11 95:62 118:55 143:19 145:12 155:11 161:20 166:8 177:25 178:13 179:4 181:17"
       ]
      ]
     ],
     [
      16,
      0,
      [
       [
        2,
        0,
        "1000 0:897 3:777 5:903 6:827 7:1000 16:58 28:271 29:485 35:191 36:520 38:102 41:11 45:479 47:251 49:35 51:398 53:56 54:32 57:198 58:89 69:311 70:115 73:514 82:174 87:48 91:48 94:194 101:172 119:48 137:102 144:96 150:69 155:517 169:96 185:36"
       ],
       [
        23,
        0,
        "100 0:100 1:7 3:71 4:3 5:86 6:82 7:95 8:61 29:48 32:42 33:5 34:4 36:24 38:17 43:7 45:44 46:4 47:37 48:4 50:7 51:62 58:23 69:2 70:16 73:11 76:31 81:3 82:17 91:9 94:2 96:36 101:6 144:13 153:12 179:28"
       ],
       [
        19,
        0,
        "100 0:92 1:10 2:19 3:49 4:2 5:87 6:91 7:66 8:59 26:2 29:65 34:28 36:46 40:12 41:3 43:6 45:32 47:59 48:10 52:27 57:4 58:20 60:3 69:29 74:1 76:8 82:20 87:19 91:9 110:8 118:4 131:7 154:14 155:63 183:6 185:16 196:8"
       ],
       [
        21,
        0,
        "100 0:95 3:71 4:20 5:94 6:76 7:90 8:66 16:4 20:23 28:39 32:28 35:9 36:33 38:23 40:4 45:62 47:37 50:13 51:20 52:9 58:28 64:4 70:23 74:9 82:5 88:23 91:4 93:9 94:15 114:3 118:19 155:40 169:5 179:5 185:8"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        2,
        0,
        "100 0:100 3:82 4:12 5:72 6:71 7:100 10:1 28:31 29:56 33:18 35:48 38:22 43:16 47:25 49:26 50:17 51:29 53:17 58:32 59:27 69:54 71:1 73:41 81:1 86:15 110:10 143:14 144:11 145:48 155:7 161:6"
       ],
       [
        23,
        0,
        "100 0:95 2:28 3:56 4:10 5:66 6:75 7:91 8:66 26:33 29:23 32:15 33:17 34:4 35:28 37:8 38:24 43:14 47:48 48:8 49:33 51:22 53:11 54:4 58:33 59:16 69:33 74:4 86:43 123:12 131:4 144:33 153:3 158:21 176:8 179:17"
       ],
       [
        19,
        0,
        "100 0:100 1:5 2:17 3:56 4:19 5:89 6:80 7:86 8:56 18:1 20:19 26:33 29:29 32:46 33:21 35:10 37:13 47:42 48:13 49:10 50:6 53:11 58:21 69:38 82:25 87:11 110:7 145:44 146:13 155:21 158:9 160:19 179:24 185:6 202:10"
       ],
       [
        21,
        0,
        "100 0:100 2:26 3:64 4:35 5:69 6:64 7:100 8:46 12:8 20:26 28:25 32:29 35:26 38:26 47:26 49:30 50:15 51:18 58:43 59:28 69:29 70:14 82:9 86:17 87:9 94:12 110:17 122:2 143:26 144:4 145:39 176:15 179:20"
       ]
      ]
     ],
     [
      21,
      0,
      [
       [
        23,
        0,
        "100 0:100 2:20 3:66 4:29 5:58 6:56 7:100 8:54 20:10 32:20 33:4 36:28 38:34 40:11 45:36 47:33 49:19 50:20 51:2 58:45 59:41 68:2 70:43 76:14 86:33 91:19 94:30 114:13 143:20 144:9 163:8 178:13 179:20"
       ],
       [
        36,
        0,
        "100 0:100 3:58 4:60 5:94 7:100 8:50 12:20 20:19 28:35 32:58 38:35 40:5 43:22 45:30 47:50 49:5 58:41 59:5 69:28 76:30 82:8 86:25 87:8 94:3 118:10 145:18 155:6 163:26 177:7 178:16 185:17 207:16"
       ],
       [
        5,
        0,
        "100 0:100 1:63 2:8 3:31 4:15 5:80 6:79 7:100 8:24 28:2 43:5 45:52 47:14 51:33 53:8 57:24 58:75 59:19 70:10 71:1 77:4 88:5 91:11 95:62 118:55 143:19 145:12 155:11 161:20 166:8 177:25 178:13 179:4 181:17"
       ],
       [
        18,
        0,
        "100 0:95 1:33 2:14 3:45 4:20 5:55 6:79 7:100 8:51 16:4 28:39 32:24 36:43 38:20 40:11 47:49 49:38 50:22 51:5 58:32 59:28 64:4 67:6 82:9 86:9 88:1 94:25 118:30 142:20 143:4 144:7 145:17 155:12 169:16 177:38"
       ],
       [
        41,
        0,
        "100 0:100 1:36 2:36 3:47 4:16 5:66 6:83 7:100 20:26 28:25 32:55 33:2 36:1 38:5 40:33 45:51 47:7 50:22 51:32 58:39 68:33 69:13 70:16 81:1 85:2 86:11 95:22 119:14 145:41 155:19 165:10 169:33 179:19"
       ]
      ]
     ],
     [
      37,
      0,
      [
       [
        2,
        0,
        "100 0:100 3:87 4:15 5:73 6:80 7:79 28:24 29:43 35:51 38:19 40:16 45:53 47:15 48:9 51:40 52:9 58:48 59:26 63:11 67:12 68:14 69:37 73:35 82:1 85:9 94:4 96:11 101:3 110:9 119:10 142:10 146:12 147:8 155:34 178:3"
       ],
       [
        23,
        0,
        "100 0:100 2:18 3:70 4:27 5:73 6:71 7:80 8:49 9:6 29:31 34:17 35:31 37:19 38:28 45:60 47:21 48:19 51:52 58:50 59:26 67:6 68:19 69:6 70:10 76:31 82:10 86:19 96:22 108:2 142:17 178:7 179:21"
       ],
       [
        19,
        0,
        "100 0:100 1:12 2:9 3:55 4:27 5:87 6:72 7:71 8:53 18:4 29:62 33:52 35:12 37:17 40:12 45:20 47:51 48:15 49:12 52:3 53:22 58:35 59:12 63:7 69:33 76:19 82:14 83:5 87:10 110:5 118:19 146:28 155:16 163:27 179:2 181:13 185:1"
       ],
       [
        21,
        0,
        "100 0:100 1:32 2:15 3:36 4:40 5:88 6:59 7:85 8:51 28:16 33:30 34:2 35:22 38:30 40:11 45:43 47:44 49:11 50:19 53:31 58:43 59:11 63:14 69:8 70:7 85:9 86:16 87:4 94:26 110:1 118:47 146:12 155:17 163:10 177:24 179:6"
       ]
      ]
     ]
    ]
   ],
   [
    35,
    [
     [
      5,
      0,
      [
       [
        2,
        0,
        "1000 0:1000 3:746 5:876 6:975 7:876 24:92 28:493 29:43 30:74 45:666 46:30 47:253 48:123 50:290 53:24 57:419 58:456 65:296 66:333 72:80 73:290 81:37 89:123 91:92 94:246 96:49 119:216 126:24 149:24 157:123 158:370 185:228 186:123"
       ],
       [
        23,
        0,
        "100 0:100 1:31 2:3 3:57 4:17 5:88 6:76 7:100 8:40 44:39 45:53 47:25 50:6 53:18 57:25 58:59 59:7 65:4 66:23 76:23 79:1 89:11 91:10 94:12 95:36 96:19 123:3 149:17 158:64 185:24 189:15 207:5"
       ],
       [
        19,
        0,
        "100 0:100 1:13 2:35 3:55 5:100 6:100 7:90 8:40 20:6 24:9 29:27 45:57 47:39 50:7 57:50 58:49 65:45 77:2 81:9 83:9 88:3 96:36 146:3 155:1 156:50 158:36 159:4 178:1 179:7 181:30 185:4"
       ],
       [
        21,
        0,
        "100 0:100 2:7 3:69 4:6 5:90 6:87 7:68 8:61 24:10 28:35 43:6 44:15 45:58 47:36 50:26 57:59 58:38 59:4 63:21 65:21 66:12 74:12 76:6 78:7 83:10 89:9 91:9 94:29 123:5 156:29 159:16 161:12 179:22 181:7 188:2 211:3"
       ]
      ]
     ],
     [
      16,
      0,
      [
       [
        2,
        0,
        "1000 0:973 3:899 4:80 5:953 6:605 7:977 16:26 29:121 30:355 36:280 38:283 39:22 40:46 45:673 47:100 49:46 50:158 57:370 58:180 64:26 71:225 72:1 73:719 81:100 94:328 96:114 99:169 101:198 126:115 149:111 153:46 154:22 155:417 156:204 157:22 185:100"
       ],
       [
        23,
        0,
        "1000 0:1000 1:273 3:514 4:380 5:868 6:619 7:769 8:219 29:325 34:230 36:200 38:78 39:230 40:71 44:280 45:221 47:424 48:33 49:46 50:127 53:139 57:18 58:362 72:293 73:213 76:506 81:205 89:6 91:84 95:209 99:187 142:52 148:13 149:288 153:131 154:196 185:345"
       ],
       [
        19,
        0,
        "100 0:94 1:27 3:64 5:97 6:71 7:84 8:57 16:5 29:57 30:19 35:7 36:61 39:15 40:2 43:27 45:21 47:47 48:2 50:21 53:13 58:30 64:5 73:3 76:14 88:7 91:2 96:20 103:12 119:7 123:2 149:28 155:49 156:7 157:15 179:9 185:12"
       ],
       [
        21,
        0,
        "100 0:100 3:78 4:21 5:84 6:71 7:100 8:64 28:16 30:52 33:2 35:18 36:30 38:28 44:21 45:34 47:34 49:11 50:32 58:35 72:28 76:28 88:21 91:4 94:4 99:12 101:7 123:15 143:15 155:24 156:5 179:8 185:13 211:6"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        2,
        0,
        "100 0:100 3:74 4:19 5:83 6:71 7:86 26:5 28:7 29:47 30:20 35:63 38:13 39:10 43:1 46:3 47:47 48:13 49:13 50:33 53:15 58:36 59:16 65:36 72:60 73:2 81:5 87:13 89:6 110:12 119:19 126:7 145:12 146:13 149:14 158:19 180:9"
       ],
       [
        23,
        0,
        "100 0:100 1:41 2:11 3:51 4:4 5:81 6:37 7:83 8:32 26:14 29:26 33:15 34:2 35:16 37:16 38:32 43:33 44:3 47:34 49:18 50:36 53:46 58:64 59:18 65:24 72:1 74:13 80:2 89:7 95:29 103:16 126:24 144:10 149:30 158:40 180:1"
       ],
       [
        19,
        0,
        "100 0:100 1:37 2:23 3:51 5:82 6:74 7:90 8:39 26:1 29:44 30:21 32:13 33:34 34:7 35:9 39:9 43:25 47:42 48:9 49:17 50:35 58:35 59:17 65:23 87:8 88:2 96:8 110:25 145:32 149:25 155:9 157:2 158:25 176:1 179:11 180:17 185:18"
       ],
       [
        21,
        0,
        "100 0:100 1:44 2:19 3:17 4:28 5:75 6:53 7:86 8:36 28:29 30:22 33:13 35:51 38:34 43:12 44:29 47:16 49:24 50:45 53:41 58:34 59:19 63:13 65:19 81:20 88:17 123:4 126:5 143:15 145:33 146:12 149:12 159:1 179:31 180:8"
       ]
      ]
     ],
     [
      21,
      0,
      [
       [
        23,
        0,
        "100 0:100 2:17 3:60 4:48 5:72 6:51 7:92 8:34 35:13 36:16 38:48 40:4 44:11 45:60 47:29 49:4 50:24 57:6 58:46 59:27 63:7 65:53 66:11 74:7 77:7 79:32 81:11 88:24 89:4 91:22 95:3 99:16 143:10 180:7 185:32"
       ],
       [
        36,
        0,
        "100 0:100 1:26 3:61 4:46 5:88 7:100 8:43 28:24 30:28 33:9 36:7 38:73 40:9 43:38 45:50 47:22 50:9 57:26 58:56 59:11 65:27 66:2 77:29 88:9 89:2 145:16 148:10 156:30 161:1 166:11 178:28 179:10 207:14"
       ],
       [
        5,
        0,
        "100 0:100 2:7 3:69 4:6 5:90 6:87 7:68 8:61 24:10 28:35 43:6 44:15 45:58 47:36 50:26 57:59 58:38 59:4 63:21 65:21 66:12 74:12 76:6 78:7 83:10 89:9 91:9 94:29 123:5 156:29 159:16 161:12 179:22 181:7 188:2 211:3"
       ],
       [
        18,
        0,
        "100 0:100 3:83 4:27 5:72 6:65 7:99 8:62 20:17 28:54 30:10 36:49 38:29 44:16 47:46 49:20 50:30 58:36 59:25 65:22 66:14 76:20 88:15 91:7 99:14 101:7 142:20 143:7 145:20 148:5 156:14 169:1 177:15"
       ],
       [
        41,
        0,
        "100 0:100 1:42 2:22 3:38 4:34 5:86 6:53 7:100 20:10 28:29 30:13 32:26 36:22 38:46 43:3 45:35 47:31 49:13 50:40 53:26 58:51 59:13 65:20 66:37 77:4 79:20 81:18 101:4 119:16 126:3 145:28 156:11 179:17 180:13 185:4"
       ]
      ]
     ],
     [
      37,
      0,
      [
       [
        2,
        0,
        "100 0:100 3:64 4:31 5:69 6:67 7:75 24:5 28:28 29:14 30:14 35:40 38:32 39:18 45:64 47:33 48:24 50:21 53:32 55:5 58:42 59:16 65:48 67:30 73:21 89:30 96:12 98:8 119:35 126:1 146:1 153:7 157:11 159:3 185:3 189:2"
       ],
       [
        23,
        0,
        "100 0:100 1:5 2:21 3:60 4:41 5:66 6:56 7:65 8:45 35:32 38:31 39:34 44:18 45:53 47:34 48:20 49:21 50:6 53:30 58:42 59:26 65:37 67:11 76:20 80:7 83:14 89:19 96:37 98:1 123:2 142:9 162:10 185:8 188:23 202:4 207:1"
       ],
       [
        19,
        0,
        "100 0:100 1:34 2:19 3:62 4:8 5:85 6:91 7:62 8:33 29:27 30:17 35:51 39:24 40:14 45:53 47:33 48:21 50:18 58:48 59:14 63:12 65:17 67:14 76:12 83:3 96:26 110:8 119:18 146:3 147:1 148:2 149:6 155:18 159:32 179:18 185:19"
       ],
       [
        21,
        0,
        "100 0:100 1:17 2:12 3:71 4:37 5:88 6:60 7:80 8:31 28:32 30:17 35:29 38:39 44:5 45:57 47:42 50:37 58:57 59:11 63:19 65:22 66:16 68:11 76:19 77:6 79:12 89:10 99:13 101:2 110:14 119:10 156:5 159:19 185:28"
       ]
      ]
     ]
    ]
   ],
   [
    29,
    [
     [
      5,
      0,
      [
       [
        2,
        0,
        "1000 0:1000 3:687 4:34 5:968 6:962 7:968 10:1 26:269 28:157 30:50 43:2 45:591 48:31 51:558 53:37 57:353 58:445 65:145 66:266 69:233 73:353 81:170 82:138 86:2 90:31 91:31 95:281 96:143 145:408 156:275 163:35 164:1 178:139 180:29 181:105 189:200 201:31"
       ],
       [
        23,
        0,
        "100 0:100 1:4 2:16 3:58 5:87 6:86 7:72 8:36 26:12 43:13 45:71 47:15 48:27 49:7 50:8 51:33 52:27 53:13 57:25 58:44 59:12 65:43 66:14 72:1 74:20 80:19 82:11 86:16 88:9 90:7 91:1 95:29 96:9 144:12 164:13 189:30 221:3"
       ],
       [
        19,
        0,
        "1000 0:1000 1:147 2:40 3:482 4:102 5:953 6:790 7:729 8:255 18:285 26:144 30:121 43:107 45:485 47:244 48:270 52:223 53:209 57:244 58:730 66:483 69:112 74:270 81:13 82:355 91:46 96:274 144:46 145:222 156:370 160:179 163:30 176:83 189:24 201:46"
       ],
       [
        21,
        0,
        "100 0:100 2:44 3:53 4:2 5:91 6:97 7:93 8:42 28:33 45:70 47:13 51:44 57:42 58:57 61:2 65:27 66:10 69:16 70:2 74:1 77:8 82:2 86:17 88:26 90:5 91:5 95:4 145:14 149:2 156:42 172:6 178:29 181:10 201:6 221:3"
       ]
      ]
     ],
     [
      16,
      0,
      [
       [
        2,
        0,
        "1000 0:859 3:684 5:918 6:833 7:958 26:137 28:38 30:486 32:309 33:20 36:479 39:35 41:81 44:34 45:520 47:6 50:301 51:371 52:5 53:134 54:58 58:190 69:313 73:686 82:281 87:34 94:337 108:41 110:31 126:160 131:140 144:5 148:166 155:326 170:81 172:28 173:6 206:6"
       ],
       [
        23,
        0,
        "100 0:100 3:75 5:93 6:89 7:60 8:53 26:38 32:14 33:9 35:16 36:18 39:39 44:2 45:38 47:51 48:20 49:2 50:2 51:34 53:8 58:40 72:46 74:3 76:42 82:22 88:2 90:35 91:3 94:16 96:1 103:1 148:9 170:5 172:6 182:4 206:10"
       ],
       [
        19,
        0,
        "100 0:100 1:7 3:67 5:91 6:82 7:70 8:61 18:11 26:46 30:16 32:27 36:36 39:28 40:6 43:9 45:32 47:59 48:10 49:1 53:17 58:35 69:28 73:2 76:12 82:23 88:2 90:29 148:8 155:52 156:7 172:2 181:12 196:8 206:8 221:7"
       ],
       [
        21,
        0,
        "100 0:100 3:69 4:12 5:84 6:87 7:80 8:76 28:38 30:21 32:28 33:24 35:7 36:17 40:8 44:30 45:55 47:39 49:6 50:7 51:29 52:19 58:21 61:6 69:21 72:1 74:5 76:8 88:30 90:13 103:12 148:5 155:30 170:1 181:9 196:7 221:8"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        2,
        0,
        "1000 0:1000 3:704 4:69 5:837 6:919 7:807 12:52 26:546 28:38 30:152 33:99 35:626 39:192 43:11 44:112 47:302 50:156 51:382 58:273 59:162 65:74 69:268 72:343 73:261 81:139 82:32 86:123 90:192 103:29 110:51 129:162 145:506 149:28 155:145 156:53 176:132 180:162"
       ],
       [
        23,
        0,
        "1000 0:1000 1:72 2:152 3:558 5:810 6:710 7:638 8:530 26:485 31:37 32:140 33:126 35:248 37:93 39:213 43:289 47:515 48:183 49:189 51:377 52:54 53:106 58:446 65:256 69:19 72:121 74:220 80:23 86:369 90:140 103:139 122:43 144:189 148:250 153:107 176:280 196:38"
       ],
       [
        19,
        0,
        "1000 0:1000 1:167 3:559 4:108 5:933 6:669 7:760 8:594 18:139 26:615 30:4 31:48 32:175 33:251 35:119 39:239 43:221 47:491 48:6 49:34 53:163 58:405 59:66 69:237 74:67 82:219 88:53 90:172 103:166 145:450 148:57 155:143 156:261 160:272 172:66 176:210 221:31"
       ],
       [
        21,
        0,
        "100 0:100 1:7 2:19 3:56 4:37 5:75 6:54 7:90 8:45 19:19 28:24 30:9 32:51 43:8 44:15 47:41 49:24 50:11 51:24 52:9 58:48 59:5 61:4 65:28 69:18 74:7 86:35 90:2 110:45 144:20 145:2 148:34 170:5 176:28 196:9"
       ]
      ]
     ],
     [
      21,
      0,
      [
       [
        23,
        0,
        "100 0:100 2:39 3:47 4:11 5:79 6:77 7:77 8:51 32:6 33:32 36:17 40:13 43:10 44:2 45:60 47:17 49:5 50:8 51:53 52:22 58:43 59:15 65:42 72:6 74:9 86:18 88:33 90:5 91:15 94:14 95:4 103:22 108:7 148:22 170:5 177:9 178:14"
       ],
       [
        36,
        0,
        "1000 0:833 1:233 3:415 4:414 5:833 7:911 8:500 12:62 28:218 30:367 31:131 32:368 40:78 41:166 42:122 43:384 44:77 45:416 47:209 50:1 51:345 52:88 58:500 65:181 69:21 76:266 86:192 88:158 104:166 108:88 148:370 149:3 155:52 163:185 178:441 181:54 193:78 196:88"
       ],
       [
        5,
        0,
        "100 0:100 2:44 3:53 4:2 5:91 6:97 7:93 8:42 28:33 45:70 47:13 51:44 57:42 58:57 61:2 65:27 66:10 69:16 70:2 74:1 77:8 82:2 86:17 88:26 90:5 91:5 95:4 145:14 149:2 156:42 172:6 178:29 181:10 201:6 221:3"
       ],
       [
        18,
        0,
        "100 0:100 1:19 2:11 3:46 5:73 6:100 7:79 8:50 28:54 30:13 32:29 33:14 35:4 36:34 40:16 44:17 47:44 49:6 50:55 51:18 52:20 58:16 59:7 61:6 65:29 76:18 82:23 85:9 90:20 129:20 144:3 145:32 170:12 177:20"
       ],
       [
        41,
        0,
        "100 0:100 1:33 2:51 3:36 5:53 6:100 7:100 19:1 28:43 32:32 33:15 36:16 40:35 45:39 47:22 49:41 50:7 51:35 58:35 59:4 65:27 69:39 77:9 81:9 86:20 120:2 145:37 156:15 170:41 176:9 180:11 221:4"
       ]
      ]
     ],
     [
      37,
      0,
      [
       [
        2,
        0,
        "100 0:100 3:79 4:3 5:78 6:96 7:70 26:13 28:49 30:6 35:53 39:20 40:21 45:63 47:20 48:26 49:21 50:1 51:29 52:9 58:46 59:21 65:42 66:3 69:22 73:31 86:20 90:18 96:8 103:3 120:20 146:11 149:3 181:10"
       ],
       [
        23,
        0,
        "100 0:100 2:28 3:71 4:20 5:97 6:79 7:70 8:41 26:19 33:20 34:7 35:22 39:29 40:1 45:51 47:40 48:10 49:2 51:53 53:2 58:49 59:2 65:30 69:18 76:20 80:8 86:28 96:30 103:18 149:8 162:12 177:26 216:9"
       ],
       [
        19,
        0,
        "100 0:100 1:5 2:5 3:70 4:14 5:83 6:85 7:64 8:48 18:14 26:27 30:32 33:49 37:35 40:1 45:43 47:48 48:20 49:14 58:50 59:16 65:16 67:1 69:28 76:26 82:23 90:18 96:1 110:13 146:7 156:8 159:9 163:14 172:14 181:13"
       ],
       [
        21,
        0,
        "100 0:96 1:1 2:26 3:60 4:17 5:93 6:82 7:82 8:54 28:27 30:28 31:14 33:25 35:14 40:6 41:3 44:12 45:43 47:40 50:44 51:19 52:16 58:45 59:6 65:28 69:15 76:17 86:37 103:16 105:3 110:1 146:9 149:6 159:7 163:11 181:22"
       ]
      ]
     ]
    ]
   ],
   [
    30,
    [
     [
      5,
      0,
      [
       [
        9,
        0,
        "1000 0:1000 1:132 2:433 5:914 6:1000 7:729 8:393 18:41 22:85 28:13 29:190 45:767 47:232 51:283 56:85 57:484 63:185 66:232 69:146 73:95 81:205 82:148 86:271 87:156 95:362 118:148 119:10 120:53 156:203 157:202 158:310 188:68 189:362 202:85"
       ],
       [
        20,
        0,
        "1000 0:1000 2:93 3:623 5:710 6:1000 7:879 8:762 17:42 29:208 30:255 45:614 46:120 51:154 55:255 56:120 57:414 66:76 69:161 77:53 81:37 82:51 86:287 95:394 118:194 121:176 143:89 156:266 157:120 158:459 176:24 178:152 180:200 186:33 220:48"
       ],
       [
        18,
        0,
        "1000 0:1000 2:194 3:603 5:767 6:1000 7:787 8:715 28:392 29:392 44:110 47:566 50:317 52:212 55:232 56:70 57:433 66:284 77:4 80:65 81:78 85:227 86:45 88:32 129:141 143:232 147:59 156:478 158:204 168:5 177:178 188:152 189:106 221:20 224:12"
       ],
       [
        38,
        0,
        "1000 0:1000 2:501 3:383 5:712 6:999 7:556 8:495 17:2 27:243 29:253 45:467 46:108 47:136 48:205 50:11 51:274 52:169 56:179 57:345 63:57 66:239 69:264 81:114 85:292 87:208 143:287 157:364 158:142 169:179 176:267 188:78 189:396 201:108"
       ],
       [
        29,
        0,
        "1000 0:1000 2:526 3:255 4:85 5:898 6:914 7:612 8:422 9:101 18:51 28:374 45:728 47:271 48:285 51:62 52:387 53:53 55:18 56:101 57:612 66:167 71:31 73:276 81:218 86:526 90:8 95:4 156:94 157:378 163:15 164:70 170:83 176:186 178:34 189:267"
       ]
      ]
     ],
     [
      16,
      0,
      [
       [
        2,
        0,
        "1000 0:1000 3:673 5:869 6:837 7:984 28:164 29:486 30:247 35:322 36:601 38:66 45:398 47:198 49:115 51:439 52:15 53:98 69:432 70:54 73:513 81:124 82:58 88:143 95:101 99:9 119:143 126:162 129:15 143:130 149:96 156:430 157:15 168:66 169:90 170:39 185:16"
       ],
       [
        23,
        0,
        "100 0:100 3:70 4:15 5:95 6:72 7:87 8:66 29:57 32:16 33:30 36:31 38:2 39:12 43:7 44:7 45:34 47:22 51:69 57:7 70:17 73:15 77:33 81:13 88:15 90:12 95:15 103:5 123:4 126:4 129:4 143:4 148:20 149:5 154:2 179:29 189:12"
       ],
       [
        19,
        0,
        "100 0:100 1:9 2:10 3:47 5:100 6:100 7:70 8:66 20:3 26:6 29:38 30:15 32:48 36:38 39:13 45:51 47:48 48:29 52:15 57:13 69:11 73:11 77:10 82:21 87:21 90:29 118:20 156:41 179:17 185:18"
       ],
       [
        21,
        0,
        "100 0:100 1:9 3:56 4:8 5:81 6:91 7:93 8:79 24:6 28:17 30:37 32:24 33:19 35:12 36:43 44:17 45:56 47:15 50:25 51:46 61:5 69:11 88:28 90:6 95:18 118:23 119:2 129:6 142:8 143:3 149:8 156:12 169:11 179:31 220:11"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        2,
        0,
        "1000 0:1000 3:576 4:167 5:643 6:732 7:933 12:177 28:312 29:299 30:220 32:697 35:291 44:155 47:545 49:152 50:77 51:85 52:66 56:10 59:147 69:376 70:47 73:398 82:77 86:345 110:10 119:189 123:208 126:100 129:55 148:5 149:84 156:10 158:302 159:66 166:137 180:356"
       ],
       [
        23,
        0,
        "100 0:100 1:12 2:29 3:34 4:24 5:75 6:68 7:99 8:46 29:45 31:4 32:48 33:24 35:21 43:6 44:29 47:68 49:24 51:7 53:19 59:4 69:29 70:12 80:11 86:51 88:2 149:31 158:42 170:17 179:7 180:21 202:3"
       ],
       [
        19,
        0,
        "1000 0:1000 1:11 2:136 3:489 4:264 5:743 6:735 7:679 8:524 18:327 22:20 29:467 30:131 32:842 33:109 47:616 49:141 52:94 59:183 63:206 69:319 70:143 82:373 87:104 110:47 123:72 129:114 148:189 149:6 156:47 158:157 159:320 160:68 176:63 179:96 180:256 189:47"
       ],
       [
        21,
        0,
        "100 0:100 1:8 2:15 3:31 4:31 5:77 6:68 7:87 8:75 12:6 21:3 28:17 30:31 32:90 35:9 44:22 47:63 49:22 50:18 51:5 63:12 70:8 86:51 87:5 90:4 118:30 122:7 123:15 149:14 159:8 161:9 176:18 179:31 180:18"
       ]
      ]
     ],
     [
      21,
      0,
      [
       [
        23,
        0,
        "100 0:100 2:30 3:48 4:13 5:87 6:83 7:59 8:69 32:12 33:1 35:30 36:25 38:16 44:21 45:46 47:41 49:12 50:19 51:14 52:11 53:1 57:30 59:12 63:28 66:27 70:2 86:30 88:20 90:40 95:16 101:2 103:10 142:1 143:11 179:38"
       ],
       [
        36,
        0,
        "1000 0:1000 1:77 3:367 4:622 5:932 7:932 8:720 12:147 20:22 30:377 32:765 36:82 38:151 43:30 44:352 45:404 47:515 52:67 56:67 57:84 66:54 77:179 86:495 87:53 88:6 118:90 120:158 148:80 159:36 161:30 162:30 163:279 176:72 179:424 180:67 193:67 207:279"
       ],
       [
        5,
        0,
        "1000 0:1000 2:351 3:481 4:6 5:851 6:993 7:431 8:648 22:19 28:222 45:720 47:180 51:266 52:56 56:148 57:553 61:49 63:420 66:229 69:115 70:6 81:166 85:42 86:21 87:159 88:109 90:270 95:148 143:98 156:450 163:6 169:25 178:279 179:157 188:298 201:72"
       ],
       [
        18,
        0,
        "100 0:100 3:68 5:63 6:100 7:64 8:73 20:25 28:62 30:4 32:20 33:2 35:21 36:54 44:5 47:61 49:25 50:38 52:10 59:8 61:11 63:24 66:26 85:9 86:21 90:32 118:25 129:10 143:24 147:3 156:4 170:15 177:5"
       ],
       [
        41,
        0,
        "100 0:100 1:68 2:27 3:13 5:83 6:100 7:67 20:3 28:40 30:4 32:67 36:32 44:8 45:35 47:48 50:33 51:32 52:16 59:10 63:16 66:31 86:18 90:27 118:4 119:45 129:16 159:4 170:5 176:18 179:29 180:16"
       ]
      ]
     ],
     [
      37,
      0,
      [
       [
        2,
        0,
        "100 0:100 3:57 4:26 5:96 6:73 7:84 28:17 29:31 30:24 33:34 35:35 38:15 39:1 45:55 47:42 48:15 50:13 51:19 52:13 53:13 66:29 68:3 69:25 73:41 85:4 86:37 99:13 119:42 148:1 159:15 165:9 168:6 169:3 179:2 180:3 189:10"
       ],
       [
        23,
        0,
        "100 0:100 2:33 3:66 4:16 5:89 6:77 7:60 8:54 26:1 29:26 33:14 34:40 35:16 38:4 39:8 45:37 47:44 49:10 50:24 51:49 59:6 63:31 66:28 69:2 70:14 80:12 85:33 96:22 101:6 103:8 148:18 179:26 180:6 189:28 202:3"
       ],
       [
        19,
        0,
        "100 0:100 1:3 2:8 3:56 4:16 5:92 6:83 7:59 8:71 20:3 29:38 30:23 33:77 35:1 37:20 45:50 47:49 48:19 49:7 52:11 53:16 59:7 63:7 66:7 69:17 77:13 82:6 83:12 87:21 90:13 118:28 159:26 163:16 179:8 180:7 189:20"
       ],
       [
        21,
        0,
        "100 0:100 2:17 3:58 4:11 5:96 6:88 7:60 8:76 28:15 30:44 31:17 33:49 34:1 35:18 38:6 45:54 47:37 50:45 51:17 52:9 63:30 66:12 69:10 78:5 85:33 86:8 90:10 103:5 118:10 119:13 129:3 149:4 159:15 170:3 179:25 180:3 188:12"
       ]
      ]
     ]
    ]
   ],
   [
    41,
    [
     [
      25,
      0,
      [
       [
        2,
        0,
        "100 0:87 3:20 5:82 6:69 7:42 30:45 36:20 38:30 39:36 47:12 48:14 52:20 53:17 54:12 58:79 65:55 69:44 85:22 90:37 94:16 101:12 118:22 123:13 126:18 129:5 134:12 143:17 145:12 146:8 154:36 157:10 170:3 185:25 224:56"
       ],
       [
        23,
        0,
        "100 0:100 3:65 5:51 6:57 7:86 38:35 39:13 43:10 47:6 48:9 51:54 57:4 58:93 65:49 69:7 76:7 81:1 85:10 90:11 93:3 96:36 98:2 101:32 106:15 123:42 143:42 148:7 158:24 185:34 202:5 211:43 220:48 224:22"
       ],
       [
        19,
        0,
        "100 0:100 1:14 3:28 5:77 6:82 7:31 24:5 30:14 32:7 36:1 39:62 47:14 48:37 58:85 65:41 69:10 76:28 81:14 83:15 90:62 98:5 101:17 103:5 118:35 123:12 143:22 145:43 148:6 185:71 196:10 211:33 220:22 224:21"
       ],
       [
        21,
        0,
        "100 0:100 3:36 5:70 6:60 7:52 24:14 36:5 38:39 51:41 52:4 58:88 63:27 65:31 69:2 76:3 81:11 88:11 90:41 93:10 94:18 98:5 101:39 103:9 118:27 123:29 143:29 145:40 155:16 185:58 211:66 220:29 224:23"
       ]
      ]
     ],
     [
      7,
      0,
      [
       [
        2,
        0,
        "100 0:91 5:91 6:79 7:87 24:12 29:92 30:2 36:42 38:20 41:8 50:7 51:56 53:20 58:54 65:73 69:26 81:36 85:21 86:1 88:4 90:5 98:3 101:20 106:4 118:40 154:3 155:23 157:3 170:8 172:8 174:8 179:32 185:20 224:23"
       ],
       [
        23,
        0,
        "100 0:100 3:24 5:100 6:76 7:58 20:46 29:27 36:14 38:23 39:17 43:3 44:25 51:3 52:23 58:85 65:47 69:21 76:21 81:14 86:16 88:12 90:41 94:30 101:20 103:23 154:18 158:36 179:2 185:49 211:31 224:31"
       ],
       [
        19,
        0,
        "100 0:100 5:90 6:90 7:34 20:47 24:30 29:39 36:33 39:34 48:17 50:13 58:56 65:71 76:15 81:43 83:19 88:5 90:51 98:10 101:9 103:9 106:3 118:56 155:9 157:3 158:4 172:9 179:37 185:52 196:9 211:28 220:9"
       ],
       [
        21,
        0,
        "100 0:100 5:92 6:71 7:47 20:55 24:22 30:15 36:40 38:28 43:9 44:8 50:26 51:7 52:30 58:59 65:62 81:40 83:6 85:15 86:14 90:52 94:24 101:2 103:28 118:41 155:13 172:7 179:40 185:21 193:7 206:9 211:37 220:7"
       ]
      ]
     ],
     [
      18,
      0,
      [
       [
        2,
        0,
        "100 0:46 3:9 5:84 6:67 7:68 16:23 29:67 30:30 36:17 38:30 47:5 50:32 51:40 52:31 54:29 58:62 64:21 65:55 81:7 88:1 90:2 98:20 101:32 118:1 129:15 130:32 145:44 148:1 155:15 157:8 170:15 172:15 224:82"
       ],
       [
        23,
        0,
        "100 0:100 3:32 5:63 6:63 7:67 20:26 29:52 36:38 39:9 44:15 47:23 50:5 51:49 52:23 58:40 65:71 79:8 81:23 86:15 90:11 98:21 101:26 106:4 126:10 142:28 148:36 154:24 158:8 170:36 172:7 211:28 220:36 224:28"
       ],
       [
        19,
        0,
        "100 0:100 3:71 5:94 6:59 7:68 20:50 29:47 30:22 36:27 39:14 47:26 48:13 49:1 52:17 58:67 65:54 81:14 90:26 98:4 101:40 106:12 145:32 148:40 154:12 155:45 170:5 172:5 211:45 220:3 224:14"
       ],
       [
        21,
        0,
        "100 0:100 3:54 5:67 6:50 7:88 20:28 30:53 36:34 38:49 44:2 49:3 50:59 51:17 52:11 58:65 65:60 79:2 81:2 88:2 90:11 93:5 101:15 126:28 142:32 145:39 155:7 170:32 206:6 211:24 220:29 224:40 227:15"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        2,
        0,
        "100 0:98 3:68 5:100 6:59 7:84 24:4 25:1 29:89 32:15 38:24 39:10 44:8 47:17 51:51 58:79 64:1 65:44 69:24 70:25 72:4 81:20 88:3 90:10 98:4 101:29 103:15 118:1 126:11 145:55 148:15 155:37 185:31"
       ],
       [
        23,
        0,
        "100 0:100 3:56 5:59 6:64 7:46 20:55 29:9 38:19 39:41 44:35 47:7 48:1 52:11 58:92 59:5 65:59 69:37 81:7 86:35 90:45 93:3 98:7 101:31 123:31 126:4 143:40 148:15 153:3 154:47 185:31 220:40 227:3"
       ],
       [
        19,
        0,
        "100 0:100 1:18 3:65 5:89 6:76 7:50 20:70 29:29 33:16 39:49 43:4 47:5 48:11 58:83 65:43 69:37 81:16 90:49 93:9 101:18 103:15 118:13 123:7 143:10 145:56 148:19 154:8 155:29 179:10 185:24 196:3 220:10"
       ],
       [
        21,
        0,
        "100 0:100 1:33 3:41 4:2 5:66 6:67 7:64 20:33 24:10 30:28 33:15 38:28 44:43 47:5 50:23 52:16 58:84 63:7 65:40 69:25 81:15 90:35 101:29 103:27 123:5 143:33 145:51 148:4 153:28 155:10 179:9 185:32 220:33"
       ]
      ]
     ]
    ]
   ],
   [
    34,
    [
     [
      25,
      0,
      [
       [
        23,
        0,
        "100 0:91 3:12 5:58 6:29 7:41 16:8 38:41 39:58 51:8 53:29 57:22 58:77 65:37 70:21 76:26 82:8 83:20 85:4 86:37 90:58 114:62 123:18 126:7 131:8 143:35 149:28 154:32 170:22 172:5 185:29 211:31 220:41 224:16"
       ],
       [
        5,
        0,
        "100 0:90 3:4 5:76 6:56 7:56 17:41 24:18 30:32 51:7 52:25 53:12 54:9 58:100 65:62 70:8 72:8 76:14 82:12 85:32 90:43 114:43 118:7 123:23 131:9 143:23 149:43 154:43 158:4 185:47 211:20 220:23 224:31"
       ],
       [
        18,
        0,
        "100 0:83 1:14 3:18 5:78 6:71 7:41 30:59 38:19 39:28 51:35 52:30 54:16 57:5 58:66 65:50 76:41 82:67 90:32 99:28 106:22 118:14 126:28 129:12 131:16 143:7 146:26 148:4 149:4 154:32 170:21 172:13 211:35 220:8"
       ],
       [
        36,
        0,
        "100 0:100 1:50 3:25 5:100 7:50 30:50 38:50 39:50 43:25 58:100 65:50 76:50 85:25 90:50 114:50 126:25 145:25 148:25 149:25 154:50 181:25 185:50"
       ],
       [
        41,
        0,
        "100 0:98 1:23 3:43 5:80 6:61 7:50 16:1 30:31 38:38 39:49 43:4 51:10 58:100 65:40 70:16 76:40 83:7 85:16 90:49 103:2 106:9 118:42 123:19 126:34 131:1 143:19 145:25 154:39 185:56 211:17 220:19 224:9"
       ]
      ]
     ],
     [
      7,
      0,
      [
       [
        23,
        0,
        "100 0:96 3:9 5:97 6:54 7:47 8:9 20:46 25:3 29:47 36:14 38:45 39:18 49:2 51:13 52:33 58:85 64:3 65:57 70:24 76:39 82:45 85:39 86:1 90:52 103:20 106:1 114:45 154:31 170:2 179:11 180:2 185:40 211:5"
       ],
       [
        5,
        0,
        "100 0:100 1:29 5:91 6:91 7:81 20:13 24:10 29:73 44:13 51:55 52:8 53:2 58:100 65:52 70:6 72:10 76:47 82:39 86:20 90:18 114:8 118:38 158:26 172:8 181:51 185:29 196:8 221:8"
       ],
       [
        18,
        0,
        "100 0:96 5:73 6:74 7:55 20:23 29:62 30:15 36:15 38:25 51:53 52:44 54:3 57:7 58:54 65:52 76:5 82:65 86:14 87:19 99:22 105:3 106:33 114:11 118:22 154:4 157:42 170:26 172:26 206:13 211:45 220:2 221:20 228:2"
       ],
       [
        36,
        0,
        "100 0:100 1:21 5:94 7:50 8:5 20:25 24:49 29:54 36:19 38:80 49:5 58:80 65:60 76:35 83:4 85:19 87:5 90:45 114:66 118:33 154:30 157:3 158:14 170:2 179:11 180:2 181:8 185:74 202:2 206:13 207:19 211:12"
       ],
       [
        41,
        0,
        "100 0:100 3:30 5:100 6:67 7:32 20:25 24:20 29:53 36:1 38:32 39:32 43:11 51:19 52:14 58:98 65:52 76:26 85:23 86:23 87:1 90:46 103:32 118:57 154:13 157:20 185:55 206:20 211:47"
       ]
      ]
     ],
     [
      18,
      0,
      [
       [
        2,
        0,
        "100 0:88 5:63 6:84 7:57 25:9 29:76 30:22 36:94 38:5 49:14 51:77 52:42 54:1 58:5 64:9 65:66 73:23 82:72 87:11 90:1 118:21 126:15 129:22 137:2 142:15 144:1 146:33 148:6 149:3 157:7 170:36 172:19 224:5"
       ],
       [
        23,
        0,
        "100 0:100 1:14 3:29 5:68 6:59 7:61 20:34 29:61 36:17 38:17 49:4 51:53 52:38 57:11 58:40 65:57 76:11 79:10 82:48 83:7 90:38 99:29 106:35 114:22 126:18 129:27 143:31 148:22 154:3 170:31 211:28"
       ],
       [
        19,
        0,
        "100 0:77 3:6 5:57 6:85 7:32 20:42 25:22 29:4 30:55 36:39 39:43 40:2 49:30 52:24 58:45 65:63 76:21 82:70 90:39 99:14 114:14 118:8 129:12 131:8 132:14 143:14 145:8 146:27 148:14 154:29 170:42 172:26 211:36"
       ],
       [
        21,
        0,
        "100 0:100 3:3 5:40 6:59 7:61 20:35 24:7 30:49 36:23 38:40 44:9 49:46 51:15 52:30 58:40 65:47 82:57 83:23 86:7 90:38 99:35 114:6 118:22 126:26 142:5 143:47 145:21 170:59 172:6 206:7 211:52 220:12"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        23,
        0,
        "100 0:66 1:8 3:11 5:71 6:31 7:31 20:63 25:21 29:14 38:56 39:12 51:4 52:55 58:99 60:11 65:71 70:20 82:29 86:28 90:56 103:30 114:58 123:16 126:9 131:33 143:28 149:11 154:38 185:31 220:28"
       ],
       [
        5,
        0,
        "100 0:100 1:44 5:68 6:62 7:52 20:12 24:18 29:56 44:31 51:21 52:29 53:9 58:100 65:45 70:5 72:4 74:12 82:3 86:34 114:37 118:26 123:22 143:19 145:19 149:37 154:43 157:35 172:3 185:57 203:8 220:31"
       ],
       [
        18,
        0,
        "100 0:77 1:18 3:7 5:73 6:58 7:45 20:70 29:29 30:17 38:41 39:2 41:15 51:11 52:51 54:6 58:58 65:81 82:58 87:14 90:42 99:41 118:33 126:41 131:22 143:18 145:6 146:11 154:46 170:26 172:7 220:10"
       ],
       [
        36,
        0,
        "100 0:100 1:39 3:21 4:7 5:70 7:57 20:40 24:26 29:49 32:20 34:19 38:52 39:7 49:9 51:18 52:7 58:60 65:60 86:1 87:10 90:22 114:52 118:25 126:27 145:37 149:34 154:42 179:29 185:41 202:29 207:12 220:19"
       ],
       [
        41,
        0,
        "100 0:81 1:28 3:22 5:81 6:54 7:35 20:54 24:13 25:18 29:25 32:2 38:45 39:21 43:8 49:1 52:29 58:97 65:71 86:17 90:57 103:29 118:69 123:15 126:36 131:18 143:18 145:10 154:34 157:6 170:2 185:45 220:10 221:6"
       ]
      ]
     ]
    ]
   ],
   [
    37,
    [
     [
      25,
      0,
      [
       [
        23,
        0,
        "100 0:100 3:33 5:72 6:45 7:41 38:19 39:58 47:13 48:31 51:23 53:3 58:86 65:53 69:6 76:22 80:10 82:18 85:35 86:10 90:45 93:27 98:13 101:8 114:46 123:27 142:24 149:35 180:3 185:59 211:40 220:27 224:1"
       ],
       [
        5,
        0,
        "100 0:100 3:7 5:72 6:57 7:52 17:26 24:36 47:11 48:47 51:18 52:11 53:10 58:88 65:55 69:2 76:4 82:2 85:30 90:33 94:23 96:14 114:42 118:23 123:16 142:16 146:13 149:42 180:11 185:59 186:11 211:41 220:27 224:23"
       ],
       [
        18,
        0,
        "100 0:94 3:32 5:82 6:69 7:32 30:44 38:21 39:35 47:12 48:44 51:43 52:32 58:69 62:5 65:44 76:32 82:55 90:12 94:16 96:14 99:30 101:12 126:18 134:5 146:55 149:8 170:17 172:10 173:6 211:55 220:11 224:11"
       ],
       [
        36,
        0,
        "100 0:100 1:11 3:20 5:77 7:20 24:46 30:20 38:65 39:33 47:13 48:53 55:12 58:86 65:45 69:20 76:43 83:16 85:4 90:46 94:11 101:1 114:79 126:18 146:33 148:14 149:20 172:9 180:3 185:66 202:9 211:22 220:22"
       ],
       [
        41,
        0,
        "100 0:100 3:39 5:61 6:72 7:25 24:13 30:24 38:26 39:60 47:11 48:39 51:31 58:88 65:51 69:28 76:40 83:6 86:7 90:28 94:7 98:11 101:1 118:28 123:27 126:25 146:33 148:1 172:27 185:32 202:11 211:20 220:38 224:32"
       ]
      ]
     ],
     [
      7,
      0,
      [
       [
        23,
        0,
        "100 0:100 3:8 5:100 6:53 7:53 20:29 29:37 38:46 39:33 48:28 50:25 52:12 53:33 58:100 65:50 69:15 76:37 82:50 85:29 86:11 90:46 93:4 94:12 101:5 103:13 114:40 178:8 185:37 211:33"
       ],
       [
        5,
        0,
        "100 0:100 5:100 6:92 7:65 17:20 20:27 24:23 29:45 44:9 48:34 51:24 52:10 53:7 58:100 65:50 69:27 76:29 82:51 85:16 86:8 90:34 94:20 114:7 118:31 163:7 178:17 181:24 185:40 211:22"
       ],
       [
        18,
        0,
        "100 0:100 3:2 5:74 6:77 7:59 20:4 29:54 30:45 38:22 39:29 48:15 49:5 51:50 52:11 58:74 65:38 76:33 82:54 86:26 98:15 99:10 101:22 118:26 155:2 157:25 170:25 172:25 178:35 211:50 215:11 224:16"
       ],
       [
        36,
        0,
        "100 0:100 3:1 5:97 7:40 20:19 24:59 29:62 38:85 48:37 50:5 58:97 65:45 69:14 76:37 82:2 83:22 86:14 90:34 98:2 101:12 114:75 118:20 157:16 162:5 178:12 179:2 180:2 185:80 193:2 207:9 211:40 220:2"
       ],
       [
        41,
        0,
        "100 0:100 3:35 5:92 6:80 7:58 20:50 29:37 38:19 39:40 48:21 50:12 58:92 65:42 69:16 85:51 86:5 90:32 94:22 98:7 101:12 103:19 118:58 155:31 157:1 179:7 180:7 185:49 193:7 211:41 220:7 224:5"
       ]
      ]
     ],
     [
      18,
      0,
      [
       [
        2,
        0,
        "100 0:81 3:28 5:89 6:53 7:66 25:7 29:63 30:35 38:26 41:10 47:29 48:22 50:29 51:35 52:33 58:46 65:85 73:14 94:1 98:6 99:46 101:9 119:7 126:35 146:14 149:20 157:12 170:9 172:10 175:18 193:1 224:64"
       ],
       [
        23,
        0,
        "100 0:100 3:55 5:84 6:45 7:78 20:5 29:63 38:12 39:21 47:28 48:15 51:63 58:59 59:2 65:53 76:32 82:15 83:5 86:7 90:21 99:40 101:25 114:12 126:16 142:14 148:41 170:12 172:1 178:31 211:46 220:15 224:15"
       ],
       [
        19,
        0,
        "100 0:100 3:46 5:89 6:58 7:51 20:43 29:43 30:25 39:25 47:30 48:30 50:2 52:23 58:58 65:53 82:7 83:7 90:20 99:41 101:33 114:7 146:28 148:7 149:33 155:46 170:10 173:10 177:7 178:2 211:46 220:10 224:38"
       ],
       [
        21,
        0,
        "100 0:100 3:37 5:75 6:35 7:74 20:22 30:60 38:57 47:15 50:64 51:1 52:25 58:59 65:47 82:15 83:25 90:10 94:4 99:40 101:2 114:25 126:37 142:24 146:15 148:1 149:6 155:23 170:24 178:12 211:52 220:24 224:21"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        23,
        0,
        "100 0:100 1:15 3:36 5:65 6:27 7:64 8:6 20:40 29:39 38:42 39:23 48:33 50:20 51:19 52:12 53:1 58:90 65:65 69:12 80:3 82:12 86:34 90:26 98:9 101:22 103:2 114:50 123:34 142:34 149:30 179:9 185:38 220:34"
       ],
       [
        5,
        0,
        "100 0:100 1:4 3:25 5:74 6:68 7:53 17:20 20:49 24:22 29:43 44:6 48:35 51:33 52:24 58:92 65:51 69:43 82:36 86:11 90:10 94:20 114:31 123:25 142:6 146:36 149:31 155:20 168:7 172:11 179:7 180:7 185:16 220:25"
       ],
       [
        18,
        0,
        "100 0:100 1:18 3:37 5:87 6:53 7:52 8:25 20:44 29:55 30:12 38:41 47:25 48:44 51:18 52:47 58:62 65:56 82:37 86:7 90:11 94:8 99:37 101:21 118:25 126:24 142:8 146:36 148:4 155:26 170:12 172:3 220:12"
       ],
       [
        36,
        0,
        "100 0:100 3:39 5:72 7:36 17:3 20:68 24:59 29:31 34:2 35:17 38:58 39:2 48:59 52:1 58:75 65:79 69:20 90:40 101:19 114:43 118:16 126:37 146:20 148:6 149:35 172:3 179:24 185:31 186:3 202:24 220:27"
       ],
       [
        41,
        0,
        "100 0:100 3:53 5:68 6:48 7:43 20:68 24:28 29:28 38:48 39:28 47:1 48:43 50:3 58:96 65:69 69:30 86:18 90:40 98:3 101:17 103:2 118:46 123:31 126:33 142:17 146:12 148:3 155:13 172:10 179:1 180:3 185:29 220:31"
       ]
      ]
     ]
    ]
   ],
   [
    40,
    [
     [
      25,
      0,
      [
       [
        23,
        0,
        "100 0:100 3:39 5:52 6:64 7:63 36:47 38:20 39:31 47:37 48:13 51:28 52:5 57:18 61:12 65:43 69:32 76:28 82:24 86:35 90:36 94:15 114:35 123:35 143:12 148:8 149:6 158:21 172:22 179:16 185:15 189:33 211:23 220:47"
       ],
       [
        5,
        0,
        "100 0:100 3:41 5:72 6:98 7:66 24:14 47:8 48:11 51:54 57:10 63:18 65:9 69:41 76:24 82:10 83:3 86:5 90:33 94:38 114:1 118:22 123:1 143:27 145:62 148:1 168:1 179:29 185:27 186:26 189:62 211:48 220:27 224:24"
       ],
       [
        18,
        0,
        "100 0:100 3:41 5:100 6:69 7:52 30:38 33:8 38:30 39:22 47:61 52:25 65:36 76:36 82:19 86:25 88:13 90:44 94:11 96:5 98:2 99:30 101:5 114:25 118:13 145:38 154:47 155:8 168:33 189:25 211:63"
       ],
       [
        36,
        0,
        "100 0:100 1:18 5:55 7:37 24:62 30:5 38:86 47:29 48:44 55:44 57:42 65:49 69:13 76:18 83:5 85:13 90:50 98:6 101:6 114:93 118:6 143:31 145:20 146:5 148:13 158:5 172:13 179:64 185:22 189:6 211:18 220:44"
       ],
       [
        41,
        0,
        "100 0:100 1:20 3:35 5:31 6:92 7:61 24:5 30:14 36:38 38:7 39:32 47:22 48:27 51:55 55:40 61:20 65:46 69:28 76:6 83:10 86:28 90:16 98:21 118:64 123:7 126:7 143:46 145:14 172:1 179:56 185:6 211:4 220:68"
       ]
      ]
     ],
     [
      7,
      0,
      [
       [
        23,
        0,
        "100 0:100 3:37 5:94 6:80 7:74 20:48 29:48 36:51 38:19 50:1 51:51 52:4 61:5 63:21 65:43 69:42 76:31 82:42 85:3 88:16 90:15 93:4 94:25 98:10 99:19 114:19 158:31 179:57 189:19 211:14 220:5"
       ],
       [
        5,
        0,
        "100 0:100 3:2 5:96 6:100 7:58 20:41 24:41 29:7 44:38 48:12 50:3 56:3 57:58 65:28 69:13 82:34 83:21 90:31 94:61 118:24 157:10 158:41 172:3 176:1 178:7 179:65 181:20 186:3 189:34 211:58"
       ],
       [
        18,
        0,
        "100 0:100 3:28 5:74 6:77 7:78 20:14 29:43 30:25 36:14 38:22 44:25 51:38 52:21 59:21 61:3 65:39 82:5 88:63 90:3 94:2 98:18 99:22 106:22 114:22 118:15 155:58 168:11 172:21 178:16 189:33 211:60 220:25 224:2"
       ],
       [
        36,
        0,
        "100 0:100 5:96 7:36 20:35 24:63 29:62 36:5 38:64 48:37 50:1 57:64 65:43 69:3 76:7 83:20 85:12 88:3 90:11 94:22 98:30 114:90 118:9 156:3 157:21 161:23 172:3 179:96 196:2 207:8 211:53 220:3"
       ],
       [
        41,
        0,
        "100 0:100 3:26 5:73 6:100 7:63 20:50 24:36 29:50 32:6 36:56 48:13 51:50 61:26 65:60 69:26 76:10 85:10 86:16 94:23 98:36 118:63 154:23 158:13 179:73 211:13 220:26 224:10"
       ]
      ]
     ],
     [
      18,
      0,
      [
       [
        2,
        0,
        "100 0:64 3:5 5:92 6:76 7:65 16:4 24:3 25:23 29:70 36:52 38:23 47:71 48:4 50:6 51:23 52:31 54:7 65:95 82:37 88:17 90:29 99:23 118:44 126:23 146:4 153:7 154:22 155:4 168:13 172:7 175:35 189:3 190:7 224:12"
       ],
       [
        23,
        0,
        "100 0:100 3:33 5:87 6:65 7:61 20:25 29:48 36:38 38:27 44:11 47:74 50:11 52:38 61:12 65:69 76:30 82:38 86:16 88:11 90:38 99:34 114:16 126:17 149:6 154:38 158:11 168:26 178:2 189:1 211:30 220:12"
       ],
       [
        19,
        0,
        "100 0:100 3:46 5:84 6:77 7:58 20:38 29:50 36:41 39:9 47:56 49:4 52:31 59:4 65:49 82:35 83:8 88:10 90:38 98:3 99:22 101:22 118:18 145:30 148:9 149:2 154:6 155:50 172:15 178:6 189:32 196:10 211:50 220:11"
       ],
       [
        21,
        0,
        "100 0:100 3:34 5:63 6:56 7:68 20:25 24:7 30:33 36:37 38:18 44:35 47:40 49:2 50:25 52:24 61:25 65:59 82:13 83:10 88:33 90:31 99:43 114:16 126:27 145:18 149:14 155:40 168:18 172:10 177:11 196:10 211:40 220:34"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        23,
        0,
        "100 0:100 1:37 3:28 5:51 6:45 7:76 20:14 29:51 32:13 38:43 44:2 47:19 48:16 50:30 51:33 52:16 57:32 61:13 63:7 65:52 69:10 82:13 86:20 98:23 99:20 114:54 123:34 143:34 148:11 158:20 179:55 189:11 220:48"
       ],
       [
        5,
        0,
        "100 0:100 1:22 3:23 5:70 6:88 7:69 20:48 24:30 29:12 44:25 48:27 50:14 51:28 57:23 65:46 69:31 82:19 86:3 90:30 94:27 114:11 118:19 123:11 143:25 145:50 148:4 149:7 168:15 172:3 179:57 186:17 189:42 220:29"
       ],
       [
        18,
        0,
        "100 0:100 1:36 3:19 5:84 6:54 7:59 20:44 29:55 38:45 47:55 52:40 61:13 65:63 78:3 82:15 86:1 88:27 90:27 94:1 98:12 99:42 114:35 118:29 126:9 145:35 154:37 155:34 168:38 172:2 186:2 189:4 220:15"
       ],
       [
        36,
        0,
        "100 0:100 1:3 3:28 4:5 5:72 7:31 20:68 24:68 29:31 32:28 34:2 38:57 43:9 47:1 48:58 57:29 61:17 65:68 69:28 90:36 98:10 114:62 126:23 145:31 148:14 149:27 172:9 179:62 186:10 188:18 220:27"
       ],
       [
        41,
        0,
        "100 0:100 1:51 3:30 5:70 6:83 7:50 20:18 24:15 29:70 32:50 38:4 44:6 47:15 48:18 50:4 51:65 52:2 61:12 63:31 65:32 69:15 86:3 98:45 118:63 123:16 126:16 143:16 145:20 148:12 158:11 179:67 188:4 220:29"
       ]
      ]
     ]
    ]
   ],
   [
    33,
    [
     [
      18,
      0,
      [
       [
        20,
        0,
        "100 0:87 6:66 7:92 8:100 29:23 30:23 36:71 51:61 52:5 54:5 55:7 59:15 60:7 81:100 96:53 99:20 106:7 143:66 149:33 154:7 155:30 174:12 178:76 193:33 200:2 203:33"
       ],
       [
        7,
        0,
        "100 0:100 6:96 7:98 8:86 29:16 30:32 36:18 38:3 40:30 50:21 51:11 52:1 57:25 58:52 73:13 76:13 81:100 94:18 96:32 99:3 101:3 106:37 108:1 155:67 169:34 172:1 178:62 203:65"
       ],
       [
        27,
        0,
        "100 0:90 6:100 7:95 8:100 28:36 29:12 36:58 48:3 50:61 52:4 54:9 58:41 81:100 90:4 94:12 96:33 106:41 135:9 143:57 145:33 155:30 169:58 172:1 178:25 203:41"
       ]
      ]
     ],
     [
      7,
      0,
      [
       [
        18,
        0,
        "100 0:100 6:96 7:98 8:86 29:16 30:32 36:18 38:3 40:30 50:21 51:11 52:1 57:25 58:52 73:13 76:13 81:100 94:18 96:32 99:3 101:3 106:37 108:1 155:67 169:34 172:1 178:62 203:65"
       ],
       [
        9,
        0,
        "100 0:100 6:100 7:100 8:50 20:50 28:21 29:7 30:21 40:14 50:42 58:100 59:14 69:50 81:100 94:42 96:7 106:85 155:57 202:50 203:35"
       ],
       [
        27,
        0,
        "100 0:100 6:89 7:100 8:100 28:5 29:5 36:15 38:10 50:47 58:84 61:5 81:100 94:47 96:42 101:10 106:52 110:10 155:52 169:10 178:47 180:10 181:31 202:47 203:36"
       ],
       [
        36,
        0,
        "100 0:100 4:2 7:94 8:100 29:40 30:13 38:13 40:26 50:19 51:16 58:100 81:100 90:5 94:38 106:59 155:55 178:40 180:1 181:13 185:44 193:16 196:5 200:5 202:40 203:31 207:80"
       ]
      ]
     ],
     [
      25,
      0,
      [
       [
        18,
        0,
        "100 0:100 6:100 7:80 8:94 30:20 36:62 51:66 52:19 58:37 59:12 65:5 76:5 81:100 90:2 94:7 96:67 106:32 108:5 143:50 145:49 155:19 157:10 169:62 172:18 203:25"
       ],
       [
        9,
        0,
        "100 0:100 6:93 7:95 8:86 30:1 36:37 40:3 47:37 51:53 58:62 59:4 69:13 76:13 81:100 90:4 93:4 94:34 96:54 101:6 106:45 110:6 143:5 145:50 149:6 155:41 200:4 202:79 203:11"
       ],
       [
        27,
        0,
        "100 0:100 6:82 7:88 8:98 36:54 52:12 58:46 69:2 76:2 81:100 90:12 93:12 94:40 96:36 101:18 106:10 110:18 143:46 145:36 149:18 153:22 155:12 158:54 169:24 179:30 181:34 202:16 203:38"
       ],
       [
        36,
        0,
        "100 0:100 7:83 8:100 30:20 38:11 39:16 48:16 58:100 81:100 90:16 94:43 96:18 101:41 106:30 126:1 143:56 145:2 149:39 158:17 163:49 181:20 185:79 193:56 203:43"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        18,
        0,
        "100 0:100 6:60 7:84 8:100 30:30 38:36 39:15 47:20 48:15 50:21 51:33 58:58 59:15 81:100 96:69 98:1 99:40 101:6 143:70 145:6 149:3 155:15 157:13 169:21 178:78 193:33 203:29"
       ],
       [
        9,
        0,
        "100 0:100 6:63 7:100 8:81 20:7 29:68 38:26 50:23 51:39 58:100 59:52 69:18 80:10 81:100 94:21 96:10 101:36 110:36 143:52 145:36 150:10 155:26 158:10 202:44 203:2"
       ],
       [
        27,
        0,
        "100 0:100 6:67 7:82 8:99 29:24 38:32 39:17 48:17 50:28 58:82 81:100 94:36 96:38 98:17 101:32 123:32 143:15 145:52 153:6 155:47 169:11 178:47 179:6 180:34 202:26 203:23"
       ],
       [
        36,
        0,
        "100 0:100 4:6 7:100 8:100 29:49 30:20 38:61 50:22 58:100 59:8 81:100 94:23 101:38 143:55 145:11 149:32 155:20 158:50 178:28 185:71 193:47 202:28 203:15 207:6"
       ]
      ]
     ]
    ]
   ],
   [
    38,
    [
     [
      18,
      0,
      [
       [
        20,
        0,
        "100 0:40 5:100 6:94 7:72 8:89 29:26 30:41 36:75 50:32 51:39 52:27 54:32 57:18 62:27 65:10 76:10 81:100 90:3 94:28 99:5 101:5 106:13 131:59 145:35 149:5 157:23 178:40"
       ],
       [
        7,
        0,
        "100 0:97 5:100 6:93 7:75 8:65 29:11 30:47 36:51 38:6 39:17 48:24 51:50 52:6 54:2 57:1 58:40 73:34 76:34 81:74 88:25 94:40 99:6 101:6 106:11 118:25 157:24 174:2 178:88"
       ],
       [
        27,
        0,
        "100 0:62 5:80 6:88 7:81 8:100 29:30 36:20 39:8 48:6 50:68 52:9 54:37 58:68 81:100 91:7 94:62 99:11 101:11 106:48 129:12 131:6 143:19 145:50 149:11 157:18 169:19 174:31 178:1"
       ]
      ]
     ],
     [
      7,
      0,
      [
       [
        18,
        0,
        "100 0:97 5:100 6:93 7:75 8:65 29:11 30:47 36:51 38:6 39:17 48:24 51:50 52:6 54:2 57:1 58:40 73:34 76:34 81:74 88:25 94:40 99:6 101:6 106:11 118:25 157:24 174:2 178:88"
       ],
       [
        9,
        0,
        "100 0:100 5:100 6:69 7:80 8:22 20:70 24:20 29:5 30:29 38:24 48:20 50:24 58:100 66:8 69:69 77:6 81:69 85:10 94:65 106:45 110:30 114:30 157:20 158:29 161:6"
       ],
       [
        27,
        0,
        "100 0:100 5:100 6:77 7:90 8:86 24:2 29:20 38:22 39:8 48:8 50:42 58:98 69:14 76:14 81:96 88:1 93:2 94:77 98:1 101:22 106:22 110:22 118:3 157:8 158:40 178:36 181:63"
       ],
       [
        36,
        0,
        "100 0:100 5:91 7:83 8:37 20:62 29:37 30:8 38:41 39:8 48:16 51:29 58:100 65:62 81:100 90:16 91:8 94:29 101:41 106:8 158:29 180:8 181:91 200:8 207:58"
       ]
      ]
     ],
     [
      25,
      0,
      [
       [
        18,
        0,
        "100 0:80 5:100 6:100 7:38 8:98 30:7 36:21 47:59 48:42 51:16 52:61 54:19 57:17 58:40 65:1 76:1 81:100 90:8 93:19 94:64 98:20 106:57 145:40 157:32 174:19"
       ],
       [
        9,
        0,
        "100 0:98 5:69 6:100 7:70 8:29 17:2 30:14 36:33 39:29 47:34 48:27 51:51 58:65 62:1 69:70 74:8 76:29 81:100 94:46 106:37 131:1 143:1 145:62 157:21 186:1 202:29 220:30"
       ],
       [
        27,
        0,
        "100 0:89 5:74 6:55 7:97 8:91 36:15 48:2 52:2 54:10 58:80 71:8 78:8 81:100 90:1 91:25 94:73 99:4 101:44 106:17 110:18 123:6 131:10 143:25 145:12 149:44 157:1 158:69 169:19 181:67"
       ],
       [
        36,
        0,
        "100 0:79 5:83 7:70 8:95 36:25 39:29 47:54 51:16 58:45 62:12 65:4 81:100 91:12 94:83 98:29 101:16 141:20 145:25 158:70 180:16 181:75 184:8 196:16 207:83 220:4"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        18,
        0,
        "100 0:75 5:100 6:66 7:62 8:100 29:16 30:33 39:33 47:25 48:25 51:37 52:4 54:12 57:4 58:62 62:12 81:87 88:12 94:50 99:33 101:33 118:12 135:25 145:16 149:33 157:37 178:83"
       ],
       [
        9,
        0,
        "100 0:98 5:85 6:74 7:73 8:25 20:74 25:1 29:22 38:25 39:16 47:13 48:26 50:1 51:11 58:86 69:74 81:98 91:14 94:62 98:13 101:24 110:20 114:1 123:4 131:1 143:14 145:66 157:12 158:33 200:10"
       ],
       [
        27,
        0,
        "100 0:77 5:70 6:58 7:65 8:70 25:9 29:4 38:21 39:34 48:34 50:27 54:12 58:100 69:29 81:90 94:65 101:23 110:20 114:9 123:20 131:22 145:36 149:20 157:34 158:4 178:58 180:29 193:8 220:29"
       ],
       [
        36,
        0,
        "100 0:100 5:81 7:75 8:100 29:12 32:6 38:31 39:25 47:12 48:25 58:87 81:100 91:18 94:68 98:6 101:31 144:6 145:62 150:18 157:18 158:37 180:12 182:87 193:18 207:50"
       ]
      ]
     ]
    ]
   ],
   [
    32,
    [
     [
      18,
      0,
      [
       [
        20,
        0,
        "100 0:76 5:100 6:65 7:68 8:100 29:13 30:34 39:26 48:16 51:32 52:5 54:8 57:33 62:16 81:100 94:32 96:20 98:32 99:34 101:6 126:28 131:24 145:13 149:34 155:52 178:86"
       ],
       [
        7,
        0,
        "100 0:86 5:96 6:73 7:73 8:72 20:11 30:34 38:26 39:18 51:41 52:8 58:73 62:13 65:11 73:16 80:16 81:93 88:6 94:16 96:49 99:26 101:26 108:3 118:6 155:34 157:23 169:3 178:88 209:13"
       ],
       [
        27,
        0,
        "100 0:75 5:78 6:64 7:100 8:88 29:19 38:32 50:27 54:24 58:64 73:11 80:11 81:97 88:2 91:21 94:27 96:32 99:35 101:31 118:2 126:4 131:24 143:21 145:46 149:3 155:51 169:21 178:53"
       ]
      ]
     ],
     [
      9,
      0,
      [
       [
        18,
        0,
        "100 0:100 5:100 6:66 7:100 8:58 20:23 29:50 38:32 47:39 50:26 51:32 57:5 58:60 65:41 80:17 81:100 94:17 96:32 99:33 101:33 145:58 148:1 155:41"
       ],
       [
        5,
        0,
        "100 0:100 5:75 6:95 7:100 8:4 20:57 29:42 47:1 51:21 58:98 59:19 69:95 80:37 81:100 91:21 94:36 123:4 126:4 143:24 145:61 149:4 155:38 158:18 186:1"
       ],
       [
        23,
        0,
        "100 0:100 5:69 6:57 7:81 8:24 20:75 29:18 38:25 39:18 47:18 50:6 58:81 59:6 65:18 69:57 81:16 82:71 86:12 91:30 94:51 98:18 101:19 103:18 114:12 123:24 126:10 143:30 149:16 158:63"
       ],
       [
        36,
        0,
        "100 0:100 5:62 7:100 8:25 20:49 29:50 30:6 32:44 38:32 47:44 58:55 65:3 69:9 72:62 81:100 91:12 94:5 101:23 143:9 145:46 155:37 158:49 193:9 202:28 207:67 220:25"
       ]
      ]
     ],
     [
      27,
      0,
      [
       [
        18,
        0,
        "100 0:75 5:78 6:64 7:100 8:88 29:19 38:32 50:27 54:24 58:64 73:11 80:11 81:97 88:2 91:21 94:27 96:32 99:35 101:31 118:2 126:4 131:24 143:21 145:46 149:3 155:51 169:21 178:53"
       ],
       [
        5,
        0,
        "100 0:100 5:75 6:78 7:80 8:45 29:35 48:19 50:6 52:17 58:100 69:54 80:41 81:100 91:11 94:39 123:21 126:18 145:38 149:21 155:39 157:19 158:3 178:57 180:24 193:2 200:1 220:12"
       ],
       [
        23,
        0,
        "100 0:100 5:79 6:60 7:78 8:86 29:16 32:20 39:21 48:2 50:30 58:57 69:13 80:13 81:79 82:20 91:20 94:63 98:21 101:16 103:19 123:20 126:23 143:15 149:40 158:46 178:53 179:42 180:4"
       ],
       [
        36,
        0,
        "100 0:83 5:44 7:86 8:50 25:2 29:44 38:67 58:86 62:13 69:49 81:97 91:6 98:13 101:18 114:2 126:32 131:16 143:18 145:7 149:24 155:53 158:39 178:52 179:13 180:33 193:38 200:13 202:3 207:7 220:49"
       ]
      ]
     ],
     [
      36,
      0,
      [
       [
        18,
        0,
        "100 0:91 5:100 7:58 8:100 30:45 38:15 39:41 47:41 48:33 51:12 58:58 62:7 81:100 94:38 96:14 98:41 126:31 131:8 149:16 155:53 178:99 207:67"
       ],
       [
        9,
        0,
        "100 0:100 5:62 7:100 8:25 20:49 29:50 30:6 32:44 38:32 47:44 58:55 65:3 69:9 72:62 81:100 91:12 94:5 101:23 143:9 145:46 155:37 158:49 193:9 202:28 207:67 220:25"
       ],
       [
        27,
        0,
        "100 0:83 5:44 7:86 8:50 25:2 29:44 38:67 58:86 62:13 69:49 81:97 91:6 98:13 101:18 114:2 126:32 131:16 143:18 145:7 149:24 155:53 158:39 178:52 179:13 180:33 193:38 200:13 202:3 207:7 220:49"
       ],
       [
        25,
        0,
        "100 0:92 5:92 7:61 8:100 38:30 39:38 48:30 58:100 62:7 81:100 90:23 91:7 94:69 101:30 135:7 143:7 145:76 149:7 157:15 158:23 185:100 193:7 207:61"
       ]
      ]
     ]
    ]
   ],
   [
    39,
    [
     [
      18,
      0,
      [
       [
        20,
        0,
        "100 0:53 5:95 6:100 8:96 29:76 36:100 44:4 46:4 48:13 50:9 51:60 52:90 62:46 65:3 80:3 81:43 82:52 86:4 95:23 131:7 143:4 145:83 155:16 178:9 200:4 209:39"
       ],
       [
        7,
        0,
        "100 0:50 5:100 6:100 8:75 28:50 30:25 39:50 50:50 51:25 52:50 58:100 62:50 81:75 94:25 106:50 155:25 178:50 209:50 211:25 224:25"
       ],
       [
        27,
        0,
        "100 0:83 5:82 6:94 8:26 28:16 36:26 38:5 39:62 48:37 50:60 52:33 58:67 62:16 81:100 93:5 94:1 95:76 99:5 129:17 137:16 145:66 155:1 169:14 172:17 178:33 200:3 206:5 211:73"
       ]
      ]
     ],
     [
      7,
      0,
      [
       [
        18,
        0,
        "100 0:50 5:100 6:100 8:75 28:50 30:25 39:50 50:50 51:25 52:50 58:100 62:50 81:75 94:25 106:50 155:25 178:50 209:50 211:25 224:25"
       ],
       [
        9,
        0,
        "100 0:100 5:92 6:82 20:55 29:1 30:36 38:17 39:32 48:14 50:25 51:8 58:100 63:67 69:75 80:19 81:83 91:7 94:54 106:32 110:17 155:45 202:7 206:17 211:25 224:16"
       ],
       [
        27,
        0,
        "100 0:100 5:100 6:85 8:92 38:14 39:44 48:11 50:66 58:100 63:55 69:7 80:7 81:100 93:7 94:77 96:14 101:3 103:14 106:22 155:22 178:22 181:77 206:11"
       ],
       [
        36,
        0,
        "100 0:96 5:89 8:90 20:9 29:33 30:10 38:28 39:30 40:10 48:5 50:28 51:25 58:100 62:3 63:59 65:9 81:100 91:10 94:46 106:30 155:30 181:59 185:40 200:10 206:28 207:71 209:3"
       ]
      ]
     ],
     [
      25,
      0,
      [
       [
        18,
        0,
        "100 0:84 5:97 6:100 8:100 28:17 30:12 36:54 47:51 48:54 51:20 52:94 58:45 62:15 63:5 81:100 91:2 93:5 94:1 95:60 106:45 145:48 155:22 169:2 172:2 209:15"
       ],
       [
        9,
        0,
        "100 0:100 5:71 6:100 8:23 30:16 36:51 39:48 47:51 48:33 51:31 58:48 63:51 69:24 72:46 76:42 81:100 93:14 94:22 96:18 145:48 155:35 202:28 211:5 220:28"
       ],
       [
        27,
        0,
        "100 0:100 5:77 6:77 8:77 36:33 39:22 48:55 52:33 58:66 63:44 69:11 76:11 81:100 91:22 94:66 96:11 101:11 106:11 110:22 126:11 143:22 145:44 148:22 153:22 179:33 181:33 211:11"
       ],
       [
        36,
        0,
        "100 0:100 5:77 8:100 30:16 36:35 38:1 39:38 47:24 48:38 51:12 58:64 63:61 81:100 91:22 94:61 101:1 106:23 126:25 143:11 145:14 149:25 155:27 169:11 181:41 185:47 202:11 207:73"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        18,
        0,
        "100 0:83 5:100 6:66 8:100 28:12 30:12 38:4 39:62 47:33 48:20 50:4 51:37 52:37 58:66 62:16 81:100 93:12 94:45 96:16 99:33 145:37 150:29 155:37 178:62 206:33 209:16"
       ],
       [
        9,
        0,
        "100 0:100 5:83 6:71 8:41 20:58 29:7 30:2 39:71 48:13 50:4 51:34 58:100 59:4 63:28 69:58 81:100 91:16 94:65 96:7 103:28 143:4 145:66 148:28 155:30 202:12 206:28"
       ],
       [
        27,
        0,
        "100 0:100 5:65 6:52 8:82 38:10 39:36 48:34 50:19 52:28 58:100 72:17 80:17 81:100 91:34 94:54 96:10 101:4 103:21 110:26 145:63 149:36 155:10 178:36 180:34 200:34 206:43"
       ],
       [
        36,
        0,
        "100 0:90 5:72 8:88 20:11 24:27 29:27 38:55 39:27 48:44 50:27 58:100 62:9 63:16 69:11 81:72 91:27 94:44 101:16 114:27 143:18 145:72 149:9 178:11 180:9 185:79 200:27 206:20 207:34 209:9"
       ]
      ]
     ]
    ]
   ],
   [
    36,
    [
     [
      20,
      0,
      [
       [
        18,
        0,
        "100 0:57 5:71 7:100 8:85 29:42 30:42 36:100 51:28 54:42 59:28 66:14 80:14 81:100 90:14 126:14 131:42 143:28 148:14 155:57 177:57 207:85"
       ],
       [
        7,
        0,
        "100 0:100 5:100 7:100 8:50 20:20 29:45 30:20 36:100 66:15 72:35 80:30 81:75 85:25 94:10 96:25 114:25 155:75 161:25 177:35 181:5 185:60 207:75"
       ],
       [
        25,
        0,
        "100 0:100 5:86 7:100 8:100 30:31 36:86 55:13 81:100 90:4 94:63 106:13 126:36 143:13 145:13 148:36 155:22 158:72 181:31 185:68 207:63"
       ]
      ]
     ],
     [
      27,
      0,
      [
       [
        20,
        0,
        "100 0:100 5:100 7:100 8:100 29:33 36:100 45:33 81:100 94:66 126:33 148:33 155:33 158:66 177:33 181:66 207:66"
       ],
       [
        11,
        0,
        "100 0:100 7:100 8:100 29:25 38:25 45:25 49:25 58:100 81:50 89:50 90:50 94:25 106:75 114:50 143:50 148:25 155:25 177:25 181:75 207:50"
       ],
       [
        9,
        0,
        "100 0:100 5:100 7:100 8:100 28:25 38:25 45:100 58:100 81:75 85:25 90:25 94:25 96:25 106:75 114:25 155:75 207:75"
       ]
      ]
     ],
     [
      7,
      0,
      [
       [
        20,
        0,
        "100 0:100 5:100 7:100 8:50 20:20 29:45 30:20 36:100 66:15 72:35 80:30 81:75 85:25 94:10 96:25 114:25 155:75 161:25 177:35 181:5 185:60 207:75"
       ],
       [
        11,
        0,
        "100 0:100 7:100 8:75 20:25 29:56 38:3 40:37 51:37 58:100 66:25 81:84 89:15 94:43 106:43 108:15 114:15 155:31 161:12 166:18 180:31 181:68 207:84"
       ],
       [
        9,
        0,
        "100 0:100 5:100 7:100 20:76 29:23 30:23 38:14 58:100 66:19 69:4 72:76 74:23 81:95 86:4 90:23 94:4 101:9 106:76 114:4 155:76 207:85"
       ]
      ]
     ]
    ]
   ],
   [
    19,
    [
     [
      20,
      0,
      [
       [
        18,
        0,
        "100 0:33 5:100 6:100 7:66 8:66 16:33 20:33 36:100 52:33 62:33 81:100 90:33 96:66 131:33 141:33 145:33 155:66 177:66"
       ],
       [
        7,
        0,
        "100 0:100 5:100 6:100 7:100 8:50 29:50 30:50 36:100 69:50 77:50 81:100 155:50 158:50 177:50 185:50"
       ],
       [
        25,
        0,
        "100 0:80 5:80 6:100 7:100 8:80 36:100 60:20 66:20 77:20 81:100 90:40 96:60 131:20 143:20 145:60 155:40 158:20 185:100"
       ]
      ]
     ],
     [
      27,
      0,
      [
       [
        20,
        0,
        "100 0:80 5:100 6:100 7:80 8:80 36:100 45:60 52:20 62:20 66:20 77:20 81:100 90:40 96:60 131:20 145:20 155:40 158:20 177:40 181:40"
       ],
       [
        11,
        0,
        "100 0:100 6:100 7:100 8:100 45:50 58:100 81:100 90:50 96:50 106:50 108:50 143:50 156:50 177:50 181:50"
       ],
       [
        9,
        0,
        "100 0:100 5:100 6:100 7:100 8:66 36:33 45:100 58:66 66:33 74:33 81:66 88:33 90:33 96:33 106:66 119:33 155:66"
       ]
      ]
     ],
     [
      7,
      0,
      [
       [
        20,
        0,
        "100 0:100 5:100 6:100 7:100 8:50 29:50 30:50 36:100 69:50 77:50 81:100 155:50 158:50 177:50 185:50"
       ],
       [
        11,
        0,
        "100 0:100 6:100 7:100 8:58 29:41 30:41 40:50 50:16 58:100 69:41 77:41 81:100 90:16 106:50 155:58 158:8 177:41 180:50 185:8"
       ],
       [
        9,
        0,
        "100 0:97 5:95 6:80 7:95 20:75 29:25 30:17 40:5 58:100 62:2 66:25 69:75 74:20 77:5 81:100 90:37 106:75 110:20 155:62 200:5 207:20 209:2"
       ]
      ]
     ]
    ]
   ],
   [
    21,
    [
     [
      20,
      0,
      [
       [
        18,
        0,
        "100 0:56 5:100 6:81 7:100 8:93 16:6 30:25 36:81 49:37 51:6 54:37 57:18 77:6 81:100 90:18 94:56 101:18 141:43 145:37 148:18 155:37 177:62"
       ],
       [
        7,
        0,
        "100 0:100 5:100 6:100 7:100 8:50 30:50 36:100 44:50 69:50 77:50 81:50 85:50 90:50 156:50 177:50 185:50"
       ],
       [
        25,
        0,
        "100 0:100 5:100 6:78 7:100 8:57 36:100 51:35 66:7 68:35 77:42 81:100 90:57 94:42 126:21 145:57 148:21 155:7 181:35 185:64"
       ]
      ]
     ],
     [
      27,
      0,
      [
       [
        20,
        0,
        "100 0:100 5:100 6:78 7:100 8:57 36:100 45:17 49:21 70:14 72:28 77:35 78:7 81:100 90:57 94:42 126:21 145:39 148:21 155:21 177:60 181:39"
       ],
       [
        11,
        0,
        "100 0:100 6:85 7:100 8:78 36:7 38:14 45:39 58:92 72:21 77:7 78:14 81:92 85:7 90:64 94:35 108:78 114:7 126:7 143:21 145:32 156:35 178:60 179:7 181:32"
       ],
       [
        9,
        0,
        "100 0:100 5:100 6:60 7:100 8:60 28:20 38:40 45:60 49:40 58:100 66:40 77:40 81:80 85:20 90:60 94:20 101:20 110:40 114:20 145:40"
       ]
      ]
     ],
     [
      7,
      0,
      [
       [
        20,
        0,
        "100 0:100 5:100 6:100 7:100 8:50 30:50 36:100 44:50 69:50 77:50 81:50 85:50 90:50 156:50 177:50 185:50"
       ],
       [
        11,
        0,
        "100 0:100 6:100 7:100 8:25 40:75 44:25 49:75 51:25 58:100 66:75 74:75 81:75 85:25 94:25 108:25 181:100"
       ],
       [
        9,
        0,
        "100 0:100 5:100 6:52 7:100 20:68 30:31 38:47 49:21 58:100 66:47 69:52 74:10 77:21 81:57 85:42 90:47 94:10 101:5 110:47 114:42 155:21 166:10"
       ]
      ]
     ]
    ]
   ],
   [
    17,
    [
     [
      20,
      0,
      [
       [
        18,
        0,
        "100 0:50 5:66 6:100 7:100 8:100 29:50 30:29 36:100 51:37 54:50 59:33 81:100 90:8 94:12 131:50 143:33 145:16 155:54 177:50"
       ],
       [
        7,
        0,
        "100 0:100 5:100 6:100 7:100 8:50 20:50 29:50 36:100 51:50 66:50 81:100 94:50 158:50 181:100"
       ],
       [
        25,
        0,
        "100 0:75 5:87 6:100 7:100 8:75 16:15 36:87 54:9 55:12 72:9 80:25 81:100 90:43 94:56 106:12 131:25 143:12 145:62 155:31 158:25 181:6 185:84"
       ]
      ]
     ],
     [
      27,
      0,
      [
       [
        20,
        0,
        "100 0:73 5:100 6:100 7:100 8:96 29:19 36:100 45:51 54:26 72:3 80:3 81:100 90:15 94:65 131:26 145:21 155:34 158:50 177:28 181:44"
       ],
       [
        11,
        0,
        "100 0:100 6:91 7:100 8:81 28:3 29:17 36:18 38:8 44:18 45:27 58:81 80:18 81:72 89:27 90:75 94:3 106:63 110:8 114:8 143:72 155:24 178:36 181:63 218:18"
       ],
       [
        9,
        0,
        "100 0:100 5:100 6:98 7:100 8:88 28:29 36:8 38:1 44:4 45:95 58:91 72:3 80:11 81:93 85:6 90:35 94:35 106:88 110:1 114:1 145:4 155:64 218:8"
       ]
      ]
     ],
     [
      7,
      0,
      [
       [
        20,
        0,
        "100 0:100 5:100 6:100 7:100 8:50 20:50 29:50 36:100 51:50 66:50 81:100 94:50 158:50 181:100"
       ],
       [
        11,
        0,
        "100 0:100 6:100 7:100 8:83 20:16 29:50 40:50 44:8 51:33 58:100 66:16 81:91 89:8 94:50 106:50 155:33 159:8 166:25 180:41 181:58"
       ],
       [
        9,
        0,
        "100 0:100 5:97 6:92 7:95 20:77 24:2 29:17 30:20 38:7 40:2 43:2 58:100 66:17 72:82 74:22 81:97 90:30 94:10 106:82 110:7 155:70 200:2 206:5"
       ]
      ]
     ]
    ]
   ],
   [
    15,
    [
     [
      12,
      0,
      [
       [
        7,
        0,
        "100 0:100 5:100 7:66 38:100 44:33 50:66 52:33 57:100 68:66 69:33 78:100 88:100 96:100 117:33 118:33 158:33 181:66"
       ],
       [
        14,
        0,
        "100 5:100 7:100 50:100 54:100 57:100 69:100 78:100 88:100 96:100 106:100 118:100 148:100"
       ]
      ]
     ],
     [
      24,
      0,
      [
       [
        7,
        0,
        "100 0:66 5:100 7:100 44:66 50:33 54:33 57:100 68:33 69:66 78:100 88:100 96:100 101:100 118:33 158:66 174:33 181:33"
       ],
       [
        12,
        0,
        "100 5:100 7:100 50:100 54:100 57:100 69:100 78:100 88:100 96:100 106:100 118:100 130:100"
       ]
      ]
     ]
    ]
   ],
   [
    23,
    [
     [
      12,
      0,
      [
       [
        7,
        0,
        "100 0:100 5:100 7:100 38:100 44:100 51:66 57:33 68:33 69:66 78:100 85:33 88:66 94:100 158:33 168:66 179:33"
       ],
       [
        14,
        0,
        "100 5:50 7:100 44:100 51:100 54:100 55:50 58:50 69:100 78:100 88:50 89:50 94:100 106:100 148:100"
       ]
      ]
     ],
     [
      24,
      0,
      [
       [
        7,
        0,
        "100 0:66 5:100 7:100 44:100 51:33 54:33 57:66 64:33 69:66 78:100 85:33 88:66 94:66 96:33 101:100 158:66 168:33 179:33"
       ],
       [
        12,
        0,
        "100 5:50 7:100 44:100 51:100 54:100 55:50 58:50 69:100 78:100 88:50 89:50 94:100 106:100 130:100"
       ]
      ]
     ]
    ]
   ],
   [
    20,
    [
     [
      12,
      0,
      [
       [
        7,
        0,
        "100 0:66 5:100 7:100 38:100 44:100 53:33 54:33 57:66 68:33 69:66 78:100 84:33 85:66 96:100 155:100 168:33"
       ],
       [
        14,
        0,
        "100 1:6 3:25 5:81 7:93 21:18 41:25 44:75 51:25 54:75 57:75 69:93 78:93 85:50 94:18 96:81 98:25 106:50 122:6 148:93 155:75 196:6 200:6"
       ]
      ]
     ],
     [
      24,
      0,
      [
       [
        7,
        0,
        "100 0:66 5:100 7:66 44:66 52:33 54:33 57:100 69:100 78:100 84:33 85:66 96:100 101:100 117:33 155:100 177:33"
       ],
       [
        12,
        0,
        "100 1:21 5:78 7:92 24:7 32:14 40:21 44:85 50:14 54:100 56:7 57:78 69:78 78:78 81:14 84:21 85:35 96:100 106:64 123:21 130:78 155:85"
       ]
      ]
     ]
    ]
   ],
   [
    25,
    [
     [
      12,
      0,
      [
       [
        7,
        0,
        "100 0:100 5:100 7:33 38:100 52:66 57:100 68:33 69:66 78:100 85:33 88:66 94:33 96:66 117:66 118:33 155:66 158:33 179:33"
       ],
       [
        14,
        0,
        "100 5:50 7:100 51:100 54:100 55:50 58:50 69:100 78:100 88:50 89:50 94:100 106:100 118:100 148:100"
       ]
      ]
     ],
     [
      24,
      0,
      [
       [
        7,
        0,
        "100 0:66 5:100 7:100 51:33 54:33 57:66 64:33 69:66 78:100 85:33 88:66 94:66 96:33 101:100 118:100 158:66 168:33 179:33"
       ],
       [
        12,
        0,
        "100 5:50 7:100 51:100 54:100 55:50 58:50 69:100 78:100 88:50 89:50 94:100 106:100 118:100 130:100"
       ]
      ]
     ]
    ]
   ],
   [
    0,
    "100 0:100 5:100 6:100 7:100 17:100 26:100 44:100 47:100 49:100 58:100 73:100 87:100 106:100 179:100"
   ]
  ]
 ],
 [
  3,
  15,
  3,
  [
   [
    40,
    [
     [
      5,
      0,
      [
       [
        10,
        21,
        "1000 0:1000 3:458 5:824 6:966 7:714 8:61 18:513 19:425 26:145 30:63 31:285 44:175 48:285 51:9 53:703 57:10 58:788 61:140 62:138 74:548 76:9 82:393 84:292 85:175 87:71 88:6 98:35 99:360 109:3 110:133 134:365 155:1 167:27 174:48 175:125 195:262 221:151 222:299 236:23"
       ],
       [
        19,
        41,
        "1000 0:1000 1:430 3:473 4:26 5:973 6:1000 7:827 10:103 18:421 19:148 26:96 28:404 46:526 50:172 53:333 54:25 56:444 62:3 69:76 74:612 82:35 83:81 84:348 109:27 110:120 154:26 158:441 177:124 189:313 195:208 202:52 206:132 207:151 208:651 209:12 226:257"
       ],
       [
        20,
        36,
        "1000 0:1000 2:217 3:256 5:1000 6:734 7:720 8:140 10:116 18:445 19:175 26:279 28:326 46:138 50:279 52:265 54:163 57:151 58:512 60:571 63:265 64:186 73:224 74:474 82:418 83:86 84:216 98:19 99:215 109:10 133:160 153:79 158:212 177:8 191:172 202:279 206:268 222:21 241:21 258:227"
       ],
       [
        21,
        19,
        "1000 0:1000 1:367 2:158 3:436 4:100 5:899 6:646 7:845 18:373 26:48 28:191 31:176 50:154 52:353 53:164 56:255 57:412 61:106 62:37 64:353 73:284 74:600 76:353 84:475 87:156 92:100 99:111 100:36 133:5 134:399 154:84 155:15 158:227 180:39 189:279 195:140 205:247 209:399 221:115"
       ],
       [
        31,
        0,
        "1000 0:1000 1:134 2:312 3:600 5:912 6:722 7:909 10:285 18:190 19:363 24:36 28:375 30:26 44:87 48:90 52:277 53:317 57:204 58:332 60:20 62:118 63:32 64:277 69:54 74:678 76:245 82:2 84:531 85:34 87:11 99:228 109:96 158:314 172:87 189:259 203:90 205:244 207:36 209:319 220:176"
       ],
       [
        36,
        19,
        "1000 0:1000 2:254 3:745 4:326 6:704 7:1000 9:83 11:107 18:240 19:505 31:99 32:29 51:60 52:235 53:377 56:24 57:343 62:87 64:295 67:37 68:46 73:86 74:829 75:315 76:248 84:318 87:490 98:254 109:50 154:136 158:191 169:305 191:167 205:9 207:170 208:444 209:81 230:320"
       ],
       [
        41,
        0,
        "10000 0:10000 1:1362 2:6255 3:3744 4:236 5:9763 6:9428 7:6516 10:3483 19:2312 22:69 26:1801 31:1161 50:3236 52:571 53:1948 56:4823 57:3680 58:1022 60:236 61:1435 62:2941 64:571 74:5681 76:571 80:246 82:1276 84:3227 87:649 98:2837 99:254 109:2345 158:4243 173:236 196:1642 202:3483 205:2067 206:835 209:3042 222:835"
       ]
      ]
     ],
     [
      10,
      0,
      [
       [
        5,
        23,
        "1000 0:1000 3:445 5:895 6:914 7:805 8:1 10:260 18:503 19:494 23:36 28:140 31:354 45:153 46:192 50:194 53:468 57:177 58:454 62:198 67:65 69:194 74:569 79:49 82:269 83:161 85:80 87:226 99:378 100:138 130:39 134:168 158:312 159:24 164:36 167:85 175:104 195:355 221:156 222:13"
       ],
       [
        16,
        23,
        "1000 0:1000 1:176 3:485 5:823 6:711 7:590 8:444 18:172 19:206 28:260 31:193 39:179 40:157 41:409 42:76 45:65 46:311 50:409 53:207 57:441 58:262 62:164 67:57 68:100 73:287 74:555 75:119 79:109 84:89 88:288 100:338 108:236 110:114 111:22 117:79 125:97 133:138 158:383 179:35 195:350"
       ],
       [
        21,
        23,
        "1000 0:1000 1:38 2:61 3:397 5:759 6:1000 7:521 8:498 11:163 18:401 28:225 31:222 38:478 40:240 45:204 46:16 50:421 53:482 56:329 57:55 59:57 62:449 67:240 73:257 74:501 82:108 84:191 98:496 100:68 111:88 125:240 127:40 133:319 155:36 158:59 179:390 189:66 195:28"
       ],
       [
        23,
        0,
        "1000 0:1000 1:208 2:140 3:614 5:976 6:720 7:678 18:650 26:120 28:79 30:113 39:279 40:145 44:23 50:289 53:385 56:182 57:469 58:46 62:385 69:37 70:132 74:779 76:272 80:32 84:530 87:113 88:147 100:31 103:24 109:15 117:6 121:274 122:270 127:23 134:220 158:307 159:17 178:220 221:51"
       ],
       [
        32,
        0,
        "1000 0:1000 3:813 4:44 5:831 6:747 7:401 10:131 11:168 18:767 19:232 28:28 30:159 38:401 39:252 45:29 48:9 50:418 53:408 56:285 57:524 62:186 67:37 69:26 74:868 75:86 77:252 80:171 83:13 84:400 85:3 87:30 88:252 99:34 100:152 122:345 133:157 159:164 178:117 220:67"
       ],
       [
        37,
        0,
        "10000 0:10000 1:1229 2:318 3:7472 4:1948 5:7975 6:4182 7:8101 10:726 11:867 18:6001 19:2451 30:372 38:592 39:5817 40:578 45:1630 50:1898 53:5090 57:4331 62:2104 70:1305 74:8694 75:75 76:5817 84:4370 88:2805 99:1297 108:451 110:907 125:2024 127:986 134:578 158:3011 167:1706 172:169 176:585 178:719 180:538 189:422"
       ]
      ]
     ],
     [
      37,
      0,
      [
       [
        7,
        23,
        "1000 0:1000 1:387 2:165 3:299 4:453 5:546 6:885 7:968 8:35 11:92 19:412 31:380 39:114 40:118 45:334 57:263 62:436 64:114 73:235 74:645 76:114 80:31 82:60 84:423 98:312 114:203 125:453 127:109 135:200 173:251 180:31 189:72 191:68 196:122 206:118 208:473 209:89 219:68 220:50"
       ],
       [
        18,
        0,
        "1000 0:1000 1:90 2:280 3:517 4:293 5:706 6:618 7:671 8:342 10:305 11:195 18:211 19:74 30:8 39:381 45:141 46:60 48:105 50:222 53:550 54:120 57:449 62:225 64:158 68:97 69:105 70:223 73:221 74:352 76:284 82:66 98:392 108:206 112:172 114:445 178:135 180:122 189:257 208:223"
       ],
       [
        23,
        0,
        "1000 0:1000 1:410 2:501 3:498 4:349 5:650 6:671 7:778 8:78 18:9 30:49 39:328 40:183 48:113 50:108 53:289 57:314 62:292 64:328 69:221 74:743 76:197 77:130 84:306 85:204 99:90 110:90 112:144 114:4 123:73 127:265 158:489 175:83 176:252 189:129 190:45 191:33 206:104 208:418 220:35"
       ],
       [
        25,
        0,
        "1000 0:1000 1:179 2:120 3:815 4:278 5:721 6:578 7:602 8:214 18:417 38:397 39:267 40:121 45:64 48:46 50:351 52:153 53:358 57:442 62:184 64:330 73:171 74:707 76:328 77:92 82:204 84:392 85:9 92:68 98:5 110:183 114:12 125:201 153:90 173:127 175:150 203:121 206:77 208:381 209:75"
       ],
       [
        32,
        0,
        "1000 0:1000 1:515 2:338 3:403 4:369 5:630 6:668 7:595 11:178 18:146 38:394 39:166 45:257 48:129 50:275 52:165 53:289 57:422 62:151 64:331 68:72 69:9 73:10 74:809 77:258 84:235 85:70 99:81 108:145 114:99 123:180 125:158 159:140 175:117 178:90 190:46 191:398 206:10 208:558 220:97"
       ],
       [
        43,
        0,
        "1000 0:1000 1:440 2:521 3:349 4:312 5:687 6:657 7:518 11:148 19:38 30:9 38:481 39:253 40:105 42:51 45:108 46:20 48:85 50:396 52:88 53:429 57:358 62:219 63:95 64:342 74:894 76:245 77:1 84:301 85:109 99:210 108:157 125:107 172:112 179:105 180:110 189:430 203:105 206:105 208:350"
       ]
      ]
     ],
     [
      42,
      0,
      [
       [
        5,
        21,
        "1000 0:1000 2:610 3:334 5:1000 6:970 10:384 18:204 19:184 24:69 26:294 27:29 30:184 46:54 48:819 53:104 56:365 57:348 58:285 61:191 62:22 64:29 69:265 73:27 74:517 76:29 80:180 82:134 84:323 87:157 98:272 158:76 189:8 196:182 201:260 206:97 208:525 209:347 219:189"
       ],
       [
        10,
        21,
        "1000 0:1000 3:784 5:935 6:726 8:201 11:64 18:427 19:370 28:286 30:257 31:28 38:261 39:273 41:53 44:64 46:138 48:314 53:618 57:353 58:221 62:107 74:785 76:273 80:685 82:22 84:292 87:144 88:273 98:57 99:158 121:346 125:64 134:12 158:66 176:138 191:2 195:18 196:86 222:214"
       ],
       [
        19,
        37,
        "1000 0:1000 1:212 2:526 3:161 5:994 6:994 8:253 18:7 24:62 26:563 28:466 38:172 40:280 44:5 46:307 48:422 50:57 53:268 56:533 59:519 60:5 62:158 68:5 69:193 74:657 84:533 114:342 115:5 121:198 158:251 189:122 197:5 198:8 201:19 205:194 207:79 208:378 219:127 220:17"
       ],
       [
        21,
        19,
        "1000 0:720 1:481 2:266 3:326 5:1000 6:634 8:76 10:24 13:25 18:175 28:501 32:56 33:279 38:464 40:255 50:293 52:333 53:228 56:81 57:416 59:171 62:136 64:365 72:279 73:57 74:662 76:359 79:5 80:535 84:390 98:192 133:171 135:235 158:144 189:43 191:322 205:74 209:281"
       ],
       [
        25,
        0,
        "1000 0:1000 1:56 2:330 3:669 5:1000 6:796 8:360 18:252 27:54 28:297 29:120 38:471 39:92 40:380 48:431 50:362 52:57 53:149 56:434 57:268 59:111 61:114 62:103 64:203 69:318 74:619 76:203 80:94 82:54 84:511 87:16 98:219 114:29 121:25 206:20 208:450 209:296 219:61"
       ],
       [
        33,
        41,
        "10000 0:8536 1:1561 3:5228 5:8439 6:8439 8:2621 10:3593 18:5817 23:833 28:2502 30:1679 33:810 34:652 38:3927 40:4608 44:1560 46:980 48:3047 50:4071 53:1319 56:5129 57:2368 59:664 62:649 64:1560 68:1560 69:5415 72:1463 80:656 84:2224 98:2139 102:237 135:2230 158:1561 189:1690 190:1040 197:726 205:1113 207:589 208:5272 213:1560"
       ],
       [
        34,
        25,
        "1000 0:791 1:344 2:497 3:353 5:720 6:1000 8:157 10:157 11:279 24:207 28:56 30:396 32:49 33:208 38:273 44:56 46:42 48:113 50:275 56:213 57:646 59:90 62:232 67:156 72:208 74:634 75:66 80:519 85:60 99:94 114:232 121:285 135:50 158:391 159:218 176:83 189:323 205:353 208:204"
       ],
       [
        37,
        33,
        "1000 0:1000 1:206 2:379 3:620 4:28 5:971 6:739 8:216 10:83 18:197 27:39 32:393 38:509 39:160 40:263 48:500 50:356 53:143 57:577 62:138 64:228 69:347 74:652 76:199 79:60 80:143 82:204 84:289 98:133 114:5 115:32 125:28 173:28 176:364 189:68 196:172 206:15 208:339 209:378"
       ],
       [
        38,
        25,
        "1000 0:697 1:596 2:371 3:281 4:113 5:848 6:910 8:32 10:132 11:4 12:89 24:122 28:2 30:505 32:6 33:302 38:129 42:57 44:37 46:209 47:70 53:241 56:221 57:645 59:251 63:41 72:254 74:745 78:47 80:678 84:144 112:109 115:89 121:311 133:99 158:688 178:16 190:466 205:112 208:112 209:231"
       ],
       [
        41,
        34,
        "1000 0:1000 1:313 2:686 3:313 4:49 5:950 6:622 10:143 12:39 26:279 27:20 30:263 38:16 39:49 40:210 48:329 50:385 53:285 56:436 57:503 61:64 62:142 63:49 64:12 69:354 73:217 74:427 76:124 79:204 80:285 84:360 87:142 98:72 115:365 121:356 173:9 196:417 197:63 209:572"
       ],
       [
        43,
        0,
        "1000 0:1000 1:485 2:479 3:342 4:72 5:927 6:722 10:12 11:72 19:35 23:30 24:70 28:144 30:65 32:236 38:570 40:153 46:75 48:306 50:439 52:42 53:211 56:358 57:423 59:131 62:108 63:72 64:155 69:236 74:763 79:204 80:122 84:429 98:71 115:122 121:153 135:102 189:416 205:211 208:438"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        5,
        0,
        "1000 0:1000 2:116 3:822 4:131 5:824 6:778 7:797 10:194 11:5 18:380 19:502 24:9 26:111 28:155 30:78 31:97 32:40 44:44 46:16 50:202 52:221 53:250 56:440 57:272 61:81 63:19 64:221 74:796 77:202 84:653 87:145 99:57 154:169 159:156 191:95 205:167 207:9 208:419 209:163 220:203"
       ],
       [
        10,
        0,
        "1000 0:1000 3:813 4:44 5:831 6:747 7:401 10:131 11:168 18:767 19:232 28:28 30:159 38:401 39:252 45:29 48:9 50:418 53:408 56:285 57:524 62:186 67:37 69:26 74:868 75:86 77:252 80:171 83:13 84:400 85:3 87:30 88:252 99:34 100:152 122:345 133:157 159:164 178:117 220:67"
       ],
       [
        20,
        0,
        "1000 0:1000 1:407 2:168 3:592 4:11 5:738 6:847 7:540 10:222 18:284 19:138 30:394 31:139 38:201 39:64 44:238 48:22 50:436 52:87 54:1 56:358 57:629 61:130 63:71 64:152 69:127 73:225 74:548 75:11 77:80 84:370 114:451 122:282 155:261 159:189 190:202 191:74 202:96 207:228 218:1"
       ],
       [
        33,
        20,
        "1000 0:741 2:355 3:469 4:360 5:609 6:788 7:706 8:270 10:205 11:178 18:283 19:90 23:49 33:258 38:192 39:161 44:30 48:47 49:110 50:135 53:316 56:510 57:129 62:489 68:211 70:101 72:258 73:283 84:345 99:312 100:13 102:154 122:162 123:225 134:144 159:390 196:40 205:314 208:427 220:14 221:130"
       ],
       [
        38,
        0,
        "10000 0:10000 1:3035 2:4250 3:5750 4:2732 5:4803 6:6375 7:4982 10:1125 11:2375 18:2714 29:267 32:35 38:2339 39:2928 51:696 53:4625 56:2803 57:4196 59:2339 63:214 64:3625 68:2339 74:7660 75:2464 77:1071 80:2678 84:3464 102:1214 112:785 122:3946 155:482 159:4196 176:267 190:160 191:1750 205:910 208:3125 209:1339"
       ],
       [
        43,
        0,
        "1000 0:991 1:338 2:429 3:556 4:137 5:800 6:774 7:452 10:31 11:177 19:232 28:174 30:160 33:8 38:547 50:547 52:225 53:226 56:199 57:457 62:159 63:11 64:225 68:22 72:8 74:968 75:62 77:191 84:450 85:1 99:67 100:37 108:98 112:186 122:257 133:14 178:31 190:284 205:316 208:251"
       ]
      ]
     ]
    ]
   ],
   [
    35,
    [
     [
      9,
      0,
      [
       [
        7,
        41,
        "1000 0:1000 1:281 5:1000 6:998 7:975 8:66 10:186 18:355 26:24 27:1 28:566 31:77 40:681 56:28 71:968 73:31 76:1 82:160 83:274 87:31 93:296 97:24 101:11 103:101 104:416 113:24 114:161 115:1 121:131 132:288 133:66 134:95 135:410 176:404 206:240 208:572 257:139"
       ],
       [
        16,
        0,
        "1000 0:1000 1:711 4:34 5:965 6:784 7:908 8:36 10:73 26:91 28:690 30:129 31:112 39:22 40:543 50:91 52:154 53:176 58:235 63:34 64:36 71:599 74:382 79:38 89:178 93:252 95:5 101:68 104:123 110:33 114:434 132:655 134:339 140:142 154:34 158:400 179:39 203:17 206:167 208:309"
       ],
       [
        21,
        34,
        "1000 0:808 1:357 2:72 4:192 5:807 6:890 7:749 10:211 18:504 26:250 32:39 40:297 50:250 53:598 56:348 64:1 65:191 71:610 73:105 74:283 79:109 83:192 87:238 91:65 101:82 103:102 104:127 107:191 112:126 113:250 114:217 115:107 132:555 134:292 158:150 171:192 176:266 206:104 257:79"
       ],
       [
        23,
        39,
        "1000 0:1000 1:25 2:376 4:206 5:774 6:1000 7:678 8:198 26:278 28:199 40:573 44:18 50:321 53:154 54:171 64:126 70:42 71:702 74:254 82:3 83:298 89:474 93:399 95:604 101:91 110:217 112:46 115:275 122:104 154:62 155:11 157:81 158:190 159:7 171:150 176:442 206:271 208:279"
       ],
       [
        32,
        41,
        "1000 0:733 1:66 2:91 4:213 5:774 6:1000 7:800 10:656 18:264 26:199 28:184 29:181 34:266 44:6 48:96 50:103 53:574 65:266 71:993 74:6 75:6 83:263 93:578 95:607 101:33 103:93 108:65 112:225 114:128 122:134 123:244 132:162 133:40 134:93 155:225 176:601 208:111 246:13"
       ],
       [
        33,
        21,
        "1000 0:951 1:374 4:440 5:559 6:895 7:612 10:504 18:232 26:178 28:119 30:200 34:8 36:39 40:495 48:387 52:104 53:184 63:73 64:92 65:48 69:208 71:676 77:30 89:12 93:393 95:289 101:157 108:7 112:42 121:64 122:349 132:421 134:289 159:323 171:440 206:185 207:19 208:489 220:115 246:108"
       ],
       [
        34,
        42,
        "1000 0:1000 1:313 2:392 4:255 5:744 6:630 7:1000 8:46 10:383 31:227 40:464 52:369 63:32 71:797 74:151 77:202 82:34 89:221 93:246 95:445 101:33 104:208 110:124 112:223 113:40 114:45 122:225 135:162 140:134 153:147 155:145 158:202 171:109 176:227 179:406 207:255 208:403 220:51"
       ],
       [
        36,
        33,
        "10000 0:10000 1:4295 4:2957 6:9053 7:9067 10:3496 11:793 19:1245 26:932 28:806 31:2253 32:3982 40:1372 44:4720 51:946 53:5002 64:946 71:4868 74:5131 75:7 76:194 83:1414 93:4458 95:1734 101:3038 113:932 114:5541 121:2154 132:2210 133:1334 140:751 141:932 155:1956 158:410 171:4935 176:1300 206:1372 208:1208 230:2314"
       ],
       [
        37,
        41,
        "1000 0:974 1:372 4:328 5:671 6:685 7:699 10:130 18:521 26:300 29:150 37:25 39:50 40:540 48:181 52:264 53:74 65:25 71:699 74:300 77:300 83:27 89:314 93:105 96:298 104:28 112:204 114:149 123:29 132:691 134:10 140:14 141:119 155:45 158:176 159:124 171:283 176:388 206:206 208:388 246:154"
       ],
       [
        39,
        36,
        "1000 0:1000 1:134 2:359 4:100 5:899 7:935 8:317 10:204 13:18 26:64 28:161 31:97 39:350 40:475 50:64 52:246 53:408 54:100 56:118 63:615 71:780 74:219 79:344 82:79 83:246 92:30 93:158 95:420 101:298 104:82 109:280 112:173 135:219 159:179 171:100 176:454 180:64 208:210 236:39"
       ],
       [
        41,
        0,
        "10000 0:8814 1:1666 2:2713 4:4484 5:5515 6:8149 7:8333 10:4643 19:473 26:1666 30:987 31:1814 35:559 36:625 39:1850 40:2234 50:1666 53:5211 56:283 63:1850 64:1850 65:1185 71:6877 74:3122 82:1608 83:2081 93:5146 95:3064 101:3602 114:3187 121:1183 122:358 132:1218 133:1507 134:1495 158:488 159:2633 171:4484 180:748 206:739"
       ],
       [
        42,
        37,
        "10000 0:9900 1:3687 2:3122 5:10000 6:8272 8:863 10:4119 20:166 24:3156 26:99 28:6877 36:99 40:996 50:2292 53:6345 64:1727 65:99 71:8272 73:1395 74:332 79:1727 80:6744 87:1328 93:2159 95:3056 114:2026 121:6877 132:764 133:863 135:2192 141:963 158:398 176:3122 206:1495 207:996 209:3554"
       ]
      ]
     ],
     [
      25,
      0,
      [
       [
        23,
        0,
        "1000 0:939 2:29 3:646 4:387 5:612 6:708 7:1000 8:338 18:90 28:387 36:60 39:124 40:189 52:166 53:502 54:103 64:24 65:60 71:646 74:353 76:226 82:205 83:189 89:267 93:541 95:323 101:29 109:104 112:284 114:186 121:154 140:65 155:162 171:224 194:353 206:203 207:104 208:74"
       ],
       [
        39,
        0,
        "1000 0:962 1:97 3:580 4:309 5:690 7:884 8:311 10:279 18:309 28:380 36:37 39:396 40:298 50:52 52:474 53:347 61:115 63:309 65:37 71:696 73:1 74:302 76:187 77:115 79:128 83:311 93:281 95:79 101:242 114:191 121:75 132:339 140:125 171:309 194:118 200:185 204:69 207:106 208:246 233:62"
       ],
       [
        32,
        0,
        "1000 0:809 2:81 3:698 4:303 5:696 6:961 7:870 8:269 10:328 28:302 29:312 36:190 38:92 39:1 48:81 51:37 53:491 56:393 65:190 70:37 71:606 74:281 83:401 89:1 93:649 95:112 101:29 104:159 112:303 114:193 122:129 123:88 132:107 140:38 141:48 155:303 194:301 207:32 208:90 220:75"
       ],
       [
        16,
        0,
        "1000 0:1000 1:158 3:569 4:127 5:872 6:638 7:789 8:564 10:122 28:650 40:532 41:82 50:210 51:284 53:127 58:221 63:34 64:208 69:127 71:569 74:219 79:77 89:153 93:276 104:271 109:221 112:93 113:127 114:163 132:430 140:249 154:127 194:124 195:58 200:246 203:82 206:92 208:197"
       ],
       [
        7,
        0,
        "1000 0:858 2:7 3:579 4:82 5:917 6:790 7:1000 8:317 18:60 28:585 31:264 37:47 40:423 56:250 62:85 65:141 71:664 74:335 79:209 81:94 82:30 83:382 89:175 93:614 96:47 101:3 104:369 112:82 114:252 115:33 121:161 132:365 171:82 194:241 200:93 206:218 208:223"
       ]
      ]
     ],
     [
      32,
      0,
      [
       [
        5,
        0,
        "1000 0:1000 1:71 2:197 3:481 4:341 5:658 6:795 7:1000 8:19 10:415 11:202 18:121 28:107 30:18 31:214 52:204 53:446 56:207 63:167 64:204 71:569 74:327 83:291 93:591 95:321 101:125 140:37 154:102 155:36 159:173 176:136 178:206 191:262 194:256 207:237 208:390 220:102"
       ],
       [
        33,
        0,
        "1000 0:714 1:208 2:140 3:466 4:449 5:550 6:909 7:869 10:567 11:132 24:130 28:334 29:75 36:285 39:88 48:130 52:2 53:351 56:216 63:11 65:285 71:783 89:90 93:650 101:193 112:318 122:130 123:177 132:212 133:25 134:154 139:79 155:316 159:119 190:30 191:405 194:96 207:99 218:27 220:188"
       ],
       [
        38,
        0,
        "10000 0:7473 1:4863 2:1149 3:2873 4:694 5:9305 6:5368 7:7523 8:3132 10:1527 19:854 24:412 28:4879 29:3276 36:2526 39:3623 51:1008 53:495 56:568 64:4154 65:2526 69:2064 71:5276 74:2658 89:476 95:549 101:1301 122:2476 123:1373 132:4342 134:1084 139:4631 141:2476 155:694 159:694 176:3856 191:3097 194:4028 207:223 208:568"
       ],
       [
        43,
        0,
        "1000 0:912 2:349 3:608 4:425 5:574 6:806 7:754 10:313 11:416 26:120 28:198 29:11 30:14 34:51 37:35 39:89 41:84 50:245 52:103 53:580 56:35 61:41 63:132 64:193 65:87 71:756 74:243 83:270 93:650 101:271 112:292 122:245 123:200 132:41 140:60 155:8 176:341 190:107 194:243 207:207"
       ],
       [
        10,
        0,
        "1000 0:1000 1:63 2:100 3:490 4:79 5:920 6:707 7:748 8:191 10:382 18:94 26:135 28:438 31:287 39:214 41:116 50:251 52:77 53:316 54:79 56:15 71:888 74:70 77:16 83:71 89:292 93:550 95:195 101:116 122:234 123:355 127:79 132:214 140:275 176:223 178:243 191:398 194:111 220:40"
       ]
      ]
     ],
     [
      41,
      0,
      [
       [
        9,
        0,
        "10000 0:8814 1:1666 2:2713 4:4484 5:5515 6:8149 7:8333 10:4643 19:473 26:1666 30:987 31:1814 35:559 36:625 39:1850 40:2234 50:1666 53:5211 56:283 63:1850 64:1850 65:1185 71:6877 74:3122 82:1608 83:2081 93:5146 95:3064 101:3602 114:3187 121:1183 122:358 132:1218 133:1507 134:1495 158:488 159:2633 171:4484 180:748 206:739"
       ],
       [
        25,
        0,
        "1000 0:1000 1:66 2:69 3:501 4:504 5:495 6:639 7:847 8:529 10:58 31:285 39:207 40:105 50:152 51:127 52:24 53:542 54:144 61:152 63:360 64:202 71:653 74:346 82:168 83:19 89:157 93:335 95:132 101:299 109:141 113:33 114:337 121:196 122:119 132:296 154:8 171:495 194:346 207:66"
       ],
       [
        34,
        0,
        "1000 0:698 2:106 3:766 4:310 5:689 6:732 7:759 8:203 10:304 11:10 19:298 26:41 31:387 36:301 39:85 40:400 50:240 52:181 56:372 61:114 65:301 70:84 71:627 74:232 82:298 89:183 93:392 101:192 108:196 114:185 122:27 133:79 134:47 140:267 159:310 171:300 179:16 184:56 194:62 207:212"
       ],
       [
        43,
        0,
        "1000 0:854 2:375 3:554 4:386 5:613 6:686 7:602 10:326 11:65 19:219 26:253 32:237 37:145 39:115 40:244 41:5 50:397 52:198 53:404 56:69 60:72 61:138 63:313 65:145 71:693 74:306 83:349 89:258 93:404 101:191 113:173 115:54 121:260 132:69 171:320 179:101 180:122 194:122 200:111 207:166"
       ],
       [
        16,
        0,
        "1000 0:748 1:374 2:219 3:442 4:149 5:850 6:714 7:716 8:190 11:149 26:14 31:386 32:75 37:251 39:50 40:360 41:4 50:283 51:71 53:168 58:566 60:27 61:265 63:122 65:251 71:358 74:515 79:163 89:285 93:215 101:168 109:167 114:333 132:337 158:476 180:283 184:126 194:123 200:14 206:42"
       ]
      ]
     ],
     [
      16,
      0,
      [
       [
        4,
        0,
        "10000 0:9832 1:2035 3:5415 5:10000 6:8940 7:6298 8:4109 10:3445 26:598 36:167 40:3667 50:3701 51:40 53:4603 58:2869 61:3103 64:265 65:167 71:6865 73:1734 74:1075 79:1018 89:408 93:3854 95:366 104:1584 113:3660 114:2118 115:385 132:3235 134:983 158:1653 160:324 164:40 178:6764 194:77 200:1403 208:3235"
       ],
       [
        25,
        0,
        "1000 0:1000 1:158 3:569 4:127 5:872 6:638 7:789 8:564 10:122 28:650 40:532 41:82 50:210 51:284 53:127 58:221 63:34 64:208 69:127 71:569 74:219 79:77 89:153 93:276 104:271 109:221 112:93 113:127 114:163 132:430 140:249 154:127 194:124 195:58 200:246 203:82 206:92 208:197"
       ],
       [
        21,
        0,
        "1000 0:925 1:489 3:214 4:53 5:946 6:734 7:727 8:456 11:53 18:53 26:200 28:608 29:231 32:53 37:74 40:388 50:272 52:108 53:380 61:71 62:187 63:53 64:260 65:74 71:498 74:293 79:156 101:47 104:47 113:272 114:259 115:5 132:614 135:171 140:55 158:182 178:338 184:207 194:318"
       ],
       [
        42,
        0,
        "10000 0:7896 1:582 2:1391 3:4660 4:291 5:9708 6:7766 8:4433 10:2168 11:291 13:291 26:4757 28:7605 32:711 37:2103 40:7831 48:1229 50:3786 53:582 58:355 61:2038 62:1132 63:291 65:2103 69:2200 71:7799 79:1941 80:809 89:2233 93:3592 114:64 132:3948 141:4174 158:226 178:1747 181:194 196:1974 206:1294 208:647 209:3300"
       ],
       [
        17,
        0,
        "1000 0:1000 3:854 4:59 5:940 6:704 7:876 8:193 10:436 11:59 19:305 26:123 28:777 31:43 32:118 39:32 40:235 50:123 53:629 58:130 64:104 71:646 73:132 74:181 79:263 89:147 93:338 104:21 112:59 113:91 114:537 115:43 134:145 158:246 164:32 184:39 194:14 200:91 208:162 240:162"
       ]
      ]
     ]
    ]
   ],
   [
    7,
    [
     [
      20,
      0,
      [
       [
        1,
        19,
        "1000 0:1000 5:946 6:868 7:816 18:415 19:117 26:183 28:222 30:134 32:156 39:131 42:12 46:117 57:777 59:147 68:40 71:525 74:434 75:53 93:466 95:144 97:36 98:582 99:52 109:71 112:53 113:183 114:409 115:131 121:78 132:616 134:120 187:91 189:155 190:100 191:30 194:474 207:222"
       ],
       [
        18,
        19,
        "1000 0:1000 1:611 3:90 5:794 6:726 7:762 8:116 10:219 18:201 28:88 31:64 39:250 40:23 46:489 57:911 59:127 61:127 64:273 67:37 68:205 73:60 74:664 75:167 76:68 80:110 82:52 93:71 95:50 98:247 109:645 112:205 113:237 114:282 133:368 189:338 191:293 193:23 222:32"
       ],
       [
        19,
        23,
        "1000 0:1000 1:482 3:94 5:897 6:982 7:802 8:78 10:286 19:439 26:197 27:17 28:424 31:259 40:22 46:453 58:91 59:132 63:17 67:102 71:437 74:459 84:136 85:17 97:64 109:315 112:68 113:197 114:540 115:17 121:153 132:307 171:102 177:380 189:362 194:231 200:177 206:158 258:143"
       ],
       [
        23,
        33,
        "10000 0:10000 1:2291 2:2317 3:2312 5:9851 6:8553 7:8915 18:1180 22:1313 26:26 28:2078 30:1153 32:3269 39:1446 57:5656 58:1249 64:1446 74:8915 75:148 76:1419 80:1057 82:712 84:6996 93:2897 95:2583 112:148 114:6236 121:2169 171:148 176:866 189:4683 194:1084 200:1919 202:1084 206:1084 233:26 257:1919 258:866"
       ],
       [
        25,
        38,
        "10000 0:10000 1:617 3:2914 5:8093 6:8363 7:9790 8:5005 28:5839 39:1636 40:1788 46:4295 56:1111 57:845 58:362 59:150 64:1636 67:1906 68:65 69:150 71:1023 73:3647 74:3205 76:1570 80:59 82:1799 84:2041 93:3840 99:3677 109:4160 112:1370 113:209 114:4994 171:1840 194:1357 200:5576 207:1788 244:536 258:2790"
       ],
       [
        31,
        0,
        "1000 0:1000 1:228 2:120 3:465 4:7 5:992 6:992 7:1000 10:240 18:89 19:275 28:585 30:197 40:228 46:325 57:399 63:7 64:7 71:468 73:62 74:387 84:531 93:286 98:205 99:100 114:612 121:158 132:89 175:7 189:325 191:201 193:7 206:116 207:255 222:81"
       ],
       [
        32,
        31,
        "1000 0:1000 1:531 5:912 6:912 7:574 8:205 19:157 22:104 26:14 28:442 30:127 31:228 39:87 46:561 57:465 67:52 68:87 71:171 74:469 75:35 80:411 84:262 95:172 97:14 99:267 109:201 112:87 114:530 115:87 122:206 133:103 134:162 177:91 190:434 194:530 200:34 202:219 207:74"
       ],
       [
        33,
        41,
        "10000 0:10000 1:2631 3:414 5:5579 6:8867 7:9223 8:731 10:3524 11:938 18:1822 28:4902 30:1158 39:1132 40:3582 46:2378 57:2747 64:268 67:3158 68:1132 71:4932 75:1262 80:776 84:2174 93:4815 95:5097 99:957 109:2116 112:4420 115:864 135:1210 175:2349 189:5517 190:1174 194:2893 202:776 206:3669 258:899"
       ],
       [
        37,
        25,
        "1000 0:1000 1:118 2:401 3:120 5:852 6:1000 7:780 8:174 10:313 19:304 26:219 30:582 31:15 40:175 57:743 67:147 71:417 74:322 84:393 96:30 97:219 99:159 112:147 114:677 132:218 134:96 171:2 175:144 177:2 180:106 189:690 194:188 202:112 206:62 258:131"
       ],
       [
        38,
        32,
        "1000 0:1000 2:61 3:264 5:955 6:808 7:560 8:342 18:169 19:243 26:65 28:423 31:17 32:327 39:191 40:281 46:454 57:549 59:65 67:44 68:17 71:217 74:315 80:374 84:475 95:219 98:450 112:44 113:130 115:191 121:160 171:26 189:362 194:306 203:308 204:173 206:150 222:95 241:182"
       ],
       [
        41,
        37,
        "1000 0:1000 1:255 2:286 5:811 6:1000 7:640 8:142 19:6 26:359 30:253 31:104 32:8 46:341 56:158 57:627 58:25 59:359 67:188 71:213 74:589 84:384 93:92 95:238 98:146 109:347 113:359 114:372 121:267 133:133 171:188 191:238 194:401 207:267 222:8 241:29 244:188"
       ]
      ]
     ],
     [
      41,
      0,
      [
       [
        4,
        22,
        "1000 0:470 1:235 3:117 5:1000 6:1000 7:941 19:411 26:58 36:117 37:58 40:529 46:352 56:352 57:411 58:117 62:117 65:529 71:58 73:117 74:705 81:352 84:411 93:352 95:176 97:58 101:352 114:294 132:117 135:235 177:58 180:58 191:235 194:529 222:117"
       ],
       [
        10,
        25,
        "1000 0:1000 4:218 5:746 6:856 7:987 8:189 19:666 26:12 31:37 32:599 39:143 40:557 46:265 57:277 62:98 71:36 74:400 84:666 95:279 97:12 99:312 101:307 104:30 105:143 117:109 121:189 135:410 171:253 177:94 180:12 184:563 191:150 194:42 196:112 200:33 229:34 244:143 257:45"
       ],
       [
        20,
        22,
        "100 0:100 1:41 2:38 4:14 5:85 6:100 7:68 10:16 19:13 26:11 30:30 40:19 46:52 56:5 57:54 58:12 59:3 73:13 74:57 80:20 84:35 95:5 98:7 99:34 109:17 113:31 114:42 121:6 133:4 171:14 191:32 194:64 207:26 213:8 222:20 244:6"
       ],
       [
        21,
        43,
        "1000 0:876 2:317 4:202 5:797 6:907 7:974 8:624 10:2 27:92 31:282 32:104 37:23 40:215 46:334 57:501 62:19 63:92 65:123 71:450 73:288 74:160 80:25 81:99 84:163 85:53 98:150 101:757 105:92 113:25 114:735 133:159 135:188 171:202 184:100 191:547 194:332 244:57"
       ],
       [
        22,
        43,
        "1000 0:970 2:47 4:234 5:765 6:1000 7:1000 8:613 19:338 31:157 32:297 37:12 46:343 57:531 62:28 65:29 71:329 81:17 84:134 85:234 95:390 98:350 101:111 104:47 109:263 114:589 121:398 135:118 171:234 184:670 196:245 200:55 206:255 209:112 257:100"
       ],
       [
        23,
        4,
        "100 0:59 2:54 4:21 5:78 6:100 7:100 8:23 30:47 32:39 37:32 40:30 57:56 65:40 71:13 74:38 81:8 84:46 95:41 98:24 99:19 101:11 109:37 114:21 121:15 171:21 184:48 191:11 194:31 196:1 200:8 207:5 244:21 257:3"
       ],
       [
        25,
        0,
        "1000 0:877 1:279 2:401 4:101 5:898 6:1000 7:1000 8:217 31:186 37:116 46:469 57:599 58:198 62:196 65:122 71:135 73:77 74:452 81:6 84:395 95:125 98:400 101:80 104:110 109:310 114:392 121:491 171:101 184:334 194:469 206:213 209:154 244:101 257:3"
       ],
       [
        33,
        34,
        "10000 0:5199 2:519 4:2322 5:7677 6:9695 7:9905 8:4474 19:2989 26:94 30:1287 31:480 37:4800 39:304 40:4468 46:2698 57:5051 59:94 62:1620 63:304 65:4800 71:4393 73:3433 84:3508 95:1208 98:2783 99:550 101:1405 105:304 109:5086 113:94 121:331 133:889 135:725 171:2322 184:2173 191:4012 194:2098 244:2017 257:3959"
       ],
       [
        34,
        37,
        "1000 0:940 2:421 3:38 4:83 5:710 6:1000 7:1000 8:54 10:450 19:343 30:223 32:270 57:627 62:147 65:60 67:205 71:358 74:85 81:60 82:76 85:109 87:69 95:378 98:141 101:441 114:567 121:432 133:125 135:36 171:289 184:350 194:463 207:372 244:180"
       ],
       [
        37,
        21,
        "1000 0:439 2:10 3:699 5:1000 6:616 7:1000 19:610 30:287 33:145 37:96 39:383 40:176 46:188 57:419 62:28 65:560 71:111 74:802 76:383 81:318 84:681 93:378 98:100 104:200 105:383 109:318 114:197 134:25 135:76 177:197 184:65 200:206 222:20"
       ],
       [
        43,
        25,
        "100000 0:62225 2:25409 3:18278 4:14222 5:69097 6:81082 7:81082 13:18917 19:64842 26:18917 32:51398 37:34338 40:20555 46:29125 56:2337 57:52536 62:17139 63:2237 65:37774 74:48601 81:3435 84:67898 99:37135 101:12604 109:8969 113:18917 121:26188 132:3795 135:10327 171:30902 184:32481 194:30842 200:1258 206:6272 207:459 215:18917 229:16679 244:9748 257:13064"
       ]
      ]
     ],
     [
      21,
      0,
      [
       [
        1,
        19,
        "1000 0:789 5:978 6:844 7:952 18:624 20:76 28:6 32:69 37:210 40:126 41:47 56:138 57:797 62:250 65:210 67:21 71:541 73:310 74:126 79:155 98:379 99:112 101:507 113:47 114:345 115:155 119:47 125:21 132:492 134:263 135:244 171:21 176:34 189:270 190:41 194:436 209:30 252:299"
       ],
       [
        18,
        19,
        "1000 0:837 1:202 2:60 5:969 6:783 7:793 8:597 10:128 18:138 28:368 32:432 34:162 40:368 46:97 57:631 62:233 64:206 65:162 68:30 73:229 74:273 75:30 79:185 80:206 82:60 89:10 98:135 99:533 101:128 112:30 113:206 114:233 132:543 133:297 184:466 189:43 190:226 193:30"
       ],
       [
        19,
        23,
        "1000 0:976 1:19 2:244 4:239 5:547 6:936 7:1000 8:126 10:233 20:536 28:223 31:292 37:23 40:86 46:419 62:332 63:63 65:23 67:212 71:247 73:49 74:489 84:547 101:452 104:192 112:315 114:510 115:63 171:452 177:84 189:376 191:87 194:140 197:63 244:72 257:251 258:84"
       ],
       [
        23,
        33,
        "1000 0:823 2:462 5:947 6:1000 7:1000 8:265 18:93 22:124 28:121 32:322 34:130 40:176 44:52 56:28 57:595 62:358 65:176 71:166 74:734 81:45 82:46 84:588 98:276 101:365 112:52 114:641 133:127 171:52 176:201 184:99 189:348 194:89 200:103 241:54 257:357"
       ],
       [
        33,
        41,
        "1000 0:674 5:813 6:1000 7:939 8:510 11:91 18:394 20:5 22:88 26:60 28:597 31:7 34:325 40:488 46:467 57:152 62:113 65:325 67:186 71:330 73:240 84:397 97:60 99:437 101:319 112:186 133:83 135:326 171:95 177:94 180:60 184:242 189:293 190:79 194:271 206:162 258:122"
       ],
       [
        34,
        0,
        "1000 0:929 1:122 2:648 4:25 5:856 6:1000 7:944 8:229 10:545 28:68 31:257 40:70 46:109 57:671 62:96 65:70 67:87 71:763 74:107 75:30 80:55 81:70 82:32 99:85 101:791 112:143 113:15 114:770 133:124 134:70 135:47 171:143 178:90 189:667 194:236 221:40"
       ],
       [
        37,
        34,
        "1000 0:842 1:26 2:453 4:223 5:776 6:1000 7:894 8:78 18:157 22:111 26:105 31:151 32:13 37:157 40:223 46:151 57:447 62:473 65:157 71:250 73:328 74:421 84:723 97:105 98:263 99:13 104:368 112:223 114:394 134:276 171:223 180:105 190:500 194:26 206:65 241:171 258:118"
       ],
       [
        38,
        0,
        "1000 0:789 2:316 5:676 6:1000 7:911 8:454 18:176 26:77 28:41 32:412 34:22 37:188 40:338 41:11 42:27 46:409 57:661 59:88 65:210 67:323 71:149 74:357 84:545 95:201 98:266 101:454 112:323 113:88 133:71 171:296 184:169 189:10 190:425 191:1 194:304 209:166 252:52"
       ],
       [
        41,
        37,
        "10000 0:9208 2:5708 4:1089 5:8351 6:10000 7:6794 8:2335 26:3205 31:3201 37:791 40:2876 56:3748 57:3512 59:3205 62:3056 65:791 67:558 71:3194 73:1357 74:4889 84:5116 87:592 98:1961 101:4475 113:3205 114:3126 133:2358 135:1575 171:1648 191:2641 194:876 196:220 207:408 209:1676 241:307 244:1648 257:358"
       ]
      ]
     ],
     [
      31,
      0,
      [
       [
        5,
        43,
        "1000 0:1000 1:83 2:309 4:32 5:967 6:992 7:990 10:350 18:95 19:55 24:9 27:7 28:291 30:142 32:128 57:387 62:353 63:7 64:7 71:359 74:284 84:550 85:15 93:455 95:648 99:149 101:59 171:32 177:247 180:9 189:571 196:74 206:365 209:586 213:9 222:346 258:41"
       ],
       [
        10,
        0,
        "1000 0:1000 1:133 2:60 3:378 5:952 6:1000 7:996 11:47 18:498 19:235 28:260 32:174 40:310 41:3 46:122 57:610 62:519 67:47 71:183 74:689 84:769 85:47 93:71 99:4 101:55 104:422 109:5 119:3 121:683 132:122 135:310 176:129 190:102 220:79 249:3 258:6"
       ],
       [
        33,
        0,
        "1000 0:500 1:15 2:149 3:347 5:1000 6:1000 7:1000 8:385 10:391 19:211 28:400 33:139 36:291 37:68 40:400 46:189 57:468 62:18 65:500 71:791 73:208 84:208 93:239 95:158 99:136 101:341 109:450 121:99 135:155 177:130 189:500 190:99 191:34"
       ],
       [
        38,
        0,
        "100 0:65 1:5 2:12 3:49 5:100 6:100 7:96 8:17 10:4 18:38 19:26 28:18 30:30 33:12 34:17 37:5 40:22 46:38 57:77 58:4 59:4 61:4 65:34 71:26 74:73 84:73 98:18 101:26 113:4 121:38 189:16 190:9 191:17 209:26"
       ],
       [
        43,
        0,
        "1000 0:624 1:1 2:301 3:382 5:933 6:962 7:1000 11:66 13:37 19:617 28:537 32:161 33:122 34:222 37:30 40:241 46:212 57:462 60:29 62:452 63:37 65:376 67:66 71:174 74:758 84:777 89:37 98:56 99:444 101:12 121:382 189:117 201:18 206:142 207:68 241:80 258:104"
       ]
      ]
     ],
     [
      10,
      0,
      [
       [
        1,
        19,
        "1000 0:1000 5:953 6:984 7:897 18:540 28:222 32:190 39:15 40:191 41:102 42:46 44:46 57:648 62:353 71:409 74:577 93:459 98:328 99:38 101:297 104:335 109:45 117:15 119:102 121:479 124:15 125:30 132:531 134:422 176:19 178:6 180:102 184:13 190:134 194:214 196:124 200:159"
       ],
       [
        18,
        1,
        "10000 0:10000 1:2283 5:8375 6:7143 7:9107 8:5663 10:3560 26:892 28:2380 32:2825 39:2856 40:5663 46:5090 57:4336 58:896 62:27 67:1348 68:1624 74:775 75:101 76:1057 82:1689 83:1028 89:2856 95:4336 99:1915 109:4793 119:892 121:587 178:2359 180:27 184:6251 190:3721 229:174 241:428 244:1624 249:865 258:572"
       ],
       [
        19,
        23,
        "1000 0:1000 1:158 3:178 5:968 6:904 7:961 8:444 19:396 26:38 28:413 31:491 39:95 40:365 46:197 59:6 62:462 68:31 71:340 74:547 84:396 96:7 97:32 101:39 104:418 105:95 117:31 121:508 132:490 176:449 178:2 180:38 184:79 191:41 194:87 200:143 229:31 258:126"
       ],
       [
        23,
        37,
        "10000 0:10000 2:244 5:10000 6:10000 7:10000 8:2844 18:541 22:1151 28:5619 32:3385 40:5427 57:1134 62:3699 71:1762 74:4572 84:7155 93:5218 95:5410 96:244 99:628 101:2635 109:209 121:4572 133:680 134:2338 176:2041 177:1204 184:3664 190:1553 200:1082 257:1082"
       ],
       [
        25,
        38,
        "10000 0:10000 1:85 5:9221 6:8443 7:9357 8:2615 18:1320 28:4417 31:1405 39:1556 40:2615 41:642 46:3012 57:1250 62:6987 67:778 68:778 74:7384 83:30 84:7269 93:4678 95:25 99:3428 101:245 104:1706 105:1556 117:778 119:642 121:3122 122:642 132:2454 177:2776 184:1059 200:1952 252:1300 257:245 258:4262"
       ],
       [
        37,
        25,
        "1000 0:1000 3:233 4:37 5:962 6:816 7:990 8:253 18:239 19:507 26:9 30:126 32:230 39:183 40:779 46:168 57:220 62:150 68:37 71:216 74:220 76:108 84:746 96:48 97:9 99:302 104:323 105:183 109:183 117:37 134:234 135:242 176:498 178:50 180:9 184:525 189:40 190:50 258:72"
       ],
       [
        38,
        0,
        "1000 0:1000 1:41 3:302 4:23 5:976 6:729 7:1000 8:97 18:512 19:279 28:170 32:179 39:270 40:232 42:23 46:444 57:618 71:105 74:678 76:247 84:634 89:156 101:350 104:276 105:114 117:23 121:449 134:224 176:58 178:14 184:216 190:244 194:88 200:148 241:69 257:28"
       ]
      ]
     ]
    ]
   ],
   [
    10,
    [
     [
      17,
      0,
      [
       [
        9,
        0,
        "100 0:100 1:32 2:11 4:48 5:8 7:36 8:55 10:8 26:33 28:36 39:14 41:29 44:36 46:17 49:21 50:42 51:58 52:26 53:94 54:82 57:5 68:91 74:8 95:8 96:24 105:3 122:55 134:2 137:6 140:2 153:44 157:31 158:23 159:8 164:5 249:2"
       ],
       [
        34,
        0,
        "100 0:100 2:11 3:72 4:6 5:71 6:5 7:47 8:58 10:5 11:16 15:13 18:29 26:27 28:52 39:25 40:15 41:11 46:16 49:21 50:31 52:68 54:28 57:29 67:21 71:41 74:35 89:1 122:47 139:41 140:52 153:28 157:43 175:11 189:12 194:15 249:5"
       ],
       [
        41,
        0,
        "100 0:100 2:24 3:75 4:72 5:21 6:11 7:30 8:73 10:24 26:23 31:1 39:1 41:33 50:62 51:49 52:37 53:94 54:66 58:21 61:12 67:6 68:78 71:12 74:2 105:2 122:65 140:5 141:7 153:34 157:51 158:13 159:10 164:3 194:7 200:4 242:1"
       ],
       [
        25,
        0,
        "100 0:100 1:5 2:10 3:65 5:54 6:26 7:60 8:76 28:76 39:23 40:13 41:39 44:11 48:32 50:7 51:36 52:13 53:82 54:45 68:45 71:54 96:12 98:16 105:13 121:4 122:19 137:34 140:17 153:60 164:10 194:30 200:3 241:6 250:9"
       ],
       [
        16,
        0,
        "100 0:99 1:5 3:94 5:16 6:19 7:52 8:84 10:7 11:1 19:2 28:98 30:1 39:37 40:5 41:47 42:8 46:5 48:1 49:1 52:42 53:91 54:83 57:1 67:26 68:73 94:8 137:56 140:7 141:45 157:78 158:15 194:3 200:2 249:1"
       ]
      ]
     ],
     [
      18,
      0,
      [
       [
        11,
        0,
        "1000 0:987 3:586 4:489 5:445 6:410 7:191 8:987 11:12 19:12 26:400 28:235 40:432 41:134 46:400 48:116 49:162 50:529 51:255 52:334 53:430 54:554 55:12 57:136 61:273 75:44 95:12 108:275 122:432 140:569 151:12 153:427 155:70 156:471 178:37 179:2 180:97 189:140 229:20"
       ],
       [
        17,
        0,
        "1000 0:1000 2:39 3:636 4:130 5:396 6:221 7:378 8:777 19:54 26:363 28:542 32:64 39:101 40:174 41:258 42:8 46:323 49:221 50:245 51:212 52:464 53:792 54:603 57:33 67:182 68:594 74:222 105:222 122:457 137:289 140:113 145:154 153:179 164:70 189:363 241:128 249:94"
       ],
       [
        34,
        0,
        "100 0:100 2:8 3:90 4:1 5:47 7:49 8:87 11:7 13:5 20:3 26:9 28:49 30:38 32:1 39:17 40:35 46:1 50:27 52:72 54:52 56:6 57:27 67:50 70:40 74:9 122:43 123:3 139:16 140:83 145:22 153:37 155:45 177:7 179:6 189:5 193:4"
       ],
       [
        28,
        0,
        "1000 0:1000 1:11 2:11 3:956 4:131 5:155 6:257 8:976 28:384 32:155 39:90 40:131 50:610 51:371 52:279 53:562 54:844 57:306 67:671 68:304 74:23 82:11 105:23 108:257 110:35 121:63 122:552 137:42 140:437 145:389 153:328 155:256 156:283 180:154 189:43 258:31"
       ]
      ]
     ],
     [
      34,
      0,
      [
       [
        22,
        0,
        "1000 0:1000 1:61 2:40 3:925 5:730 6:12 7:537 8:863 21:33 28:506 32:293 39:358 41:191 46:33 50:371 52:628 57:371 67:179 70:271 71:549 75:90 85:74 101:12 108:159 121:209 122:180 125:59 139:595 140:392 144:91 153:535 155:269 157:180 159:136 179:122 189:74"
       ],
       [
        18,
        0,
        "100 0:100 2:8 3:90 4:1 5:47 7:49 8:87 11:7 13:5 20:3 26:9 28:49 30:38 32:1 39:17 40:35 46:1 50:27 52:72 54:52 56:6 57:27 67:50 70:40 74:9 122:43 123:3 139:16 140:83 145:22 153:37 155:45 177:7 179:6 189:5 193:4"
       ],
       [
        9,
        0,
        "100 0:100 1:71 2:7 4:73 5:26 6:6 7:65 8:21 26:14 28:19 39:1 40:19 46:78 49:25 50:9 51:7 52:84 54:8 57:1 70:19 71:13 74:66 89:6 95:7 96:6 121:38 122:34 123:5 139:67 140:26 153:21 155:73 157:20 159:65 177:5"
       ],
       [
        31,
        0,
        "100 0:100 1:20 2:20 3:79 4:2 5:79 7:59 8:39 10:19 11:20 19:18 28:68 40:19 41:9 48:5 49:35 52:94 54:20 57:5 67:2 70:30 71:64 74:2 75:15 108:8 122:31 123:38 139:12 140:87 153:29 157:4 158:31 177:23 189:15 193:5"
       ]
      ]
     ],
     [
      1,
      0,
      [
       [
        9,
        0,
        "1000 0:1000 2:672 4:193 5:397 6:602 7:338 18:133 26:257 38:95 39:209 41:209 49:128 50:532 52:187 53:380 54:590 56:186 57:619 67:347 70:97 71:162 74:392 75:60 94:193 95:124 96:203 98:116 99:76 101:221 122:467 124:17 140:397 153:153 156:602 158:730 159:11"
       ],
       [
        34,
        0,
        "100 0:100 2:15 3:84 4:27 5:50 6:20 7:54 18:57 19:26 39:16 41:24 50:34 52:54 54:49 56:27 57:45 62:5 67:22 70:21 71:17 74:36 101:15 122:45 123:13 139:39 140:39 144:11 153:27 154:6 155:42 157:30 158:42 197:9"
       ],
       [
        41,
        0,
        "100 0:100 2:58 3:41 4:31 5:63 6:44 7:19 19:12 26:15 41:23 42:25 50:72 51:31 52:5 53:49 54:36 56:7 57:50 61:2 67:5 69:23 70:15 71:29 74:26 94:29 99:10 101:31 105:10 122:50 140:18 144:7 153:29 154:11 158:70 187:36 191:1 193:18"
       ],
       [
        25,
        0,
        "1000 0:1000 3:580 4:370 5:483 6:354 7:516 18:564 28:32 38:96 40:80 41:80 50:483 51:64 52:177 53:354 54:516 57:564 69:306 71:483 74:209 93:48 94:387 95:403 105:32 121:467 122:96 124:177 137:145 140:645 153:435 154:129 155:225 156:161 194:16 197:403 258:16"
       ],
       [
        16,
        0,
        "1000 0:1000 3:840 5:423 6:312 7:458 18:541 28:458 39:319 40:83 41:90 42:229 50:319 51:48 52:319 53:312 54:576 57:458 61:159 67:451 69:243 70:48 71:83 74:173 94:458 95:159 116:111 123:145 124:20 137:13 140:687 144:222 154:347 157:618 158:298 180:83"
       ]
      ]
     ]
    ]
   ],
   [
    16,
    [
     [
      17,
      0,
      [
       [
        22,
        0,
        "1000 0:1000 1:224 3:686 5:863 6:460 7:331 8:775 26:89 28:628 30:267 32:103 41:435 46:313 48:35 50:425 52:539 53:626 57:317 58:24 61:143 67:136 68:136 71:290 112:136 113:203 115:224 140:373 141:87 142:120 157:315 158:224 164:29 195:114 200:56 202:292 203:143"
       ],
       [
        18,
        0,
        "1000 0:1000 3:677 4:282 5:322 6:443 7:39 8:590 11:339 18:180 19:228 26:322 28:331 39:14 41:422 49:155 50:600 51:228 52:313 53:819 54:677 57:180 61:214 67:9 68:338 74:214 105:205 113:453 114:23 115:86 129:322 137:62 140:110 142:94 145:109 187:107 203:437 249:70"
       ],
       [
        9,
        0,
        "100 0:100 1:63 2:14 5:66 6:33 7:48 10:36 18:21 26:19 28:63 39:21 41:8 42:2 44:12 46:55 47:23 48:21 50:6 51:10 52:33 53:65 54:33 57:34 58:1 68:31 71:6 74:30 95:15 96:1 113:19 114:16 115:32 137:20 140:34 157:33 158:46 202:31"
       ],
       [
        31,
        0,
        "100 0:97 1:18 3:81 4:22 5:43 6:24 7:55 8:48 10:24 18:2 19:30 28:68 30:6 34:2 41:26 44:18 47:17 51:10 52:64 53:92 54:56 55:2 57:7 58:1 64:17 67:15 68:56 71:18 113:27 114:35 115:7 141:26 157:50 158:12 187:18 203:9 249:7"
       ]
      ]
     ],
     [
      18,
      0,
      [
       [
        11,
        0,
        "1000 0:1000 2:37 3:614 4:558 5:309 6:724 7:94 8:652 10:333 18:164 19:130 26:385 41:149 46:347 48:620 51:275 53:777 54:652 57:222 61:258 63:38 105:74 108:137 110:27 113:741 114:108 137:131 140:222 141:83 145:201 155:482 156:207 178:144 181:111 187:14 241:14"
       ],
       [
        17,
        0,
        "1000 0:1000 3:677 4:282 5:322 6:443 7:39 8:590 11:339 18:180 19:228 26:322 28:331 39:14 41:422 49:155 50:600 51:228 52:313 53:819 54:677 57:180 61:214 67:9 68:338 74:214 105:205 113:453 114:23 115:86 129:322 137:62 140:110 142:94 145:109 187:107 203:437 249:70"
       ],
       [
        34,
        0,
        "1000 0:892 3:905 4:48 5:436 6:212 7:407 8:719 10:57 13:223 19:280 26:94 28:331 30:214 32:127 37:107 40:348 41:52 46:94 48:197 49:98 50:236 52:563 54:563 57:342 61:94 65:107 67:515 70:350 74:30 105:278 113:489 114:2 140:787 145:59 155:563 203:103 207:85 208:105"
       ],
       [
        28,
        0,
        "100 0:100 3:99 4:25 5:3 6:48 8:85 11:14 19:14 28:21 30:26 49:31 50:52 51:26 52:25 53:51 54:73 57:48 67:70 68:3 74:14 105:4 108:21 112:16 113:78 114:4 140:48 145:15 154:16 155:13 156:48 222:5 224:6"
       ]
      ]
     ],
     [
      34,
      0,
      [
       [
        22,
        0,
        "1000 0:932 1:276 3:723 5:670 6:153 7:575 8:723 28:455 30:310 31:229 32:5 37:67 39:189 41:164 46:276 48:421 50:2 52:466 57:533 62:81 65:67 67:329 70:259 71:326 112:243 113:335 139:27 140:818 154:27 155:301 157:586 159:86 179:11 184:5 193:189 203:78 207:209"
       ],
       [
        18,
        0,
        "1000 0:892 3:905 4:48 5:436 6:212 7:407 8:719 10:57 13:223 19:280 26:94 28:331 30:214 32:127 37:107 40:348 41:52 46:94 48:197 49:98 50:236 52:563 54:563 57:342 61:94 65:107 67:515 70:350 74:30 105:278 113:489 114:2 140:787 145:59 155:563 203:103 207:85 208:105"
       ],
       [
        9,
        0,
        "100 0:87 1:59 2:28 4:57 5:34 6:24 7:26 8:12 10:16 26:21 28:14 34:4 37:8 39:4 41:32 44:4 46:47 48:28 49:44 52:71 54:34 57:28 65:12 67:4 70:20 71:17 74:48 95:19 113:51 139:56 140:18 155:65 157:10 158:38 159:30 202:9 207:14 249:12"
       ],
       [
        31,
        0,
        "100 0:69 1:2 2:2 3:98 4:5 5:75 6:30 7:44 8:44 9:1 10:29 11:22 18:18 19:33 28:62 35:31 40:42 41:13 48:37 49:18 51:16 52:51 54:25 57:32 65:31 70:42 71:55 74:1 75:19 110:11 113:13 140:69 157:9 158:35 193:2 207:25"
       ]
      ]
     ],
     [
      1,
      0,
      [
       [
        22,
        0,
        "1000 0:845 3:922 4:70 5:859 6:352 7:239 18:408 19:140 27:77 28:274 30:246 37:154 41:140 46:77 47:14 50:746 51:239 52:253 53:380 55:154 57:507 58:147 63:28 67:7 69:338 70:267 71:387 75:63 94:450 112:112 113:309 115:281 140:619 155:140 157:98 158:514 193:77 207:112"
       ],
       [
        18,
        0,
        "1000 0:1000 3:551 4:216 5:610 6:330 7:137 18:620 19:280 26:448 30:29 32:4 46:448 48:408 50:162 52:418 53:472 54:389 57:527 58:128 61:54 67:172 69:290 70:68 74:467 94:98 105:128 113:763 115:236 140:527 144:54 145:236 154:9 155:379 187:142 193:251"
       ],
       [
        9,
        0,
        "1000 0:798 2:454 4:396 5:242 6:603 7:197 18:149 26:406 34:51 37:149 38:163 41:78 48:603 50:199 51:261 52:134 53:354 54:757 57:603 65:201 67:360 69:153 71:242 74:242 94:396 95:504 96:41 101:47 113:406 114:20 115:128 140:396 155:394 156:363 157:267 158:325 207:41"
       ],
       [
        31,
        0,
        "100 0:50 3:99 4:55 5:43 6:47 7:61 18:43 19:38 37:45 38:1 40:6 41:7 48:29 49:8 52:51 53:43 54:56 55:45 57:38 58:6 65:3 70:29 71:37 74:32 93:10 94:6 113:31 114:8 140:52 151:4 156:56 157:14 158:47 207:11"
       ]
      ]
     ]
    ]
   ],
   [
    37,
    [
     [
      17,
      0,
      [
       [
        9,
        0,
        "1000 0:972 1:445 2:520 4:445 5:275 6:181 7:457 10:343 18:34 26:467 34:27 39:99 41:75 44:278 46:113 48:542 51:508 52:210 53:649 54:438 57:281 65:27 68:521 71:188 74:218 77:259 96:87 112:286 114:160 115:350 140:37 153:467 158:532 175:203 177:69 202:72 208:74 249:210"
       ],
       [
        34,
        0,
        "1000 0:664 1:127 2:366 3:624 4:204 5:742 6:177 7:698 8:260 10:455 18:245 26:248 30:183 34:335 39:366 40:2 41:53 46:9 48:205 50:96 52:456 54:257 57:544 65:335 67:53 68:257 71:405 74:284 77:144 114:242 140:420 153:429 157:393 177:251 189:174 200:201 208:87 249:157"
       ],
       [
        41,
        0,
        "100 0:85 1:37 2:37 3:62 4:53 5:46 7:38 8:24 10:37 30:8 37:14 39:18 41:34 47:26 48:7 50:27 51:25 52:56 53:54 54:53 57:18 65:14 68:46 71:15 77:22 114:8 115:23 140:31 153:27 157:49 158:20 171:3 175:4 177:19 191:22 194:8 200:7 202:38"
       ],
       [
        25,
        0,
        "1000 0:1000 1:312 3:558 4:455 5:152 7:470 8:355 10:314 18:332 39:80 41:226 42:54 44:392 47:302 51:68 52:851 53:605 54:639 68:471 71:166 77:139 98:80 105:211 112:208 114:100 115:329 140:377 141:226 153:458 164:10 171:321 194:46 200:394 202:270 203:91 249:17 258:48"
       ],
       [
        16,
        0,
        "100 0:100 1:26 3:73 4:76 5:23 6:17 7:52 8:48 10:21 11:2 18:23 41:47 42:17 46:26 50:16 51:8 52:70 53:78 54:54 57:21 68:56 94:1 112:21 114:12 115:1 141:30 157:80 158:15 164:2 187:23 197:3 202:40 203:3 208:21"
       ]
      ]
     ],
     [
      18,
      0,
      [
       [
        5,
        0,
        "1000 0:1000 2:374 3:618 4:597 5:188 6:269 7:444 8:625 10:164 11:139 13:69 26:381 32:27 46:6 48:444 50:111 51:216 52:444 53:374 54:779 57:153 63:31 64:185 67:213 70:174 74:55 140:625 153:370 155:251 156:419 177:248 189:328 191:52 202:255 203:300 204:73 206:153"
       ],
       [
        43,
        0,
        "100 0:90 1:62 2:37 3:31 4:46 5:31 6:18 7:62 10:15 13:9 26:6 37:9 39:25 41:12 46:31 48:37 52:46 53:31 54:68 57:53 65:9 67:21 68:21 69:9 70:9 74:15 82:12 108:15 115:53 140:59 153:18 154:15 155:31 189:68 202:21 206:6"
       ],
       [
        33,
        0,
        "1000 0:608 3:608 4:782 5:43 6:86 7:347 8:1000 26:391 34:130 35:260 39:130 40:173 46:86 47:130 48:217 49:304 52:782 53:565 54:739 57:217 65:391 67:173 68:695 69:43 70:86 77:173 108:217 112:217 124:86 132:304 139:43 153:434 155:260 189:391"
       ],
       [
        38,
        0,
        "1000 0:663 2:272 3:618 4:481 6:272 7:581 8:727 10:63 26:345 35:109 36:227 39:309 40:54 46:81 47:72 49:209 51:418 53:427 54:881 57:518 65:336 67:518 68:454 77:36 82:209 98:36 108:245 112:118 115:181 134:27 140:236 141:136 153:336 155:200 156:345 189:336 191:45 203:27"
       ],
       [
        10,
        0,
        "1000 0:1000 1:220 2:52 3:682 4:247 5:325 7:561 8:703 18:23 26:27 32:183 39:618 40:293 41:88 49:84 50:353 52:381 53:283 54:674 57:423 67:427 68:217 69:164 70:157 74:32 77:142 96:69 105:273 108:220 135:195 140:640 153:483 156:457 176:56 189:222 190:94 249:76"
       ]
      ]
     ],
     [
      34,
      0,
      [
       [
        22,
        0,
        "1000 0:746 1:54 2:160 3:839 4:399 5:545 6:253 7:523 8:746 13:172 21:39 26:106 30:34 37:253 39:12 41:311 48:357 52:561 57:438 60:5 65:253 70:58 71:871 75:54 85:27 108:405 112:422 139:176 140:569 141:118 153:688 154:80 155:373 158:91 177:162 189:149 200:5 203:70"
       ],
       [
        18,
        0,
        "1000 0:633 1:74 2:200 3:799 4:338 5:237 6:155 7:628 8:725 13:176 26:125 30:319 34:56 35:193 37:117 39:167 40:199 48:350 49:21 52:501 54:643 57:498 65:366 67:423 68:173 70:245 74:157 77:37 82:23 108:141 112:118 114:148 140:633 153:576 155:588 176:36 177:125 189:200"
       ],
       [
        9,
        0,
        "1000 0:675 1:665 2:334 4:256 5:561 6:384 7:632 10:257 26:77 30:132 37:324 39:132 40:223 44:182 46:482 47:22 48:257 49:88 52:482 54:101 57:260 65:324 70:267 71:283 74:418 85:17 99:257 108:272 110:3 112:319 139:33 140:581 153:259 155:438 158:517 177:482 202:31 249:59"
       ],
       [
        31,
        0,
        "1000 0:500 1:356 2:356 3:643 4:31 5:812 6:500 7:500 8:175 10:468 18:112 34:413 37:86 40:103 41:280 48:404 52:462 54:187 57:537 65:500 70:219 71:656 74:124 75:156 108:367 110:132 123:115 140:500 141:95 153:251 157:29 158:285 171:12 175:175 177:242 189:318 193:8 197:29"
       ]
      ]
     ],
     [
      1,
      0,
      [
       [
        9,
        0,
        "1000 0:711 2:776 4:223 5:221 6:549 7:389 26:365 35:288 38:183 39:165 44:59 48:414 52:284 53:261 54:778 57:245 65:288 67:495 69:37 70:23 71:221 74:221 94:223 96:163 98:367 99:102 114:32 115:329 140:450 141:196 153:97 154:1 155:466 156:309 158:535 177:432 179:99 206:61"
       ],
       [
        34,
        0,
        "1000 0:569 2:121 3:878 4:430 5:495 6:227 7:715 18:365 19:439 26:113 37:430 39:121 40:65 48:178 52:650 54:365 57:268 65:430 67:73 70:170 71:430 74:325 77:203 93:73 99:8 110:81 112:138 123:243 140:569 141:105 153:487 154:8 155:495 157:113 158:333 177:300 200:121"
       ],
       [
        41,
        0,
        "100 0:84 2:42 3:57 4:57 5:26 6:15 7:94 19:45 35:5 37:9 39:37 51:13 52:8 53:26 54:70 57:24 65:15 67:16 68:26 69:5 71:29 74:22 93:11 98:9 99:33 115:46 140:58 141:5 153:38 154:46 158:52 159:2 177:18 193:26 194:6 200:9 206:21"
       ],
       [
        25,
        0,
        "1000 0:868 2:143 3:760 4:463 5:441 6:306 7:374 18:392 36:131 38:278 40:197 44:95 47:51 48:13 50:303 52:639 53:174 54:558 57:77 65:131 69:294 71:441 74:49 93:43 94:419 98:239 115:392 140:693 141:256 153:301 155:511 171:47 177:411 193:54 194:184 203:205 206:138 222:9"
       ],
       [
        16,
        0,
        "100 0:85 3:99 4:54 5:22 6:40 7:63 18:45 19:29 37:14 39:8 40:14 41:19 48:8 50:14 52:50 53:33 54:70 57:45 63:6 65:14 67:23 69:16 71:29 74:15 93:3 94:21 115:43 140:52 141:13 154:22 155:54 157:15 158:54 203:15 206:5"
       ]
      ]
     ]
    ]
   ],
   [
    25,
    [
     [
      17,
      0,
      [
       [
        5,
        0,
        "10000 0:10000 1:2581 2:1691 3:3560 4:682 5:8427 6:2136 7:4183 8:5727 15:1691 28:7626 44:890 47:3649 48:2166 51:1988 52:5875 53:8278 54:1275 63:296 64:1661 71:3145 74:2789 76:593 77:1632 95:771 96:1483 140:1721 153:6201 164:118 171:1572 181:474 194:5934 200:29 202:2433 203:1632 204:3501 257:1602"
       ],
       [
        43,
        0,
        "100 0:100 1:65 2:34 3:34 5:69 6:10 7:20 10:17 15:17 28:65 41:27 44:30 47:33 50:36 51:26 52:63 53:65 54:26 57:8 61:1 68:4 71:52 74:1 77:4 112:4 113:18 115:34 122:14 140:34 141:10 153:55 171:26 187:46 194:8 200:8 202:42"
       ],
       [
        33,
        0,
        "100 0:100 1:18 2:3 3:62 4:47 5:38 6:17 7:21 8:62 10:18 18:15 28:33 38:16 44:14 47:61 50:17 52:82 53:81 54:43 57:17 68:59 71:31 77:22 95:19 112:17 113:36 115:18 122:10 153:63 175:1 194:37 202:8 208:18"
       ],
       [
        38,
        0,
        "100 0:100 1:26 2:2 3:50 4:41 5:45 6:8 7:31 8:53 10:20 18:17 28:35 31:2 39:7 44:12 46:11 47:68 51:83 53:74 54:29 57:16 68:54 71:38 74:1 77:20 95:22 112:24 113:34 115:25 122:7 140:15 153:65 177:5 194:49 202:6 208:9"
       ],
       [
        10,
        0,
        "100 0:100 1:5 2:10 3:65 5:54 6:26 7:60 8:76 28:76 39:23 40:13 41:39 44:11 48:32 50:7 51:36 52:13 53:82 54:45 68:45 71:54 96:12 98:16 105:13 121:4 122:19 137:34 140:17 153:60 164:10 194:30 200:3 241:6 250:9"
       ]
      ]
     ],
     [
      18,
      0,
      [
       [
        5,
        0,
        "100 0:92 1:19 2:18 3:67 4:59 5:21 6:28 7:24 8:56 10:2 14:4 15:17 18:5 28:16 47:21 48:8 50:45 51:21 52:46 53:32 54:78 55:7 61:32 67:17 74:11 77:4 95:13 140:67 151:7 153:71 155:11 156:67 177:24 202:42 203:28 207:21"
       ],
       [
        43,
        0,
        "100 0:100 1:50 2:50 3:50 4:9 5:37 6:12 7:59 15:15 28:40 39:28 41:8 48:40 52:59 53:49 54:58 56:24 57:25 61:15 67:52 68:6 74:8 82:34 112:3 113:8 115:49 122:1 140:47 153:38 155:55 184:2 187:32 202:10 203:19 207:9"
       ],
       [
        33,
        0,
        "100 0:85 2:5 3:94 4:74 6:28 7:10 8:85 10:13 18:8 28:12 34:11 36:3 47:48 49:11 50:28 52:71 53:64 54:86 57:10 61:5 63:9 64:8 65:14 67:25 68:36 69:35 77:4 98:4 112:4 113:44 122:36 139:20 153:50 155:63 177:3 202:2"
       ],
       [
        38,
        0,
        "100 0:79 1:13 2:15 3:84 4:71 6:20 7:34 8:70 10:15 28:11 31:1 36:20 47:28 49:37 51:79 53:73 54:77 55:12 57:7 61:11 65:7 67:28 68:33 69:26 74:2 76:22 98:1 112:22 113:32 121:1 122:23 140:18 153:41 155:66 177:9 187:4 202:9 207:7"
       ],
       [
        10,
        0,
        "100 0:100 3:100 4:21 5:17 6:17 7:57 8:100 28:53 39:27 40:17 41:14 50:42 51:48 52:6 53:63 54:82 57:19 58:6 67:25 68:46 69:4 70:23 75:10 110:25 121:23 122:17 137:25 140:36 153:59 155:4 156:31"
       ]
      ]
     ],
     [
      34,
      0,
      [
       [
        22,
        0,
        "100 0:93 1:11 2:5 3:88 4:35 5:64 6:6 7:40 8:69 15:9 18:13 28:25 31:14 35:6 39:15 41:6 46:6 47:29 48:22 49:7 52:71 57:28 65:6 70:13 71:84 85:9 110:5 112:25 113:27 122:16 140:93 153:72 155:35 177:11 193:5 200:6 202:2 207:30"
       ],
       [
        18,
        0,
        "1000 0:821 1:159 2:159 3:840 4:552 5:120 6:11 7:350 8:680 14:38 15:120 28:287 37:178 39:108 41:19 47:42 49:66 50:62 51:62 52:778 54:879 61:159 65:178 67:326 68:167 70:268 74:120 113:346 114:159 122:186 139:661 140:159 141:478 153:653 155:712 177:159 202:116 207:19"
       ],
       [
        9,
        0,
        "1000 0:910 1:384 2:384 4:560 5:439 6:318 7:634 8:180 10:229 18:50 28:4 37:89 38:89 39:39 40:305 47:276 48:89 52:641 54:294 57:358 65:89 71:705 74:170 85:205 95:519 96:95 112:60 114:173 122:241 139:26 140:655 153:681 155:560 177:76 202:110 203:13 207:233 208:228"
       ],
       [
        31,
        0,
        "1000 0:749 1:367 2:180 3:632 4:35 5:768 6:196 7:434 8:222 10:410 18:229 28:325 34:250 38:26 40:305 44:186 47:248 48:317 51:168 52:372 54:231 57:407 61:51 65:250 70:239 71:760 75:8 110:228 113:131 114:81 122:205 140:749 153:563 175:231 187:53 193:235 197:26 207:286"
       ]
      ]
     ],
     [
      1,
      0,
      [
       [
        5,
        0,
        "10000 0:10000 3:5003 4:3965 5:5666 6:3235 7:7354 18:5500 28:534 44:368 47:564 50:2081 51:2565 52:4198 53:3548 54:2731 58:2633 63:1602 69:2081 71:4634 74:2271 93:2866 94:1632 95:4143 99:368 140:5162 153:6764 155:859 156:963 171:2510 177:356 194:4996 202:773 203:239 206:3406 207:2688 208:1289 258:484"
       ],
       [
        43,
        0,
        "1000 0:1000 2:331 3:658 4:547 5:222 6:678 7:455 28:121 38:299 41:17 44:9 47:143 50:217 51:131 53:678 54:502 56:148 67:220 69:84 71:349 74:346 93:527 94:141 98:86 99:254 112:274 113:403 121:4 140:321 141:183 153:321 155:356 156:237 171:183 194:150 197:190 207:321"
       ],
       [
        33,
        0,
        "1000 0:641 2:89 3:422 4:437 5:434 6:608 7:479 18:473 37:358 38:109 44:72 48:215 50:305 52:346 53:547 54:466 57:410 63:98 65:358 67:56 69:410 71:533 93:133 94:303 95:374 98:109 101:93 113:184 121:315 122:32 132:41 153:391 155:454 175:110 177:41 187:292 194:240 197:44"
       ],
       [
        38,
        0,
        "1000 0:978 2:394 3:410 4:219 5:359 6:356 7:283 18:385 37:21 39:58 47:548 51:419 53:257 54:577 55:21 56:11 57:293 63:63 67:420 69:168 71:410 94:219 95:139 98:287 101:161 113:491 115:423 122:4 132:54 140:580 144:168 153:220 155:519 156:95 175:25 177:449 194:422 197:166"
       ],
       [
        10,
        0,
        "1000 0:1000 3:580 4:370 5:483 6:354 7:516 18:564 28:32 38:96 40:80 41:80 50:483 51:64 52:177 53:354 54:516 57:564 69:306 71:483 74:209 93:48 94:387 95:403 105:32 121:467 122:96 124:177 137:145 140:645 153:435 154:129 155:225 156:161 194:16 197:403 258:16"
       ]
      ]
     ]
    ]
   ],
   [
    1,
    [
     [
      17,
      0,
      [
       [
        22,
        0,
        "100 0:28 2:63 3:16 5:45 6:12 7:28 20:36 26:71 32:36 35:34 37:37 50:9 51:47 52:40 53:28 56:63 65:71 67:21 68:54 95:10 99:2 122:28 133:10 144:62 153:42 157:45 159:54 176:16 177:20 189:12 190:71 202:9 220:15 229:33"
       ],
       [
        36,
        0,
        "100 2:50 6:3 7:21 20:50 24:21 26:39 32:50 34:3 37:17 47:17 50:50 51:42 52:46 56:50 65:100 67:50 68:46 95:39 122:78 133:10 144:3 146:7 151:78 157:96 158:3 175:3 177:46 190:96 191:3 220:3 227:50"
       ],
       [
        33,
        0,
        "100 0:7 2:78 5:50 6:14 7:12 21:21 24:20 26:67 28:15 30:5 37:12 50:14 52:85 53:15 55:44 56:67 59:5 64:5 65:48 67:50 68:50 95:12 122:87 133:8 139:35 144:7 145:60 151:80 157:20 158:20 159:50 177:17 190:84 200:10"
       ],
       [
        11,
        0,
        "100 2:80 5:69 6:5 7:25 20:5 21:13 24:25 26:50 32:19 34:16 37:8 49:8 50:50 51:80 52:13 53:13 55:77 56:66 65:22 95:19 99:5 122:75 139:63 144:16 151:75 153:16 157:69 159:30 175:30 177:2 189:13 190:69 191:16 229:30"
       ]
      ]
     ],
     [
      39,
      0,
      [
       [
        34,
        0,
        "100 2:100 24:50 26:50 35:50 48:50 50:50 51:100 55:50 56:100 65:50 67:50 68:50 122:50 151:50 159:100 189:100 205:50 207:50 227:50"
       ],
       [
        17,
        0,
        "100 0:15 2:95 3:4 5:39 7:17 20:4 24:33 26:48 28:2 32:2 34:2 37:15 50:51 51:84 52:2 53:77 55:67 56:85 65:16 67:27 68:60 71:11 99:13 122:82 139:5 144:17 146:13 151:66 158:27 159:60 177:11 189:72 190:22 229:33"
       ],
       [
        28,
        0,
        "100 0:46 2:92 5:53 20:7 28:7 50:92 51:61 53:7 54:7 55:53 56:92 63:7 67:30 68:38 95:7 98:38 101:53 122:100 139:38 146:7 151:53 158:61 159:30 190:92 194:7 207:46 225:30 227:7 229:7"
       ],
       [
        11,
        0,
        "100 0:25 2:100 5:50 24:50 26:25 35:25 47:25 50:75 51:75 52:25 53:25 55:75 56:100 63:25 101:25 122:75 140:25 151:50 158:75 159:25 189:25 190:75 205:25 207:50 227:50"
       ]
      ]
     ],
     [
      28,
      0,
      [
       [
        22,
        0,
        "100 0:44 2:54 3:8 5:52 6:38 19:40 28:20 32:20 35:50 37:5 50:89 51:61 53:15 56:79 65:55 67:47 68:47 95:37 98:28 99:10 101:15 122:44 140:13 144:10 153:11 157:49 158:3 159:47 189:6 190:72 191:11 202:5 207:84 252:5"
       ],
       [
        36,
        0,
        "100 0:27 2:61 6:22 21:38 28:38 50:95 51:72 53:4 55:50 56:52 57:9 64:9 65:22 67:50 68:27 95:38 98:4 99:4 101:52 122:100 146:4 151:72 157:68 158:27 190:61 191:34 194:4 205:20 207:27 223:22 227:50"
       ],
       [
        33,
        0,
        "100 0:22 2:85 5:47 6:66 20:14 28:14 50:62 52:33 55:35 56:85 65:41 67:50 68:31 71:14 95:14 98:66 101:18 122:100 145:18 147:18 151:77 155:18 157:14 159:52 190:47 191:33 194:18 205:39 207:22 218:4 227:2"
       ],
       [
        11,
        0,
        "100 0:14 2:72 3:1 5:42 6:42 20:27 28:9 32:18 50:100 51:57 53:1 54:14 55:72 56:66 65:12 95:25 98:42 101:29 122:100 151:85 157:57 159:42 176:24 190:66 191:31 205:55 207:14 227:57"
       ]
      ]
     ],
     [
      11,
      0,
      [
       [
        21,
        0,
        "100 2:100 24:100 35:100 50:100 51:100 56:100 65:100 153:100 159:100 190:100 207:100 227:100"
       ],
       [
        42,
        0,
        "100 2:100 5:50 24:50 26:50 36:50 49:50 50:50 51:50 52:50 55:100 56:100 121:50 140:50 151:50 157:50 159:50 190:100 205:50 207:50 227:50"
       ],
       [
        17,
        0,
        "100 2:80 5:69 6:5 7:25 20:5 21:13 24:25 26:50 32:19 34:16 37:8 49:8 50:50 51:80 52:13 53:13 55:77 56:66 65:22 95:19 99:5 122:75 139:63 144:16 151:75 153:16 157:69 159:30 175:30 177:2 189:13 190:69 191:16 229:30"
       ],
       [
        4,
        0,
        "100 0:39 5:57 6:32 7:28 19:92 20:7 24:71 35:39 48:7 50:21 52:28 54:7 56:92 65:60 95:28 113:32 114:28 133:71 140:25 145:3 146:39 151:21 154:7 157:64 159:35 176:7 190:92 191:7 205:14 207:78 227:35 229:7"
       ]
      ]
     ]
    ]
   ],
   [
    11,
    [
     [
      34,
      0,
      [
       [
        21,
        0,
        "100 1:25 2:58 4:15 5:25 6:46 7:25 11:74 24:74 32:10 34:5 35:61 36:20 50:46 51:38 55:12 56:64 59:12 64:25 65:87 113:12 130:5 133:35 146:15 151:12 157:12 159:74 176:20 189:74 194:12 205:12 207:87 229:53 253:15"
       ],
       [
        42,
        0,
        "100 1:17 2:82 4:1 5:32 6:32 11:67 13:12 24:45 26:27 32:16 34:33 36:32 49:55 50:34 51:54 55:32 56:83 61:27 65:67 82:2 101:9 121:34 133:17 140:1 141:10 151:34 157:11 159:67 176:14 189:51 194:20 205:21 207:65 229:65"
       ],
       [
        17,
        0,
        "100 1:13 2:43 5:47 6:19 7:15 11:29 13:56 20:43 24:15 26:21 28:27 32:29 37:15 49:15 50:68 51:23 55:27 56:52 61:47 64:17 65:72 95:47 99:1 122:84 133:9 140:27 151:84 157:47 159:52 176:19 189:52 227:23 229:29"
       ],
       [
        4,
        0,
        "100 0:8 1:41 3:34 5:33 6:23 7:52 12:58 19:50 21:8 24:23 36:39 50:26 54:25 55:50 56:49 61:23 64:17 65:41 114:13 122:47 130:6 133:58 140:15 141:2 146:17 151:51 155:8 157:58 159:41 176:50 189:41 205:43 207:48 229:60"
       ]
      ]
     ],
     [
      17,
      0,
      [
       [
        44,
        0,
        "100 0:63 1:9 2:63 5:54 11:36 13:54 20:27 24:90 28:27 32:9 35:36 49:36 50:63 51:45 53:9 54:9 56:72 61:9 64:9 65:36 122:63 133:36 139:9 140:45 153:36 157:18 158:45 159:36 190:72 191:18 227:9 229:36"
       ],
       [
        15,
        0,
        "100 2:36 5:52 6:36 7:10 8:15 11:47 13:36 20:47 24:84 26:5 28:10 32:52 50:31 51:15 52:10 53:5 55:5 56:47 65:94 99:10 113:47 115:10 122:42 133:63 144:57 157:52 159:47 176:31 177:10 187:15 190:57 191:26 229:47"
       ],
       [
        22,
        0,
        "100 0:46 2:53 5:46 7:46 11:6 12:33 13:60 18:6 20:40 26:53 28:6 32:33 35:6 37:46 51:6 56:66 65:53 99:46 122:46 133:46 140:46 144:53 153:53 157:46 159:53 175:13 176:13 190:73 191:26 229:53"
       ]
      ]
     ],
     [
      33,
      0,
      [
       [
        21,
        0,
        "100 0:5 1:31 2:68 4:31 5:7 6:39 7:28 11:22 12:44 24:33 26:18 34:20 36:7 50:49 52:15 53:18 55:77 56:68 61:20 64:31 65:16 84:1 101:16 113:71 133:31 145:22 151:66 157:6 159:92 190:79 205:48 207:33 227:25 229:34"
       ],
       [
        42,
        0,
        "100 1:37 2:62 4:28 5:15 6:44 11:25 12:33 24:36 26:15 30:8 34:20 36:15 47:27 50:47 52:22 53:15 55:74 56:71 61:20 64:19 65:25 84:4 101:11 121:63 133:37 145:25 151:63 157:11 159:84 190:79 205:48 207:36 227:25 229:29"
       ],
       [
        17,
        0,
        "100 1:10 2:89 7:14 11:14 13:75 24:14 26:46 28:10 34:14 49:28 50:42 52:25 53:25 55:25 56:89 61:25 64:10 65:75 98:10 99:17 113:28 122:57 133:10 144:14 151:85 153:60 159:100 190:75 227:85 229:14"
       ],
       [
        4,
        0,
        "100 1:50 5:50 6:50 7:50 12:50 19:50 24:50 34:50 48:50 55:50 56:100 65:50 113:50 133:100 151:50 157:50 159:50 190:50 191:50 205:50 207:50 229:50"
       ]
      ]
     ],
     [
      1,
      0,
      [
       [
        21,
        0,
        "100 2:100 24:100 35:100 50:100 51:100 56:100 65:100 153:100 159:100 190:100 207:100 227:100"
       ],
       [
        42,
        0,
        "100 2:100 5:50 24:50 26:50 36:50 49:50 50:50 51:50 52:50 55:100 56:100 121:50 140:50 151:50 157:50 159:50 190:100 205:50 207:50 227:50"
       ],
       [
        17,
        0,
        "100 2:80 5:69 6:5 7:25 20:5 21:13 24:25 26:50 32:19 34:16 37:8 49:8 50:50 51:80 52:13 53:13 55:77 56:66 65:22 95:19 99:5 122:75 139:63 144:16 151:75 153:16 157:69 159:30 175:30 177:2 189:13 190:69 191:16 229:30"
       ],
       [
        4,
        0,
        "100 0:39 5:57 6:32 7:28 19:92 20:7 24:71 35:39 48:7 50:21 52:28 54:7 56:92 65:60 95:28 113:32 114:28 133:71 140:25 145:3 146:39 151:21 154:7 157:64 159:35 176:7 190:92 191:7 205:14 207:78 227:35 229:7"
       ]
      ]
     ]
    ]
   ],
   [
    4,
    [
     [
      17,
      0,
      [
       [
        22,
        0,
        "100 0:44 1:8 5:56 7:55 8:11 13:52 19:30 20:22 26:44 37:55 50:19 51:47 56:100 65:55 67:31 68:43 95:47 122:44 133:36 135:16 140:44 141:8 144:16 153:16 157:83 159:16 190:100 220:25 229:12 244:27"
       ],
       [
        36,
        0,
        "100 1:16 7:45 8:13 12:59 13:10 20:59 21:10 24:32 26:21 36:13 37:18 50:8 51:29 56:89 65:100 67:40 68:40 95:29 114:13 122:54 133:70 141:45 151:67 157:100 176:10 190:89 191:10 220:18 229:59"
       ],
       [
        33,
        0,
        "100 1:43 5:47 6:25 7:28 8:4 13:46 19:9 20:37 24:28 36:4 37:24 47:43 50:28 52:28 56:100 65:100 67:30 68:52 95:28 113:25 122:46 133:71 151:71 153:22 157:52 159:47 190:100 220:16 229:21 244:5"
       ],
       [
        11,
        0,
        "100 1:28 5:57 6:14 7:42 12:42 13:28 20:28 21:42 24:42 26:14 37:42 48:57 51:14 55:42 56:57 65:57 95:14 113:14 122:42 133:85 140:42 151:57 153:28 157:57 159:42 176:42 190:57 191:42 229:42"
       ]
      ]
     ],
     [
      39,
      0,
      [
       [
        34,
        0,
        "100 0:44 1:40 3:20 7:40 12:59 19:59 24:35 26:3 34:40 48:21 50:17 56:100 61:20 65:55 67:40 68:9 113:40 122:18 133:79 140:30 146:19 151:14 159:100 189:59 205:14 207:85 223:30 225:19 229:59"
       ],
       [
        17,
        0,
        "100 0:41 1:19 3:8 5:43 7:36 12:23 13:54 19:41 20:36 24:41 26:21 37:36 48:58 51:17 53:8 56:91 65:58 67:21 68:32 71:8 74:36 95:8 113:63 133:78 135:4 140:32 146:4 151:21 158:36 159:54 176:8 190:91 229:34 244:2"
       ],
       [
        28,
        0,
        "100 0:25 1:74 3:7 5:29 12:22 13:3 19:25 48:25 50:14 51:7 52:7 53:7 55:55 56:92 65:18 67:18 68:48 71:7 95:7 101:11 113:51 122:48 133:85 146:59 151:74 158:48 159:44 176:7 190:92 205:62 207:25 224:25 229:51"
       ],
       [
        11,
        0,
        "100 0:45 1:15 3:10 5:30 7:20 11:15 12:55 19:70 20:15 24:75 34:15 35:10 37:5 48:20 50:10 51:5 56:100 61:5 65:55 83:15 113:70 133:90 140:30 141:10 146:40 151:25 158:30 159:70 190:85 205:15 207:70 229:70"
       ]
      ]
     ],
     [
      28,
      0,
      [
       [
        34,
        0,
        "100 1:78 3:8 5:10 6:42 11:14 12:7 19:21 35:66 44:3 49:45 50:24 52:21 54:1 55:33 56:94 64:3 65:66 67:31 68:3 95:12 122:33 133:75 146:29 151:33 157:8 159:87 176:5 189:91 205:33 207:66 223:64 229:54"
       ],
       [
        17,
        0,
        "100 1:50 5:45 13:50 20:50 35:30 48:10 50:50 51:50 55:5 56:100 65:95 67:15 68:55 74:25 95:50 122:70 133:50 140:5 141:15 144:5 145:20 151:70 153:30 157:50 159:50 190:100 224:5 229:40"
       ],
       [
        33,
        0,
        "100 0:30 1:65 5:13 6:24 12:34 19:21 20:13 49:34 50:34 52:34 55:25 56:100 65:44 67:40 68:29 95:34 113:56 122:44 133:65 151:69 156:6 157:41 158:2 159:56 190:93 193:6 205:56 207:30 213:30 227:16 229:30"
       ],
       [
        1,
        0,
        "100 0:50 5:36 6:28 19:28 20:50 50:39 51:21 52:7 56:100 65:50 67:21 68:28 95:39 99:10 101:50 113:28 122:71 133:60 145:31 146:28 151:50 157:39 159:60 190:100 207:50 223:34 224:2 225:13 229:42"
       ]
      ]
     ],
     [
      11,
      0,
      [
       [
        34,
        0,
        "100 0:8 1:41 3:34 5:33 6:23 7:52 12:58 19:50 21:8 24:23 36:39 50:26 54:25 55:50 56:49 61:23 64:17 65:41 114:13 122:47 130:6 133:58 140:15 141:2 146:17 151:51 155:8 157:58 159:41 176:50 189:41 205:43 207:48 229:60"
       ],
       [
        17,
        0,
        "100 1:28 5:57 6:14 7:42 12:42 13:28 20:28 21:42 24:42 26:14 37:42 48:57 51:14 55:42 56:57 65:57 95:14 113:14 122:42 133:85 140:42 151:57 153:28 157:57 159:42 176:42 190:57 191:42 229:42"
       ],
       [
        33,
        0,
        "100 1:50 5:50 6:50 7:50 12:50 19:50 24:50 34:50 48:50 55:50 56:100 65:50 113:50 133:100 151:50 157:50 159:50 190:50 191:50 205:50 207:50 229:50"
       ],
       [
        1,
        0,
        "100 0:39 5:57 6:32 7:28 19:92 20:7 24:71 35:39 48:7 50:21 52:28 54:7 56:92 65:60 95:28 113:32 114:28 133:71 140:25 145:3 146:39 151:21 154:7 157:64 159:35 176:7 190:92 191:7 205:14 207:78 227:35 229:7"
       ]
      ]
     ]
    ]
   ],
   [
    28,
    [
     [
      34,
      0,
      [
       [
        22,
        0,
        "100 0:50 1:37 2:50 3:12 5:12 6:37 11:12 12:50 28:12 32:25 35:50 49:50 50:50 51:12 56:75 65:50 67:87 68:12 99:50 122:50 133:37 140:50 157:12 159:87 175:12 189:87 207:100 252:12"
       ],
       [
        36,
        0,
        "100 0:12 1:50 2:50 6:12 11:25 12:25 28:37 32:12 35:50 49:50 50:50 51:62 55:25 56:50 64:37 65:62 67:50 68:37 95:50 122:50 151:37 158:50 176:12 189:50 194:50 205:37 207:62 223:12 229:50"
       ],
       [
        33,
        0,
        "100 0:37 1:49 2:50 4:15 6:35 12:45 13:5 28:33 50:50 52:13 54:18 55:24 56:50 59:15 64:30 65:37 67:60 68:39 95:18 99:26 101:5 122:100 133:30 145:33 151:62 159:81 189:66 194:18 205:56 207:37 227:15 229:9"
       ],
       [
        11,
        0,
        "100 0:20 1:56 2:43 3:17 4:10 5:25 6:35 11:41 12:2 28:23 32:23 49:33 50:66 51:61 55:58 56:51 64:25 65:20 95:25 113:33 122:66 133:12 151:79 157:5 159:74 176:15 189:61 194:20 205:79 207:20 227:30 229:33"
       ]
      ]
     ],
     [
      17,
      0,
      [
       [
        22,
        0,
        "100 0:12 1:27 2:44 5:58 6:12 13:72 20:27 28:18 32:36 35:54 37:33 50:33 51:15 55:17 56:63 65:70 67:25 68:41 95:21 99:50 113:12 133:33 140:29 144:66 153:29 157:58 159:41 176:17 190:63 191:36 202:33 229:16"
       ],
       [
        36,
        0,
        "100 1:45 2:45 11:16 13:37 20:8 28:16 32:37 50:100 51:62 55:16 56:46 57:22 64:15 65:83 67:58 68:41 95:54 122:100 139:16 151:100 157:84 158:15 177:13 190:83 191:16 227:41"
       ],
       [
        33,
        0,
        "100 1:18 2:74 5:38 6:29 11:11 13:70 20:6 28:25 49:5 50:90 53:3 55:23 56:74 59:3 64:25 65:76 67:55 68:44 95:16 98:55 99:9 113:5 122:94 133:9 139:19 151:100 157:38 159:61 190:74 191:22 227:5"
       ],
       [
        11,
        0,
        "100 1:43 2:43 4:6 5:53 11:6 13:50 20:12 28:21 32:28 50:75 51:50 55:59 56:71 65:40 95:31 99:25 122:100 133:25 139:37 140:21 145:25 151:100 153:21 157:53 159:46 190:78 191:21 227:40"
       ]
      ]
     ],
     [
      33,
      0,
      [
       [
        21,
        0,
        "100 1:50 2:50 4:50 6:25 12:25 13:25 35:25 50:75 52:25 55:75 56:50 64:50 65:25 67:25 68:50 95:25 101:25 113:75 133:25 151:75 157:25 159:75 190:100 205:50 207:25 213:25 227:25"
       ],
       [
        42,
        0,
        "100 1:46 2:54 4:46 6:10 11:6 12:4 13:44 34:44 49:44 50:54 52:42 53:2 54:42 55:60 56:54 59:2 64:4 65:40 67:32 68:68 98:2 99:4 101:46 102:2 121:56 133:46 151:56 157:42 159:58 190:56 191:42 205:12 207:42 227:22"
       ],
       [
        17,
        0,
        "100 1:18 2:74 5:38 6:29 11:11 13:70 20:6 28:25 49:5 50:90 53:3 55:23 56:74 59:3 64:25 65:76 67:55 68:44 95:16 98:55 99:9 113:5 122:94 133:9 139:19 151:100 157:38 159:61 190:74 191:22 227:5"
       ],
       [
        4,
        0,
        "100 0:30 1:65 5:13 6:24 12:34 19:21 20:13 49:34 50:34 52:34 55:25 56:100 65:44 67:40 68:29 95:34 113:56 122:44 133:65 151:69 156:6 157:41 158:2 159:56 190:93 193:6 205:56 207:30 213:30 227:16 229:30"
       ]
      ]
     ],
     [
      1,
      0,
      [
       [
        22,
        0,
        "100 0:44 2:54 3:8 5:52 6:38 19:40 28:20 32:20 35:50 37:5 50:89 51:61 53:15 56:79 65:55 67:47 68:47 95:37 98:28 99:10 101:15 122:44 140:13 144:10 153:11 157:49 158:3 159:47 189:6 190:72 191:11 202:5 207:84 252:5"
       ],
       [
        36,
        0,
        "100 0:27 2:61 6:22 21:38 28:38 50:95 51:72 53:4 55:50 56:52 57:9 64:9 65:22 67:50 68:27 95:38 98:4 99:4 101:52 122:100 146:4 151:72 157:68 158:27 190:61 191:34 194:4 205:20 207:27 223:22 227:50"
       ],
       [
        33,
        0,
        "100 0:22 2:85 5:47 6:66 20:14 28:14 50:62 52:33 55:35 56:85 65:41 67:50 68:31 71:14 95:14 98:66 101:18 122:100 145:18 147:18 151:77 155:18 157:14 159:52 190:47 191:33 194:18 205:39 207:22 218:4 227:2"
       ],
       [
        11,
        0,
        "100 0:14 2:72 3:1 5:42 6:42 20:27 28:9 32:18 50:100 51:57 53:1 54:14 55:72 56:66 65:12 95:25 98:42 101:29 122:100 151:85 157:57 159:42 176:24 190:66 191:31 205:55 207:14 227:57"
       ]
      ]
     ]
    ]
   ],
   [
    0,
    "100 2:100 6:33 7:66 12:55 14:11 26:100 28:100 30:55 32:44 37:77 47:33 61:100 63:11 65:100 67:88 68:44 69:100 113:22 151:22 157:66 159:33 203:11 218:22 220:66 224:55 229:11"
   ]
  ]
 ]
]

# In order: sparse boundaries, odd N, even N. Denominator, weights, dual.
PROFILES = [
    ( 9 , [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 5, 5, 3, 5, 5, 3, 3, 3, 3, 3, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 5, 2, 3, 2, 3, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 1, 1, 3, 1, 1, 3, 1, 1, 3, 1, 1, 3, 1, 1, 3, 1, 1] , [
         ([19, 92, 9, 1, 5], 122323400935, 2777022966261) ,
         ([6, 0, 0, 1, 0], 12689982772225, 16662137797566) ,
         ([25, 82, 9, 1, 3], 1648935873778, 8331068898783) ,
         ([3, 0, 0, 5, 0], 1311536574315, 1851348644174) ,
         ([19, 144, 17, 1, 3], 935607852361, 16662137797566) ,
         ([33, 144, 11, 3, 2], 95748399700, 2777022966261) ,
         ([6, 0, 0, 4, 0], 3972155025341, 16662137797566) ,
         ([25, 82, 9, 4, 5], 1615112785307, 16662137797566) ,
         ([10, 0, 0, 2, 0], 3596247111931, 5554045932522) ,
         ([14, 144, 17, 0, 5], 8384540843, 5554045932522) ,
         ([26, 165, 8, 1, 2], 9945566537, 108902861422) ,
         ([20, 91, 9, 1, 0], 4451098583569, 16662137797566) ,
         ([40, 72, 9, 1, 2], 2988128774392, 8331068898783) ,
         ([43, 0, 1, 1, 0], 3028010619341, 5554045932522) ,
         ([60, 0, 0, 3, 0], 4418568427411, 16662137797566) ,
         ([38, 73, 9, 1, 0], 1319034946774, 8331068898783) ,
         ([39, 62, 12, 0, 5], 7370819319125, 16662137797566) ,
         ([50, 71, 9, 3, 4], 1058790916469, 5554045932522) ,
         ([38, 73, 9, 4, 5], 172433498251, 326708584266) ,
         ([45, 0, 1, 1, 0], 2971613007494, 8331068898783) ,
         ([8, 67, 16, 1, 2], 728531700167, 5554045932522) ,
         ([13, 0, 0, 5, 0], 12593144053561, 16662137797566) ,
         ([28, 62, 4, 5, 2], 2223929659771, 16662137797566) ,
         ([25, 82, 9, 5, 0], 244921013389, 980125752798) ,
         ([38, 73, 9, 2, 3], 3414211687156, 8331068898783) ,
         ([30, 81, 9, 1, 2], 418123399573, 1851348644174) ,
         ([27, 72, 16, 3, 4], 3627245667653, 5554045932522) ,
         ([47, 0, 0, 3, 0], 4533598310374, 8331068898783) ,
         ([38, 73, 9, 5, 0], 316831636747, 1851348644174) ,
         ([55, 0, 0, 4, 0], 1104902328277, 5554045932522) ,
         ([60, 0, 0, 0, 0], 12243569370155, 16662137797566) ,
         ([57, 0, 0, 1, 0], 857382241663, 1851348644174) ,
         ([46, 70, 9, 0, 1], 1532542142449, 8331068898783) ,
         ([26, 80, 9, 2, 1], 2489806005301, 16662137797566) ,
         ([33, 66, 10, 2, 3], 1636372878263, 8331068898783) ,
         ([33, 76, 9, 0, 1], 712373367113, 1851348644174) ,
         ([40, 72, 9, 4, 3], 3063223821296, 8331068898783) ,
         ([30, 81, 9, 3, 2], 928566471929, 16662137797566) ,
         ([30, 91, 9, 2, 1], 3707396832731, 8331068898783) ,
         ([54, 0, 0, 3, 0], 12243569370155, 16662137797566) ,
         ([19, 143, 17, 1, 0], 1782786656879, 5554045932522) ,
         ([26, 165, 8, 0, 5], 122323400935, 2777022966261) ,
         ([18, 62, 4, 1, 0], 5193130985389, 16662137797566) ,
         ([60, 0, 0, 5, 0], 1648935873778, 8331068898783) ,
         ([44, 0, 1, 5, 0], 1579768756066, 8331068898783) ,
         ([24, 67, 16, 5, 4], 3204170690030, 8331068898783) ,
         ([6, 0, 0, 0, 0], 66824997955, 1960251505596) ,
         ([39, 82, 9, 0, 1], 613450720657, 5554045932522) ,
         ([28, 72, 10, 5, 4], 2951972788523, 16662137797566) ,
         ([27, 63, 4, 2, 3], 2433766066907, 8331068898783) ,
         ([40, 91, 17, 2, 3], 138500421865, 8331068898783) ,
         ([39, 62, 10, 5, 0], 98744676838, 8331068898783) ,
         ([38, 62, 10, 4, 3], 1741581744173, 16662137797566) ,
         ([47, 0, 0, 4, 0], 15027257873011, 16662137797566) ,
         ([43, 0, 1, 4, 0], 1634879924555, 16662137797566) ,
         ([50, 0, 0, 5, 0], 6751300142717, 8331068898783) ,
         ([35, 91, 17, 1, 0], 3628813558973, 16662137797566) ,
         ([30, 66, 16, 1, 2], 4039741886846, 8331068898783) ,
         ([8, 62, 16, 0, 1], 921263101187, 3702697288348) ,
         ([54, 0, 0, 4, 0], 12977509775765, 16662137797566) ,
         ([43, 0, 1, 2, 0], 11867720360879, 16662137797566) ,
         ([25, 82, 9, 3, 5], 184960518485, 8331068898783) ,
         ([14, 67, 16, 3, 1], 1275713581177, 8331068898783) ,
         ([20, 66, 4, 0, 5], 101735856290, 925674322087) ,
         ([29, 65, 12, 5, 2], 544315704629, 16662137797566) ,
         ([29, 72, 10, 0, 5], 99956730113, 925674322087) ,
         ([20, 101, 9, 5, 5], 990308075, 980125752798) ,
         ([53, 66, 9, 2, 3], 298839217445, 2777022966261) ,
         ([40, 81, 9, 5, 0], 10438642767685, 16662137797566) ,
         ([50, 0, 0, 0, 0], 3797470588409, 8331068898783) ,
         ([45, 0, 1, 2, 0], 1634879924555, 16662137797566) ,
         ([19, 92, 9, 4, 3], 867436626151, 5554045932522) ,
         ([46, 70, 9, 0, 5], 253366508357, 2777022966261) ,
         ([9, 62, 4, 1, 0], 893279962420, 8331068898783) ,
         ([44, 0, 1, 3, 0], 4418568427411, 16662137797566) ,
         ([8, 67, 16, 0, 5], 540782693174, 8331068898783) ,
         ([54, 0, 0, 0, 0], 3684628021801, 16662137797566) ,
         ([20, 101, 9, 4, 5], 545181097220, 2777022966261) ,
         ([14, 154, 17, 3, 2], 23812977443, 980125752798) ,
         ([60, 0, 0, 1, 0], 993966402511, 1851348644174) ,
         ([25, 92, 9, 4, 3], 408980159783, 2777022966261) ,
         ([40, 91, 17, 1, 3], 490999644029, 1851348644174) ,
         ([10, 66, 4, 2, 3], 4987242858383, 16662137797566) ,
         ([8, 62, 4, 5, 0], 539812069859, 1851348644174) ,
         ([38, 73, 9, 5, 2], 186433045993, 5554045932522) ,
         ([29, 156, 8, 5, 5], 184960518485, 8331068898783) ,
         ([50, 0, 0, 2, 0], 1579768756066, 8331068898783) ,
         ([20, 132, 17, 0, 1], 1039606012453, 16662137797566) ,
         ([3, 0, 0, 4, 0], 443076801695, 8331068898783) ,
         ([54, 0, 0, 5, 0], 4418568427411, 16662137797566) ,
         ([25, 82, 9, 2, 3], 37058941039, 326708584266) ,
         ([47, 0, 0, 1, 0], 1634879924555, 16662137797566) ,
         ([57, 0, 0, 2, 0], 4449143604245, 5554045932522) ,
         ([30, 82, 9, 0, 5], 2910260675069, 16662137797566) ,
         ([20, 67, 4, 5, 0], 2026079253365, 8331068898783) ,
         ([55, 0, 0, 5, 0], 993966402511, 1851348644174) ,
         ([19, 72, 16, 3, 2], 507953623228, 8331068898783) ,
         ([18, 72, 16, 0, 1], 2567840502859, 16662137797566) ,
         ([36, 64, 12, 3, 4], 3494503345805, 16662137797566) ,
         ([8, 62, 16, 3, 4], 107522057199, 1851348644174) ,
         ([4, 174, 17, 3, 5], 216145006330, 925674322087) ,
         ([25, 132, 17, 3, 1], 746985547618, 2777022966261) ,
         ([35, 91, 17, 5, 1], 871740602501, 5554045932522) ,
         ([9, 164, 17, 0, 1], 2030037418643, 5554045932522) ,
    ]),
    ( 24 , [8, 8, 9, 8, 9, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 9, 10, 10, 9, 10, 10, 9, 9, 9, 9, 9, 9, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 6, 4, 6, 4, 11, 6, 10, 5, 10, 6, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 7, 4, 4, 7, 4, 4, 7, 4, 4, 7, 4, 4, 7, 3, 4, 7, 4, 3] , [
         ([26, 80, 9, 1, 0], 8904487, 16289644) ,
         ([60, 0, 0, 5, 0], 28835329, 32579288) ,
         ([35, 113, 18, 5, 5], 7605749, 16289644) ,
         ([33, 76, 9, 5, 3], 104889, 1163546) ,
         ([20, 143, 18, 1, 1], 14414293, 16289644) ,
         ([30, 81, 9, 2, 3], 840703, 8144822) ,
         ([8, 67, 16, 1, 2], 2102363, 16289644) ,
         ([54, 0, 0, 3, 0], 12545685, 16289644) ,
         ([10, 71, 4, 3, 1], 77227, 2327092) ,
         ([6, 0, 0, 3, 0], 2003053, 8144822) ,
         ([58, 63, 9, 2, 3], 597879, 16289644) ,
         ([13, 0, 0, 3, 0], 6141769, 8144822) ,
         ([24, 67, 16, 2, 1], 56502, 4072411) ,
         ([33, 76, 9, 4, 3], 466877, 4072411) ,
         ([43, 0, 1, 5, 0], 19403, 8144822) ,
         ([55, 0, 0, 3, 0], 3743959, 32579288) ,
         ([8, 62, 16, 1, 5], 3946111, 8144822) ,
         ([10, 0, 0, 3, 0], 7448435, 16289644) ,
         ([6, 89, 9, 0, 5], 11610883, 48868932) ,
         ([35, 82, 9, 0, 1], 1875351, 16289644) ,
         ([55, 0, 0, 0, 0], 3743959, 32579288) ,
         ([19, 62, 4, 0, 1], 690729, 2327092) ,
         ([4, 62, 4, 1, 0], 6256253, 16289644) ,
         ([44, 0, 1, 2, 0], 3705153, 16289644) ,
         ([39, 82, 9, 2, 3], 1875351, 16289644) ,
         ([23, 174, 8, 0, 5], 52504, 4072411) ,
         ([28, 62, 16, 0, 5], 551345, 4072411) ,
         ([20, 91, 9, 5, 3], 1717455, 8144822) ,
         ([60, 0, 0, 0, 0], 28835329, 32579288) ,
         ([57, 0, 0, 1, 0], 28835329, 32579288) ,
         ([38, 73, 9, 1, 4], 17596, 581773) ,
         ([50, 0, 0, 5, 0], 3705153, 16289644) ,
         ([25, 82, 9, 5, 3], 6598481, 16289644) ,
         ([8, 77, 16, 5, 4], 32063, 16289644) ,
         ([54, 0, 0, 1, 0], 3743959, 32579288) ,
         ([50, 0, 0, 4, 0], 12545685, 16289644) ,
         ([8, 67, 16, 5, 4], 1966010, 4072411) ,
         ([6, 89, 9, 4, 5], 11610883, 24434466) ,
         ([45, 0, 1, 5, 0], 12545685, 16289644) ,
         ([8, 62, 16, 3, 4], 819855, 16289644) ,
         ([23, 174, 8, 3, 1], 504849, 2327092) ,
         ([3, 0, 0, 0, 0], 1091267, 97737864) ,
         ([26, 80, 9, 1, 3], 249208, 4072411) ,
         ([4, 67, 16, 0, 5], 12945, 32579288) ,
         ([60, 0, 0, 4, 0], 3743959, 32579288) ,
         ([20, 143, 18, 2, 5], 3605534, 4072411) ,
         ([35, 82, 9, 5, 0], 2076779, 16289644) ,
         ([47, 0, 0, 2, 0], 12584491, 16289644) ,
         ([35, 113, 18, 1, 1], 4736121, 16289644) ,
         ([47, 0, 0, 1, 0], 3743959, 16289644) ,
         ([40, 72, 9, 3, 4], 41373, 1163546) ,
         ([54, 0, 0, 2, 0], 26747633, 32579288) ,
         ([30, 81, 9, 5, 4], 8023983, 16289644) ,
         ([35, 91, 17, 0, 5], 275879, 2327092) ,
         ([9, 67, 4, 0, 1], 1428409, 8144822) ,
         ([54, 0, 0, 4, 0], 5831655, 32579288) ,
         ([30, 81, 9, 1, 2], 2507195, 8144822) ,
         ([29, 82, 9, 5, 0], 416795, 4072411) ,
         ([40, 72, 9, 5, 4], 251196, 4072411) ,
         ([24, 67, 16, 4, 5], 546375, 4072411) ,
         ([19, 62, 16, 2, 1], 309049, 16289644) ,
         ([18, 72, 16, 1, 2], 19403, 8144822) ,
         ([33, 76, 9, 0, 1], 210383, 16289644) ,
         ([12, 77, 16, 5, 4], 309049, 16289644) ,
         ([28, 62, 16, 1, 2], 1326919, 16289644) ,
         ([50, 0, 0, 3, 0], 12584491, 16289644) ,
         ([6, 89, 9, 2, 1], 8125419, 16289644) ,
         ([47, 0, 0, 0, 0], 3705153, 16289644) ,
         ([39, 84, 17, 1, 3], 215541, 16289644) ,
         ([15, 153, 18, 1, 1], 1836545, 16289644) ,
         ([33, 76, 9, 0, 5], 1753251, 2327092) ,
         ([15, 153, 18, 5, 5], 12545685, 16289644) ,
         ([43, 0, 1, 0, 0], 2210133, 4072411) ,
         ([6, 89, 9, 4, 1], 1270909, 48868932) ,
         ([58, 63, 9, 4, 3], 1877060, 4072411) ,
         ([15, 153, 18, 2, 5], 222637, 2327092) ,
         ([10, 163, 18, 5, 5], 3743959, 16289644) ,
         ([10, 66, 4, 3, 2], 3474659, 16289644) ,
         ([29, 82, 9, 1, 3], 11754, 4072411) ,
         ([15, 153, 18, 4, 1], 12545685, 16289644) ,
         ([30, 81, 9, 3, 4], 2653633, 8144822) ,
         ([40, 81, 9, 1, 2], 5422647, 8144822) ,
         ([30, 82, 9, 0, 1], 795355, 8144822) ,
         ([58, 63, 9, 2, 1], 445969, 16289644) ,
         ([5, 173, 18, 1, 1], 19403, 8144822) ,
         ([54, 0, 0, 5, 0], 3743959, 32579288) ,
         ([33, 76, 9, 3, 2], 175613, 16289644) ,
         ([8, 77, 16, 0, 5], 135557, 4072411) ,
         ([57, 0, 0, 2, 0], 3743959, 32579288) ,
         ([44, 0, 1, 1, 0], 12545685, 16289644) ,
         ([6, 89, 9, 0, 1], 12823583, 48868932) ,
         ([58, 63, 9, 4, 5], 3993597, 16289644) ,
         ([43, 0, 1, 3, 0], 3705153, 16289644) ,
         ([60, 0, 0, 3, 0], 3743959, 32579288) ,
         ([43, 0, 1, 4, 0], 3743959, 16289644) ,
         ([5, 173, 18, 4, 1], 8125419, 16289644) ,
         ([4, 62, 4, 5, 3], 332113, 1163546) ,
         ([40, 81, 9, 5, 0], 2066943, 8144822) ,
         ([4, 77, 16, 0, 1], 2096835, 8144822) ,
         ([37, 0, 1, 3, 0], 3251271, 16289644) ,
    ]),
    ( 81 , [27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 30, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 30, 36, 30, 30, 36, 30, 30, 42, 30, 42, 30, 42, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 17, 15, 15, 21, 16, 39, 20, 33, 18, 39, 19, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 24, 12, 12, 12, 12, 12, 24, 12, 18, 12, 18, 15, 24, 9, 18, 12, 18, 9] , [
         ([3, 0, 0, 0, 0], 6132349, 84047274) ,
         ([26, 80, 9, 4, 5], 819905, 4669293) ,
         ([20, 91, 9, 2, 3], 682588, 4669293) ,
         ([26, 80, 9, 3, 4], 600523, 4669293) ,
         ([13, 0, 0, 4, 0], 11774, 1556431) ,
         ([9, 62, 16, 5, 4], 627144, 1556431) ,
         ([6, 0, 0, 4, 0], 1224902, 4669293) ,
         ([19, 82, 19, 4, 1], 635830, 1556431) ,
         ([30, 81, 9, 5, 4], 640927, 1556431) ,
         ([6, 0, 0, 3, 0], 245291, 4669293) ,
         ([50, 0, 0, 1, 0], 920601, 1556431) ,
         ([40, 72, 9, 2, 1], 1803838, 4669293) ,
         ([30, 81, 9, 4, 3], 718732, 1556431) ,
         ([3, 0, 0, 4, 0], 682588, 4669293) ,
         ([50, 0, 0, 2, 0], 920601, 1556431) ,
         ([33, 144, 11, 1, 4], 141793, 1556431) ,
         ([20, 143, 18, 1, 4], 889007, 4669293) ,
         ([14, 62, 4, 3, 1], 533285, 4669293) ,
         ([14, 67, 16, 3, 5], 241272, 1556431) ,
         ([33, 144, 11, 3, 4], 361809, 1556431) ,
         ([30, 81, 9, 3, 1], 21536, 1556431) ,
         ([26, 80, 9, 1, 0], 92186, 4669293) ,
         ([38, 73, 9, 5, 0], 1738573, 4669293) ,
         ([8, 62, 4, 2, 3], 171725, 4669293) ,
         ([35, 91, 17, 4, 3], 413788, 1556431) ,
         ([47, 0, 0, 3, 0], 3359531, 4669293) ,
         ([9, 87, 19, 4, 1], 920601, 1556431) ,
         ([15, 153, 18, 1, 4], 3780286, 4669293) ,
         ([60, 0, 0, 0, 0], 3359531, 4669293) ,
         ([9, 62, 16, 3, 5], 1411532, 4669293) ,
         ([24, 67, 16, 1, 5], 847400, 4669293) ,
         ([54, 0, 0, 1, 0], 1025671, 4669293) ,
         ([40, 103, 18, 1, 4], 961063, 4669293) ,
         ([40, 81, 9, 0, 1], 2800847, 4669293) ,
         ([30, 91, 9, 2, 3], 853685, 4669293) ,
         ([57, 0, 0, 5, 0], 1025671, 4669293) ,
         ([60, 0, 0, 3, 0], 1025671, 4669293) ,
         ([43, 0, 1, 1, 0], 635830, 1556431) ,
         ([8, 62, 16, 3, 4], 1036064, 4669293) ,
         ([40, 81, 9, 1, 2], 708244, 4669293) ,
         ([39, 62, 12, 2, 1], 174957, 1556431) ,
         ([43, 0, 1, 0, 0], 1803100, 4669293) ,
         ([8, 62, 4, 1, 0], 1369319, 4669293) ,
         ([30, 81, 9, 5, 3], 94697, 1556431) ,
         ([30, 81, 9, 3, 2], 116521, 1556431) ,
         ([30, 81, 9, 0, 5], 1454941, 4669293) ,
         ([6, 89, 9, 2, 5], 635830, 1556431) ,
         ([40, 81, 9, 4, 5], 380560, 4669293) ,
         ([4, 174, 17, 0, 1], 111628, 1556431) ,
         ([38, 0, 1, 3, 0], 597728, 4669293) ,
         ([47, 0, 0, 4, 0], 635830, 1556431) ,
         ([5, 173, 18, 1, 4], 635830, 1556431) ,
         ([50, 0, 0, 5, 0], 635830, 1556431) ,
         ([4, 174, 17, 0, 5], 2108210, 14007879) ,
         ([30, 123, 18, 5, 2], 1309762, 4669293) ,
         ([54, 0, 0, 4, 0], 3359531, 4669293) ,
         ([57, 0, 0, 3, 0], 94697, 1556431) ,
         ([50, 0, 0, 0, 0], 1309762, 4669293) ,
         ([43, 0, 1, 5, 0], 920601, 1556431) ,
         ([40, 81, 9, 1, 0], 1797178, 4669293) ,
         ([20, 143, 18, 5, 2], 2976101, 4669293) ,
         ([6, 0, 0, 0, 0], 592937, 3112862) ,
         ([40, 81, 9, 5, 4], 1178923, 4669293) ,
         ([20, 91, 9, 4, 3], 606796, 1556431) ,
         ([4, 67, 16, 5, 1], 1027630, 4669293) ,
         ([4, 62, 4, 1, 5], 958703, 4669293) ,
         ([8, 62, 4, 3, 5], 556117, 4669293) ,
         ([30, 123, 18, 1, 4], 1803100, 4669293) ,
         ([55, 0, 0, 3, 0], 3359531, 4669293) ,
         ([40, 81, 9, 1, 3], 259143, 1556431) ,
         ([30, 81, 9, 1, 2], 1926607, 4669293) ,
         ([29, 62, 16, 5, 1], 178124, 4669293) ,
         ([10, 0, 0, 3, 0], 1420289, 4669293) ,
         ([9, 67, 4, 1, 3], 433781, 4669293) ,
         ([15, 153, 18, 5, 2], 1693192, 4669293) ,
         ([33, 144, 11, 5, 2], 242042, 1556431) ,
         ([40, 72, 9, 2, 3], 483859, 1556431) ,
         ([44, 0, 1, 2, 0], 635830, 1556431) ,
         ([13, 0, 0, 3, 0], 2986138, 4669293) ,
         ([19, 82, 19, 2, 5], 920601, 1556431) ,
         ([54, 0, 0, 0, 0], 1309762, 4669293) ,
         ([4, 62, 4, 5, 3], 854138, 4669293) ,
         ([10, 0, 0, 5, 0], 302031, 1556431) ,
         ([54, 0, 0, 5, 0], 3643622, 4669293) ,
         ([35, 82, 9, 4, 3], 23756, 1556431) ,
         ([40, 72, 9, 0, 5], 1833124, 4669293) ,
         ([57, 0, 0, 2, 0], 2866193, 4669293) ,
         ([23, 174, 8, 3, 1], 442739, 1556431) ,
         ([19, 62, 4, 3, 2], 180763, 4669293) ,
         ([35, 113, 18, 5, 2], 1025671, 4669293) ,
         ([60, 0, 0, 1, 0], 3643622, 4669293) ,
         ([45, 0, 1, 4, 0], 920601, 1556431) ,
         ([30, 91, 9, 5, 0], 176969, 1556431) ,
         ([23, 174, 8, 0, 5], 228214, 4669293) ,
         ([30, 81, 9, 5, 0], 147876, 1556431) ,
         ([45, 0, 1, 3, 0], 1309762, 4669293) ,
    ]),
]
SHAPES = (((0, 0, 0), (10, 20, 30)), ((0, 0, 0), (10, 20, 30, 40)), ((3, 3, 1), (1, 10, 11, 12, 22)), ((-1, 1, -1), (1, 2, 10, 11, 12)), ((2, 1, 1), (1, 10, 11, 12, 22)), ((3, 1, 1), (1, 10, 11, 21)), ((-1, 1, -1), (1, 10, 11, 21)), ((-1, 1, -1), (1, 10, 11, 20, 21)), ((-1, 1, -1), (1, 10, 20, 30)), ((5, 3, 1), (1, 10, 11, 21)), ((5, 3, 1), (1, 10, 11, 12, 21)), ((-1, 1, -1), (1, 10, 11, 20, 30)), ((5, 2, 1), (1, 10, 11, 21, 31)), ((3, 1, 1), (1, 10, 11, 21, 22)), ((5, 2, 1), (1, 10, 11, 20, 21)), ((3, 3, 1), (1, 2, 10, 11, 12)), ((2, 2, 1), (1, 2, 10, 11, 12)), ((5, 1, 1), (1, 10, 11, 20, 21)), ((-1, 1, -1), (1, 10, 11, 20)), ((-1, 1, -1), (1, 10, 11, 2)))

# The four-field descriptors here are synchronized triples.
GAPS = [
    [
         ([6, 0, 0, 1, 0], 180056530355, 563023858926) ,
         ([10, 72, 17, 0, 5], 11587112516, 281511929463) ,
         ([5, 0, 0, 5, 0], 104277922808, 281511929463) ,
         ([21, 0, 1, 5, 0], 1, 2) ,
         ([7, 34, 16, 2, 1], 13705890830, 93837309821) ,
         ([8, 0, 0, 4, 0], 57588321301, 563023858926) ,
         ([19, 32, 12, 3, 2], 4066555203, 93837309821) ,
         ([2, 88, 17, 0, 5], 20578643105, 187674619642) ,
         ([30, 0, 0, 4, 0], 1, 2) ,
         ([19, 32, 10, 0, 5], 7255614182, 93837309821) ,
         ([12, 33, 4, 4, 3], 33616722683, 563023858926) ,
         ([20, 41, 9, 0, 1], 31346406869, 563023858926) ,
         ([5, 33, 4, 5, 3], 15095306425, 281511929463) ,
         ([15, 41, 9, 3, 4], 24804560308, 281511929463) ,
         ([9, 32, 16, 0, 1], 11389265299, 187674619642) ,
         ([10, 46, 9, 4, 3], 11055902905, 563023858926) ,
         ([12, 43, 9, 0, 1], 20039675893, 281511929463) ,
         ([9, 32, 4, 5, 0], 34972469111, 563023858926) ,
         ([24, 0, 0, 1, 0], 1, 2) ,
         ([16, 75, 11, 1, 1], 71515235707, 563023858926) ,
         ([18, 38, 9, 4, 5], 46725180293, 281511929463) ,
         ([0, [23, 0, 1, 1, 0, 20, 49, 5, 1, 2, 23, 49, 7, 1, 2], 13, 1], 135931509992, 281511929463) ,
         ([12, 34, 16, 5, 4], 47373477065, 281511929463) ,
         ([15, 36, 10, 1, 2], 19896518029, 93837309821) ,
         ([13, 41, 9, 5, 4], 8106704767, 281511929463) ,
         ([8, 32, 4, 4, 3], 1437286547, 187674619642) ,
         ([7, 78, 17, 3, 2], 21077996597, 281511929463) ,
         ([3, 37, 4, 4, 3], 4284935906, 93837309821) ,
         ([15, 46, 9, 2, 3], 20148897973, 281511929463) ,
         ([19, 32, 10, 5, 0], 42802055381, 281511929463) ,
         ([3, 32, 16, 1, 5], 15807056431, 281511929463) ,
         ([10, 46, 9, 1, 0], 81843022715, 563023858926) ,
         ([7, 34, 16, 3, 4], 33185020294, 281511929463) ,
         ([15, 46, 9, 1, 0], 19236056144, 93837309821) ,
         ([27, 0, 0, 3, 0], 1, 2) ,
         ([10, 47, 9, 0, 5], 22272399743, 187674619642) ,
         ([15, 41, 9, 5, 0], 42742193299, 187674619642) ,
         ([23, 0, 1, 4, 0], 1, 2) ,
         ([5, 0, 0, 4, 0], 66425528161, 187674619642) ,
         ([3, 0, 0, 0, 0], 23826628324, 281511929463) ,
         ([9, 32, 16, 3, 5], 32001085160, 281511929463) ,
         ([25, 0, 0, 2, 0], 1, 2) ,
         ([20, 46, 17, 4, 3], 34372717333, 563023858926) ,
         ([16, 75, 11, 3, 4], 38528033945, 281511929463) ,
         ([11, 32, 4, 5, 0], 99354427, 1321652251) ,
         ([9, 32, 4, 1, 3], 6123183452, 281511929463) ,
         ([20, 37, 9, 1, 0], 64416274285, 563023858926) ,
         ([6, 32, 4, 5, 0], 102033943, 563023858926) ,
         ([17, 43, 9, 4, 3], 318820645, 93837309821) ,
         ([12, 43, 9, 4, 5], 27952020391, 187674619642) ,
         ([20, 41, 9, 5, 0], 51990739849, 563023858926) ,
         ([8, 32, 16, 5, 4], 112409365885, 563023858926) ,
         ([16, 40, 9, 2, 1], 14665349695, 93837309821) ,
         ([25, 0, 0, 3, 0], 1, 2) ,
         ([9, 37, 16, 5, 4], 67511522417, 563023858926) ,
         ([12, 33, 4, 1, 0], 9838148993, 563023858926) ,
         ([14, 37, 10, 2, 3], 30578801581, 281511929463) ,
         ([2, 0, 0, 5, 0], 14255156999, 187674619642) ,
         ([0, [23, 0, 1, 1, 0, 20, 49, 5, 1, 2, 23, 49, 7, 1, 2], 59, -1], 145580419471, 281511929463) ,
         ([28, 0, 0, 1, 0], 1, 2) ,
         ([29, 0, 0, 0, 0], 1, 2) ,
         ([23, 36, 9, 0, 5], 40802064813, 187674619642) ,
         ([18, 46, 17, 5, 0], 3992784430, 281511929463) ,
         ([10, 46, 9, 5, 0], 22172179369, 187674619642) ,
         ([2, 88, 17, 0, 1], 53883530281, 844535788389) ,
         ([27, 0, 0, 2, 0], 1, 2) ,
         ([2, 47, 9, 0, 1], 20783982845, 1689071576778) ,
         ([16, 40, 9, 0, 5], 28922937153, 187674619642) ,
         ([12, 82, 8, 3, 2], 7782321077, 187674619642) ,
         ([15, 36, 10, 4, 3], 164039145607, 563023858926) ,
         ([1, 0, 0, 1, 0], 249897816601, 563023858926) ,
         ([2, 34, 16, 4, 5], 4586752849, 187674619642) ,
         ([18, 32, 10, 4, 5], 2065169401, 187674619642) ,
         ([10, 46, 9, 0, 1], 926062627, 8403341178) ,
         ([30, 0, 0, 5, 0], 1, 2) ,
         ([2, 88, 17, 3, 2], 15807056431, 281511929463) ,
         ([5, 39, 16, 2, 1], 15807056431, 281511929463) ,
         ([25, 36, 9, 0, 1], 22806662525, 187674619642) ,
         ([13, 41, 9, 1, 0], 18439167716, 281511929463) ,
         ([19, 32, 12, 0, 1], 481038811, 2801113726) ,
         ([23, 46, 17, 0, 5], 9750462917, 563023858926) ,
         ([6, 32, 4, 3, 2], 33109127182, 281511929463) ,
         ([10, 41, 15, 1, 2], 7366009489, 563023858926) ,
    ],
    [
         ([16, 40, 9, 0, 5], 13, 706) ,
         ([13, 32, 16, 1, 4], 421, 5648) ,
         ([5, 0, 0, 3, 0], 47, 353) ,
         ([0, [22, 25, 4, 1, 1, 22, 47, 5, 1, 2, 25, 44, 5, 1, 2], 29, 1], 1173, 2824) ,
         ([4, 32, 16, 5, 2], 31, 706) ,
         ([10, 73, 18, 5, 5], 1375, 5648) ,
         ([6, 0, 0, 3, 0], 118, 353) ,
         ([3, 32, 16, 0, 1], 471, 5648) ,
         ([16, 75, 11, 3, 4], 307, 5648) ,
         ([3, 0, 0, 3, 0], 775, 5648) ,
         ([21, 0, 1, 5, 0], 91, 706) ,
         ([22, 0, 1, 4, 0], 145, 5648) ,
         ([13, 41, 9, 5, 3], 815, 11296) ,
         ([2, 46, 9, 0, 5], 8, 353) ,
         ([16, 40, 9, 0, 1], 21, 706) ,
         ([18, 38, 9, 5, 4], 1649, 5648) ,
         ([29, 0, 0, 0, 0], 4959, 22592) ,
         ([20, 41, 9, 3, 4], 69, 1412) ,
         ([30, 0, 0, 1, 0], 4959, 22592) ,
         ([18, 46, 17, 0, 5], 729, 2824) ,
         ([25, 0, 0, 4, 0], 331, 5648) ,
         ([13, 41, 9, 2, 3], 523, 5648) ,
         ([17, 72, 11, 3, 2], 1, 16) ,
         ([24, 0, 0, 1, 0], 421, 5648) ,
         ([28, 0, 0, 3, 0], 4959, 22592) ,
         ([5, 83, 18, 4, 1], 511, 2824) ,
         ([25, 0, 0, 2, 0], 2493, 5648) ,
         ([13, 32, 16, 5, 4], 899, 5648) ,
         ([15, 41, 9, 1, 0], 93, 5648) ,
         ([2, 34, 16, 5, 4], 47, 353) ,
         ([2, 34, 16, 0, 1], 77, 5648) ,
         ([2, 89, 18, 5, 5], 1449, 5648) ,
         ([13, 41, 9, 4, 1], 365, 2824) ,
         ([27, 0, 0, 2, 0], 4959, 22592) ,
         ([15, 42, 9, 2, 3], 155, 1412) ,
         ([4, 32, 4, 5, 0], 117, 5648) ,
         ([6, 32, 4, 1, 4], 29, 5648) ,
         ([7, 79, 18, 2, 5], 467, 5648) ,
         ([27, 0, 0, 0, 0], 6337, 22592) ,
         ([28, 0, 0, 4, 0], 3329, 22592) ,
         ([2, 46, 9, 0, 1], 289, 2824) ,
         ([10, 73, 18, 4, 1], 10, 353) ,
         ([30, 0, 0, 3, 0], 6337, 22592) ,
         ([7, 79, 18, 4, 1], 1651, 5648) ,
         ([13, 41, 9, 4, 3], 161, 2824) ,
         ([1, 32, 4, 1, 1], 89, 1412) ,
         ([8, 32, 16, 5, 4], 197, 5648) ,
         ([15, 41, 9, 1, 2], 659, 5648) ,
         ([3, 35, 4, 0, 1], 507, 5648) ,
         ([15, 46, 9, 5, 0], 63, 1412) ,
         ([25, 0, 0, 3, 0], 259, 706) ,
         ([3, 32, 16, 0, 5], 595, 5648) ,
         ([3, 32, 4, 3, 5], 595, 2824) ,
         ([25, 0, 0, 5, 0], 331, 5648) ,
         ([15, 42, 9, 5, 0], 429, 2824) ,
         ([1, 32, 4, 5, 5], 129, 2824) ,
         ([4, [24, 0, 1, 1, 0, 21, 24, 4, 1, 1, 21, 48, 5, 1, 2], 59, 1], 69, 706) ,
         ([2, 46, 9, 2, 5], 71, 2824) ,
         ([12, 82, 8, 3, 2], 49, 11296) ,
         ([14, 42, 9, 4, 3], 1305, 5648) ,
         ([27, 0, 0, 5, 0], 4959, 22592) ,
         ([8, 32, 16, 1, 2], 515, 2824) ,
         ([10, 46, 9, 0, 5], 73, 1412) ,
         ([5, 44, 19, 1, 4], 899, 5648) ,
         ([29, 0, 0, 5, 0], 6337, 22592) ,
         ([5, 83, 18, 1, 1], 3, 16) ,
         ([2, 46, 9, 2, 1], 1669, 5648) ,
         ([4, 32, 16, 3, 4], 107, 5648) ,
         ([9, 32, 4, 5, 0], 79, 5648) ,
         ([13, 41, 9, 1, 3], 689, 11296) ,
         ([5, 83, 18, 2, 5], 1013, 5648) ,
         ([6, 32, 4, 3, 4], 161, 5648) ,
         ([9, 32, 4, 0, 5], 69, 5648) ,
         ([13, 41, 9, 0, 1], 359, 5648) ,
         ([9, 42, 19, 5, 2], 1173, 5648) ,
         ([20, 37, 9, 0, 5], 547, 2824) ,
         ([30, 0, 0, 4, 0], 6337, 22592) ,
         ([4, 32, 4, 1, 0], 255, 2824) ,
         ([2, 46, 9, 4, 5], 1, 16) ,
         ([0, [22, 25, 4, 1, 1, 22, 47, 5, 1, 2, 25, 44, 5, 1, 2], 29, -1], 899, 2824) ,
         ([14, 42, 9, 0, 1], 577, 5648) ,
         ([21, 0, 1, 3, 0], 47, 353) ,
         ([15, 63, 18, 1, 1], 689, 11296) ,
         ([30, 0, 0, 2, 0], 4959, 22592) ,
         ([15, 42, 9, 2, 5], 15, 2824) ,
         ([20, 37, 9, 1, 2], 119, 1412) ,
         ([24, 0, 0, 0, 0], 47, 353) ,
         ([12, 82, 8, 3, 4], 1087, 11296) ,
         ([10, 73, 18, 2, 5], 69, 1412) ,
         ([24, 0, 0, 4, 0], 259, 706) ,
         ([18, 38, 9, 1, 2], 129, 1412) ,
         ([15, 42, 9, 1, 0], 481, 2824) ,
         ([27, 0, 0, 1, 0], 6337, 22592) ,
         ([11, 90, 8, 3, 1], 94, 353) ,
         ([3, 0, 0, 0, 0], 117, 1412) ,
         ([20, 41, 9, 1, 0], 389, 1412) ,
         ([15, 63, 18, 5, 5], 815, 11296) ,
         ([18, 38, 9, 5, 0], 1175, 5648) ,
         ([21, 0, 1, 2, 0], 331, 5648) ,
         ([10, 73, 18, 1, 1], 5, 16) ,
         ([23, 0, 1, 1, 0], 615, 2824) ,
         ([23, 0, 1, 5, 0], 433, 2824) ,
    ],
    [
         ([28, 0, 0, 5, 0], 1, 2) ,
         ([20, 37, 9, 0, 1], 9911, 76514) ,
         ([10, 73, 18, 5, 2], 21617, 153028) ,
         ([17, 72, 11, 3, 4], 2681, 76514) ,
         ([16, 75, 11, 3, 2], 433, 2284) ,
         ([20, 37, 9, 5, 0], 84135, 306056) ,
         ([15, 63, 18, 5, 2], 10081, 306056) ,
         ([3, 0, 0, 0, 0], 1953, 306056) ,
         ([13, 41, 9, 2, 1], 3641, 306056) ,
         ([10, 46, 9, 4, 3], 86715, 306056) ,
         ([17, 72, 11, 3, 2], 937, 76514) ,
         ([24, 0, 0, 3, 0], 32445, 306056) ,
         ([19, 32, 12, 2, 1], 91, 571) ,
         ([3, 32, 4, 5, 0], 34225, 306056) ,
         ([13, 32, 16, 5, 1], 16995, 306056) ,
         ([11, 90, 8, 5, 5], 5, 1142) ,
         ([18, 46, 17, 5, 0], 583, 76514) ,
         ([7, 34, 16, 3, 5], 42769, 306056) ,
         ([4, 32, 4, 5, 3], 721, 153028) ,
         ([18, 46, 17, 4, 3], 19307, 306056) ,
         ([11, 90, 8, 3, 1], 88, 571) ,
         ([13, 41, 9, 0, 1], 21069, 306056) ,
         ([24, 0, 0, 1, 0], 81837, 306056) ,
         ([23, 0, 1, 0, 0], 81295, 306056) ,
         ([2, 89, 18, 5, 2], 16063, 306056) ,
         ([0, [22, 25, 4, 1, 1, 22, 47, 5, 1, 2, 25, 44, 5, 1, 2], 29, -1], 16063, 153028) ,
         ([20, 37, 9, 4, 5], 27045, 306056) ,
         ([1, 0, 0, 4, 0], 1747, 76514) ,
         ([6, 0, 0, 3, 0], 591, 2284) ,
         ([7, 79, 18, 5, 2], 13473, 38257) ,
         ([3, 32, 4, 3, 4], 14143, 306056) ,
         ([18, 46, 17, 2, 3], 9771, 306056) ,
         ([20, 37, 9, 4, 3], 30997, 306056) ,
         ([20, 41, 9, 0, 5], 40773, 306056) ,
         ([0, [22, 25, 4, 1, 1, 22, 47, 5, 1, 2, 25, 44, 5, 1, 2], 29, 1], 32445, 153028) ,
         ([13, 32, 16, 5, 5], 16063, 306056) ,
         ([30, 0, 0, 2, 0], 71733, 306056) ,
         ([7, 79, 18, 1, 4], 51365, 153028) ,
         ([2, 0, 0, 3, 0], 49, 571) ,
         ([27, 0, 0, 3, 0], 128463, 306056) ,
         ([25, 0, 0, 0, 0], 24023, 306056) ,
         ([5, 36, 16, 1, 5], 76, 571) ,
         ([4, 32, 16, 5, 4], 50649, 153028) ,
         ([5, 44, 19, 4, 1], 86715, 306056) ,
         ([21, 0, 1, 4, 0], 80497, 306056) ,
         ([21, 0, 1, 5, 0], 15673, 76514) ,
         ([18, 57, 18, 1, 4], 81295, 306056) ,
         ([1, 0, 0, 0, 0], 30877, 306056) ,
         ([22, 0, 1, 5, 0], 375, 2284) ,
         ([9, 42, 19, 4, 1], 66313, 306056) ,
         ([2, 46, 9, 2, 5], 237, 2284) ,
         ([15, 41, 9, 5, 4], 11271, 38257) ,
         ([20, 37, 9, 1, 2], 18595, 306056) ,
         ([13, 41, 9, 2, 3], 46657, 306056) ,
         ([25, 0, 0, 5, 0], 24023, 306056) ,
         ([8, 32, 16, 3, 1], 4801, 306056) ,
         ([29, 0, 0, 0, 0], 128463, 306056) ,
         ([15, 41, 9, 5, 0], 16371, 306056) ,
         ([2, 88, 17, 0, 5], 6655, 306056) ,
         ([20, 41, 9, 0, 1], 72611, 306056) ,
         ([27, 0, 0, 0, 0], 24565, 306056) ,
         ([28, 33, 9, 4, 5], 6237, 153028) ,
         ([3, 32, 16, 1, 2], 861, 306056) ,
         ([15, 63, 18, 1, 4], 76885, 306056) ,
         ([1, 32, 4, 1, 3], 919, 306056) ,
         ([30, 0, 0, 3, 0], 24565, 306056) ,
         ([21, 0, 1, 3, 0], 24565, 306056) ,
         ([9, 32, 16, 5, 1], 15, 2284) ,
         ([18, 46, 17, 1, 0], 27841, 306056) ,
         ([13, 41, 9, 1, 2], 59219, 306056) ,
         ([9, 42, 19, 2, 5], 72531, 306056) ,
         ([18, 46, 17, 3, 2], 5, 1142) ,
         ([28, 33, 9, 2, 1], 2205, 153028) ,
         ([4, 32, 4, 1, 0], 44969, 306056) ,
         ([25, 0, 0, 2, 0], 129005, 306056) ,
         ([23, 0, 1, 1, 0], 19373, 153028) ,
         ([15, 41, 9, 4, 3], 11311, 76514) ,
         ([10, 73, 18, 1, 4], 25149, 153028) ,
         ([5, 44, 19, 2, 5], 48739, 306056) ,
         ([10, 46, 9, 2, 3], 37235, 306056) ,
         ([20, 41, 9, 2, 3], 3515, 38257) ,
         ([27, 0, 0, 1, 0], 24565, 306056) ,
         ([3, 0, 0, 4, 0], 21631, 153028) ,
         ([30, 0, 0, 1, 0], 128463, 306056) ,
         ([5, 0, 0, 3, 0], 395, 1142) ,
         ([15, 41, 9, 0, 5], 52765, 306056) ,
         ([27, 0, 0, 4, 0], 128463, 306056) ,
         ([20, 37, 9, 5, 4], 10499, 76514) ,
         ([13, 32, 16, 1, 1], 4231, 76514) ,
         ([24, 0, 0, 4, 0], 71191, 306056) ,
         ([18, 46, 17, 1, 2], 15521, 306056) ,
         ([25, 0, 0, 3, 0], 48009, 153028) ,
         ([2, 88, 17, 0, 1], 5941, 306056) ,
         ([2, 89, 18, 1, 4], 65543, 306056) ,
         ([13, 84, 8, 5, 1], 15, 2284) ,
         ([18, 57, 18, 5, 2], 24565, 306056) ,
         ([2, 34, 16, 3, 5], 6761, 306056) ,
         ([21, 0, 1, 2, 0], 24023, 306056) ,
         ([24, 0, 0, 0, 0], 271, 153028) ,
         ([20, 37, 9, 1, 0], 1222, 38257) ,
    ],
]


if __name__ == "__main__":
    upper()
    prices()
    crossings()
    survivors()
