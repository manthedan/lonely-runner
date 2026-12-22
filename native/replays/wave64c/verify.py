"""Exact polynomial signs and interval checks for Wave 64C."""

from fractions import Fraction as F
from math import comb
from itertools import product


def need(test, reason):
    if not test:
        raise ValueError(reason)


def interpolation(n, bounded):
    """Column j transforms values at nodes to coefficients of Lagrange polynomial j."""
    columns = []
    for j in range(n + 1):
        c = [F(1)]
        for i in range(n + 1):
            if i != j:
                c = [
                    F((n if bounded else 1) * u - i * v, j - i)
                    for u, v in zip([0] + c, c + [0])
                ]
        if bounded:
            c = [
                sum(c[i] * F(comb(k, i), comb(n, i)) for i in range(k + 1))
                for k in range(n + 1)
            ]
        columns.append(c)
    return list(zip(*columns))


def tensor(values, degree):
    for axis in range(3):
        matrix = interpolation(degree, axis != 0)
        out = {}
        for u, v in product(range(degree + 1), repeat=2):
            column = [values[j, u, v] for j in range(degree + 1)]
            for k, row in enumerate(matrix):
                out[u, v, k] = sum(a * b for a, b in zip(row, column))
        values = out
    return values


def defect(aux, zone, n, x, s):
    r = (x * s, x + (1 - 2 * x) * s, 1 - x * s)[zone]
    y = n + r
    if aux:
        fun = lambda z: z * z * (y - z) ** 4 * (y + 8 * z)
        integral = F(1, 105) + F(8, 280)
        return (
            sum(fun(j + e) for e in (x, -x) for j in range(1, int(y - e) + 1))
            + 2 * x * x * y**5
            - 2 * integral * y**8
        )
    return 2 * y**6 - 60 * sum(
        (j + e) ** 2 * (y - j - e) ** 3
        for e in (x, -x)
        for j in range(1, int(y - e) + 1)
    )


def certificates():
    for aux in (False, True):
        d = 8 if aux else 6
        start = 8 if aux else 1
        for zone in range(3):
            vals = {
                (i, j, k): defect(aux, zone, i + start, F(j, 8 * d), F(k, d))
                for i, j, k in product(range(d + 1), repeat=3)
            }
            coeff = tensor(vals, d)
            need(min(coeff.values()) == 0, (aux, zone))
    need(F(7, 8) ** 3 * F(15, 16) ** 4 > F(3, 8), "dual integral")
    need(F(1, 864) - F(20, 32**3) > F(1, 2000), "mass reserve")
    need(
        60 * F(2, 5) ** 2 * F(3, 5) ** 3 <= F(21, 10) < 20 * F(7, 8) * F(1, 8),
        "component cost",
    )
    print("Six exact polynomial certificates passed")


def side(rows, d, eta, R, cut, dual):
    # Rows in outside-to-cut order. Distances are multiplicative.
    H = F(10, d)
    triples = []
    for a, b, L in rows:
        x = max(F(a, cut), F(cut, a))
        cap = b * (1 - sum(max(0, 1 - F(H * x, y)) * m for y, _, m in triples))
        if dual:
            L = cap
        need(0 <= L <= cap <= b, "directional recurrence")
        triples.append((x, b, L))
    P = 1 - sum(L for _, _, L in triples)
    Y = sum(min(1, F(H, x)) * L for x, _, L in triples)
    A = sum(b for x, b, _ in triples if x <= R)
    need(P >= F(eta, 12) and Y <= (A + F(eta, 6)) * (P + Y), "one side")
    return P, Y


def check_cut(rows, d, m):
    eta = 1 - 2 * d * m
    R = F(800, d * d * max(d, F(eta * eta, 16)))
    rest = F(sum(b for _, b, _ in rows), 2)
    left, right = [], []
    for a, b, L in rows:
        q = min(rest, b)
        if q:
            left.append((a, q, L * F(q, b)))
        if q < b:
            right.append((a, b - q, L * F(b - q, b)))
        rest -= q
    cut = left[-1][0]
    need(
        all(
            sum(b for a, b, _ in rows if x <= a <= x * R * R) <= 1 - eta + F(d, 2)
            for x, _, _ in rows
        ),
        "sample concentration",
    )
    P, Y = side(left, d, eta, R, cut, False)
    Q, Z = side(reversed(right), d, eta, R, cut, True)
    need(1 - sum(L for _, _, L in rows) >= P * Q - Y * Z >= F(eta**3, 864), "cut")


def cumulative(x):
    return x**3 * (20 - 45 * x + 36 * x * x - 10 * x**3)


def intervals(v):
    # A rational first cut with initial mass in [p/8,p/4], for layer tests.
    d = F(1, len(v) + 1)
    p = 2 * d
    z = next(F(j, 1000) for j in range(1, 500) if cumulative(F(j, 1000)) >= F(p, 8))
    T = F(d, z)
    a0 = F(1 - d, T)
    holes = [(z, F(1))]
    rows = [(a0, F(d, 2), cumulative(z))]
    need(rows[0][2] <= F(d, 2), "initial loss")
    for a in v:
        if a <= a0:
            continue
        y = a * T
        out = []
        for lo, hi in holes:
            for n in range(int(lo * y), int(hi * y) + 1):
                l, r = max(lo, F(n + d, y)), min(hi, F(n + 1 - d, y))
                if l < r:
                    out.append((l, r))
        L = (
            1
            - sum(cumulative(r) - cumulative(l) for l, r in out)
            - sum(h for _, _, h in rows)
        )
        need(
            0 <= L <= p - sum(max(0, p - F(20 * b, a)) * h for b, _, h in rows),
            "layer inequality",
        )
        rows.append((a, p, L))
        holes = out


