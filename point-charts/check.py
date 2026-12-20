"""Exact finite tests accompanying the point-coordinate arguments."""

from collections import Counter, deque
from fractions import Fraction
from itertools import combinations, product
from math import comb


def differences(n, arcs):
    adj = [[] for _ in range(n)]
    for i, j, c in arcs:
        adj[i].append((j, c))
        adj[j].append((i, -c))
    roots, w = {}, {}
    for x in range(n):
        if x in w:
            continue
        w[x], roots[x] = 0, x
        q = deque([x])
        while q:
            i = q.popleft()
            for j, c in adj[i]:
                if j in w:
                    if w[j] != w[i] + c:
                        return None
                    continue
                roots[j], w[j] = x, w[i] + c
                q.append(j)
    return roots, w


def graphs():
    pairs = list(combinations(range(5), 2))
    w = (4, 0, -3, 9, 4)
    connected = circuits = bridges = total = 0
    for k in range(1 << len(pairs)):
        arcs = [(i, j, w[j] - w[i]) for h, (i, j) in enumerate(pairs) if (k >> h) & 1]
        roots, a = differences(5, arcs)
        connected += len(set(roots.values())) == 1
        for i, j in pairs:
            if roots[i] == roots[j]:
                total += 1
                assert a[j] - a[i] == w[j] - w[i]
        for h, (i, j, c) in enumerate(arcs):
            pieces, _ = differences(5, arcs[:h] + arcs[h + 1 :])
            altered = arcs.copy()
            altered[h] = (i, j, c + 1)
            consistent = differences(5, altered) is not None
            assert consistent == (pieces[i] != pieces[j])
            bridges += consistent
            circuits += not consistent
    assert connected == 728 and bridges + circuits == 5120
    print("graphs", k + 1, connected, total, bridges, circuits)


def volumes():
    # Different input and output Haar counting units in the discrete model.
    perm = (4, 8, 1, 5, 0, 2, 7, 3, 6)
    m = len(perm)
    seen = zero = tests = 0
    for c in range(1, 5):
        n = m * c

        def j(x, size=n, copies=c):
            return perm[(x % size) // copies]

        assert Counter(map(j, range(n))) == Counter({r: c for r in range(m)})
        for offset in range(1, n):
            raw = Counter()
            image = Counter()
            for x in range(n):
                y = (x + offset) % n
                weight = (x * x + 3 * y + 2 * x * y) % 11
                diff = (j(y) - j(x)) % m
                zero += int(diff == 0)
                for a in range(n):
                    seen += 1
                    src = (x - a) % n
                    dst = (j(x) - j(a)) % m
                    assert ((j(y) - j(a)) - dst) % m == diff
                    if src % 5 in (0, 2):
                        raw[diff] += weight
                    if dst % 4 in (1, 2):
                        image[diff] += weight
            A = sum(i % 5 in (0, 2) for i in range(n))
            B = sum(i % 4 in (1, 2) for i in range(m))
            for h in range(m):
                tests += 1
                assert image[h] * A == c * B * raw[h]
    print("volumes", seen, zero, tests)


def dyadic():
    def W(a, b):
        return 1 << (a ^ b).bit_length()

    def f(x, perm):
        offset = 0
        for k in (2, 1, 0):
            node = (1 << (2 - k)) + (x >> (k + 1))
            bit = ((x >> k) ^ (perm >> (node - 1))) & 1
            offset = 2 * offset + bit
        return offset

    n = 8
    images = [[f(x, k) for x in range(n)] for k in range(1 << (n - 1))]
    assert len({tuple(v) for v in images}) == len(images)
    for v in images:
        assert sorted(v) == list(range(n))
    for a, b in combinations(range(n), 2):
        assert 2 * sum(abs(v[b] - v[a]) for v in images) == len(images) * W(a, b)

    detours = triangle = caps = 0
    for a, b, d in combinations(range(n), 3):
        small = min(W(a, b), W(b, d))
        assert max(W(a, b), W(b, d)) == W(a, d)
        total = 0
        for v in images:
            u, w, h = abs(v[a] - v[b]), abs(v[b] - v[d]), abs(v[a] - v[d])
            detours += 1
            total += u + w - h
            triangle += u + w == h
            for t in range(1, n + 1):
                assert min(t, u) + min(t, w) >= min(t, h)
                caps += 1
        assert 2 * total == len(images) * small
    print("dyadic", len(images), comb(n, 2), detours, triangle, caps)


def valuations(n):
    c = Counter()
    d = 2
    while n > 1:
        while n % d == 0:
            c[d] += 1
            n //= d
        d += 1
    return c


def entropy():
    # The coefficient of log(p) in length times entropy.
    def gap(parts):
        n = sum(parts)
        return tuple(
            n * vals[n][p] - sum(x * vals[x][p] for x in parts) for p in primes
        )

    def add(x, y):
        return tuple(a + b for a, b in zip(x, y))

    primes = (2, 3, 5, 7, 11, 13, 17, 19)
    vals = [valuations(i) for i in range(21)]
    comparisons = 0
    for n in range(3, 21):
        for i, j in combinations(range(1, n), 2):
            A, B, C = i, j - i, n - j
            expected = gap([A, B, C])
            assert add(gap([A, B + C]), gap([B, C])) == expected
            assert add(gap([A + B, C]), gap([A, B])) == expected
            comparisons += 2
    tests = 0
    for n in range(2, 21):
        for i, t, v in product(range(1, n), range(1, 18), range(22)):
            x = Fraction(i, n)
            val = min(x * v, t) + min((1 - x) * v, t) - min(v, t)
            assert 0 <= val <= t * (v > t)
            tests += 1
    print("refinement", comparisons, tests)


if __name__ == "__main__":
    graphs()
    volumes()
    dyadic()
    entropy()
