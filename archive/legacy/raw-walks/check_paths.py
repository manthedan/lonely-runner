"""Exact assigned factors, neighboring keys, and odd path reversal."""

from collections import defaultdict
from itertools import islice, pairwise
from math import gcd, prod


def power(m, p):
    a = 1
    while m % p == 0:
        a *= p
        m //= p
    return a


def graph(x, mode):
    edges = {}
    adj = defaultdict(list)
    for y in range(36, 66):
        for z in range(67, 100):
            for b in range(1, 18):
                for c in range(1, 18):
                    a, r = divmod(c * z - b * y, x)
                    if r or not a or gcd(a, b, c) > 1:
                        continue
                    L = (0, y, power(b, 2), power(c, 11))
                    R = (1, z, power(b, 11), power(c, 3))
                    if mode:
                        L = (0, y, power(b, 11), 1)
                        R = (1, z, 1, power(c, 11))
                    if (L, R) in edges:
                        continue
                    i, j = L[2] * R[2], L[3] * R[3]
                    edges[L, R] = [b // i, c // j]
                    adj[L].append(R)
                    adj[R].append(L)
    spec = {}
    for side in (0, 1):
        for v, W in adj.items():
            if v[0] != side:
                continue
            factors = [edges[ordered(v, w)] for w in W]
            spec[v] = tuple(gcd(*nums) for nums in zip(*factors))
            for h in factors:
                for i in range(2):
                    h[i] //= spec[v][i]
    return edges, adj, spec


def ordered(v, w):
    return (v, w) if v[0] == 0 else (w, v)


def key(x, v):
    i, l, b, c = v
    U, W = (b, c) if i == 0 else (c, b)
    d = gcd(W, x)
    return d, (U * l * pow(W // d, -1, x // d)) % (x // d)


def edge_factors(e, spec, v, w):
    r, s = e[ordered(v, w)]
    return r * spec[v][0] * spec[w][0], s * spec[v][1] * spec[w][1]


def validate(x, e, adj, spec):
    nonunit = 0
    for v, W in adj.items():
        for w in W:
            B, C = edge_factors(e, spec, v, w)
            i, l, b, c = v
            if i:
                b, c, B, C = c, b, C, B
            d, k = key(x, w)
            assert (C * c * k - d * B * b * l) % (x // d) == 0
            nonunit += int(d > 1)
    return nonunit


def walks(adj, path, steps):
    if not steps:
        yield path
    else:
        for v in adj[path[-1]]:
            yield from walks(adj, path + (v,), steps - 1)


def paths(x, mode, steps):
    e, adj, spec = graph(x, mode)
    nonunit = validate(x, e, adj, spec)
    count = reps = lost = 0
    for v in adj:
        if v[0]:
            continue
        for walk in islice(walks(adj, (v,), steps), 120):
            count += 1
            w = walk[-1]
            P = v[2] * w[2]
            Q = v[3] * w[3]
            for i, (l, r) in enumerate(pairwise(walk)):
                B, C = edge_factors(e, spec, l, r)
                if i % 2:
                    B, C = C, B
                P *= B
                Q *= C

            # Interior divisors removed at the first and second cancellation.
            D = prod(t[1] * t[2] * t[3] for t in walk[1:-1])
            M = prod(prod(spec[t]) for t in walk[1:-1])
            assert P % M == Q % M == 0
            p, q = P // M, Q // M
            m = x // gcd(x, D * M)
            assert (p * v[1] - q * w[1]) % m == 0
            reps += int(M > 1)
            lost += int(m != x)
    return len(e), nonunit, count, reps, lost


if __name__ == "__main__":
    for steps in (3, 5):
        rows = [paths(x, mode, steps) for x in (55, 77) for mode in (0, 1)]
        totals = list(map(sum, zip(*rows)))
        assert min(totals) > 0
        print("steps", steps, "edges nonunit paths cancellation modulus", *totals)
