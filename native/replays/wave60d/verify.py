"""Wave 60D. Exact digit, phase-cell and continuous-window certificates."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product, combinations_with_replacement, combinations
from math import gcd


def check(condition, info):
    if not condition:
        raise ValueError(info)


@lru_cache(None)
def halfmask(m, v, b):
    return sum(
        1 << i
        for i in range(1, m // 2 + 1)
        if 2 * m <= ((2 * i * v + b * m) % (2 * m)) * 7 <= 12 * m
    )


def good(m, T):
    u = halfmask(m, T[0], 0)
    for i, v in enumerate(T[1:], 1):
        u &= halfmask(m, v, int(i >= 4))
    return u


def center(x, m):
    return min(x % m, -x % m)


def norm(m, T):
    return min(
        tuple(sorted(center(x * r, m) for x in T[:4]))
        + tuple(sorted(center(x * r, m) for x in T[4:]))
        for y in T[:4]
        if y % 7
        for r in [pow(y, -1, m)]
    )


def small():
    S = set()
    for a in combinations_with_replacement(range(1, 25), 3):
        if not any(x % 7 == 0 for x in a):
            continue
        for b in combinations_with_replacement(range(25), 2):
            if sum(x % 7 == 0 for x in a + b) > 2:
                continue
            T = (1,) + a + b
            if not good(49, T):
                S.add(norm(49, T))
    check(len(S) == 162, len(S))
    m = 343
    R = set()
    for T in S:
        for W in product(*[{center(x + 49 * j, m) for j in range(7)} for x in T[1:]]):
            if not good(m, (1,) + W):
                R.add(norm(m, (1,) + W))
    check(len(R) == 3378, len(R))
    return R


# Cell-mask routines adapted from Wave 56D.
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
def powers(v, mover, n):
    # Left endpoints in units 1/98. The mover correction vanishes at odd n.
    tab = []
    for x in range(49):
        s = (2 * n * x + (49 if mover and n % 2 == 0 else 0)) % 98
        t = (1 << 49) - 1
        for i in range(s // 2, (s + 2 * n - 1) // 2 + 1):
            t &= cells(v)[i % 49]
        tab.append(t)
    return tab


def four_light():
    keys = {
        slope_key((1,) + t)
        for t in combinations_with_replacement([x for x in range(1, 25) if x % 7], 3)
    }
    hits = 0
    exceptions = []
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
        for j in list(combinations(range(4), 2)) + list(combinations(range(4), 1)):
            R = S
            for n in (2, 3):
                H, A, B, C = [powers(v, i in j, n) for i, v in enumerate(T)]
                h = H[0]
                R = [(x, y, z) for x, y, z in R if not (h & A[x] & B[y] & C[z])]
            if R:
                exceptions.append((T, j, len(R)))
                check(all(x in (24, 25) for x, y, z in S), S)
    check(
        sorted(exceptions) == [((1, 1, 2, 6), j, 12) for j in [(0, 2), (1, 2)]],
        exceptions,
    )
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
        for j in sorted(
            {
                tuple(
                    sorted(
                        (
                            T.index(T[a]),
                            T.index(T[b]) if T[a] != T[b] else T.index(T[a]) + 1,
                        )
                    )
                )
                for a, b in combinations(range(5), 2)
            }
        ):
            R = S
            for n in range(2, 7 if T == (1,) * 5 else 6):
                H, A, B, C, D = [powers(v, i in j, n) for i, v in enumerate(T)]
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
            ok = {x for x in range(1, 5) if T[x] == T[0] and x not in j}
            check(T != (1,) * 5 and 0 in j and 1 <= len(ok) <= 2, (T, j))
            check(all(any(abs(2 * r[k - 1] - 49) <= 5 for k in ok) for r in R), (T, j))
            cases.append((T, j, len(R)))
    check(
        (len(keys), hits, total, len(cases)) == (4048, 405, 3523336, 45),
        (len(keys), hits, total, len(cases)),
    )
    print("Five light rows", len(keys), hits, total, len(cases), flush=True)


def masses():
    for b in (1, 2):
        for a in range(1, 36):
            if gcd(a, b) > 1:
                continue
            # Image coordinate is a*x shifted by an integer mod b.
            mass = F(
                sum(
                    max(0, min(12 * a, 70 * i + 5 * b) - max(10 * a, 70 * i - 5 * b))
                    for i in range(a + 1)
                ),
                2 * a * b,
            )
            check(mass <= (F(7, 12) if (a, b) == (6, 1) else F(5, 13)), (a, b, mass))


def template(T, h=None, m=343):
    U = T[:4] if h is None else tuple(x for i, x in enumerate(T[:4]) if i != h)

    def scale(r):
        return tuple(sorted(center(x * r, m) for x in U)) + tuple(
            sorted(center(x * r, m) for x in T[4:])
        )

    return min(
        (scale(r) for r in range(1, m // 2 + 1) if r % 7), key=lambda x: (max(x), x)
    )


def classify(T):
    for x in set(T[:4]) & set(T[4:]):
        if x % 7:
            r = pow(x, -1, 343)
            if sorted(center(r * y, 343) for y in T[4:]) == [1, 2] and any(
                center(r * y, 343) == 6 for y in T[:4]
            ):
                left = [center(r * y, 343) for y in T[:4]]
                left.remove(1)
                left.remove(6)
                for v, h in (left, left[::-1]):
                    if h % 7 == 0:
                        return "core"
    return min(
        [template(T)] + [template(T, h) for h, x in enumerate(T[:4]) if not x % 7],
        key=lambda x: (max(x), len(x), x),
    )


@lru_cache(None)
def mask(m, v, b, e):
    return sum(
        1 << i
        for i in range(m)
        if 2 * m // 7 + v
        <= (2 * v * i + m * b + 2 * m // 7 * e) % (2 * m)
        <= 12 * m // 7 - v
    )


def splits(C, m):
    for e in product(range(7), repeat=len(C) - 1):
        if next((x for x in e if x), 0) != 1:
            continue

        def passing(l):
            s = -1
            for j, (v, a) in enumerate(zip(C, (0,) + e)):
                s &= mask(m, v, int(j >= len(C) - 2), a * l % 7)
            return s

        yield e, tuple(passing(l) for l in (1, 2, 3))


@lru_cache(None)
def gaps(v):
    g = gcd(v, 343)
    m = 343 // g
    w = v // g
    # All shifts of a translated open arc remove at most 2m/7 consecutive labels.
    columns = [0] * m
    for i in range(343):
        columns[w * i % m] |= 1 << i
    r = sum(columns[2 * m // 7 :])
    out = []
    for j in range(m):
        out.append(r)
        r ^= columns[j] | columns[(j + 2 * m // 7) % m]
    return tuple(out)


heavy_gaps = tuple(z for h in range(7, 172, 7) if h % 49 for z in gaps(h))


def loss(s, patterns):
    return s.bit_count() - min((s & z).bit_count() for z in patterns)


def five_tail():
    for C, E in [
        ((1, 12, 20, 1, 2), []),
        ((1, 3, 4, 1, 3), []),
        ((1, 1, 6, 1, 2), [(1, 0, 0, 0), (1, 6, 1, 2)]),
        ((1, 2, 6, 1, 2), [(1, 0, 0, 0)]),
        ((1, 6, 6, 1, 2), [(0, 1, 0, 0), (1, 0, 0, 0)]),
    ]:
        left = [
            e
            for e, sets in splits(C, 343)
            if not any(all(s & z for z in heavy_gaps) for s in sets)
        ]
        check(left == E, (C, left))


def core():
    exceptions = []
    for e, sets in splits((1, 6, 1, 2), 343):
        tests = [(s, s.bit_count() - loss(s, heavy_gaps)) for s in sets]
        check(any(7 * n > 3 * s.bit_count() for s, n in tests), e)
        for v in range(1, 172):
            if v in (1, 2, 6) or v % 49 == 0:
                continue
            if all(n <= loss(s, gaps(v)) for s, n in tests):
                exceptions.append((e, v))
                check(
                    any(
                        all(s & z & w for z in heavy_gaps for w in gaps(v))
                        for s in sets
                    ),
                    (e, v),
                )
    check(exceptions == [((1, i, i), 3) for i in (1, 3, 5)], exceptions)


def shallow():
    rest = []
    counts = [0, 0, 0]
    for T in small():
        key = classify(T)
        if key == "core":
            counts[0] += 1
        elif key in ((1, 12, 20, 1, 2), (1, 3, 4, 1, 3)):
            counts[1] += 1
        else:
            counts[2] += 1
            for w in product(
                *[{center(x + 343 * j, 2401) for j in range(7)} for x in T[1:]]
            ):
                if not good(2401, (1,) + w):
                    C = template((1,) + w, m=2401)
                    check(C[0] % 7 and len(set(C)) < 6, C)
                    check(all(any(sets) for e, sets in splits(C, 2401)), C)
                    rest.append(C)
    check(counts == [3318, 42, 18] and len(rest) == 15, (counts, rest))
    print("Shallow stationary rows", counts, len(rest), flush=True)
    five_tail()
    core()


def threshold(m, d):
    B = m - 1
    return max(F(m * (j * d // B) + 1, j) for j in range(1, B))


def ranks(m, d):
    # Nodes A_a, D_b are the slopes of layers 1, m-1 divided by the layer number.
    # Arrows point from smaller to larger. A_0 is the reference speed z.
    B = m - 1
    edges = {(j, a): set() for j in (1, B) for a in range(d) if j == 1 or a}
    for h in range(1, (m * d - 2) // B + 1):
        if gcd(h, m) != 1:
            continue
        s = 1 if h % m == 1 else -1
        k = (h - s) // m
        for r in range(1, d) if h == d else [-h % d]:
            a = -k * pow(r, -1, d) % d
            b = -(h - k) * pow(r, -1, d) % d
            u, w = (1, a), (B, b)
            if s < 0:
                u, w = w, u
            edges[u].add(w)
    ranking = {}
    while edges:
        v = next((x for x in edges if not edges[x]), None)
        check(v is not None, edges)
        ranking[v] = len(edges)
        del edges[v]
        for e in edges.values():
            e.discard(v)
    return {v: i - ranking[1, 0] for v, i in ranking.items()}


def profile(m, d, u, w, eps):
    q = m * d
    P = ranks(m, d)
    z = min(i * d for i in range(1, m) if i not in (u, w)) + q * (
        4 * m * d * q * eps.denominator
    )
    V = {i * d: z + (i * d - z) % q for i in range(1, m)}
    for a in range(1, d):
        for j in range(1, m + 1):
            slot = (j * d + a) % q
            if slot == 1:
                V[slot] = 1
            else:
                v = j * z + 2 * q * j * P.get((j, a), 0)
                V[slot] = v + (slot - v) % q
                check(q * abs(V[slot] - j * z) <= eps * z, (slot, j))
    check(
        sorted(V) == list(range(1, q))
        and all(v > 0 and v % q == i for i, v in V.items()),
        V,
    )
    check(all(q * abs(V[i * d] - z) <= eps * z for i in range(1, m)), z)
    return z, V


def covered(m, d, z, V, x):
    # Open bad bands in the x coordinate. Only use z and stationary nonmultiples.
    scale = z * z
    target = x * z
    check(x < z, x)  # r=0 is blocked by speed 1
    for r in range(1, d):
        arcs = []
        for i, v in V.items():
            if i % d:
                for k in range(-r * i % d, 2 * d, d):
                    # Round strictly inside or to the exact endpoints in units 1/z.
                    arcs.append(
                        (((m * k - 1) * scale + v - 1) // v, (m * k + 1) * scale // v)
                    )
        end = z
        for l, h in sorted(arcs):
            if l >= end:
                break
            end = max(end, h)
            if end > target:
                break
        check(end > target, (m, d, r, end, x))


def rescue(m, d, z, V, x, movers, r):
    q = m * d
    for i, v in V.items():
        p = m * r * v + x * F(v, z) + movers.get(i, 0)
        check(center(p, q) >= 1 + (i in movers), (i, p, x, r))


def windows():
    eps = F(1, 10000)
    total = 0
    for m, d in [(4, 31), (4, 41), (6, 31), (6, 37), (6, 43), (6, 59)]:
        q = m * d
        H = threshold(m, d)
        x = H + 2 * eps
        k = (x + F(1, 2)) // 1
        r = (-k) % d or 1
        check(F(q - 1, m - 1) <= H < x < F(q, m - 1), H)
        cases = (
            [(2, w, 2, 2) for w in (1, 3)] + [(1, 3, s, s) for s in (-1, 1)]
            if m == 4
            else [(1, 5, s, s) for s in (-1, 1)]
            + [
                (2 * h % m, g % m, 2 * h * s, -g * s)
                for h, g, s in product((-1, 1), repeat=3)
            ]
        )
        for u, w, a, b in cases:
            z, V = profile(m, d, u, w, eps)
            covered(m, d, z, V, H - m * eps)
            movers = {u * d: a * d, w * d: b * d}
            rescue(m, d, z, V, x, movers, r)
            # A second witness, even with arbitrarily separated layers.
            for i in V:
                if i % d and i != 1:
                    V[i] += z * q * i
            rescue(m, d, z, V, F(q, m - 1), movers, 1)
            total += 1
    print("Continuous window certificates", total, flush=True)


if __name__ == "__main__":
    windows()
    shallow()
    four_light()
    masses()
    five_light()