def cases():
    samples = [[1, 3, 4, 7], list(range(1, 25)), [1, 2, 8, 9, 25, 50, 1000]]
    for v in samples:
        intervals(v)
    # Endpoint losses saturating the triangular relaxation, both cutoff regimes.
    count = 0
    for k in (7, 8, 19, 40, 61, 100):
        d = F(1, k + 1)
        H = 10 * (k + 1)
        for m in sorted({1, k // 3, k // 2}):
            eta = 1 - 2 * d * m
            R = F(800, d * d * max(d, F(eta * eta, 16)))
            for mode in range(3):
                rows = [(1, F(d, 2), F(d, 2))]
                for i in range(k - 1):
                    group, r = divmod(i, m)
                    a = (2 * R * R * H**3) ** group * (1, H ** (r % 3), 1 + r)[mode]
                    rows.append((a, 2 * d, None))
                rows.sort(key=lambda z: z[0])
                for j, (a, b, _) in enumerate(rows):
                    L = b * (
                        1 - sum(max(0, 1 - F(H * u, a)) * h for u, _, h in rows[:j])
                    )
                    rows[j] = (a, b, L)
                check_cut(rows, d, m)
                count += 1
    print("Median tests", count)


def sharpness():
    base = (297, 698, 931, 1243, 1551, 1719, 2209)
    delta = (0, 2, 1, 2, 1, 2, 2)
    chain = [
        [0, 1],
        [6, 9],
        [5, 9],
        [4, 9],
        [3, 9],
        [6, 17],
        [2, 9],
        [5, 17],
        [4, 17],
        [1, 9],
        [3, 17],
        [5, 25],
        [6, 33],
        [4, 25],
        [2, 17],
        [5, 33],
        [3, 25],
        [4, 33],
        [6, 49],
        [1, 17],
        [0, 9],
        [4, 49],
        [3, 41],
        [1, 25],
        [4, 57],
        [5, 65],
        [3, 49],
        [6, 89],
    ]
    for t in (0, 1):
        v = [a + t * b for a, b in zip(base, delta)]
        need(all(a < b for a, b in zip(v, v[1:])) and v[6] < 32 * v[0], "speed order")
        for (i, u), (j, w) in zip(chain, chain[1:]):
            need(
                w % 8 == 1
                and w >= 9
                and (w - 2) * v[i] + t <= u * v[j] <= w * v[i] - t,
                "chain",
            )
        for a, q in zip(v, (1, 3, 4, 6, 7, 8, 11)):
            need((8 * q + 1) * v[6] <= 89 * a <= (8 * q + 7) * v[6], "last endpoint")
    need(
        chain[0] == [0, 1]
        and chain[-1] == [6, 89]
        and F(89 * 297, 8 * 2209) == F(26433, 17672),
        "limit",
    )


def edge(A, i, j, u, w):
    if i == j:
        return A if u > w else None
    a, b = A[i][j]
    if a * w <= b * u:
        return A
    a, b = A[j][i]
    if a * u <= b * w:
        return None
    B = list(A)
    for l, row in enumerate(A):
        x, y = row[i]
        x *= u
        y *= w
        a, b = row[j]
        if x * b < a * y:
            new = list(row)
            for m, (c, d) in enumerate(A[j]):
                a, b = row[m]
                if x * c * b < y * d * a:
                    new[m] = (x * c, y * d)
            B[l] = new
    return B


def walk(job):
    A, i, u, t, z = job
    x, y = A[0][i]
    need(u * x * 2209 <= 26433 * y, "endpoint")
    count = 1
    for B in children(A, i, u, t, z):
        count += walk(B)
    return count


def children(A, i, u, t, z):
    for j, (a, b) in enumerate(A[i]):
        if i == j:
            continue
        x, y = A[j][i]
        w = 8 * max(1, (u * b - a) // (8 * a) + 1) + 1
        while (w - 2) * y < u * x:
            B = edge(A, i, j, u, w - 2)
            if B:
                B = edge(B, j, i, w, u)
            if B and z:
                B = edge(B, j, t, w - 2, z)
            if B:
                yield B, j, w, i, u
            w += 8


def bounded():
    from multiprocessing import Pool

    root = [[(1 if i <= j else 32, 1) for j in range(7)] for i in range(7)]
    first = list(children(root, 0, 1, 0, 0))
    jobs = []
    for job in first:
        A, i, u, _, _ = job
        x, y = A[0][i]
        need(u * x * 2209 <= 26433 * y, "first")
        jobs.extend(children(*job))
    with Pool(6) as pool:
        total = 1 + len(first) + sum(pool.imap_unordered(walk, jobs, chunksize=1))
    need(total == 3153542, "tree size")
    print("Seven speeds through ratio 32:", total, "nodes, supremum 26433/17672")


if __name__ == "__main__":
    certificates()
    cases()
    sharpness()
    bounded()
