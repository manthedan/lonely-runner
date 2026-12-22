"""Exact six-speed replay. Every search returns a count or raises on failure."""

from fractions import Fraction as F
from functools import lru_cache
from multiprocessing import Pool


def require(condition, label):
    if not condition:
        raise ValueError(label)


M = 1 << 24


@lru_cache(200000)
def arc(p, P, j):
    """Unshifted outer intervals meeting window j."""
    out = []
    a = (7 * j + 1) * M
    b = a + 5 * M
    for k in range(a // P // 7, b // p // 7 + 2):
        l = (7 * k - 1) * (p if k > 0 else P)
        r = (7 * k + 1) * (P if k >= 0 else p)
        if r > a and l < b:
            out.append((l, r))
    return tuple(out)


def holes(seq, j):
    a = (7 * j + 1) * M
    b = a + 5 * M
    for l, r in sorted(seq):
        if l >= a:
            yield a, l
        a = max(a, r)
    if a <= b:
        yield a, b


def split(f, B, i):
    m = (B[i] + B[i + 1]) // 2
    if m == B[i]:
        raise ValueError(B)
    return 1 + f(B[: i + 1] + (m,) + B[i + 2 :]) + f(B[:i] + (m,) + B[i + 1 :])


@lru_cache(500000)
def trains(p, P, x, X):
    """Translated outer intervals for each signed multiple, in units of 1/M."""
    res = []
    for n in (1, -1, 2, -2, 3, -3, 4, -4, 5, -5):
        a, b = sorted((x * n, X * n))
        u = []
        for k in range(
            ((M * M // P - b - M) // (7 * M)) + 1,
            1 + (6 * M * M // p - a + M) // (7 * M),
        ):
            l = 7 * M * k + a - M
            r = 7 * M * k + b + M
            L = l * (p if l > 0 else P) // M
            R = -(-r * P // M)
            if R > M and L < 6 * M:
                u.append((L, R))
        res.append(tuple(u))
    return res


def fit(segments, lo, hi):
    """Fourier-Motzkin comparisons for a common last period and offset."""
    segments.sort(key=lambda z: z[1] - z[0], reverse=True)

    def extend(i, low, high, rows):
        if i == len(segments):
            return True
        a, b, n = segments[i]
        if a < 0:
            kmin = (a // low - 4 * n - 1) // 7
        else:
            kmin = (a // high - 4 * n - 1) // 7
        if b > 0:
            kmax = (b // low + 4 * n + 1) // 7
        else:
            kmax = (b // high + 4 * n + 1) // 7
        for k in range(kmin, kmax + 1):
            c, d = 7 * k + 1, 7 * k - 1
            s, t = low, high
            for e, f, h, u, v in rows:
                w, m = h * b - n * e, h * c - n * v
                if m > 0:
                    s = max(s, w // m)
                elif m < 0:
                    t = min(t, -(-w // m))
                elif w >= 0:
                    break
                w, m = n * f - h * a, n * u - h * d
                if m > 0:
                    s = max(s, w // m)
                elif m < 0:
                    t = min(t, -(-w // m))
                elif w >= 0:
                    break
                if s >= t:
                    break
            else:
                if extend(i + 1, s, t, rows + [(a, b, n, c, d)]):
                    return True
        return False

    return extend(0, lo, hi, [(0, 0, 1, 4, -4)])


def flex(B):
    p, P, x, X, q, Q, y, Y = B
    if q >= P:
        return 1
    H = min(P, Q)
    L = 0
    segs = []
    for n in Ns:
        i = 2 * abs(n) - 2 + (n < 0)
        u = trains(p, P, x, X)[i]
        v = trains(q, Q, y, Y)[i]
        if not u or not v:
            return 1
        for a, b in holes(u + v, 0):
            if b - a >= 2 * H:
                return 1
            L = max(L, (b - a) // 2)
            if n > 0:
                segs.append((a, b, n))
            else:
                segs.append((-b, -a, -n))
    if L > M // 8 and not fit(segs, L, H):
        return 1
    i = max(
        range(0, 8, 2),
        key=lambda i: (B[i + 1] - B[i]) * (5 * M // B[i + 1] if i % 4 == 0 else 1),
    )
    return split(flex, B, i)


@lru_cache(None)
def reject(p, P, x, X):
    """A signed triple of full subgaps in the first three windows."""
    if P * 12 > 5 * M:
        return False
    for y, Y in ((x, X), (-X, -x)):
        for j in range(4):
            if (
                p * (7 * j * M + y + M) >= M * M
                and 3 * P * (7 * j * M + Y) - P * M <= 6 * M * M
            ):
                return True
    return False


def possible(seg, lo, hi):
    seg.sort(key=lambda t: t[0] - t[1])

    def step(i, l, h):
        if i == len(seg):
            return True
        a, b = seg[i]
        for k in range((b // h - 1) // 7 + 1, (a // l + 1) // 7 + 1):
            s = max(l, b // (7 * k + 1))
            t = min(h, -(-a // (7 * k - 1)))
            if s < t and step(i + 1, s, t):
                return True
        return False

    return step(0, lo, hi)


def search(B):
    p, P, q, Q, r, R = B
    if q >= P or r >= min(P, Q):
        return 1
    if Q * 2 <= p or R * 8 <= 3 * p:
        if (
            12 * P <= 5 * M
            or 10 * Q <= 5 * M // 2 - P
            or 8 * R <= 5 * M // 2 - 3 * P
            or R <= M // 16
        ):
            return 1
    L = 0
    H = min(P, Q, R)
    seg = []
    for j in J:
        for a, b in holes(arc(p, P, j) + arc(q, Q, j) + arc(r, R, j), j):
            if b - a >= 2 * H:
                return 1
            L = max(L, (b - a) // 2)
            seg.append((a, b))
    if L > H // 6 and not possible(seg, L, H):
        return 1
    return split(
        search, B, max((0, 2, 4), key=lambda i: (B[i + 1] - B[i]) * M // B[i + 1])
    )


@lru_cache(None)
def mask(p, P, x, X):
    """Two bits per finite anchor, recording both signs of the common reflection."""
    out = 0
    for m in range(4, 12):
        for sign in (1, -1):
            u, v = (x, X) if sign == 1 else (-X, -x)
            k = (7 * m * M * M // P + u + 7 * M - 1) // (7 * M)
            if (7 * k * M - v) * p <= 7 * m * M * M:
                out |= 1 << (m * 2 + (sign == 1))
    return out


def finite(B, ma):
    for m in range(4, 12):
        for bit in (2 * m, 2 * m + 1):
            if not (ma >> bit) & 1:
                continue
            seg = []
            L = 0
            H = min(B[1], B[5], B[9])
            for j in range(m - 1, 6 * m - 11):
                for a, b in holes(
                    arc(B[0], B[1], j) + arc(B[4], B[5], j) + arc(B[8], B[9], j), j
                ):
                    L = max(L, (b - a) // 2)
                    seg.append((a, b))
                if L >= H:
                    break
            else:
                if L <= H // 6 or possible(seg, L, H):
                    return True
    return False


def joint(B):
    p, P, x, X, q, Q, y, Y, r, R, z, Z = B
    if q >= P or r >= min(P, Q) or reject(p, P, x, X):
        return 1
    if Q * 2 <= p or R * 8 <= 3 * p:
        if (
            12 * P <= 5 * M
            or 10 * Q <= 5 * M // 2 - P
            or 8 * R <= 5 * M // 2 - 3 * P
            or R <= M // 16
        ):
            return 1
    H = min(P, Q, R)
    L = 0
    segs = []
    ma = mask(p, P, x, X) & mask(q, Q, y, Y) & mask(r, R, z, Z)
    if (
        ma
        and P - p < M // 256
        and Q - q < M // 256
        and R - r < M // 256
        and not finite(B, ma)
    ):
        ma = 0
    s = 3 if ma & 4095 else 4 if ma else 5
    for n, uu, vv, ww in zip(
        (1, -1, 2, -2, 3, -3, 4, -4, 5, -5),
        trains(p, P, x, X),
        trains(q, Q, y, Y),
        trains(r, R, z, Z),
    ):
        if n > s:
            break
        for a, b in holes(uu + vv + ww, 0):
            if b - a >= 2 * H:
                return 1
            L = max(L, (b - a) // 2)
            if n > 0:
                segs.append((a, b, n))
            else:
                segs.append((-b, -a, -n))
    if L > H // 5 and not fit(segs, L, H):
        return 1
    weights = (6, 6, 5, 5, 4, 4)
    i = max(
        range(0, 12, 2),
        key=lambda i: (
            (B[i + 1] - B[i])
            * (5 * M // B[i + 1] if i % 4 == 0 else 1)
            * weights[i // 2]
        ),
    )
    return split(joint, B, i)


def translated(j):
    A = 3 * M // 17
    B = (
        A + (M - A) * j // 16,
        A + (M - A) * (j + 1) // 16,
        0,
        7 * M // 2,
        3 * M // 34,
        M,
        -7 * M // 2,
        7 * M // 2,
        M // 16,
        M,
        -7 * M // 2,
        7 * M // 2,
    )
    return joint(B)


@lru_cache(None)
def u(p, P):
    return tuple(arc(p, P, 0))


@lru_cache(None)
def cut(p, P, q, Q):
    if q > M // 10:
        return False
    H = tuple(holes(u(p, P), 0))
    for m in range(1, 1 + (6 * M // Q + 6) // 21):
        if all(
            any(
                (7 * j + 1) * q >= a and (7 * j + 6) * Q <= b
                for j in (m * n - 1, m * n)
                for a, b in H
            )
            for n in (1, 2, 3)
        ):
            return True
    return False


def sm(B):
    p, P, q, Q, r, R, z, Z = B
    if cut(p, P, q, Q) or q >= P or r >= min(P, Q) or z >= min(P, Q, R):
        return 1
    if Q * 12 <= max(5 * p if P * 13 <= 6 * M else 0, 10 * M // 9) and (
        2 * R <= q or 8 * Z <= 3 * q
    ):
        return 1
    A = u(p, P) + u(q, Q)
    if any(b - a >= 10 * R for a, b in holes(A, 0)):
        return 1
    A += u(r, R)
    if any(b - a >= 4 * Z for a, b in holes(A, 0)):
        return 1
    H = min(Z, (M + 23) // 24)
    seg = list(holes(A + u(z, Z), 0))
    L = max(((b - a) // 2 for a, b in seg), default=0)
    if L >= H or L > H // 8 and not possible(seg, L, H):
        return 1
    i = max((0, 2, 4, 6), key=lambda i: (B[i + 1] - B[i]) * M // B[i + 1] * (10 - i))
    return split(sm, B, i)


def small(j):
    B = (
        2 * M // 9,
        M,
        M // (j + 1),
        (M + j - 1) // j,
        M // (2 * (j + 1)) if j >= 11 else M // 128,
        (M + j - 1) // j,
        3 * M // (8 * (j + 1)) if j >= 11 else M // 256,
        (M + j - 1) // j,
    )
    return sm(B)


def check(B):
    p, P, q, Q, r, R = B
    if q >= P or r >= min(P, Q):
        return 1
    A = u(p, P) + u(q, Q)
    if any((b - a) * 128 >= 10 * M and b - a >= 10 * R for a, b in holes(A, 0)):
        return 1
    if r > 0 and any((b - a) * 256 >= 4 * M for a, b in holes(A + u(r, R), 0)):
        return 1
    i = max(
        (0, 2, 4),
        key=lambda i: (
            (B[i + 1] - B[i]) * M // B[i + 1] if i != 4 or R > M // 128 else 0
        ),
    )
    return split(check, B, i)


def ck(B):
    p, P, q, Q = B
    if q >= P or any((b - a) * 128 >= 10 * M for a, b in holes(u(p, P) + u(q, Q), 0)):
        return 1
    return split(ck, B, 0 if P - p > Q - q else 2)


def ok(a, b):
    for m in range((b + 6) // 7, (6 * b + 6) // 21 + 1):
        if all(
            any(
                7 * m * n + j >= b + 1
                and 7 * m * n + j + 5 <= 6 * b
                and (7 * m * n + j) * a >= (7 * h + 1) * 100 * (b + 1)
                and (7 * m * n + j + 5) * (a + 1) <= (7 * h + 6) * 100 * b
                for j in (1, -6)
                for h in range(5)
            )
            for n in (1, 2, 3)
        ):
            return True
    return False


def chains():
    K = 6
    D = 7
    E = 24

    def impose(A, i, j, q):
        if q >= A[i][j]:
            return A
        if q * A[j][i] <= 1:
            return None
        return tuple(
            tuple(min(old, row[i] * q * right) for old, right in zip(row, A[j]))
            if row[i] * q < row[j]
            else row
            for row in A
        )

    intervals = []
    count = 0
    best = 1
    late = 0
    hi = 0

    def tree(A, i, u):
        nonlocal count, best, late, hi
        count += 1
        if u * A[0][i] >= best:
            best = u * A[0][i]
            require(best < F(55, 6) or i != 0, "fixed endpoint")
        if u * A[0][i] > K:
            late += 1
            hi = max(hi, min(A[-1][0], A[-1][i] * F(u, K)))
            intervals.append(
                (
                    max(F(1, A[0][-1]), F(K, u * A[i][-1])),
                    min(A[-1][0], A[-1][i] * F(u, K)),
                )
            )
        for j in range(K):
            if j == i:
                continue
            w = D * (max(0, (F(u, A[i][j]) - 1) // D) + 1) + 1
            while w - 2 < u * A[j][i]:
                B = impose(A, i, j, F(u, w - 2))
                if B:
                    C = impose(B, j, i, F(w, u))
                    if C:
                        tree(C, j, w)
                w += D

    tree(tuple(tuple(F(1 if i <= j else E) for j in range(K)) for i in range(K)), 0, 1)
    require(
        (count, late, best, hi) == (140876, 9935, F(55, 6), F(473, 39)), "chain counts"
    )
    out = []
    for l, h in sorted(intervals):
        require(l < h, "late projection")
        if not out or out[-1][1] <= l:
            out.append([l, h])
        else:
            out[-1][1] = max(h, out[-1][1])
    require(
        out == [[6, F(43, 6)], [F(468, 55), F(3509, 390)], [F(123, 11), F(473, 39)]],
        "ratio union",
    )
    return count


def task(j):
    global J
    if j == -1:
        return chains()
    if j == -2 or j == -3:
        J = range(1, 4) if j == -2 else range(2, 7)
        return search((3 * M // 17, M, 3 * M // 34, M, M // 16, M))
    if j == -4:
        for b in range(56, 401):
            for a in range(100, 450):
                require(ok(a, b), (a, b))
        return 345 * 350
    if j < 16:
        return translated(j)
    return small(j - 15)


def first(v):
    """Greedy endpoint walk. Integers u,i encode s=u*min(v)/i."""
    D = len(v) + 1
    u, i = 1, min(v)
    for _ in range(10000):
        for j in v:
            w = (u * j + i) // (D * i) * D + 1
            if (w - 2) * i < u * j < w * i:
                u, i = w, j
                break
        else:
            return F(u * min(v), i)
    raise ValueError(("sample walk", v))


def samples():
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from oracle import CANONICAL_SETS

    for v in [values[0] for values in CANONICAL_SETS.values()] + [[1, 3, 4, 7]]:
        s = first(v)
        require(
            all(1 <= F(s * j, min(v)) % (len(v) + 1) <= len(v) for j in v),
            "oracle contact",
        )
    chain = [
        (0, 1),
        (5, 8),
        (4, 8),
        (3, 8),
        (2, 8),
        (1, 8),
        (3, 15),
        (5, 22),
        (4, 22),
        (2, 15),
        (5, 29),
        (3, 22),
        (1, 15),
        (0, 8),
        (5, 50),
        (1, 22),
        (2, 29),
        (4, 50),
    ]
    base = [3509, 8580, 11310, 14520, 19140, 21054]
    sample = [x + (i > 0) for i, x in enumerate(base)]
    for (i, u), (j, w) in zip(chain, chain[1:]):
        require((w - 2) * sample[i] < u * sample[j] < w * sample[i], "strict chain")
        require((w - 2) * base[i] <= u * base[j] <= w * base[i], "limit chain")
    require(50 * base[0] * 6 == 55 * base[4], "limit")
    for n in (1, 2, 1000):
        v = [n * x + (i > 0) for i, x in enumerate(base)]
        require(first(v) == F(50 * v[0], v[4]), "integer family")
    # The samples are diagnostic. The progression proof is uniform in both parameters.
    heights = []
    for k in (6, 7, 8, 9, 10, 12, 15, 20, 30, 50):
        require(
            first(range(k, 2 * k)) == 1 and (k + 2) ** (k - 1) < k**k, "short covers"
        )
        require(first([1] + list(range(3, k + 2))) > F(k, 2), "missing two")
        peak = max(
            first([10] + [a + j * h for j in range(k - 1)])
            for a in range(11, 401, 3)
            for h in range(1, 301, 3)
        )
        heights.append(peak)
    require(
        heights
        == [
            F(145, 31),
            F(85, 22),
            F(370, 91),
            F(410, 89),
            F(280, 71),
            F(530, 129),
            F(325, 73),
            F(106, 21),
            F(83, 11),
            F(664, 53),
        ],
        "progression grid",
    )


def replay():
    global Ns
    for Ns, total in [
        ((1, 2, 3), 4271),
        ((1, -2, 3), 5253),
        ((1, 2, -3), 5765),
        ((1, -2, -3), 5537),
    ]:
        require(
            flex(
                (
                    M // 2,
                    M,
                    -7 * M // 2,
                    7 * M // 2,
                    3 * M // 8,
                    M,
                    -7 * M // 2,
                    7 * M // 2,
                )
            )
            == total,
            Ns,
        )
    require(ck((2 * M // 9, M, M // 11, M)) == 99, "two boxes")
    require(check((2 * M // 9, M, M // 11, M, M // 128, M)) == 1973, "three boxes")
    jobs = [-1, -3] + list(reversed(range(16))) + [-2, -4] + list(range(16, 72))
    with Pool(16) as pool:
        results = dict(zip(jobs, pool.map(task, jobs, chunksize=1)))
    counts = (
        results[-2],
        results[-3],
        sum(results[j] for j in range(16)),
        sum(results[j] for j in range(16, 72)),
    )
    require(counts == (126619, 573257, 4436182, 705652), "tail counts")
    print("Tail boxes", counts)
    print("Late ratios (6,43/6) U (468/55,3509/390) U (123/11,473/39)")
    print("S6 = 55/42, unattained. Progression grid passed.")


if __name__ == "__main__":
    samples()
    replay()
