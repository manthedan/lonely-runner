"""Finite checks of the relation charts and degree-conditioning formulas."""

from fractions import Fraction as F
from itertools import combinations
from math import gcd, prod


def upper():
    K = 12
    M = 10**6
    nonzero = [k for k in range(-16, 17) if k]
    total = signs = 0
    for k in nonzero:
        for kp in nonzero:
            h = k - kp
            if h == 0:
                continue
            g = gcd(k, kp)
            a, b = k // g, kp // g
            t = max(abs(a), abs(b))
            direct = set()
            for x in range(1, K + 1):
                for y in range(1, K + 1):
                    if x == y or (k * x - kp * y) % h:
                        continue
                    u = (k * x - kp * y) // h
                    if 1 <= u <= K:
                        assert k * (M + x) - kp * (M + y) == h * (M + u)
                        direct.add((x, y, u))
            generated = {
                (u + b * d, u + a * d, u)
                for u in range(1, K + 1)
                for d in range(-(K // t), K // t + 1)
                if d and 1 <= u + b * d <= K and 1 <= u + a * d <= K
            }
            assert direct == generated
            assert t * len(direct) <= 2 * K * K
            signs += 1
            total += len(direct)
    print("signed coefficient pairs", signs, "upper chart edges", total)


def lower(s):
    N = 180
    M = N**5
    scale = 4
    K = N * scale
    ps = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
    i, m = 2, 1

    def support(x):
        if any(x % (p * p) == 0 for p in ps):
            return frozenset()
        return frozenset(p for p in ps if x % p == 0)

    all_edges = set()
    stars = set()
    extra = 0

    for k in range(N // 4, N // 3 + 1):
        for kp in range(N // 2, 2 * N // 3 + 1):
            co = (k, kp, k - kp)
            sets = tuple(map(support, co[:s]))
            if any(len(S) != i for S in sets):
                continue
            common = frozenset.intersection(*sets)
            if len(common) != m or any(
                S & T != common for S, T in combinations(sets, 2)
            ):
                continue
            g = prod(common)
            a, b = k // g, kp // g
            for d in range(1, scale * g // 4 + 1):
                for u in range(1, K // 2 + 1):
                    x, y = u + b * d, u + a * d
                    assert 1 <= u < x <= K and u < y < x
                    assert k * (M + x) - kp * (M + y) == co[2] * (M + u)
                    entry = x, y, u, *co
                    assert entry not in all_edges
                    all_edges.add(entry)
                    extra += gcd(a, b) > 1
                    offs = x, y, u
                    for r in range(s):
                        for j in range(3):
                            if j != r:
                                key = r, j, co[r], offs[r], offs[j], g, d
                                assert key not in stars
                                stars.add(key)
                for x in range(K // 3, K // 2 + 1):
                    u = x - b * d
                    assert 1 <= u <= K // 2
                    assert (x, u + a * d, u, *co) in all_edges
    assert 0 < extra < len(all_edges)
    print(
        s,
        "capped positions",
        len(all_edges),
        "edges",
        len(stars),
        "reconstructions",
        extra,
        "extra gcd examples",
    )


def sample():
    tested = 0
    for K in range(5, 12):
        for N in range(3, K + 1):
            family = [set(t) for t in combinations(range(1, K), N - 1)]
            n = len(family)
            marginal = F((N - 1) * (N - 2), (K - 1) * (K - 2))
            assert F(sum({1, 2} <= a for a in family), n) == marginal
            assert F(sum({1, 2, 3, 4} <= a for a in family), n) <= marginal**2
            tested += n
    print("conditional subset tests", tested)


if __name__ == "__main__":
    upper()
    lower(2)
    lower(3)
    sample()
