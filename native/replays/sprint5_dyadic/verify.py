"""Exact certificate replay. Invoke from the fd415a45 checkout with python3 -OB."""

import gzip
import json
import sys
from fractions import Fraction as F
from pathlib import Path
from math import gcd
from copy import copy
from ledger import Model, check

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle

D = Path(__file__).resolve().parent


def branch(M):
    R = copy(M)
    R.rows = M.rows[:]
    R.lb = M.lb[:]
    R.c = M.c[:]
    return R


def certificate(rows, bounds, cost, weights, scale):
    res = [scale * w for w in cost]
    b = 0
    seen = set()
    for i, w in weights:
        check(
            type(i) == type(w) == int
            and w > 0
            and 0 <= i < len(rows)
            and i not in seen,
            i,
            w,
        )
        seen.add(i)
        v, terms = rows[i]
        b += w * v
        for j, k in terms:
            check(type(k) == int and 0 <= j < len(res), j, k)
            res[j] -= k * w
    check(len(res) == len(bounds))
    return F(b + sum(min(l * r, h * r) for (l, h), r in zip(bounds, res)), scale)


def wide(records):
    n = 24
    check(len(records) == 7)
    leaves = []
    inner = []
    weight_count = 0
    depth = []

    def test(M, w):
        nonlocal weight_count
        weight_count += len(w)
        value = certificate(M.rows, [(a, 1) for a in M.lb], M.c, w, 10**9) * F(1, 4 * n)
        check(value > 1, "low dual", t, i, p, value)
        return value

    for t, rec in enumerate(records, 36):
        M = Model(n, t)
        M.lifting()
        M.support()
        M.boundary(t)
        i = 2 * n
        j = 0
        while True:
            check(j < len(rec), "unclosed branch", t, i)
            final = rec[j][1] == -1
            check(i >= 9 * n // 8 and (final or i > 9 * n // 8), "uncovered", t, i)
            for p in [-1] if final else [0, 2]:
                idx, r, sub, w = rec[j]
                j += 1
                check((idx, r) == (i, p), "missing class", idx, r, i, p)
                R = branch(M)
                if not final:
                    R.evenpoint(i, p)
                depth.append(len(sub))
                for d, k, u in sub:
                    check(
                        type(d) == type(k) == int and 0 <= d < n and k in [1, 3], d, k
                    )
                    P = branch(R)
                    P.pivot(d, k, "first")
                    inner.append(test(P, u))
                    R.row(R.g(d, k), 1)
                leaves.append(test(R, w))
            if final:
                break
            M.row(M.par(i - 1, 0), 2)
            i -= 1
        check(j == len(rec), "extra leaf")
    print(
        "wide slabs",
        len(records),
        "even cases",
        len(leaves),
        "odd exclusions",
        len(inner),
        "max per case",
        max(depth),
        "weights",
        weight_count,
    )
    print("minimum mass bounds, even cases", min(leaves), "odd exclusions", min(inner))


# Small-window rows and weights adapted from Wave 21B Phase 2, mrows/small2.
def narrow_rows(p, s):
    a = 2 * p + s

    # Unit of length e/32. Coefficient units 1/4, before expansion of parity means.
    def indices(k, i):
        if k == 0:
            return [i, 64 + i]
        if k == 1:
            return [128 + i]
        if k == 2:
            return [192 + i]
        if k == 3:
            return [320 + i]
        if k == 4:
            return [448]
        return [64 * (k - 5) + i]

    def row(v, *terms):
        L = []
        for k, l, h, c in terms:
            check(0 <= l < h <= [64, 64, 128, 128, 1, 64, 64][k], k, l, h)
            for i in range(l, h):
                for j in indices(k, i):
                    L.append((j, c if k == 0 else 2 * c))
        return 4 * v, L

    for r in (0, 1):
        for x in range(0, 32, 2):
            yield row(2, (r, x, x + 2, 2), (5 + r, 2 * x, 2 * x + 4, 1))
        for x in range(0, 64, 2):
            yield row(
                2,
                (r, x, x + 2, 2),
                (3 - r, 64 + x, 66 + x, 2),
                (3 - r, 62 - x, 64 - x, 2),
            )
    for z in range(32, 126 - 2 * p, 2):
        yield row(
            2, (3, z, z + 2, 2), (3, z - a, z - a + 2, 2), (3, z + a, z + a + 2, 2)
        )
    yield row(64, (2, 32, 96, 2), (4, 0, 1, 2))
    yield row(32, (2, 32, 64, 2), (3, 64, 96, 2), (3, 0, 32, 2), (1, 16, 32, 4))
    yield row(32, (2, 64, 96, 2), (3, 64, 96, 4), (1, 0, 16, 4))
    if p < 15:
        yield row(64 - 2 * a, (3, 96, 128, 8), (5, 32, 64, 2), (3, 0, 32, 4))


def narrow(weights):
    check(len(weights) == 16)
    vals = []
    for p, w in enumerate(weights):
        for s in range(3):
            a = 2 * p + s
            bounds = [
                (int(i < a or 64 <= i < 64 + a or 352 <= i < 384), 1)
                for i in range(448)
            ] + [(32, 64)]
            # All rows scaled by 4. Price W in units e/32.
            v = certificate(
                list(narrow_rows(p, s)), bounds, [2] * 128 + [4] * 321, w, 10**6
            ) * F(1, 4 * 32)
            check(v > 6, p, s, v)
            vals.append(v)
    check(min(vals) == F(384149399, 64000000), min(vals))
    print(
        "narrow slabs",
        len(weights),
        "endpoint scores",
        len(vals),
        "minimum W/e",
        min(vals),
    )


def reject(value):
    raise ValueError(value)


def replay():
    small, large = json.loads(
        gzip.decompress((D / "weights.json.gz").read_bytes()),
        parse_float=reject,
        parse_constant=reject,
    )
    narrow(small)
    wide(large)


def actual(n, V, a, q, j=0, ordinary=False):
    u, v = (a, q) if not j else (a * j * n + 1, q * j * n)
    return {x for x in V if n * min(x * u % v, -x * u % v) < v + int(ordinary)}


def misses(n, V):
    cnt = [0, 0, 0, 0, 0]
    for q in range(1, 3 * n):
        for a in range(q):
            if gcd(q, a) != 1:
                continue
            if q <= 2 * n:
                cnt[int(q > n)] += int(not actual(n, V, a, q))
            if q <= n:
                cnt[2] += int(not actual(n, V, a, q, 1))
                cnt[3] += int(not actual(n, V, a, q, 3))
            if q not in (n, 2 * n):
                cnt[4] += int(not actual(n, V, a, q, ordinary=True))
    return cnt


def controls():
    for V, n in oracle.CANONICAL_SETS.values():
        check((oracle.exact_L(V)[0] <= F(1, n)) == (oracle.exact_p_N(V, n) == 0), V)
    check(oracle.exact_L([1, 3, 4, 7])[0] == F(1, 5), "EX_COPRIME_1347")
    check(
        oracle.verify_f_kill_mass()
        and oracle.verify_239_240_exact()
        and oracle.verify_g2_barrier_exact(),
        "profinite controls",
    )
    print(
        "native oracle controls",
        len(oracle.CANONICAL_SETS),
        "plus 1347, F_KILL (including two-sided strip), 239/240, G2",
    )
    print("finite list   n size P1 P2 S1 S3 ordinary p=0")

    def trial(name, n, V):
        V = set(V)
        check(max(V) <= 9 * n // 4 and min(V) > 0, name)
        counts = misses(n, V)
        zero = oracle.exact_p_N(V, n) == 0
        print(name, n, len(V), *counts, zero)
        return counts, zero

    for g in (1, 2):
        check(
            trial("grid" + str(g), 22, [g * i for i in range(1, 23)])
            == ([0] * 5, True),
            g,
        )
    ct, _ = trial("n22", 22, [1, 4, 5, 6, 7, 16, 25, 29, *range(34, 48)])
    check(ct[:4] == [0] * 4, "n22")
    for m in range(1, 6):
        ct, _ = trial("3m", 3 * m, [*range(1, m), *range(4 * m + 1, 6 * m + 1)])
        check(ct[:3] == [0] * 3 and ct[3] > 0, m)
    n = 74
    D0 = {70, 72}
    check(
        all(gcd(y, z) > 1 for y in D0 for z in range(n - y, 2 * (n - y))), "gap check"
    )
    ct, zero = trial("sprint4", n, (set(range(1, n)) - D0) | {2 * y for y in D0})
    check(ct[0] > 0 and ct[4] == 0 and zero, "equality")
    # Examples satisfying a left-and-right near-unit strip but hiding the multiples of 3.
    n = 120
    band = range(7 * n // 4 + 1, 9 * n // 4)
    V = {v for v in band if v % 3}
    rough = {v for v in band if 16 * oracle.euler_phi(v) > 15 * v}
    check(rough and rough <= V, "near-unit strip")
    for r in [1, 3]:
        holes = [v for v in band if v < 2 * n and v % 4 == r and v not in V]
        check(
            holes and all(3 * oracle.euler_phi(v) <= 2 * v for v in holes), "hidden", r
        )
    print(
        "near-unit strip n=120 covered", len(rough), "odd class omissions confined to 3"
    )


def finite():
    counts = [0] * 6
    for n in range(3, 33):
        H = 9 * n // 4
        V = range(1, H + 1)
        for q in range(1, 3 * n):
            for a in range(q):
                if gcd(a, q) != 1:
                    continue
                h = pow(a, -1, q)
                strict = actual(n, V, a, q)
                rr = {h * i % q for i in range(-((q - 1) // n), (q - 1) // n + 1)}
                check(strict == {v for v in V if v % q in rr}, n, a, q)
                if q not in (n, 2 * n):
                    check(actual(n, V, a, q, ordinary=True) == strict, n, a, q)
                if n < q < 2 * n and 2 * q > H:
                    check(
                        strict - {q} == set(V) & {h, q - h, q + h, 2 * q - h}, n, a, q
                    )
                if q <= n:
                    check(
                        actual(n, V, a, q, 3)
                        == set(V)
                        & (
                            {q, 2 * q}
                            | {v for v in V if v > 3 * (n - q) and (a * v + 1) % q == 0}
                        ),
                        n,
                        a,
                        q,
                    )
                counts[0] += 1
        for x in range(1, (3 * n + 3) // 4):
            for w in range(3 * n - 3 * x + 1, 3 * n - 2 * x):
                if gcd(w, x) != 1:
                    continue
                q = w + 2 * x
                L = {x, 2 * x, w, w + x} & set(V)
                check(
                    q > H
                    and q < 3 * n
                    and actual(n, V, pow(x, -1, q), q, ordinary=True) == L,
                    n,
                    x,
                    w,
                )
                check(actual(n, V, pow(-w, -1, x), x, 3) == L, n, x, w)
                counts[1] += 1
            for h in range(n + 1, 2 * n):
                if gcd(h, x) != 1:
                    continue
                P = {x, h, h + x, h - x, 2 * h, 2 * h + x, 2 * h - x, 3 * h - x}
                check(actual(n, V, pow(x, -1, h), h) == P & set(V), "P", n, x, h)
                counts[2] += 1
                if h >= n + x or h + x >= 2 * n or 2 * h + x == 3 * n:
                    continue
                L = {x, h, h + x, 2 * h, 2 * h + x, 2 * h + 2 * x}
                if 2 * h + x < 3 * n:
                    q = h - x
                    check(actual(n, V, pow(-x, -1, q), q, 1) <= L, "L1", n, x, h)
                    q = 2 * h + x
                    check(
                        actual(n, V, pow(h, -1, q), q, ordinary=True) <= L,
                        "L2",
                        n,
                        x,
                        h,
                    )
                    counts[3] += 1
                else:
                    q = h + x
                    check(
                        actual(n, V, pow(x, -1, q), q) <= L | {h + 2 * x}, "L3", n, x, h
                    )
                    counts[4] += 1
        for k in range(n + 1, 2 * n):
            if k % 2 == 0:
                continue
            for h in range(2, k, 2):
                for z in range(h + 4, k, 4):
                    m = (z - h) // 2
                    steps = [(k - 2 * m, h), (k - m, h), (k - m, h + m)]
                    if not all(q > n and q + l > H and 2 * q - l > H for q, l in steps):
                        continue
                    test = (gcd(h, z - k), gcd(h // 2, z // 2 - k), gcd(h + k, z - k))
                    check(
                        (max(test) == 1) == all(gcd(q, l) == 1 for q, l in steps),
                        n,
                        h,
                        z,
                        k,
                    )
                    if max(test) > 1:
                        continue
                    for q, l in steps:
                        check(
                            actual(n, V, pow(l, -1, q), q) == {q, l, q - l},
                            n,
                            h,
                            z,
                            q,
                            l,
                        )
                    counts[5] += 1
    check(min(counts) > 0, counts)
    print("n=3..32 ordinary rows, two lifts, P, L below, L above, short jumps", *counts)
    for p in [3, 5, 7, 11, 13, 17]:

        def allowed(u, v):
            return not ((u == 0 and v in [1, 2]) or (u == p - 1 and v == 1))

        for i in range(p):
            for j in range(p):
                candidates = [v for v in range(p) if allowed(i, v) and allowed(v, j)]
                if p == 3:
                    if [1, 2, 0].index(i) <= [1, 2, 0].index(j):
                        choice = i if i == j else j
                        check(choice in candidates, i, j)
                else:
                    check(len(candidates) >= p - 4, p, i, j)
        # Relative line weights scaled by p(p-1)(p-2).
        hist = [[0] * p for j in range(3)]
        for x in range(p):
            for w in range(p):
                if x == w == 0:
                    continue
                r = (x, w, (x + w) % p)
                a = p - 2 if 0 in r else p - 3
                for j, b in enumerate(r):
                    hist[j][b] += a
        check(hist == [[(p - 1) * (p - 2)] * p for j in range(3)], "uniform", p)
    print("modular jumps and three uniform marginals checked at 3,5,7,11,13,17")


if __name__ == "__main__":
    controls()
    finite()
    replay()
