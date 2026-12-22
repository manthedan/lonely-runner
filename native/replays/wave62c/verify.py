"""Wave 62C. All cell labels and mask positions are zero-based."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache as cache
from itertools import (
    combinations_with_replacement as mult,
    combinations,
    permutations,
    product,
)
from math import gcd, lcm


def check(ok, info):
    if not ok:
        raise ValueError(info)


def fold_screen():
    # Eighths. Reflection alone permits this missed interior point.
    points = [(0, 4), (4, 0), (2, -2), (-2, 2)]

    def passes(a, b):
        return any(7 * min(center(x + a, 8), center(y + b, 8)) >= 8 for x, y in points)

    check(
        all(passes(a, b) for a, b in product(range(0, 8, 2), repeat=2))
        and not passes(1, 1),
        "fold",
    )


def screen():
    # Supplementary rational interior screen. The proof below is independent.
    M = 840
    T = {
        (v, a): sum(1 << i for i in range(M) if 120 < (v * i + 35 * a) % M < 720)
        for v in (*range(1, 13), 37, 40)
        for a in range(12)
    }
    n = 0
    for S in combinations(range(1, 13), 4):
        mask = T[S[0], 0] & T[S[1], 0] & T[S[2], 0] & T[S[3], 0]
        for u, v in combinations([x for x in range(1, 13) if x not in S] + [37, 40], 2):
            for a in range(1, 12):
                m = mask & T[u, a]
                for b in range(1, 12):
                    n += 1
                    check(m & T[v, b], (S, u, v, a, b))
    check(n == 2695275, n)
    print("Interior screen", n, flush=True)


def key(T):
    return min(
        tuple(sorted(center(x * r, 49) for x in T))
        for y in T
        if y % 7
        for r in [pow(y, -1, 49)]
    )


def keys(n, cap):
    return {
        key((1,) + t)
        for t in mult(range(1, 25), n - 1)
        if sum(x % 7 == 0 for x in t) <= cap
    }


def center(v, m):
    return min(v % m, -v % m)


@cache(None)
def cells(v, m=49):
    return tuple(
        sum(1 << i for i in range(m) if m // 7 <= (v * i + j) % m < m - m // 7)
        for j in range(m)
    )


def good(x, m=49):
    return cells(x, m)[0] | cells(x, m)[-1]


@cache(None)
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


@cache(None)
def refine(t, z):
    return tuple(
        sum(
            1 << i
            for i in range(343)
            if 49 <= (i * (t + 49 * k) + max(z, 0) * 7) % 343 <= 294 - 7 * (z >= 0)
        )
        for k in range(7)
    )


def lift(S, u, v, cells0):
    A, B, C, D = [refine(t, -1) for t in S]
    h = A[0]
    rows = [
        (i, j, k, h & b & c & d)
        for i, b in enumerate(B)
        for j, c in enumerate(C)
        for k, d in enumerate(D)
    ]
    for x, y in cells0:
        U, V = refine(u, x), refine(v, y)
        for i, j, k, m in rows:
            for l, r in enumerate(U):
                w = m & r
                for n, s in enumerate(V):
                    if not w & s:
                        yield (i, j, k, l, n, x, y)


def orders(k, A):
    """Local collision constraints for each pair, followed by all pair differences."""
    ends = [x for x in A if x - 1 not in A]

    def inside(x, d):
        return x // d % 49 in A or (x % d == 0 and (x // d - 1) % 49 in A)

    full = [
        d
        for d in range(2, 5)
        if any(all(inside(49 * j + z * d, d) for j in range(d)) for z in ends)
    ]
    check(full == ([2, 3] if k == 5 else []), full)
    # b is the heavy order. Outside full grids it must divide each order d.
    for b in range(2, 63):
        R = [F(a, d) for d in full for a in range(1, d) if gcd(a, d) == 1]
        for d in range(b, 63, b):
            if d in full or (b in [2, 4] and d > 3 * b):
                continue
            # The indices are reindexed by a unit lifting the heavy numerator.
            G = [j for j in range(d) if j % b < (5 * b) // 7]
            # Optimize the number of hits by sliding to a left endpoint.
            if not any(
                sum(inside(49 * j + z * d, d) for j in range(d)) >= len(G) for z in ends
            ):
                continue
            for a in range(1, d):
                if gcd(a, d) > 1:
                    continue
                if any(
                    all(inside(49 * (j - i) * a + z * d, d) for j in G)
                    for z in ends
                    for i in G
                ):
                    R.append(F(a, d))
        for x in combinations(R, k - 2):
            if all(abs(i - j) in R for i, j in combinations(x, 2)):
                D = lcm(b, *(i.denominator for i in x))
                for h in range(1, b):
                    if gcd(h, b) == 1:
                        # Undo the reindexing on all pair differences simultaneously.
                        r = next(j for j in range(h, D + 1, b) if gcd(j, D) == 1)
                        yield (
                            D,
                            h * D // b,
                            tuple(sorted(int((i * r % 1) * D) for i in x)),
                        )


def gap(p, m):
    positions = sorted([0, *p, m])
    return max(y - x for x, y in zip(positions, positions[1:]))


def finish(k, A, lim, counts):
    """Anchor at a good endpoint collision, then test every remaining phase cell."""
    L = [
        p
        for x in combinations(range(1, 49), k - 2)
        if gap(x, 49) <= lim
        for p in permutations(x)
    ]
    R = list(orders(k, A))
    print(k, len(L), len(R), Counter(D for D, H, P in R))
    z = 0
    for D, H, P in R:
        m = 49 * D
        U = L
        g = [49 * j for j in range(D) if (j * H % D) * 7 <= 5 * D - 7 * gcd(D, H)]
        for j in g[1:]:
            U = [
                p
                for p in U
                if gap([(D * x + a * j) % m for x, a in zip(p, P)], m) <= (lim + 1) * D
            ]
            if not U:
                break
        z += len(U)

        for p in U:
            # All excessively large gaps must map inside one heavy bad arc.
            K = []
            for j in range(m):
                if (
                    gap([(D * x + a * j) % m for x, a in zip(p, P)] + [D * j % m], m)
                    > (lim + 1) * D
                ):
                    K.append(H * j % m)
            check(
                K and not any(all((y - x) % m <= 14 * D for y in K) for x in K),
                (D, H, P, p),
            )
    check((len(R), z) == counts, (len(R), z))


# Closed sets represented by the left labels of their unit intervals.
THREE = set(range(20, 29))
FOUR2 = {x for a in (13, 20, 27, 34) for x in (a, a + 1)}
FOUR36 = set(range(13, 20)) | set(range(29, 36))
FIVE = set(range(6, 15)) | set(range(20, 29)) | set(range(34, 43))


def tails():
    finish(3, THREE, 29, (1, 10))
    finish(4, FOUR2, 22, (0, 0))
    finish(4, FOUR36, 22, (2, 252))
    finish(5, FIVE, 15, (237, 448))


def bits(x):
    while x:
        yield (x & -x).bit_length() - 1
        x &= x - 1


def pairs(u, v, x):
    A, B, C, D, E, F0, G = forbidden_table(u, v)
    return (
        A[x & 255]
        & B[x >> 8 & 255]
        & C[x >> 16 & 255]
        & D[x >> 24 & 255]
        & E[x >> 32 & 255]
        & F0[x >> 40 & 255]
        & G[x >> 48]
    )


def four_lights():
    K = keys(4, 0)
    hits = []
    for T in sorted(K):
        _, a, b, c = T
        X = [
            (i, *divmod(j, 49))
            for i, x in enumerate(cells(a))
            for j in bits(pairs(b, c, cells(1)[0] & x))
        ]
        if not X:
            continue
        hits.append(T)
        Y = {i + e for i, j, k in X for e in (-1, 0)}
        check(a == 1 and (Y == FIVE if T == (1,) * 4 else len(Y) < 21), T)
    check((len(K), len(hits)) == (506, 7), hits)
    # Exact maximum intersection after shifting either of two combs.
    for a in range(2, 14):
        for b in range(1, a):
            if gcd(a, b) > 1 or a == 3 * b:
                continue
            m = 49 * a * b
            X = sum(1 << j for j in range(m) if j // b % 49 in FIVE)
            Y = sum(1 << j for j in range(m) if j // a % 49 in FIVE)
            YY = Y | (Y << m)
            check(
                all(7 * (X & (YY >> i)).bit_count() < 3 * m for i in range(49 * a)),
                (a, b),
            )
    print("Two heavy rows", len(K), hits, flush=True)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def distinct(T, X):
    """Extract independent exact speed relations from low-measure projections."""
    basis = []
    rows = []
    for a in product(range(-4, 5), repeat=5):
        n = sum(map(abs, a))
        if not 1 <= n <= 7 or dot(a, T) % 49:
            continue
        v = a
        for b in basis:
            j = next(i for i, x in enumerate(b) if x)
            v = tuple(b[j] * x - v[j] * y for x, y in zip(v, b))
        if not any(v):
            continue
        U = {(dot(a[1:], p) + k) % 49 for p in X for k in range(n)}
        if len(U) >= 35:
            continue
        basis.append(v)
        rows.append(a)
        if len(basis) == 5:
            return
    check(
        len(basis) == 4 and T[-1] <= 8 and all(not dot(a, T) for a in rows), (T, rows)
    )


def cluster(T, X, k):
    bound = {3: 21, 4: 28, 5: 35}[k]
    check(all(max(p[: k - 1]) >= bound for p in X), T)
    A = THREE if k == 3 else FOUR2 if T[-1] == 2 else FOUR36 if k == 4 else FIVE
    # Label equality is necessary at a collision of the first two rows.
    for p in X:
        if p[0]:
            continue
        for i, j in combinations((0,) + p[1 : k - 1], 2):
            check(all((j - i + e) % 49 in A for e in (-1, 0)), (T, p, i, j))


def one_heavy():
    K = keys(5, 1)
    misses = set()
    counts = Counter()
    for T in sorted(K):
        X = list(covers(T))
        if not X:
            continue
        misses.add(T)
        if len(set(T)) == 5:
            distinct(T, X)
            counts[0] += 1
            continue
        k = T.count(1)
        if k >= 4:
            cluster(T, X, k)
            counts[k] += 1
            continue
        for i, j in combinations(range(5), 2):
            if T[i] != T[j]:
                continue
            Y = {
                ((p[j - 1] - (p[i - 1] if i else 0)) + e) % 49
                for p in X
                for e in (-1, 0)
            }
            if len(Y) < 35:
                break
        else:
            check(k == 3, T)
            cluster(T, X, k)
            counts[k] += 1
    check((len(K), len(misses)) == (4048, 405), (len(K), len(misses)))
    check(counts == {0: 7, 3: 10, 4: 23, 5: 1}, counts)
    print("One heavy row", len(K), len(misses), counts, flush=True)
    return misses


def tied(T, misses):
    for x in set(T):
        if T.count(x) == 1:
            continue
        V = list(T)
        V.remove(x)
        if sum(y % 7 == 0 for y in V) == 2 or key(V) not in misses:
            return False
    k = T.count(1)
    check(k in (3, 4), T)
    V = T[1:]
    X = list(covers(V))
    bound = 14 if k == 3 else 12
    check(X and all(center(p[0], 49) >= bound for p in X), (T, bound))
    return True


def no_heavy(misses):
    K = keys(4, 2)
    ties = set()
    survivors = []
    n = z = 0
    for S in sorted(K):
        a, b, c, d = S
        h = good(a) & good(b) & good(c) & good(d)
        for u, v in mult(range(1, 25), 2):
            T = S + (u, v)
            if not 1 <= sum(x % 7 == 0 for x in T) <= 2:
                continue
            r = pairs(u, v, h) & ((1 << (25 * 49)) - 1)
            if not r:
                continue
            n += 1
            z += r.bit_count()
            if len(set(T)) < 6:
                ties.add(key(T))
            else:
                for data in lift(S, u, v, [divmod(i, 49) for i in bits(r)]):
                    survivors.append((T, data))
    check((len(K), n, z, len(ties)) == (825, 951, 8048, 565), (len(K), n, z, len(ties)))
    L = [t for t in ties if tied(t, misses)]
    check(len(L) == 23, L)
    check(survivors == [((1, 3, 4, 11, 5, 7), (0, 0, 0, 0, 0, 2, 1))], survivors[:5])
    mask = good(1, 343) & good(3, 343) & good(4, 343) & good(11, 343)
    check(
        all(mask & x & y for x in cells(5, 343)[14:21] for y in cells(7, 343)[7:14]),
        "fine",
    )
    print("No heavy rows", n, z, len(ties), len(L), survivors, flush=True)


if __name__ == "__main__":
    fold_screen()
    screen()
    tails()
    four_lights()
    no_heavy(one_heavy())
    print("Wave 62C passed")
