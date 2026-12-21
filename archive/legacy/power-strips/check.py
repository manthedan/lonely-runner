"""Finite diagnostics for squarefree lifts, parent grouping and boundaries."""

from collections import Counter
from itertools import product
from math import gcd, prod


def factors(n):
    return [
        d for d in range(2, n + 1) if n % d == 0 and all(d % a for a in range(2, d))
    ]


def traces():
    count = opposite = 0
    for r in (2, 3, 5, 6, 7, 10, 14, 15, 21, 30):
        c = [prod(p * int(z % p == 0) - 1 for p in factors(r)) for z in range(r)]
        # Trace over conjugates of the discrete Fourier identity.
        # b is the original phase, a the added lift. Negative n occurs
        # in the forward transform, so the Ramanujan argument is n+a.
        for a, b, m in product(range(r), repeat=3):
            lhs = r * int(gcd(m, r) == 1) * c[(a + b) * m % r]
            rhs = sum(c[(n + a) % r] * c[(b - n) * m % r] for n in range(r))
            wrong = sum(c[(n - a) % r] * c[(b - n) * m % r] for n in range(r))
            assert lhs == rhs
            opposite += lhs != wrong
            count += 1
    assert opposite > 0
    return count, opposite


def parents():
    count = projections = 0
    limit = 300
    primes = [factors(m) for m in range(limit + 1)]
    for cutoff in (1, 2, 3, 5, 7, 13, 19):
        rad = [prod(p for p in f if p > cutoff) for f in primes]
        mult = Counter()
        for d in set(rad[1:]):
            for m in range(d, limit + 1, d):
                keep = d % rad[m // d] == 0
                assert keep == (rad[m] == d)
                if keep:
                    mult[m] += 1
                count += 1
            for m in range(1, limit + 1):
                g = gcd(d, m)
                r = d // g
                assert gcd(m // g, r) == 1
                assert (m // g) * d == m * r
                projections += 1
        assert mult == Counter(range(1, limit + 1))
    return count, projections


def branches():
    blocks = reductions = 0
    for q in range(1, 19):
        for a, b in product(range(q), repeat=2):
            g = gcd(q, a, b)
            d = q // g
            x, y = a // g, b // g
            assert gcd(d, x, y) == 1
            hist = Counter(
                (x * i + y * j) % d for i in range(-7, d - 7) for j in range(11, d + 11)
            )
            assert len(hist) == d
            assert min(hist.values()) == max(hist.values()) == d
            reductions += 1
            if g == 1:
                blocks += 1
    return blocks, reductions


def mass():
    checked = 0
    for m in (3, 7, 11, 20):
        for a, b in ((7, 5), (10, 8), (16, 13)):
            entries = Counter()
            for j, k in product(range(1, a + 1), range(1, b + 1)):
                for t in range(m, 2 * m):
                    entries[t * j, t * k, gcd(j, k)] += 1
            for g in range(1, min(a, b) + 1):
                for h in range(1, g + 1):
                    collisions = sum(
                        n * entries[x, y, h]
                        for (x, y, d), n in entries.items()
                        if d == g
                    )
                    rays = (a // g) * (b // g)
                    assert collisions <= rays * ((2 * m - 1) * gcd(g, h) // g)
                    checked += 1
    return checked


if __name__ == "__main__":
    print("traced phases and reversed-sign failures", *traces())
    print("parent memberships and conductors", *parents())
    print("full blocks and reductions", *branches())
    print("content comparisons", mass())
