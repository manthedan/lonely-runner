"""Wave 54B. Exact exceptional grids, relation descent and strip covers."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, product, combinations
from math import gcd, isqrt, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle


def check(condition, info):
    if not condition:
        raise ValueError(info)


@lru_cache(None)
def mask(D, v, x=0, s=0):
    return sum(
        1 << i for i in range(D) if D // 12 <= (i * v + x) % D <= D - D // 12 - s
    )


def norm(W, D, row):
    def rep(r):
        V = [(r * v) % D for v in W]
        A = tuple(sorted(min(a, D - a) for a in V[:-2]))
        a, b = V[-2:]
        if row == rows[0]:
            return A + (min(a, D - a), min(b, D - b)), (a > D // 2, b > D // 2)
        if row == rows[3]:
            return A + (a, b), False
        return A + tuple(sorted(V[-2:])), a > b

    return min(
        rep(pow(-x if row == rows[3] and x % 6 == 5 else x, -1, D))
        for x in W[:-2]
        if gcd(x, D) == 1
    )


def exceptional(row, expected):
    u, w, a, b = row
    S = tuple(i for i in range(1, 12) if i not in (u, w)) + (u, w)
    C = {S: set(product([a - 1, a], [b - 1, b]))}
    D = 12
    counts = []
    for p in [3, 2, 2, 2, 2]:
        E = D * p
        A = defaultdict(set)
        for V, cells in C.items():
            check(V[0] == 1, V)
            mov = defaultdict(list)
            for v in range(V[-2], E, D):
                for z in range(V[-1], E, D):
                    for x, y in cells:
                        for i, j in product(
                            range(x * p, x * p + p), range(y * p, y * p + p)
                        ):
                            mov[mask(E, v, i, 1) & mask(E, z, j, 1)].append(
                                (v, z, i, j)
                            )
            for W in product(*[(V[0],)] + [range(a, E, D) for a in V[1:-2]]):
                r = mask(E, 1)
                for v in W[1:]:
                    r &= mask(E, v)
                for m, lis in mov.items():
                    if not m & r:
                        for v, z, i, j in lis:
                            A[W + (v, z)].add((i, j))
        C = {}
        D = E
        for W, cells in A.items():
            key, swap = norm(W, D, row)
            if row == rows[0]:
                cells = {
                    (D - 1 - i if swap[0] else i, D - 1 - j if swap[1] else j)
                    for i, j in cells
                }
                swap = False
            C.setdefault(key, set()).update(
                {(j, i) for i, j in cells} if swap else cells
            )
        counts.append((len(C), sum(map(len, C.values()))))
        if not C:
            break
    check(not C and counts == expected, (row, counts))
    print("exceptional", row, counts, flush=True)


rows = [(6, 9, 6, 6), (3, 9, 3, 3), (2, 10, 2, 2), (4, 2, 4, -2)]


def grids():
    for row, expected in zip(
        rows,
        [
            [(450, 16200), (672, 63936), (614, 99216), (0, 0)],
            [(498, 17604), (3156, 86886), (390, 11124), (4, 36), (0, 0)],
            [(60, 240), (454, 4036), (101, 968), (0, 0)],
            [(468, 5376), (135, 3840), (0, 0)],
        ],
    ):
        exceptional(row, expected)
    mask.cache_clear()


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


@lru_cache(None)
def ball(n, R):
    if n == 0:
        return [()]
    m = isqrt(R)
    return [(x,) + y for x in range(-m, m + 1) for y in ball(n - 1, R - x * x)]


def pairs():
    """First two Korkine-Zolotarev rows, modulo signed permutations."""
    for a in combinations_with_replacement(range(4), 5):
        A = dot(a, a)
        if not (3 <= A <= 14 and gcd(*a) == 1):
            continue
        Bmax = max(F(37 * A * (A - x * x), (2 * A - 3 * x) ** 2) for x in a)
        if Bmax <= F(3 * A, 4):
            continue
        for b in ball(5, int(Bmax + F(A, 4))):
            B = dot(b, b)
            if B < A or gcd(*b) != 1:
                continue
            h = dot(a, b)
            if h < 0 or 2 * h > A or A * B - h * h >= A * Bmax:
                continue
            if any(
                (a[i] == 0 and b[i] < 0)
                or (i < 4 and a[i] == a[i + 1] and b[i] > b[i + 1])
                for i in range(5)
            ):
                continue
            P = tuple(x * y - hh * k for (x, k), (hh, y) in combinations(zip(a, b), 2))
            if gcd(*P) != 1:
                continue
            yield a, b


def bound(a, b, e, f):
    """Two choices of correction in the affine section for this parity pair."""
    A = dot(a, a)
    B = dot(b, b)
    h = dot(a, b)
    D = A * B - h * h

    ab = list(zip(a, b))
    z = [D - B * x * x - A * y * y + 2 * h * x * y for x, y in ab]
    if min(z) == 0:
        return -1
    for i, j in combinations(range(5), 2):
        if z[i] == z[j] and z[i] == abs(
            B * a[i] * a[j] + A * b[i] * b[j] - h * (a[i] * b[j] + a[j] * b[i])
        ):
            return -1

    def worst(k, l):
        c = [abs((B * k - h * l) * x + (A * l - h * k) * y) for x, y in ab]
        w = (
            max(F(18 * D * v, (2 * D - 3 * t) ** 2) for v, t in zip(z, c))
            if 3 * max(c) < 2 * D
            else None
        )
        r = max(
            F(abs(x * l - y * k), sum(abs(x * t - y * s) for s, t in ab))
            for x, y in ab
            if x or y
        )
        if r >= F(2, 3):
            return None
        v = 2 * F(max(z), D) / (F(2, 3) - r) ** 2
        return min(w, v) if w else v

    return min(y for j in (f, -f) for y in [worst(e, j)] if y)


indices = list(combinations(range(5), 2))


def triples(a, b, T):
    """Yield complementary minors of each surviving primitive triple."""
    A = dot(a, a)
    B = dot(b, b)
    h = dot(a, b)
    D = A * B - h * h
    if T * 4 * A <= 3 * D:
        return
    P = {(i, j): a[i] * b[j] - b[i] * a[j] for i, j in indices}
    terms = [
        (P[j, k], i, -P[i, k], j, P[i, j], k, (-1) ** (r + s + 1))
        for r, s in indices
        for i, j, k in [sorted(set(range(5)) - {r, s})]
    ]
    for c in ball(5, int(T + F(A, 4) + F(D, 4 * A))):
        C = dot(c, c)
        if C < A:
            continue
        g = dot(a, c)
        if abs(g) * 2 > A:
            continue
        l = dot(b, c)
        w = A * l - h * g
        if w < 0 or w * 2 > D or A * C - g * g < D:
            continue
        H = D * C - B * g * g + 2 * h * g * l - A * l * l
        if H * T.denominator >= T.numerator * D:
            continue
        if gcd(*c) != 1:
            continue
        p = tuple(s * (x * c[i] + y * c[j] + z * c[k]) for x, i, y, j, z, k, s in terms)
        if gcd(*p) != 1:
            continue
        yield p


def basis(p):
    rows = [[0] * 5 for i in range(5)]
    for (i, j), z in zip(indices, p):
        rows[i][j] = z
        rows[j][i] = -z
    if (
        len(
            {
                tuple(row if row > [-t for t in row] else [-t for t in row])
                for row in rows
                if any(row)
            }
        )
        != 5
    ):
        return
    # build lattice basis vector with minimal positive first coordinate
    u = rows[0]
    w = [0] * 5
    for r in rows[1:]:
        while r[0]:
            t = w[0] // r[0]
            w, r = r, [x - t * y for x, y in zip(w, r)]
    if w[0] < 0:
        w = [-x for x in w]
    u = [x // w[0] for x in u]
    while True:
        A = dot(u, u)
        B = dot(w, w)
        if A > B:
            u, w = w, u
            A = B
        h = dot(u, w)
        if abs(h) * 2 <= A:
            break
        t = (2 * h + A) // (2 * A)
        w = [y - t * x for x, y in zip(u, w)]
    check(
        all(abs(u[i] * w[j] - u[j] * w[i]) == abs(z) for (i, j), z in zip(indices, p)),
        p,
    )
    return tuple(u), tuple(w)


def canonical(u, w):
    c = [(x, y) if x > 0 or x == 0 and y > 0 else (-x, -y) for x, y in zip(u, w)]
    return tuple(sorted(c))


def planes(counter):
    L = set()
    for a, b in pairs():
        counter["pairs"] += 1
        for p in triples(
            a, b, max(bound(a, b, e, f) for e, f in product(range(2), repeat=2))
        ):
            counter["triples"] += 1
            z = basis(p)
            if z:
                key = canonical(*z)
                if key not in L:
                    L.add(key)
                    counter["planes"] += 1
                    yield z


def centers(u, w):
    left = set(product((0, 1), repeat=5))
    for m, b in [
        (12, 4),
        (24, 7),
        (60, 16),
        (60, 15),
        (120, 27),
        (120, 25),
        (120, 24),
        (120, 23),
        (120, 22),
        (120, 21),
    ]:
        if not left:
            break
        masks = [
            (
                planar_mask(m, x % m, y % m, b, False),
                planar_mask(m, x % m, y % m, b, True),
            )
            for x, y in zip(u, w)
        ]
        for a in list(left):
            r = masks[0][a[0]]
            for i in range(1, 5):
                r &= masks[i][a[i]]
            if r:
                yield m, b
                left.remove(a)
    if left:
        raise ValueError((u, w, left))


@lru_cache(None)
def planar_mask(m, x, y, b, last):
    return sum(
        1 << (i * m + j)
        for i in range(m)
        for j in range(m)
        if b <= (i * x + j * y + last * (m // 2)) % m <= m - b
    )


def packed(m, n):
    # odd first, free other four starts. By reflection restrict 0<=t<=1/2
    width = m // 2 + 2
    top = sum(1 << (width * i + width - 1) for i in range(16))
    low = sum(1 << (width * i) for i in range(16))
    rows = [[] for i in range(5)]
    for x in range(n + 1):
        a = sum(1 << i for i in range(m // 2 + 1) if m // 6 <= x * i % m <= m - m // 6)
        b = sum(
            1 << i
            for i in range(m // 2 + 1)
            if m // 6 <= (x * i + m // 2) % m <= m - m // 6
        )
        for j in range(5):
            rows[j].append(
                sum((b if i * 2 >> j & 1 else a) << (width * i) for i in range(16))
            )
    return top, low, rows


def slopes(u, w, table, counter):
    A = dot(u, u)
    B = dot(w, w)
    h = dot(u, w)
    D = A * B - h * h
    R = max(F(m, 2 * (b - m // 6)) for m, b in centers(u, w))
    limit = D * R.numerator**2
    den = R.denominator**2
    check(limit <= 360**2 * den, (u, w, R))
    X = isqrt(B * R.numerator**2 // den)
    Y = isqrt(A * R.numerator**2 // den)
    (x, y, z, p, q), (a, b, c, d, e) = u, w
    top, low, (J, K, L, M, N) = table
    for s in range(0, X + 1):
        for t in range(-Y, Y + 1):
            if gcd(s, t) != 1 or (A * s * s + B * t * t + 2 * h * s * t) * den >= limit:
                continue
            r, i, j, k, l = (
                abs(s * x + t * a),
                abs(s * y + t * b),
                abs(s * z + t * c),
                abs(s * p + t * d),
                abs(s * q + t * e),
            )
            if not r % 2:
                if i % 2:
                    r, i = i, r
                elif j % 2:
                    r, j = j, r
                elif k % 2:
                    r, k = k, r
                elif l % 2:
                    r, l = l, r
                else:
                    raise ValueError("primitivity")
            bits = J[r] & K[i] & L[j] & M[k] & N[l]
            # The guard bit of a zero block clears after subtracting its low bit.
            missing = top ^ (((bits | top) - low) & top)
            if missing:
                v = (r, i, j, k, l)
                if 0 in v or len(set(v)) != 5:
                    continue
                counter["extra"] += 1
                fallback(v, missing)
            counter["disk"] += 1


@lru_cache(None)
def exact_mask(m, x, start):
    return sum(
        1 << i
        for i in range(m // 2 + 1)
        if m // 6 <= (x * i + start * (m // 2)) % m <= m - m // 6
    )


def fallback(v, missing):
    while missing:
        j = ((missing & -missing).bit_length() - 1) // 122
        missing &= missing - 1
        for m in (840,) + tuple(6 * x for x in v):
            r = (1 << (m // 2 + 1)) - 1
            for i, x in enumerate(v):
                r &= exact_mask(m, x, j * 2 >> i & 1)
                if not r:
                    break
            if r:
                break
        else:
            raise ValueError((v, j))


def halves():
    counter = Counter()
    table = packed(240, 360)
    for u, w in planes(counter):
        slopes(u, w, table, counter)
    check(
        counter
        == dict(pairs=953, triples=50436, planes=20283, disk=7780787, extra=2692),
        counter,
    )
    print("half grid", counter, flush=True)


@lru_cache(None)
def stationary_mask(v, q):
    return sum(
        1 << i
        for i in range(60 * q)
        if 60 <= (53 if q == 8 else 37) * i * v % (60 * q) <= 60 * q - 60
    )


def strip_test(bits, u, v, q):
    D = 60 * q
    points = []
    while bits and len(points) < 24:
        t = (bits & -bits).bit_length() - 1
        points.append(
            ((53 if q == 8 else 37) * t * u % D, (53 if q == 8 else 37) * t * v % D)
        )
        bits &= bits - 1
    if not points:
        return False
    for a, _ in points:
        s = sorted(y for x, y in points if (x - a) % D >= 120)
        if (
            not s
            or s[-1] - s[0] < 120
            or any(j - i > D - 120 for i, j in zip(s, s[1:]))
        ):
            return False
    return True


def contact(A, u, v, q):
    R = lcm(*A, u, v)
    M = 16 * R * R
    D = R * q * M
    h = R * (M - 1)
    fixed = [((j * D - h) // a, (j * D + h) // a) for a in A for j in range(a + 1)]
    for a in A:
        for i in range(a):
            s = ((i * D + h) // a + h // u) % (D // u)
            end = 0
            gaps = []
            for x, y in sorted(
                fixed
                + [
                    (s + (j * D - h) // u, s + (j * D + h) // u)
                    for j in range(-1, u + 1)
                ]
            ):
                if end < x and end < D:
                    gaps.append((v * end, v * min(D, x)))
                end = max(end, y)
            if not gaps or any(
                all((x - b) % D + y - x <= 2 * h for x, y in gaps) for b, _ in gaps
            ):
                raise ValueError((A, u, v, s))


def hunt(k):
    q = k + 1
    seeds = [set(range(1, q)), set(range(2, q + 1))]
    if k >= 6:
        seeds.append({1, 2, 3, 4, 6, 9} | set(range(10, k + 4)))
    speeds = {
        tuple(sorted((A - {a}) | {x}))
        for A in seeds
        for a in A
        for x in range(1, (96 if k == 5 else 48) + 1)
        if x not in A - {a}
    }
    total = contacts = 0
    for V in sorted(speeds):
        for u, v in combinations(V, 2):
            A = tuple(a for a in V if a not in (u, v))
            bits = -1
            for a in A:
                bits &= stationary_mask(a, q)
            total += 1
            if not strip_test(bits, u, v, q) or (
                V[-1] == 24 and V[:2] == (1, 2) and u == 1 and v == 24
            ):
                contact(A, u, v, q)
                contact(A, v, u, q)
                contacts += 1
    return len(speeds), total, contacts


def searches():
    for k, expected in enumerate(
        [
            (816, 8160, 54),
            (662, 9930, 58),
            (812, 17052, 211),
            (915, 25620, 67),
            (1008, 36288, 55),
            (1095, 49275, 27),
            (1176, 64680, 70),
        ],
        5,
    ):
        result = hunt(k)
        check(result == expected, (k, result))
        print("two movers", k, result, flush=True)


if __name__ == "__main__":
    check(oracle.exact_L([1, 2, 3, 4, 5])[0] == F(1, 6), "sharpness")
    grids()
    halves()
    searches()
