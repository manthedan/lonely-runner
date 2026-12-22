"""Wave 56D. Continuous section descent, phase boxes and modular obstructions."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, combinations_with_replacement, combinations
from math import gcd, isqrt, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle


def check(condition, info):
    if not condition:
        raise ValueError(info)


# KZ enumeration and plane basis routines adapted from the Wave 54B replay.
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


def tbound(a, b):
    A = dot(a, a)
    B = dot(b, b)
    h = dot(a, b)
    D = A * B - h * h
    ab = list(zip(a, b))
    z = [D - B * x * x - A * y * y + 2 * h * x * y for x, y in ab]
    check(min(z) >= 0, z)
    if min(z) == 0 or any(
        z[i]
        == z[j]
        == abs(B * a[i] * a[j] + A * b[i] * b[j] - h * (a[i] * b[j] + a[j] * b[i]))
        for i, j in indices
    ):
        return 0
    tests = []
    for x, y in ab:
        if not x and not y:
            continue
        ds = [abs(x * t - y * s) for s, t in ab]
        tests.append(
            (
                x,
                y,
                sum(ds),
                sum(d * (1 + isqrt((2000000 * w) // D)) for d, w in zip(ds, z)),
            )
        )
    # norm bound on candidate triangle centers
    best = 100000
    for (i, j), (k, l) in [
        ((1, 0), (0, 1)),
        ((1, 0), (0, -1)),
        ((1, 0), (1, 1)),
        ((1, 0), (1, -1)),
        ((0, 1), (1, 1)),
        ((0, 1), (-1, 1)),
    ]:
        check(abs(i * l - j * k) == 1, (i, j, k, l))
        for m, n in [
            (6, 6),
            (4, 4),
            (3, 6),
            (6, 3),
            (5, 5),
            (6, 4),
            (4, 6),
            (3, 5),
            (5, 3),
            (2, 5),
            (5, 2),
            (3, 3),
            (4, 5),
            (5, 4),
            (4, 3),
            (3, 4),
        ]:
            check(m >= 0 and n >= 0 and m + n <= 12, (m, n))
            val = max((3 * (1 + isqrt(2000000 * w // D)) + 1) // 2 for w in z)
            for x, y, d, w in tests:
                e = x * j - y * i
                f = x * l - y * k
                t = m * e + n * f
                gap = 8 * d - 2 * max(
                    abs(t),
                    abs(12 * e - t),
                    abs(12 * f - t),
                    6 * abs(e),
                    6 * abs(f),
                    6 * abs(e - f),
                )
                if gap <= 0:
                    val = 100000
                    break
                val = max(val, (12 * w + gap - 1) // gap)
            best = min(val, best)
    check(best < 100000, (a, b, best))
    return F(best**2, 10**6)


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


def planes():
    keys = set()
    np = nc = nt = 0
    for a, b in pairs():
        np += 1
        T = tbound(a, b)
        if 4 * dot(a, a) * T > 3 * (dot(a, a) * dot(b, b) - dot(a, b) ** 2):
            nc += 1
        for p in triples(a, b, T):
            nt += 1
            z = basis(p)
            if z:
                keys.add(canonical(*z))
    print("pairs, active pairs, triples, planes", np, nc, nt, len(keys), flush=True)
    check((np, nc, nt, len(keys)) == (953, 223, 21587, 7826), (np, nc, nt, len(keys)))
    return keys


@lru_cache(None)
def pmask(m, x, y, b, j, w):
    # w width, j label
    t = 0
    for a in range(m):
        s = (a * x + j) % m
        for l in range(m):
            if b <= s <= m - b - w:
                t |= 1 << (a * m + l)
            s = (s + y) % m
    return t


def scan(key, T, m):
    u, w = zip(*key)
    A = dot(u, u)
    B = dot(w, w)
    h = dot(u, w)
    D = A * B - h * h
    ms = []
    for x, y in key:
        z = B * x * x + A * y * y - 2 * h * x * y
        b = m // 6 + 1 + isqrt((m * m * z - 1) // (4 * D * T))
        if 2 * b >= m:
            return False
        ms.append((m, x, y, b))
    fixed = [pmask(*p, 0, 0) for p in ms]

    def rec(mask, p, q, i, j, d):
        if mask & pmask(*p, i, d) & pmask(*q, j, d):
            return True
        if d == 1:
            return False
        k = d // 2
        return all(rec(mask, p, q, i + x, j + y, k) for x in (0, k) for y in (0, k))

    for i, j in indices:
        a, b, c = [fixed[r] for r in range(5) if r != i and r != j]
        mask = a & b & c
        d = m // 6
        for s in range(0, m // 2, d):
            for t in range(0, m, d):
                if not rec(mask, ms[i], ms[j], s, t, d):
                    return False
    return True


def disks(keys):
    counts = Counter()
    for key in keys:
        for T, m in [
            (9, 24),
            (16, 24),
            (25, 24),
            (36, 48),
            (64, 48),
            (100, 48),
            (144, 96),
        ]:
            if scan(key, T, m):
                counts[T] += 1
                yield key, T
                break
        else:
            raise ValueError(key)
    print("plane bounds", sorted(counts.items()), flush=True)
    check(
        counts == {9: 3371, 16: 2832, 25: 1039, 36: 539, 64: 23, 100: 12, 144: 10},
        counts,
    )


def dirs(bb):
    n = 0
    vv = set()
    for key, hi in bb:
        u, w = zip(*key)
        A = dot(u, u)
        B = dot(w, w)
        h = dot(u, w)
        D = A * B - h * h
        r = D * hi

        for s in range(1 + isqrt(B * r // D)):
            z = isqrt(B * r - D * s * s)
            for t in range((-z - h * s + B - 1) // B, (z - h * s) // B + 1):
                if gcd(s, t) != 1 or not A * s * s + 2 * h * s * t + B * t * t < r:
                    continue
                v = tuple(sorted(abs(s * x + t * y) for x, y in key))
                if v[0] == 0 or len(set(v)) < 5:
                    continue
                vv.add(v)
                n += 1
    print("dirs", n, len(vv), max(v[-1] for v in vv))
    check((n, len(vv), max(v[-1] for v in vv)) == (1603973, 423115, 228), n)
    return vv


@lru_cache(None)
def gmask(m, x, j, d):
    return sum(1 << t for t in range(m) if m // 6 <= (x * t + j) % m <= m - m // 6 - d)


@lru_cache(None)
def packed(m, x, y):
    d = m // 6
    return sum(
        (gmask(m, x, s * d, d) & gmask(m, y, t * d, d)) << ((m + 1) * (s * 6 + t))
        for s in range(3)
        for t in range(6)
    )


def sieve(vv, m):
    mul = sum(1 << ((m + 1) * i) for i in range(18))
    guard = mul << m
    fail = []
    for v in vv:
        a, b, c, d, e = [gmask(m, x, 0, 0) for x in v]
        for mask, i, j in [
            (c & d & e, 0, 1),
            (b & d & e, 0, 2),
            (b & c & e, 0, 3),
            (b & c & d, 0, 4),
            (a & d & e, 1, 2),
            (a & c & e, 1, 3),
            (a & c & d, 1, 4),
            (a & b & e, 2, 3),
            (a & b & d, 2, 4),
            (a & b & c, 3, 4),
        ]:
            if (((mask * mul & packed(m, v[i], v[j])) | guard) - mul) & guard != guard:
                fail.append((v, i, j))
    check(len(fail) == 1860, len(fail))
    print("sieve", len(fail), flush=True)
    return fail


def adaptive(mask, m, u, v, i, j, d):
    if mask & gmask(m, u, i, d) & gmask(m, v, j, d):
        return True
    if d == 1:
        return False
    k = d // 2
    return all(adaptive(mask, m, u, v, i + x, j + y, k) for x in (0, k) for y in (0, k))


def adapt(ff, m):
    fail = []
    for v, i, j in ff:
        a, b, c = [gmask(m, x, 0, 0) for r, x in enumerate(v) if r != i and r != j]
        mask = a & b & c
        d = m // 6
        if not all(
            adaptive(mask, m, v[i], v[j], s, t, d)
            for s in range(0, m // 2, d)
            for t in range(0, m, d)
        ):
            fail.append((v, i, j))
    print("adapt", m, len(fail), flush=True)
    return fail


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


def five():
    check(oracle.exact_L([1, 2, 3, 4, 5])[0] == F(1, 6), "sharpness")
    vv = dirs(disks(planes()))
    ff = adapt(sieve(vv, 192), 384)
    check(
        sorted(ff)
        == [
            ((1, 2, 3, 4, 5), 0, 4),
            ((1, 2, 4, 5, 10), 1, 4),
            ((1, 3, 4, 5, 9), 0, 3),
            ((1, 3, 4, 5, 10), 0, 4),
            ((1, 3, 4, 5, 10), 3, 4),
        ],
        ff,
    )
    for v, i, j in ff:
        fixed = [x for r, x in enumerate(v) if r not in (i, j)]
        contact(fixed, v[i], v[j], 6)
        contact(fixed, v[j], v[i], 6)
    print("five speeds: all mover pairs pass", flush=True)


# Six speeds. A direct grid and its two possible tails.
@lru_cache(None)
def halfmask(m, v, b):
    return sum(
        1 << i
        for i in range(1, m // 2 + 1)
        if 2 * m <= ((2 * i * v + b * m) % (2 * m)) * 7 <= 12 * m
    )


def good(m, T):
    u = halfmask(m, T[-1], 1)
    for v in T[:-1]:
        u &= halfmask(m, v, 0)
    return u


def center(x, m):
    return min(x % m, -x % m)


def norm(m, T):
    return min(
        tuple(sorted(center(x * r, m) for x in T[:-1])) + (center(T[-1] * r, m),)
        for y in T[:-1]
        if y % 7
        for r in [pow(y, -1, m)]
    )


def no_stationary_zero():
    units = [i for i in range(1, 25) if i % 7]
    S = set()
    for n in (1, 2):
        for s in combinations_with_replacement(units, 4 - n):
            for h in combinations_with_replacement((7, 14, 21), n):
                for v in range(25):
                    T = (1,) + s + h + (v,)
                    if not good(49, T):
                        S.add(norm(49, T))
    check(len(S) == 30, S)
    lifted = set()
    for T in S:
        for W in product(*[{center(x + 49 * j, 343) for j in range(7)} for x in T[1:]]):
            if not good(343, (1,) + W):
                lifted.add(norm(343, (1,) + W))
    expected = {norm(343, (1, 4, 6, 10, h, 1)) for h in range(7, 172, 7) if h % 49}
    expected.add((1, 3, 4, 5, 168, 168))
    check(lifted == expected and len(lifted) == 22, lifted)
    print("49 and 343 grids", len(S), len(lifted), flush=True)


@lru_cache(None)
def tailmask(v, d, b):
    return sum(
        1 << i
        for i in range(343)
        if 98 + v <= (2 * i * v + 98 * d + b * 343) % 686 <= 588 - v
    )


def tail(C, free):
    count = 0
    for e in product(range(7), repeat=len(C) - 1):
        if not any(e):
            continue
        count += 1
        for l in range(1, 7):
            r = tailmask(C[0], 0, 0)
            for j, (v, d) in enumerate(zip(C[1:], e), 1):
                r &= tailmask(v, d * l % 7, int(j == len(C) - 1))
            if free:
                # Three distinct classes mod 49 over one class mod 7.
                r = any(
                    sum(bool(r & column) for column in group) >= 3 for group in groups
                )
            if r:
                break
        else:
            raise ValueError((C, e))
    print("tail", C, count, flush=True)


groups = [
    [sum(1 << i for i in range(j, 343, 49)) for j in range(k, 49, 7)] for k in range(7)
]


# Stationary zero modulo 49. Only the digit slopes, not the actual
# signed speeds in the continuous offsets, are rescaled by a unit.
def slope_key(T):
    return min(
        tuple(sorted(center(x * r, 49) for x in T))
        for y in T
        if y % 7
        for r in [pow(y, -1, 49)]
    )


@lru_cache(None)
def cells(v):
    return tuple(
        sum(1 << i for i in range(49) if 7 <= (v * i + j) % 49 < 42) for j in range(49)
    )


@lru_cache(None)
def forbidden_table(c, d):
    # Bits index the two final cell labels. A bit is set if no
    # translate in the specified byte of the prefix can rescue them.
    pairs = [x & y for x in cells(c) for y in cells(d)]
    cols = [sum(1 << i for i, y in enumerate(pairs) if y >> j & 1) for j in range(49)]
    tab = []
    for i in range(0, 49, 8):
        row = [(1 << len(pairs)) - 1]
        for x in cols[i : i + 8]:
            row += [y & ~x for y in row]
        tab.append(row)
    return tab


def covers(T):
    _, a, b, c, d = T
    A, B, C, D, E, F0, G = forbidden_table(c, d)
    for i, p in enumerate(cells(a)):
        p &= cells(1)[0]
        for j, q in enumerate(cells(b)):
            x = q & p
            r = (
                A[x & 255]
                & B[(x >> 8) & 255]
                & C[(x >> 16) & 255]
                & D[(x >> 24) & 255]
                & E[(x >> 32) & 255]
                & F0[(x >> 40) & 255]
                & G[x >> 48]
            )
            while r:
                k, l = divmod((r & -r).bit_length() - 1, 49)
                yield (i, j, k, l)
                r &= r - 1


@lru_cache(None)
def powers(v, mover, M, n):
    # Coordinates of a starting box have denominator 49*M, M=1 or 2.
    tab = []
    for x in range(49 * M):
        s = (2 * n * x + (49 * M if mover and n % 2 == 0 else 0)) % (98 * M)
        t = (1 << 49) - 1
        for i in range(s // (2 * M), (s + 2 * n - 1) // (2 * M) + 1):
            t &= cells(v)[i % 49]
        tab.append(t)
    return tab


def four_light():
    keys = {
        slope_key((1,) + t)
        for t in combinations_with_replacement([x for x in range(1, 25) if x % 7], 3)
    }
    hits = 0
    for T in keys:
        _, a, b, c = T
        S = []
        last = cells(c)
        for x, p in enumerate(cells(a)):
            p &= cells(1)[0]
            for y, q in enumerate(cells(b)):
                mask = p & q
                for z, r in enumerate(last):
                    if not (mask & r):
                        S.append((x, y, z))
        if not S:
            continue
        hits += 1
        for j in range(-1, 4):
            R = S
            for n in (2, 3):
                H, A, B, C = [powers(v, i == j, 1, n) for i, v in enumerate(T)]
                h = H[0]
                R = [(x, y, z) for x, y, z in R if not (h & A[x] & B[y] & C[z])]
            check(not R, (T, j, R[:1]))
    check((len(keys), hits) == (506, 7), (len(keys), hits))
    print("four light rows", len(keys), hits, flush=True)


def five_light():
    keys = {
        slope_key((1,) + t)
        for t in combinations_with_replacement(range(1, 25), 4)
        if sum(x % 7 == 0 for x in t) <= 1
    }
    cases = []
    hits = total = 0
    for T in sorted(keys):
        S = list(covers(T))
        if not S:
            continue
        total += len(S)
        hits += 1
        for j in range(5):
            if j and T[j] == T[j - 1]:
                continue
            R = S
            for n in range(2, 6):
                H, A, B, C, D = [powers(v, i == j, 1, n) for i, v in enumerate(T)]
                h = H[0]
                R = [
                    (x, y, z, w)
                    for x, y, z, w in R
                    if not (h & A[x] & B[y] & C[z] & D[w])
                ]
                if not R:
                    break
            if not R:
                continue
            cases.append((T, j, len(R)))
            if T == (1, 2, 9, 10, 19):
                U = [
                    tuple(2 * x + y for x, y in zip((0,) + t, e))
                    for t in R
                    for e in product(range(2), repeat=5)
                ]
                for n in range(1, 6):
                    H, A, B, C, D = [powers(v, i == j, 2, n) for i, v in enumerate(T)]
                    U = [
                        (u, x, y, z, w)
                        for u, x, y, z, w in U
                        if not (H[u] & A[x] & B[y] & C[z] & D[w])
                    ]
                check(not U, U)
            else:
                k = j + 1
                check(
                    T[j] == T[k]
                    and all(
                        ((0,) + x)[k] - ((0,) + x)[j] in (-25, -24, 24, 25) for x in R
                    ),
                    (T, j),
                )
    check((len(keys), hits, total) == (4048, 405, 3523336), (len(keys), hits, total))
    check(
        cases
        == [
            ((1, 1, 1, 24, 24), 3, 24),
            ((1, 1, 4, 6, 10), 0, 32),
            ((1, 1, 11, 18, 20), 0, 12),
            ((1, 2, 9, 10, 19), 1, 4),
        ],
        cases,
    )
    print("five light rows", len(keys), hits, total, cases, flush=True)


def six():
    no_stationary_zero()
    tail((1, 4, 6, 10, 1), True)
    tail((2, 6, 8, 10, 7, 7), False)
    four_light()
    five_light()


def barrier(p, row):
    m, u, v, a, b = row
    q = m * p * p
    M = lcm(*range(1, p))
    # Start from the least positive representative of each residue.
    w = list(range(q))
    for i in range(1, q):
        if i % p:
            j = (i - 1) % m + 1
            w[i] = j + m * M * ((i - j) * pow(m * M, -1, p * p) % (p * p))
    special = [m * p * M]
    if m == 4:
        special.append(3 * q // 4 if u == 2 else 3 * q // 2)
    else:
        special.extend([2 * q // 3, 5 * q // 2])
    movers = {u * p * p: a * p * p, v * p * p: b * p * p}
    for x in special:
        check(x % q and x % q not in movers, x)
        w[x % q] = x
    dyadic = 1 << p.bit_length()
    for i in range(1, q):
        for j in range(2 * p):
            y = w[i] + j * q * M
            if all(
                center(y + h * movers.get(i, 0), q * h) >= 2 * h for h in (p, dyadic)
            ):
                w[i] = y
                break
        else:
            raise ValueError((p, row, i))
    step = 2 * p * q * M
    w[2] += step * ((1 - w[2]) * pow(step, -1, w[1]) % w[1])
    check(gcd(w[1], w[2]) == 1, row)
    check(all(x > 0 and x % q == i for i, x in enumerate(w) if i), row)
    check(
        all(
            center(w[i] + h * movers.get(i, 0), q * h) >= 2 * h
            for i in range(1, q)
            for h in (p, dyadic)
        ),
        row,
    )
    # A stationary zero or an exact mover-center cancellation kills the base grid.
    for t in range(q):
        check(
            any((t * w[i] + movers.get(i, 0)) % q == 0 for i in range(1, q)),
            (p, row, t),
        )
    for h in range(2, p):
        for t in range(h * q):
            if gcd(t, h) == 1:
                check(
                    any(
                        (t * w[i] + h - 1) % (q * h) < 2 * h - 1
                        for i in range(1, q)
                        if i not in movers
                    ),
                    (p, row, h, t),
                )


def obstructions():
    for p in (5, 7, 11):
        for row in [
            (4, 2, 1, 2, 2),
            (4, 1, 3, 1, 1),
            (6, 1, 5, 1, 1),
            (6, 2, 1, 2, -1),
        ]:
            barrier(p, row)
    print("exceptional grid barriers passed")


if __name__ == "__main__":
    five()
    six()
    obstructions()
