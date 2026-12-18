"""Finite checks of the two group estimates, using exact arithmetic."""

from collections import deque
from itertools import product
from math import gcd, lcm
from random import Random


def flow(rows, d4):
    """Capacitated matching for d=d4/4, sending units of 1/(4m^2)."""
    m = len(rows)
    preload = int(d4 == 3)
    cap = {1: 16, 2: 8, 3: 6}[d4]
    # At d=3/4 and zeta=1/4, (1-zeta)/(2-zeta)-(1-d)=5/28>1/6.
    n = 2 * m + 2
    source, sink = n - 2, n - 1
    g = [[0] * n for i in range(n)]
    deg = [sum(row) for row in rows] + [sum(col) for col in zip(*rows, strict=True)]
    for i in range(m):
        g[source][i] = 4 * m - preload * deg[i]
        g[m + i][sink] = 4 * m - preload * deg[m + i]
        for j in range(m):
            g[i][m + j] = 4 * cap * rows[i][j]
    while True:
        prev = [-1] * n
        prev[source] = source
        queue = deque([source])
        while queue and prev[sink] == -1:
            x = queue.popleft()
            for y, c in enumerate(g[x]):
                if c and prev[y] == -1:
                    prev[y] = x
                    queue.append(y)
        if prev[sink] == -1:
            break
        j = sink
        add = 4 * m
        while j != source:
            i = prev[j]
            add = min(add, g[i][j])
            j = i
        j = sink
        while j != source:
            i = prev[j]
            g[i][j] -= add
            g[j][i] += add
            j = i
    w = [[g[m + j][i] + preload * rows[i][j] for j in range(m)] for i in range(m)]
    for i, j in product(range(m), repeat=2):
        assert preload * rows[i][j] <= w[i][j] <= (4 * cap + preload) * rows[i][j]
    assert all(sum(row) <= 4 * m for row in w)
    assert all(sum(col) <= 4 * m for col in zip(*w, strict=True))
    deficit = sum(max(0, d4 * m - 4 * x) for x in deg)
    total = sum(map(sum, w))
    assert total >= min(4, 2 * d4) * m * m - cap * deficit
    return w, deficit == 0, total == 4 * m * m


def matches():
    n = tight = full = 0
    for m in range(1, 5):
        for bits in product((0, 1), repeat=m * m):
            rows = [bits[i * m : (i + 1) * m] for i in range(m)]
            for d in (1, 2, 3) if m < 4 else (2,):
                _, a, b = flow(rows, d)
                n += 1
                tight += a
                full += b
    rng = Random(21011)
    for m in (10, 17, 31):
        for d in (1, 2, 3):
            for step in range((d * m + 3) // 4, m + 1):
                x = list(range(m))
                y = x.copy()
                rng.shuffle(x)
                rng.shuffle(y)
                rows = [[int((i - j) % m < step) for j in y] for i in x]
                _, a, b = flow(rows, d)
                assert a
                n += 1
                tight += a
                full += b
    print(f"{n:,} weighted matrices, {tight:,} with zero degree deficit, {full:,} full")


def averages():
    n = 0
    for m, size in ((2, 6), (3, 9)):
        s = tuple(range(m))
        u = tuple(m * r for r in range(m))
        z = range(size)
        scale = 4 * m * m
        for a in product((0, 1), repeat=size):
            h = [0] * size
            p = h.copy()
            q = h.copy()
            for t in z:
                rows = [[a[(t + r + k) % size] for k in u] for r in s]
                w, _, _ = flow(rows, 2)
                for i, r in enumerate(s):
                    for j, k in enumerate(u):
                        h[(t + r + k) % size] += w[i][j]
                        p[(t + k) % size] += w[i][j]
                        q[(t + r) % size] += w[i][j]
            assert sum(h) == sum(p) == sum(q)
            assert max(p + q) <= scale
            assert all(0 <= h[t] <= scale * 8 * a[t] for t in z)
            for f in ((t * t for t in z), a, p, q):
                f = list(f)
                for g, shifts in ((p, s), (q, u)):
                    cost = sum(abs(f[(t + r) % size] - f[t]) for t in z for r in shifts)
                    err = abs(sum((h[t] - g[t]) * f[t] for t in z))
                    assert m * err <= scale * 8 * cost
                    n += 1
    print(f"{n:,} shift comparisons")


def order(a, b):
    return a // gcd(a, b)


def ratios():
    n = pairs = masks = 0
    for a, b in product(range(1, 51), repeat=2):
        M = lcm(a, b)
        g = gcd(a, b)
        W = M // a
        for v in range(1, 51):
            qa, qb = order(a, v), order(b, v)
            assert qa * qb == order(M, v) * order(g, v)
            assert (W * order(g, v)) % qb == 0
            assert order(g, v) % order(qb, W) == 0
            n += 1
            for w in (1, 7, 12, 30, 45):
                d = order(qb, order(b, w))
                assert d == order(gcd(b, w), v)
                assert order(gcd(M, w), gcd(M, v)) % d == 0
                pairs += 1
    for w in range(1, 200):
        for p in (2, 3, 5, 7, 11, 13):
            G = p
            v = w
            pt = 1
            while v % p == 0:
                v //= p
                pt *= p
            while w % G == 0:
                for j in range(G):
                    diff = sum(
                        gcd(k, pt) != gcd(k + j * (w // G), pt) for k in range(w)
                    )
                    assert diff * pt * p <= 2 * w * G
                    masks += 1
                G *= p
    print(f"{n:,} order products, {pairs:,} step comparisons, {masks:,} gcd changes")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    matches()
    averages()
    ratios()
