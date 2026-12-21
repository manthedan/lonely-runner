"""Small exact identities used in raw counts after removal of one center."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm


def hits(V, r, t):
    result = []
    for v in V:
        lo = v * t - r[v]
        hi = v * t + r[v]
        for n in range(-(-lo // 1), hi // 1 + 1):
            result.append((v, n))
    return result


def largest(H):
    return max(Counter(F(n, v) for v, n in H).values(), default=0)


def disp(left, right):
    v, n = left
    w, m = right
    return (v * m - w * n) // gcd(v, w)


def valuation(v, p):
    e = 0
    while v % p == 0:
        e += 1
        v //= p
    return e


def overlap(V, r, D):
    counts = Counter()
    for j in range(D):
        t = F(2 * j + 1, 2 * D)
        H = hits(V, r, t)
        for x, y in product(H, repeat=2):
            counts[x[0], y[0], disp(x, y)] += 1
        counts[0] += len(H)
    assert counts.pop(0) == 2 * D * sum(r.values())
    nterms = 0
    for v, w in product(V, repeat=2):
        g = gcd(v, w)
        x = r[v] / v
        y = r[w] / w
        step = F(g, v * w)
        volume = 0
        bound = (x + y) // step
        for d in range(-bound, bound + 1):
            size = max(F(0), min(x, d * step + y) - max(-x, d * step - y))
            actual = F(counts.pop((v, w, d), 0), D)
            assert actual == g * size
            volume += actual * (d != 0)
            nterms += 1
        assert volume <= 4 * r[v] * r[w]
    assert not counts
    return nterms


def projection(V, r, D, p):
    powers = {v: valuation(v, p) for v in V}
    total = Counter()
    old = Counter()
    test = Counter()
    wide = {v: p * x for v, x in r.items()}
    for j in range(D):
        t = F(2 * j + 1, 2 * D)
        H = hits(V, r, t)
        W = hits(V, wide, t)
        E = Counter()
        for x, y in product(W, repeat=2):
            d = disp(x, y)
            if d and d % p == 0:
                E[x, y] += 1
        for x, y in product(H, repeat=2):
            if disp(x, y):
                e = min(powers[x[0]], powers[y[0]])
                old[e] += 1
        for e in set(powers.values()):
            d = p**e
            for b in range(p):
                F0 = [x for x in hits(V, r, (t + F(b, d)) / p) if x[0] % d == 0]
                F1 = [(v, p * n - b * (v // d)) for v, n in F0]
                assert set(F1) <= set(W)
                assert largest(F0) == largest(F1)
                for x, y in product(range(len(F0)), repeat=2):
                    a, b0 = F0[x], F0[y]
                    if min(powers[a[0]], powers[b0[0]]) != e or disp(a, b0) == 0:
                        continue
                    A, B = F1[x], F1[y]
                    assert p * disp(a, b0) == disp(A, B)
                    assert E.pop((A, B)) == 1
                    total[e] += 1
                    test["positive"] += e > 0
                    test["repeated"] += a[0] == b0[0]
        assert not E
    assert total == {e: p * n for e, n in old.items()}
    return sum(total.values()), test


def role_cuts(V, r, D, p):
    powers = {v: valuation(v, p) for v in V}
    ncuts = nkept = 0
    for j in range(D):
        t = F(2 * j + 1, 2 * D)
        H = hits(V, r, t)
        for a in range(2, len(V) - 1):
            roles = [
                H,
                [x for x in H if x[0] in V[: a + 1]],
                [x for x in H if x[0] in V[a - 1 :]],
            ]
            K = [len(G) - largest(G) for G in roles]
            if min(K) < 2:
                continue
            for G in roles:
                G.sort(key=lambda x: powers[x[0]])
            cut, i = min(
                (powers[G[(k - 1) // 4][0]], i)
                for i, (G, k) in enumerate(zip(roles, K))
            )
            ncuts += 1
            eligible = 0
            G = roles[i]
            for x in G[: (K[i] + 3) // 4]:
                for y in G:
                    if not disp(x, y):
                        continue
                    e = min(powers[x[0]], powers[y[0]])
                    assert e <= cut
                    for L, k in zip(roles, K):
                        A = [z for z in L if powers[z[0]] >= e]
                        assert 4 * (len(L) - len(A)) < k
                        assert 2 * (len(A) - largest(A)) >= k
                    eligible += 1
            assert 4 * eligible >= K[i] ** 2
            nkept += eligible
    return ncuts, nkept


def main():
    V = [2, 4, 3, 8, 6, 12]
    pairs = sums = events = kept = 0
    checks = Counter()
    for radii in ((1, 1, 1, 1, 1, 1), (5, 4, 3, 2, 6, 7), (8, 9, 7, 2, 3, 4)):
        r = {v: F(n, 6) for v, n in zip(V, radii)}
        D = 6 * lcm(*V)
        pairs += overlap(V, r, D)
        for p in (2, 3, 5):
            n, test = projection(V, r, D, p)
            checks.update(test)
            sums += n
            n, m = role_cuts(V, r, D, p)
            events += n
            kept += m
    assert checks["positive"] and checks["repeated"]
    assert events and kept
    print("overlap displacements", pairs)
    print(
        "projected pairs",
        sums,
        "positive cut",
        checks["positive"],
        "same label",
        checks["repeated"],
    )
    print("multi-role events", events, "witnesses", kept)


if __name__ == "__main__":
    main()
