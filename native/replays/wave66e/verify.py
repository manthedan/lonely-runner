"""Standalone exact replay. Run with Python 3.9+ even under -OB."""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import gcd


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def center(w, m):
    return min(w % m, -w % m)


# One bit per rational witness, including equality. The fallback tests
# ends of open bad intervals, so even isolated survivors are visible.
@lru_cache(None)
def masks(q, v):
    times = [
        (a, d)
        for d in range(2, 2 * q + 5)
        for a in range(1, d // 2 + 1)
        if gcd(a, d) == 1
    ]
    return tuple(
        sum(
            1 << i
            for i, (a, d) in enumerate(times)
            if center(2 * a * v + h * d, 2 * d) * q >= 2 * d
        )
        for h in (0, 1)
    )


def endpoint(q, V, B):
    for w in V:
        d = 2 * q * w
        for j in range(w):
            a = q * (2 * j + (w in B)) + 2
            if all(center(a * v + d // 2 * (v in B), d) * q >= d for v in V):
                return True
    return False


# Frozen speed inputs from oracle.CANONICAL_SETS, plus EX_COPRIME_1347.
SAMPLES = [
    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
    [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24],
    [3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 1],
    [2, 3, 4, 6],
    [1, 4, 6, 7, 10, 11, 13, 16, 17, 18, 19, 23],
    [
        1,
        4,
        5,
        6,
        7,
        9,
        11,
        13,
        16,
        17,
        19,
        20,
        21,
        22,
        23,
        24,
        25,
        28,
        29,
        30,
        31,
        35,
        37,
        41,
        43,
        47,
        49,
        52,
        53,
        54,
        59,
        61,
    ],
    [1, 5, 7, 11, 13, 17, 18, 19, 23, 24, 30, 36],
    [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23],
    [5, 7, 8, 9, 11, 13, 17, 19, 23, 29, 31, 37],
    [5, 7, 10, 11, 13, 14, 15, 20, 21, 22, 26, 28, 33, 39, 44, 52],
    [1, 3, 4, 7],
]


def samples():
    yield from SAMPLES
    smooth = [n for n in range(1, 500) if 2**9 * 3**6 * 5**4 % n == 0]
    for k in range(3, 21):
        for j in range(5):
            yield smooth[j : j + k]
        for d in [1, 3, 5, 9]:
            yield (
                sorted((set(range(2, 2 * k + 1, 2)) - {4, 8}) | {d, 3 * d})
                if k >= 4
                else [2, d, 3 * d]
            )
        yield from combinations(range(1, min(15, k + 5) + 1), k)


def screen():
    count = [0, 0, 0]
    for V in samples():
        q = len(V) + 1
        require(len(set(V)) == len(V), V)
        pairs = [masks(q, v) for v in V]
        for size in (1, 2):
            for B in combinations(V, size):
                live = -1
                for v, p in zip(V, pairs):
                    live &= p[v in B]
                if not live:
                    require(endpoint(q, V, B), (V, B))
                    count[0] += 1
                count[size] += 1
    V = (1, 2, 3, 4, 7, 9)
    B = (2, 3, 4)
    require(not endpoint(7, V, B), "defect three control")
    hits = [
        sum((2 * a * v + (v in B) * d) % (2 * d) == 0 for v in V)
        for w in V
        for d in [2 * w]
        for a in range(d)
    ]
    require(max(hits) == 3, hits)
    require(count == [11, 92660, 398065], count)
    print("Screen (fallback, singles, pairs)", count, flush=True)


# Dyadic tree. A key lists stationary slopes first. Normalize a
# stationary odd slope to 1, using the least such normalized tuple.
@lru_cache(None)
def points(m, h, q):
    return [
        sum(
            1 << i
            for i in range(1, m // 2 + 1)
            if center(i * w + h * m // 2, m) * q >= m
        )
        for w in range(m // 2 + 1)
    ]


def scaled(t, m, s, r):
    return tuple(
        sorted(center(r * w, m) for w in t[:s])
        + sorted(center(r * w, m) for w in t[s:])
    )


def canonical(t, m, s):
    return min(scaled(t, m, s, pow(a, -1, m)) for a in set(t[:s]) if a % 2)


def initial(m, q, h):
    s = q - 1 - h
    g, f = points(m, 0, q), points(m, 1, q)
    out = set()
    moving = []
    for b in combinations_with_replacement(range(m // 2 + 1), h):
        mask = -1
        for w in b:
            mask &= f[w]
        moving.append((b, mask, sum(w % 2 for w in b)))
    for tail in combinations_with_replacement(range(1, m // 2 + 1), s - 1 - (m > 8)):
        t = (1,) + tail + (() if m == 8 else (m // 2,))
        live = g[1]
        for w in t[1:]:
            live &= g[w]
        odds = sum(x % 2 for x in t)
        for b, mask, odd in moving:
            if live & mask:
                continue
            o = odds + odd
            if o < 2 or (o < 4 and (odd == 2 or all(x % 4 != 2 for x in t + b))):
                continue
            out.add(canonical(t + b, m, s))
    return out


def lift(rows, m, q, h):
    s = q - 1 - h
    g, f = points(2 * m, 0, q), points(2 * m, 1, q)
    out = set()

    def walk(i, live):
        if i == len(opts):
            if not live:
                out.add(canonical(tuple(key), 2 * m, s))
            return
        for value, mask in opts[i]:
            key[i + 1] = value
            walk(i + 1, live & mask)

    key = [1] * (q - 1)
    for t in rows:
        opts = [
            [(v, (g if i < s else f)[v]) for v in {w, m - w}]
            for i, w in enumerate(t[1:], 1)
        ]
        walk(0, g[1])
    return out


BASE = 512


@lru_cache(None)
def robust_mask(q, w, moved, d, den):
    # Both ends of the interval of corrections lie in the same good arc.
    M = BASE * den
    return sum(
        1 << j
        for j in range(BASE)
        for x in [(w * j * den + BASE * d + (M // 2) * moved) % M]
        if M <= q * x and q * (x + w) <= (q - 1) * M
    )


@lru_cache(None)
def enough(live, omitted, q):
    if not live:
        return False
    if omitted is None:
        return True
    a = sorted((i * omitted) % BASE for i in range(BASE) if live >> i & 1)
    return max(y - x for x, y in zip(a, a[1:] + [BASE + a[0]])) * q <= (q - 2) * BASE


def split(c, omitted, q, h):
    anchor = next(i for i, v in enumerate(c) if v % 2)
    digits = list(
        product(*(range(1) if i == anchor else range(2) for i in range(len(c))))
    )
    remaining = [(0,) * len(c)]
    for den in (2, 4):
        new = []
        for x in remaining:
            for e in digits:
                if den == 2 and not any(e):
                    continue
                ds = tuple(d + b * (den // 2) for d, b in zip(x, e))
                live = -1
                for i, d in enumerate(ds):
                    live &= robust_mask(q, c[i], i >= len(c) - h, d, den)
                    if not live:
                        break
                if not enough(live, omitted, q):
                    new.append(ds)
        remaining = new
        if not remaining:
            return True
        if len(remaining) > 4:
            return False  # skip this candidate, never certify it
    return False


def small(t, s):
    return min(
        (max(u), u, r) for r in range(1, BASE // 2, 2) for u in [scaled(t, BASE, s, r)]
    )[1:]


def certify(t, q, h):
    s = len(t) - h
    for omit in (None, *range(s)):
        ts = t if omit is None else t[:omit] + t[omit + 1 :]
        c, r = small(ts, len(ts) - h)
        if not any(v % 2 for v in c) or not min(c):
            continue
        # An exact proportionality with distinct entries needs its own time.
        if len(set(c)) == len(c):
            if omit is not None or not endpoint(q, c, c[s:]):
                continue
        w = None if omit is None else center(r * t[omit], BASE)
        if split(c, w, q, h):
            return omit is not None
    raise ValueError(("uncovered template", q, h, t))


def trees():
    for q, h, limit in [
        (8, 2, 64),
        (9, 0, 32),
        (9, 1, 32),
        (9, 2, 8),
        (10, 1, 8),
        (11, 1, 8),
    ]:
        for start in (8, 16, 32, 64):
            if start > limit or (start == 8 and not h):
                continue
            m = start
            rows = initial(m, q, h)
            counts = [len(rows)]
            while rows and m < 2 * BASE:
                rows = lift(rows, m, q, h)
                m *= 2
                counts.append(len(rows))
            projections = {small(t, q - 1 - h)[0] for t in rows}
            drops = sum(certify(t, q, h) for t in sorted(projections))
            print(
                "q,h,start",
                q,
                h,
                start,
                counts,
                "patterns",
                len(projections),
                "omissions",
                drops,
                flush=True,
            )


# Exact snapshots of EX_W45C_BITS (NEW) and EX_W54E_BITS (MASK).
NEW = (
    "110011110011000011111010111111110000000010110011000011000011110011111111111111110011000111110000111111111010111100000000000000001001000000000110000000110000001111110000111111000000000011111111000000000001001000110011110000001000000000000000000000000000",
    "010010110111000011111010110110010000000011110011000011000101110100010100000011110011000111110000111111111010111100000000000100110000001100000001001000010100000100000011111000111000110001111111111111111111111111111111111111111000000000000000000000000000",
)
MASK = (
    (
        "110011110110000111100011111111000000001111110000000000000111111111111111111110000100"
        "011111111111111111111111111111000000000000000000000000000000000000000011111111001111"
        "110000000000000000000000000000000000000000000000000000000000000000000000000000000000"
        "000000001111000000000000001100000001000000000001111111110000000000000000111100000000"
        "000011111111111111111111111111111111111111111111111111111111111111111111111111111111"
        "111111111111111111111111111110000000000000000000000000000000000000000000000000000000"
    ),
    (
        "010011110110000111100011111110000000001111100000000000000111111111111111111110000100"
        "011111111111111111111111111111000000000000000000011100000111000000000011111111001111"
        "110000000000000000000000000000000000000000000000000000000000000000000000000000000000"
        "000000000011010000000000011100000111000000110000000011110000000001111100111100000001"
        "000011111111111111111111111111111111111111111111111111111111111111111111111111111111"
        "111111111111111111111111111110000000000000000000000000000000000000000000000000000000"
    ),
)


def orbit():
    Q = 120
    a, b, h, j = 87, 17, 1, 14
    require((j * a - h * b) % Q == 1, "Bezout")
    S = 1120000
    x, z = 917589, 1767404
    # Coordinates in units S, theta=-35/100. In a box of radius
    # 10^-12, the scaled horizontal and vertical tests change by <1.
    eps = Fraction(1, 10**12)
    require(330 * S * eps < 1 and (330 + 3 + Q) * 100 * S * eps < 1, "box")
    require(
        800 * S // 1000 < x < 830 * S // 1000 and 155 * S // 100 < z < 160 * S // 100,
        "bounds",
    )
    for bits, step in ((NEW, 10000), (MASK, 5000)):
        require(bits[0][0] == "1", "fixed centers")
        require(
            all(
                len(row) * step == 9 * S // 4 and set(row) == {"0", "1"} for row in bits
            ),
            "shape",
        )
        require(sum(row.count("1") for row in bits) * step * 224 == 223 * 2 * S, "mass")
    hits = [[0] * Q for _ in (NEW, MASK)]
    missing = []
    eligible = 0
    for m, l in product(range(-200, 201), range(-130, 131)):
        if m == l == 0:
            continue
        X = m * x + l * z
        require(X != 0 and X != 9 * S // 4, (m, l, "height"))
        if X < 0 or X > 9 * S // 4:
            continue
        Y = abs(100 * S * m - 35 * X)
        require(Y != 100 * Q * z, (m, l, "vertical"))
        if Y > 100 * Q * z:
            continue
        require(X % 5000 != 0, (m, l, "bin"))
        v = m * a + l * b
        digits = [i for i in range(Q) if (m * h + l * j + v * i) % Q == 0]
        if not digits:
            continue
        eligible += 1
        require(len(digits) == gcd(v, Q), (m, l, digits))
        if 114 in digits:
            missing.append((m, l, X // 5000, v % 2))
        for i in digits:
            hits[0][i] += int(NEW[v % 2][X // 10000])
            hits[1][i] += int(MASK[v % 2][X // 5000])
    require(
        eligible == 237
        and missing == [(-152, 79, 30, 1), (-112, 59, 301, 1), (40, -20, 271, 0)],
        missing,
    )
    sums = ((3, 3), (4, 4), (9, 6), (9, 6), (13, 12), (17, 11), (31, 23), (289, 258))
    for q, expected in zip((2, 3, 4, 5, 6, 8, 12, 120), sums):
        profiles = [[row[(114 + i * Q // q) % Q] for i in range(q)] for row in hits]
        require(all(p[0] == 0 and sum(p) > q for p in profiles), profiles)
        require(tuple(map(sum, profiles)) == expected, (q, profiles))
        print("Orbit", q, [(sum(p), p.count(0)) for p in profiles])


# The threshold-96 packet of EX_W52B_LOCAL_PACKETS.
DELETED = (8, 32, 36, 108, 192)
GROUPS = (
    (0, 4, (16, 64)),
    (1, -1, (3, 27)),
    (1, 0, (9, 81)),
    (2, -2, (12, 24, 48, 96)),
)


def packet():
    installed = {v: (a, h) for a, h, vs in GROUPS for v in vs}
    touched = DELETED + tuple(v for v in installed if v % 2 == 0)
    require(
        len(set(touched)) == len(touched) == len(installed) + 1 == 11
        and max(touched) == 192,
        "gain",
    )
    require(set(DELETED).isdisjoint(installed), "deletion")
    for v in set(touched) | set(installed):
        require(0 < v <= 192 and (v % 4 == 0 or v % 3 == 0), v)
        while v % 2 == 0:
            v //= 2
        while v % 3 == 0:
            v //= 3
        require(v == 1, "smooth")
    for w, j in product(touched, (1, 3)):
        require(w % 4 == 0, w)
        spans = sorted(
            (Fraction((-4 - h) * w, 4 * v), Fraction((4 - h) * w, 4 * v))
            for v, (a, h) in installed.items()
            if (4 * v * j + a * w) % (4 * w) == 0 and (4 * v) % w == 0
        )
        end = -1
        for lo, hi in spans:
            if lo <= end:
                end = max(end, hi)
        require(end >= 1, (w, j, spans))
    require(
        Fraction(35, 32) - Fraction(2, 40) == Fraction(167, 160) > Fraction(864, 863),
        "separation",
    )
    n = 8000
    V = set(range(2, 2 * n, 2))
    cs = [3 * u for u in range(1, (n - 1) // 288 + 1) if gcd(u, 6) == 1]
    for c in cs:
        for w in DELETED:
            V.remove(c * w)
        V.update(c * w for w in installed)
    R = 192 * 75
    require(75 in cs and len(V) == n - 1 - len(cs) and max(V) < 2 * n, len(V))
    require(all(gcd(1 + i * (R // 120), R) == 1 for i in range(120)), R)
    require(min(center(v, R) for v in V) == 2, "unshifted control")
    print("Packet, 22 interval unions and 120 simultaneous holes", n, len(V))


if __name__ == "__main__":
    orbit()
    packet()
    screen()
    trees()
