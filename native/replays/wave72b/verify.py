"""Exact replay for the digit and dyadic tests."""

from fractions import Fraction as F
from itertools import product, combinations
from pathlib import Path
import sys
from functools import lru_cache

try:
    import oracle
except ModuleNotFoundError:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import oracle


def check(p, detail):
    if not p:
        raise ArithmeticError(detail)


EXPECTED = {
    (0, 20): [(5, 0), (3, 2), (3, 19)],
    (1, 20): [(3, 13), (2, 109)],
    (0, 21): [(5, 0), (4, 142), (3, 647)],
    (1, 21): [(3, 399), (3, 1810)],
}


def mask(m, js):
    a = 0
    for j in js:
        a |= 1 << (j % m)
    return a


def needs(e, n, even=9):
    s = [i for i in (0, 1, 3, 5, 7, 8, 10, 12, 14) if i != 8 or not e]
    L = [
        next(i for i in range(128) if pow(3, i, 512) in (j, 512 - j))
        for j in range(1, 512 // n + 1, 2)
    ]

    def cols(i, f):
        return [
            tuple(
                mask(
                    m,
                    (
                        j + h + z
                        for z in range(0, m, m // f)
                        for h in L[: ((m * 4 // (n * f) + 1) // 2)]
                    ),
                )
                for m in (32, 64, 128)
            )
            for j in range(i, 128 // f, 16)
        ]

    C = [cols(i, 1) for i in s] + [cols(even, 2)] * e

    def fold(a, m):
        return (a | a >> m | a >> (2 * m) | a >> (3 * m)) & ((1 << m) - 1)

    for idx in product([0], *([range(4)] * (len(s) - 1) + [range(2)] * e)):
        p = q = 0
        for i, d in zip(idx, C):
            x, y, z = d[i]
            p |= x
            q |= y
        if fold(~p, 8).bit_count() <= 7:
            yield (fold(~p, 8), fold(~q, 16)), idx, C


@lru_cache(None)
def prelim(b):
    d = {}
    for t in combinations(range(16), b):
        x = mask(8, t)
        d.setdefault(x, []).append((mask(16, [h + j for j in t for h in (0, 1)]), t))
    return d


def options(x, y, b):
    # Each valuation-two speed gives one point and a domino.
    for a, ls in prelim(b).items():
        if x & ~a:
            continue
        for d, t in ls:
            u = y & ~d
            c = (u | (u >> 8)) & 255
            check(c.bit_count() >= 7 - b, "redundant protected entry")
            if c.bit_count() == 7 - b:
                yield t, tuple(i for i in range(8) if c >> i & 1)


def full(z):
    return z & z >> 32 & z >> 64 & z >> 96 & ((1 << 32) - 1)


def outs(idx, C):
    d = [(C[0][0][2], (0,))]
    for j, c in zip(idx[1:], C[1:]):
        d = [(z | c[l][2], t + (l,)) for z, t in d for l in (j, j + len(c) // 2)]
    return d


def pro(t, a):
    H = [mask(32, [i + j for j in (0, 1, 11)]) for i in t] + [
        mask(32, [i + j for j in (0, 1, 16, 17)]) for i in a
    ]
    W = [(0, ())]
    for i, w in enumerate(H):
        r = 16 if i < len(t) else 8
        W = [
            (p | q, l + (j,))
            for p, l in W
            for j, q in enumerate((w, ((w << r) | (w >> (32 - r))) & ((1 << 32) - 1)))
        ]
    return W


def solve(e, n):
    # Group lower-shell demands. The union U only prunes impossible branches.
    if e:
        check(not any(needs(e, n, 1)), "other even residue")
    d = {}
    for key, idx, C in needs(e, n):
        d.setdefault(key, []).append(idx)
    for b in range(5 + e, 8):
        ns = 0
        best = 8
        for (x, y), idxs in d.items():
            if x.bit_count() > b:
                continue
            ops = list(options(x, y, b))
            if not ops:
                continue
            Z = {}
            for idx in idxs:
                for v, o in outs(idx, C):
                    Z.setdefault(full(v), []).append(o)
            U = 0
            for z in Z:
                U |= z
            for t, a in ops:
                W = pro(t, a)
                for m, sg in W:
                    g0 = ~(m | U)
                    if ((g0 | g0 >> 8 | g0 >> 16 | g0 >> 24) & 255).bit_count() > max(
                        best - 1, n - 17
                    ):
                        continue
                    for z, A in Z.items():
                        r = ~(m | z)
                        need = (r | r >> 8 | r >> 16 | r >> 24) & 255
                        d0 = need.bit_count()
                        if d0 < best:
                            best = d0
                        if d0 <= n - 17:
                            ns += len(A)
                            yield (e, n, b, t, a, sg, need, A)
        check((best, ns) == EXPECTED[e, n][b - 5 - e], (e, n, b, best, ns))
        print(
            "orbit, N, b, minimum top count at 512, rejected prefixes at 1024:",
            e,
            n,
            b,
            best,
            ns,
        )


def lift(n, exps, step):
    m = step * 2
    logs = [
        j
        for j in range(m)
        if min(pow(3, j, 4 * m), -pow(3, j, 4 * m) % (4 * m)) <= 4 * m // n
    ]
    return [
        (mask(m, [i + x for x in logs]), mask(m, [i + x + step for x in logs]))
        for i in exps
    ]


def combine(A, fix=False):
    W = [0]
    for p, q in A:
        W = [z | w for z in W for w in ((p,) if fix else (p, q))]
        fix = False
    return W


@lru_cache(None)
def nextout(e, n, idx):
    # Only classes occupied on all four lifts need no protected speed.
    s = [i for i in (0, 1, 3, 5, 7, 8, 10, 12, 14) if i != 8 or not e]
    L = lift(n, [i + 16 * j for i, j in zip(s, idx)], 128)
    if e:
        L.append(
            tuple(w * (1 + (1 << 128)) for w in lift(n, [9 + 16 * idx[-1]], 64)[0])
        )
    R = {v & v >> 64 & v >> 128 & v >> 192 & ((1 << 64) - 1) for v in combine(L, True)}
    U = 0
    for r in R:
        U |= r
    return U, R


@lru_cache(None)
def top(n, need):
    a = [j for j in range(8) if need >> j & 1]
    A = combine(lift(n, a, 8))
    for _ in range(n - 17 - len(a)):
        A = {w | v for w in A for x in lift(n, range(8), 8) for v in x}
    return [x * ((1 << 64) - 1) // 65535 for x in A]


@lru_cache(None)
def protected(n, t, a, sg):
    h = [i + 16 * j for i, j in zip(t, sg)]
    f = [i + 8 * j for i, j in zip(a, sg[len(t) :])]
    return combine(
        lift(n, h, 32)
        + [tuple(v * (1 + (1 << 32)) for v in item) for item in lift(n, f, 16)]
    )


def test(e, n, b, t, a, sg, need, A):
    W = protected(n, t, a, sg)
    for idx in A:
        U, R = nextout(e, n, idx)
        for d in top(n, need):
            m = ~(d | U) & ((1 << 64) - 1)
            for w in W:
                if m & ~w:
                    continue
                r = ~(w | d) & ((1 << 64) - 1)
                if any(r & ~z == 0 for z in R):
                    raise ArithmeticError((e, n, b, t, a, sg, need, idx, d, w))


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


def prefixes():
    a = list(range(16, 32))
    for h in range(6, 15):
        a = [
            x
            for i in a
            for x in (2 * i, 2 * i + 1)
            if all(survives(x, h, 6, k) for k in (5, 4, 6, 3) if k < h)
        ]
    check(len(a) == 72 and sum(x >= 16128 for x in a) == 43, "14 digit prefix count")
    centers = [
        F(3, 5),
        F(9, 14),
        F(2, 3),
        F(7, 10),
        F(5, 7),
        F(5, 6),
        F(11, 12),
        F(13, 14),
    ]
    check(
        all(
            x >= 16128
            or any(
                max(abs(x - 16384 * y), abs(x + 1 - 16384 * y)) < 18 for y in centers
            )
            for x in a
        ),
        "prefix neighborhoods",
    )
    print("72 surviving prefixes of length 14")


def odd_checks():
    # Lower-edge rounding and the two-shell argument.
    for h in range(4, 14):
        B = 1 << h
        D = B // 4
        for s in range(3, B):
            if s * s >= B + s:
                break
            M = B + s
            q = 1 << ((s - 1).bit_length() - 2)
            levels = [D >> h0 for h0 in range(q.bit_length())]
            for i in range(8):
                t = 1 << i
                total = sum((2 * s * l * t + M) // (2 * M) for l in levels)
                check(B * total >= (s - 1) * sum(levels) * t, "telescoping loss")
    for k in (19, 20):
        check(oracle.exact_L(range(1, k + 1))[0] == F(1, k + 1), "equality control")
        for e in (0, 1):
            v = [
                pow(3, -i, 64)
                for i in (0, 1, 3, 5, 7, 8, 10, 12, 14)
                if i != 8 or not e
            ] + [2 * pow(3, -9, 32)] * e
            v += [4 * (2 * i + 1) for i in range(k - 10)] + [16]
            check(oracle.exact_p_N(v, k + 1) > 0, "orbit representative")
    # Gap from dyadic first moment, using S0 >= 1/5.
    check(F(1, 5) + F(22, 10) - (1 << 22) * F(1, 1 << 26) > 2, "dominance")
    print("Edge losses, controls, orbit representatives and gap checked")


if __name__ == "__main__":
    odd_checks()
    prefixes()
    check(
        sum(x for pairs in EXPECTED.values() for _, x in pairs) == 3141, "prefix total"
    )
    for n in (20, 21):
        for e in (0, 1):
            for case in solve(e, n):
                test(*case)
