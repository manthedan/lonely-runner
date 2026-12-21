"""Finite tests for pair heights, valuations and returns. Run with assertions."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod


def divisors(n):
    return [i for i in range(1, n + 1) if n % i == 0]


def H(x, y):
    return max(x, y) // gcd(x, y)


def neighbors():
    cases = valid = 0
    for x, y in product(range(1, 28), repeat=2):
        p, q = x // gcd(x, y), y // gcd(x, y)
        for height in (2, 5, 11):
            cases += 1
            actual = {
                z
                for z in range(1, min(x, y) * height + 1)
                if max(H(x, z), H(y, z)) <= height
            }
            cover = set()
            for a0 in divisors(p):
                d0 = p // a0
                for b0 in divisors(q):
                    c0 = q // b0
                    A, B = height // max(b0, d0), height // max(a0, c0)
                    assert A * B * H(x, y) <= height**2
                    for u in range(1, B + 1):
                        for v in range(1, A + 1):
                            z = F(x * b0 * v, a0 * u)
                            if z.denominator == 1:
                                cover.add(z.numerator)
            assert actual == cover
            assert (
                len(actual) * H(x, y) <= len(divisors(p)) * len(divisors(q)) * height**2
            )
            for z in actual:
                a, b = x // gcd(x, z), z // gcd(x, z)
                c, d = y // gcd(y, z), z // gcd(y, z)
                u, v = gcd(a, c), gcd(b, d)
                assert p == (a // u) * (d // v) and q == (b // v) * (c // u)
                valid += 1
    print("Anchor tests", cases, "integer common neighbors", valid)


def coeffs():
    seen = 0
    for size in range(1, 13):
        for r in range(1, 6):
            for xx in product(range(1, size + 1), repeat=r):
                if sum(xx) > size:
                    continue
                cap = max(xx)
                q, u = divmod(size, cap)
                assert sum(x * x for x in xx) <= q * cap * cap + u * u
                s = F(cap, size)
                delta = F(q * cap * cap + u * u, size * size)
                m = 1 // delta
                assert s >= delta
                assert m == q and m * (m + 1) * s >= m
                assert (m * (m + 1) * s - m) ** 2 == m * ((m + 1) * delta - 1)
                seen += 1
    print("Sharp proportion tests", seen)


def layers():
    count = tri = 0
    for k in range(3, 6):
        I = frozenset(range(k))
        for vs in product((1, 2, 3, 4, 5, 6, 10), repeat=k):
            D = defaultdict(lambda: 1)
            for p in (2, 3, 5):
                q = p
                while q <= max(vs):
                    S = frozenset(i for i, v in enumerate(vs) if v % q == 0)
                    if S and S != I:
                        D[S] *= p
                    q *= p
            s = min(D[frozenset([i])] * D[I - {i}] for i in I)
            for i, j in product(range(k), repeat=2):
                n = prod(v for S, v in D.items() if i in S and j not in S)
                assert n == vs[i] // gcd(vs[i], vs[j])
            x, y, z = vs[:3]
            assert H(x, z) * s <= H(x, y) * H(y, z)
            assert x // D[frozenset([0])] in divisors(lcm(*vs[1:]))
            count += 1
            tri += s > 1
    print("Valuation tuples", count, "with nontrivial common subtraction", tri)


def distribution(speeds, n):
    events = Counter()
    for v in speeds:
        for j in range(v + 1):
            events[max(0, F(j * n - 1, n * v))] += 1
            events[min(1, F(j * n + 1, n * v))] -= 1
    out = Counter()
    active = last = 0
    for x in sorted(events):
        out[active] += x - last
        active += events[x]
        last = x
    assert active == 0 and sum(out.values()) == 1
    return out


def boxes():
    moments = tuples = thresholds = 0
    for A, B in product(range(1, 8), range(1, 6)):
        N = max(A * B, 5)
        h = lcm(*range(1, B + 1))
        V = {h * a // b for a in range(1, A + 1) for b in range(1, B + 1)}
        ab = {v: (v // gcd(h, v), h // gcd(h, v)) for v in V}
        counts = Counter(b for a, b in ab.values())
        dist = distribution(V, N)
        assert sum(j * m for j, m in dist.items()) == F(2 * len(V), N)
        for k in range(2, 7):
            moment = sum(j**k * m for j, m in dist.items())
            assert moment >= F(2, A * N) * sum(n**k for n in counts.values())
            moments += 1
        for K in range(1, A + 1):
            W = {h * a // b for a in range(1, A // K + 1) for b in range(1, B + 1)}
            assert all(w * i in V for w in W for i in range(1, K + 1))
            assert 1 - distribution(W, K * N)[0] <= sum(
                m for n, m in dist.items() if n >= K
            )
            thresholds += 1
        for vs in product(V, repeat=3):
            a, b = zip(*(ab[v] for v in vs))
            L = lcm(*b)
            assert max(vs) // gcd(*vs) == max(
                x * (L // y) for x, y in zip(a, b)
            ) // gcd(*a)
            tuples += 1
    print(
        "Tuple heights",
        tuples,
        "exact moments",
        moments,
        "tail comparisons",
        thresholds,
    )


if __name__ == "__main__":
    assert __debug__
    neighbors()
    coeffs()
    layers()
    boxes()
