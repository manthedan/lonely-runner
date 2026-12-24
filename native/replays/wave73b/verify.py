"""Exact dyadic cover replay. Bit positions represent classes or lift assignments.
The two integer dictionaries adapt the Wave 72B and Wave 70B replays.
"""

from concurrent.futures import ProcessPoolExecutor
from itertools import combinations_with_replacement as multisets, product
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import sys

try:
    import oracle
except ModuleNotFoundError:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import oracle


def check(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def bits(x):
    while x:
        y = x & -x
        yield y.bit_length() - 1
        x -= y


def mask(seq, m):
    a = 0
    for i in seq:
        a |= 1 << (i % m)
    return a


@lru_cache(None)
def cols(n, m, j):
    d = m >> j
    log = [
        i
        for i in range(d)
        if min(pow(3, i, 4 * d), -pow(3, i, 4 * d) % (4 * d)) * n <= 4 * d
    ]
    return [
        mask((i + x for x in log), d) * (((1 << m) - 1) // ((1 << d) - 1))
        for i in range(d)
    ]


def fold(v, d):
    return v & v >> d & v >> (2 * d) & v >> (3 * d) & ((1 << d) - 1)


def outside(n, e):
    s = (0, 1, 3, 5, 7, 10, 12, 14) + ((1,) if e else (8,))
    L = [
        [(cols(n, 32, j)[i % (32 >> j)], cols(n, 64, j)[i], i) for i in r]
        for j, r in zip(
            [0] * 8 + [e],
            [[0]]
            + [range(x, 64 >> j, 8 if j else 16) for x, j in zip(s[1:], [0] * 7 + [e])],
        )
    ]
    A = {}
    for z in product(*L):
        a = b = 0
        for p, q, _ in z:
            a |= p
            b |= q
        key = fold(a, 8) ^ 255, fold(b, 16) ^ 65535
        A.setdefault(key, []).append(tuple(i for _, _, i in z))
    return A


def inside(b, c, A):
    U = {}
    for x, y in A:
        for p in range(256):
            if p & x == x and p.bit_count() <= b:
                U.setdefault(p, {}).setdefault(y, []).append((x, y))
    C = [(mask(a, 8) * 257, a) for a in multisets(range(8), c)]
    for p, Y in U.items():
        M = {}
        for ls in multisets(list(bits(p)), b - p.bit_count()):
            T = tuple(bits(p)) + ls
            for t in product(*[(i, i + 8) for i in T]):
                q = mask((i + j for i in t for j in (0, 1)), 16)
                for r, a in C:
                    v = q | r
                    if v not in M:
                        M[v] = [k for y in Y if y & v == y for k in Y[y]]
                    if M[v]:
                        yield t, a, M[v]


def tables(pairs):
    # Return bitsets of binary lift choices filling each class.
    h = len(pairs)
    full = (1 << (1 << h)) - 1
    Z = []
    for j, (i, M) in enumerate(pairs):
        d = len(M) // 2
        all1 = (full // ((1 << (1 << j)) + 1)) << (1 << j)
        Z.extend(((M[i], full ^ all1), (M[i + d], all1)))
    return full, Z


def lifted(n, m, seq):
    return tables([(i, cols(n, m, j)) for i, j in seq])


def fills(n, m, e, idx):
    full, Z = lifted(n, m, [(i, 0) for i in idx[1 : 9 - e]] + [(idx[-1], 1)] * e)
    a = [0] * m
    for x, y in Z + [(cols(n, m, 0)[0], full)]:
        for i in bits(x):
            a[i] |= y
    d = m // 4
    return [a[i] & a[i + d] & a[i + 2 * d] & a[i + 3 * d] for i in range(d)]


def raise_all(idx, j, step):
    return tuple(i + ((j >> k) & 1) * s for k, (i, s) in enumerate(zip(idx, step)))


LOW = (1 << 32) - 1
ALL = (1 << 256) - 1


def joint(n, e, v):
    Y = fills(n, 128, e, v)
    # Project the 1024 shell to period 128 and ask for at least two hits.
    a = [0] * 128
    b = [0] * 128
    even = [0] * 64
    for j, i in enumerate(v):
        r = e if j == 8 else 0
        M = cols(n, 256, r)
        d = 64 >> r
        L = ALL // ((1 << (1 << (j - 1))) + 1) if j else ALL
        for x, z in ((M[i], L), (M[i + d], ALL ^ L)):
            if r:
                for h in bits((x | x >> 64) & ((1 << 64) - 1)):
                    even[h] |= z
            else:
                for h in bits((x | x >> 128) & ((1 << 128) - 1)):
                    b[h] |= a[h] & z
                    a[h] |= z
    H = [(b[i] & b[i + 64]) | (even[i] & (b[i] | b[i + 64])) for i in range(64)]
    Y.extend(H[i] | H[i + 32] for i in range(32))
    Y.extend(H[i] & H[i + 32] for i in range(32))
    return Y


def options(n, t, a):
    W = [(0, 0, 0)]
    for i, j in [(i, 2) for i in t] + [(i, 3) for i in a]:
        M = cols(n, 128, j)
        Q = cols(n, 256, j)
        R = []
        for k in (i, i + len(M) // 2):
            x = (Q[k] | Q[k + len(M)]) & LOW
            if j == 2:
                R.extend((g | M[k], p | x, q | (p & x)) for g, p, q in W)
            else:
                R.extend((g | M[k], p | x, q | x) for g, p, q in W)
        W = R
    return W


@lru_cache(None)
def extras(n, r, d):
    M = cols(n, 256, 4)
    A = []
    for L in multisets(range(8), d):
        g = mask(L, 8)
        if r & ~g:
            continue
        p = 0
        for i in L:
            p |= (M[i] | M[i + 8]) & LOW
        A.append((L, g * 0x1010101, p, p))
    return A


def index(Z):
    size = (len(Z) + 7) // 8
    M = [bytearray(size) for i in range(32)]
    for i, z in enumerate(Z):
        v = 1 << (i % 8)
        for j in bits(z):
            M[j][i // 8] |= v
    one = (1 << len(Z)) - 1
    T = []
    for j in range(8):
        P = {0: one}
        for h in range(j, 32, 8):
            x = int.from_bytes(M[h], "little")
            P.update({k + (1 << h): v & x for k, v in P.items()})
        T.append((0x1010101 << j, P))
    return T


def search(n, e, b, c, part, parts):
    d = n - 10 - b - c
    A = outside(n, e)
    groups = {}
    for t, a, ls in inside(b, c, A):
        groups.setdefault(tuple(ls), set()).add((tuple(sorted(t)), a))
    M = (1 << 32) - 1
    cache = {}
    passed = actual = 0
    for ls, ts in sorted(groups.items(), key=lambda x: len(x[0])):
        # Shard only the largest groups. Every protected tuple goes to one worker.
        ts = sorted(ts)[part::parts]
        if not ts:
            continue
        I = [v for k in ls for v in A[k]]
        Z = [next_upper(n, 128, e, v) for v in I]
        T = index(Z)
        for t, a in ts:
            W = options(n, t, a)
            for j, (w, p, pp) in enumerate(W):
                g = M & ~w
                z0 = (1 << len(I)) - 1
                z1 = z2 = z3 = z0
                for q, P in T:
                    if q & g:
                        h = P[q & g]
                        if d == 1:
                            z1 = (z1 & h) | z0
                            if not z1:
                                break
                        elif d == 2:
                            z2 = (z2 & h) | z1
                            if not z2:
                                break
                            z1 = (z1 & h) | z0
                        else:
                            z3 = (z3 & h) | z2
                            if not z3:
                                break
                            z2 = (z2 & h) | z1
                            z1 = (z1 & h) | z0
                        z0 &= h
                else:
                    for i in bits((z1, z2, z3)[d - 1]):
                        passed += 1
                        v = I[i]
                        if v not in cache:
                            cache[v] = joint(n, e, v)
                        Y = cache[v]
                        U = (1 << 256) - 1
                        demand = g & ~Z[i]
                        req = (demand | demand >> 8 | demand >> 16 | demand >> 24) & 255
                        for L, mm, x, xx in extras(n, req, d):
                            # Demand both projected classes at zero protected hits, one at a singleton.
                            holes = (
                                (g & ~mm)
                                | ((LOW & ~(pp | xx | (p & x))) << 32)
                                | ((LOW & ~(p | x)) << 64)
                            )
                            V = U
                            for y in bits(holes):
                                V &= Y[y]
                                if not V:
                                    break
                            if V:
                                actual += V.bit_count()
                                yield t, a, j, L, v, V
    yield passed, actual


@lru_cache(4096)
def pro(n, m, seq):
    full, Z = lifted(n, m, seq)
    u = [0] * (m // 4)
    for x, y in Z:
        for i in bits(x & ((1 << (m // 4)) - 1)):
            u[i] |= y
    return full, u


@lru_cache(32768)
def next_upper(n, m, e, idx):
    a = b = 0
    M = cols(n, m, 0)
    for i in idx[: 9 - e]:
        v = M[i] | M[i] >> (m // 2)
        b |= a & v
        a |= v
    d = m // 4
    y = b & (b >> d)
    if e:
        x = cols(n, m, 1)[idx[-1]]
        y |= (x | (x >> d)) & (b | (b >> d))
    return y & ((1 << d) - 1)


def expand(n, m, e, seq, idx):
    V, P = pro(n, m, seq)
    d = m // 4
    U = next_upper(n, m, e, idx)
    for i in bits(U ^ ((1 << d) - 1)):
        V &= P[i]
        if not V:
            return
    Y = fills(n, m, e, idx)
    for j in bits(V):
        C = (1 << 256) - 1
        for h in bits(U):
            if not (P[h] >> j) & 1:
                C &= Y[h]
                if not C:
                    break
        if C:
            S = tuple(
                (i + ((j >> k) & 1) * (m >> (r + 1)), r) for k, (i, r) in enumerate(seq)
            )
            for l in bits(C):
                yield S, (0,) + raise_all(idx[1:], l, [m // 2] * 7 + [(m // 2) >> e])


def run(n, e, b, c, part, parts):
    count = 0
    for case in search(n, e, b, c, part, parts):
        if len(case) == 2:
            return case + (count,)
        t, a, j, L, v, V = case
        s = raise_all(t + a, j, [16] * b + [8] * c)
        seq = tuple(zip(s + L, [2] * b + [3] * c + [4] * len(L)))
        for w in bits(V):
            idx = (0,) + raise_all(v[1:], w, [64] * 7 + [64 >> e])
            for S, I in expand(n, 256, e, seq, idx):
                count += 1
                for z in expand(n, 512, e, S, I):
                    raise ArithmeticError((n, e, b, c, z))
    raise ArithmeticError("missing census")


def infeas(rows):
    # Pivots only propose certificates. Check each against the original rows.
    original = [r[:] for r in rows]
    basis = list(range(len(rows[0]) - 1, len(rows[0]) - 1 + len(rows)))
    free = list(range(len(rows[0]) - 1))
    cost = [-1] * len(free) + [0]
    den = 1
    for step in range(512):
        if min(cost[:-1]) >= 0:
            return False
        i = cost.index(min(cost[:-1]))
        choices = [
            (F(r[-1], r[i]), basis[k], k) for k, r in enumerate(rows) if r[i] > 0
        ]
        if not choices:
            return False
        j = min(choices)[2]
        a = rows[j]
        pivot = a[i]

        def transform(r):
            z = [(v * pivot - u * r[i]) // den for v, u in zip(r, a)]
            z[i] = -r[i]
            return z

        cost = transform(cost)
        rows = [transform(r) for r in rows]
        rows[j] = a
        a[i] = den
        free[i], basis[j] = basis[j], free[i]
        den = pivot
        if cost[-1] > den:
            y = [
                rows[basis.index(k)][-1] if k in basis else 0 for k in range(len(free))
            ]
            check(
                min(y) >= 0
                and all(
                    sum(w * (entry - r[-1]) for w, entry in zip(y, r)) < 0
                    for r in original
                ),
                "prefix separation",
            )
            return True
    return False


def survives(a, h, cap=6, j0=5):
    # Scale each row by 2*d*t, with dyadic parameter t/u. Add the scale
    # to each coefficient for the dictionary and remove it on verification.
    d = 1 << h
    j = h - j0
    rows = []
    for r in range(-j, cap + 1):
        t = 1 << max(0, r)
        u = 1 << max(0, -r)
        row = []
        for i in range(j):
            l = 1 << i
            v = ((2 * (a + 1) * l * t - 1 + d * u) // (2 * d * u)) * u
            row.append(
                min((2 * v - u * (i > 0 and l * t == u)) * d - 2 * a * l * t, d * u)
            )
        row.append(
            min(
                2 * d * u,
                2 * ((a + 1) * (1 << j) * t - d * u * ((a * (1 << j) * t) // (d * u)))
                - d * u * (r <= -j),
            )
            - (a * a * t * (d - 2 * (1 << j)) // (d * d))
        )
        rows.append([x + 2 * d * t for x in row] + [2 * d * t])
    t = 1 << (cap + 1)
    rows.append(
        [2 * t * d + d] * j
        + [2 * t * d + 2 * d - a * a * t * (d - 2 * (1 << j)) // (d * d), 2 * t * d]
    )
    return not infeas(rows)


def weights(b, n, w, cap):
    shells = [1 << j for j in range(b.bit_length() - w)]
    # Dictionary rows are common-denominator numerators with RHS last.
    rows = []
    for j in range(1 - len(shells), cap + 1):
        t, d = 1 << max(j, 0), 1 << max(-j, 0)
        row = [
            d
            * (2 * ((4 * b * l * t + n * d) // (2 * n * d)) - int(l > 1 and l * t == d))
            for l in shells
        ]
        rows.append(row + [2 * t])
    rows.append([4 * b * l * (2 << cap) + n for l in shells] + [2 * n * (2 << cap)])
    basis = list(range(len(shells), len(shells) + len(rows)))
    free = list(range(len(shells)))
    cost = [-l for l in shells] + [0]
    den = 1
    for step in range(512):
        if min(cost[:-1]) >= 0 or b * cost[-1] * 2 > (n - 2) * den:
            break
        i = cost.index(min(cost[:-1]))
        j = min((F(r[-1], r[i]), basis[k], k) for k, r in enumerate(rows) if r[i] > 0)[
            2
        ]
        a = rows[j]
        pivot = a[i]

        def transform(r):
            z = [(v * pivot - u * r[i]) // den for v, u in zip(r, a)]
            z[i] = -r[i]
            return z

        cost = transform(cost)
        rows = [transform(r) for r in rows]
        rows[j] = a
        a[i] = den
        free[i], basis[j] = basis[j], free[i]
        den = pivot
    vals = [rows[basis.index(i)][-1] if i in basis else 0 for i in range(len(shells))]
    return shells, vals, den


def certify(b, n, w):
    cap = 6
    ls, y, den = weights(b, n, w, cap)
    check(den > 0 and min(y) >= 0, "weight signs")
    mass = sum(l * v for l, v in zip(ls, y))
    check(4 * b * mass * (2 << cap) + n * sum(y) <= 2 * n * (2 << cap) * den, "tail")
    delta = 2 * b * mass - (n - 2) * den
    if delta < 0:
        return False
    exact = {l for l, v in zip(ls, y) if v > 0}
    for j in range(1 - len(ls), cap + 1):
        num, div = 1 << max(j, 0), 1 << max(-j, 0)
        cost = 0
        for l, v in zip(ls, y):
            rounded = (4 * b * l * num + n * div) // (2 * n * div)
            cost += v * div * (2 * rounded - int(l > 1 and l * num == div))
        check(cost <= 2 * num * den, "finite column")
        if cost == 2 * num * den and div > 1:
            exact.discard(div)
    return delta > 0 or len(exact) >= 2


def children(a, h):
    offsets = (5, 4, 6, 3) if h <= 14 else (4, 5)
    return [
        x
        for i in a
        for x in (2 * i, 2 * i + 1)
        if all(survives(x, h, 6, k) for k in offsets if k < h)
    ]


def branch(i):
    a = [i]
    leaves = 0
    for h in range(14, 32):
        if not a:
            break
        B = 1 << h
        for x in a:
            for m in range(B * B // (x + 1) + 1, B * B // x + 1):
                if m < 2 * B and (m - B) ** 2 >= m:
                    check(certify(B, 2 * m, 2), ("leaf", B, m))
                    leaves += 1
        a = children(a, h + 1)
    return a, leaves


def controls():
    for n in (20, 21):
        check(oracle.exact_L(range(1, n))[0] == F(1, n), "equality")
        for e in (0, 1):
            s = (0, 1, 3, 5, 7, 10, 12, 14) + ((9,) if e else (8,))
            v = [pow(3, -i, 64) for i in s[: 9 - e]] + [2 * pow(3, -9, 32)] * e
            v += [4 * (2 * i + 1) for i in range(n - 11)] + [16]
            check(oracle.exact_p_N(v, n) > 0, "orbit positive measure")
        for m in (32, 64, 128, 256):
            for r in range(5):
                for i, row in enumerate(cols(n, m, r)):
                    u = pow(3, -i, 4 * m) << r
                    y = mask(
                        (
                            j
                            for j in range(m)
                            if min(
                                u * pow(3, j, 4 * m) % (4 * m),
                                -u * pow(3, j, 4 * m) % (4 * m),
                            )
                            * n
                            <= 4 * m
                        ),
                        m,
                    )
                    check(y == row, "signed hit mask")


def main():
    controls()
    a = list(range(16, 32))
    for h in range(6, 15):
        a = children(a, h)
    check(len(a) == 72, "initial frontier")
    jobs = {}
    with ProcessPoolExecutor(max_workers=14) as pool:
        # Start the largest tasks first.
        for n in (21, 20):
            for total in range(n - 11, 7, -1):
                for b in range(total, 4, -1):
                    for e in (1, 0):
                        if b < 5 + e:
                            continue
                        key = n, e, b, total - b
                        parts = 2 if n == 21 and e and total == 10 and b >= 8 else 1
                        jobs[key] = [
                            pool.submit(run, *key, i, parts) for i in range(parts)
                        ]
                if n == 21 and total == 10:
                    paths = [pool.submit(branch, i) for i in reversed(a)]
        result = []
        leaves = 0
        for job in paths:
            cells, num = job.result()
            result.extend(cells)
            leaves += num
        old = sorted({i >> 18 for i in result})
        check(
            len(result) == 117
            and old == [9830, 10532, 10922, 11468, 11702, 13653, 15018, 15213, 16383],
            "surviving cells",
        )
        if leaves != 1193:
            raise AssertionError(("terminal certificates", leaves))
        groups = [[x for x in result if x >> 18 == ancestor] for ancestor in old]
        sizes = tuple(map(len, groups))
        if sizes != (3, 2, 5, 2, 4, 11, 3, 3, 84):
            raise AssertionError(("group sizes", sizes))
        ratios = (F(3, 5), F(9, 14), F(2, 3), F(7, 10),
                  F(5, 7), F(5, 6), F(11, 12), F(13, 14))
        for group, ratio in zip(groups[:8], ratios):
            for x in group:
                for endpoint in (x, x + 1):
                    if not abs(endpoint - (1 << 32) * ratio) < 20:
                        raise AssertionError(("endpoint", endpoint, ratio))
        if min(groups[8]) != (1 << 32) - 131072:
            raise AssertionError(("ninth minimum", min(groups[8])))
        print(
            "leaf certificates", leaves, "final prefixes", len(result), old, flush=True
        )
        for n in (20, 21):
            for e in (0, 1):
                for total in range(8, n - 10):
                    stats = [
                        f.result()
                        for (N, E, b, c), ls in jobs.items()
                        if (N, E, b + c) == (n, e, total)
                        for f in ls
                    ]
                    counts = tuple(map(sum, zip(*stats)))
                    check(
                        len(counts) == 3 and counts[0] >= 1 and counts[2] == 0,
                        ("census", n, e, total, counts),
                    )
                    print(
                        "N, orbit, b+c, coarse pairs, joint assignments, full 1024 covers",
                        n,
                        e,
                        total,
                        *counts,
                        flush=True,
                    )


if __name__ == "__main__":
    main()
