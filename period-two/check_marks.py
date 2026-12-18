"""Small exact diagnostics for translated-pair.md §§3–5. No conjectural input."""

from collections import Counter
from itertools import product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Enable assertions")


def val(n, p, e):
    for k in range(1, e + 1):
        if n % p**k:
            return k - 1
    return e


def check(v, w):
    g = gcd(v, w)
    A, B = v // g, w // g
    L = lcm(v, w)
    x = pow(B, -1, A)
    z = (B * x - 1) // A
    assert B * x - A * z == 1
    pairs = {
        ((x * n + A * l) % v, (z * n + B * l) % w)
        for n, l in product(range(L), range(g))
    }
    assert len(pairs) == v * w
    tot["global pairs"] += len(pairs)
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23):
        if L % p:
            continue
        a, b = val(v, p, 6), val(w, p, 6)
        e, m = max(a, b), min(a, b)
        h = p**e
        u = p**m
        assert h * u == p**a * p**b
        translates = [
            ((0,), (0,)),
            ((0, 1, v // 2), (0, -1, w // 3)),
            ((0, 1, 1 + p, 1 + p**2), (0, w - 1, 2 * w - 1, p)),
        ]
        for ls, rs in translates:

            def label(t, side, p=p, exponents=(a, b), shifts=(ls, rs)):
                return tuple(val(t - r, p, exponents[side]) for r in shifts[side])

            U, V = [
                Counter(label(t, j) for t in range(p**k)) for j, k in enumerate([a, b])
            ]
            R = sorted({(B * i - A * j) % h for i, j in product(ls, rs)})
            ref = Counter()
            byvals = {}
            laws = []
            for n in range(h):
                law = Counter(
                    (label(x * n + A * l, 0), label(z * n + B * l, 1)) for l in range(u)
                )
                laws.append(law)
                ref.update(law)
                key = tuple(val(n - r, p, e) for r in R)
                assert byvals.setdefault(key, law) == law
                if a == b:
                    tot["common laws"] += 1
                    assert Counter({i: sum(law[i, j] for j in V) for i in U}) == U
                    assert Counter({j: sum(law[i, j] for i in U) for j in V}) == V
                    if max(key) == 0:
                        assert all(not any(i) or not any(j) for i, j in law)
                        tot["off collision"] += 1
                else:
                    tot["reduced laws"] += 1
            assert ref == Counter({(i, j): U[i] * V[j] for i, j in product(U, V)})
            tree = {}
            for j in range(e + 1):
                for r in {r % p**j for r in R}:
                    exits = [
                        n
                        for n in range(r, h, p**j)
                        if j == e or all((n - t) % p ** (j + 1) for t in R)
                    ]
                    F = laws[exits[0] if exits else 0]
                    assert all(laws[n] == F for n in exits)
                    if j:
                        parent = tree[j - 1, r % p ** (j - 1)]
                        assert sum(abs(F[k] - parent[k]) for k in ref) <= 2 * u
                        tot["tree differences"] += 1
                    tree[j, r] = F
            for n in range(h):
                path = [
                    tree[j, n % p**j] for j in range(e + 1) if (j, n % p**j) in tree
                ]
                assert path[-1] == laws[n]
                for F in path:
                    assert sum(abs(F[k] - laws[n][k]) for k in ref) <= 2 * u
                    tot["residual differences"] += 1


tot = Counter()
for v, w in product(range(1, 25), repeat=2):
    check(v, w)
for k, count in tot.items():
    print(k, count)
