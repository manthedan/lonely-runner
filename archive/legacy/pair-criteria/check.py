"""Finite checks for pair criteria. Run with assertions enabled."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def root_test():
    # Binary occupancy on a circle. Antipodal XOR is an observation
    # preserving every first moment, with nonconstant pair conditionals.
    n = 10
    domain = range(n)
    units = [u for u in domain if gcd(u, n) == 1]
    root, pair, obs, raw = Counter(), Counter(), Counter(), Counter()
    for w in product((0, 1), repeat=n):
        b = tuple(w[i] ^ w[(i + n // 2) % n] for i in domain)
        obs[b] += 1
        for i in domain:
            if w[i]:
                seen = b[i:] + b[:i]
                root[seen] += 1
                for j in domain:
                    if i != j and w[j]:
                        pair[seen, (j - i) % n] += 1
                        raw[b, i, j] += 1
    recoveries = dilations = 0
    for b in obs:
        assert 2 * root[b] == n * obs[b]
        for i in domain:
            seen = b[i:] + b[:i]
            for j in domain:
                assert 2 * raw[b, i, j] * root[seen] == pair[seen, (j - i) % n] * obs[b]
                recoveries += 1
            for u in units:
                moved = tuple(b[(v * pow(u, -1, n)) % n] for v in domain)
                assert pair[b, i] == pair[moved, (i * u) % n]
                dilations += 1
    print(
        "Root observations, ordered pairs, recoveries, dilations",
        len(obs),
        pair.total(),
        recoveries,
        dilations,
    )


def norm_test():
    # A cyclic model for kernels with mark parameters.
    # The varying sign cocycle has the form u(b+k)/u(b).
    transports = cocycles = grams = 0
    for n in range(2, 14):
        group = range(n)
        u = [1 if i * i % n <= i else -1 for i in group]

        def v(x, b, u=u, n=n):
            return u[b] * ((b - x) % n + 1)

        def gram(x, y, group=group, v=v):
            return sum(v(x, b) * v(y, b) for b in group)

        for k, x, b in product(group, repeat=3):
            for mark in range(3):
                assert (b - x + mark) % n == ((b + k) % n - (x + k) % n + mark) % n
                transports += 1
            assert v((x + k) % n, (b + k) % n) == u[(b + k) % n] * u[b] * v(x, b)
            cocycles += 1
            assert gram((x + k) % n, (b + k) % n) == gram(x, b)
            grams += 1
    print("Transports, unitary cocycle, Gram", transports, cocycles, grams)


def averages():
    # In the circle of order p M, use the order-M subgroup and
    # the order-p subgroup. The former models K itself.
    pairs = characters = 0
    for m in range(1, 20):
        for p in [2, 3, 5, 7, 11, 13]:
            if not m % p:
                continue
            n = m * p
            for b in range(n):
                assert sorted((b + i * m) % p for i in range(p)) == list(range(p))
                pairs += 1
            for xi in range(n):
                # Triviality of xi on <M> equals triviality of M xi
                # on the whole cyclic group.
                assert ((m * xi) % n == 0) == (xi % p == 0)
                characters += 1
    print("Smaller subgroup projections and character tests", pairs, characters)


def positions():
    counts = weights = 0
    for left, right, common in product(range(40), repeat=3):
        n0 = left + common
        n1 = right + common
        assert left <= left * right + max(0, n0 - 1) + int(n1 == 0)
        counts += 1
    for i in range(100):
        z = 1 + F(i, 400)
        for j in range(1, 100):
            eps = F(j, 1600)
            cost = z - 1 + 4 * eps
            half = F(1, 2)
            assert half - cost - half**2 == F(5, 4) - z - 4 * eps
            d = 2 * cost
            assert 0 < d < 1
            assert d * d / (d - cost) == 4 * (z - 1) + 16 * eps
            weights += 1
    print("Coverage counts and rational weight tests", counts, weights)


if __name__ == "__main__":
    root_test()
    norm_test()
    averages()
    positions()
