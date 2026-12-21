"""Finite checks for recurrence of unmarked real lags."""

from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def subsets(items):
    items = sorted(items)
    for n in range(len(items) + 1):
        for choice in combinations(items, n):
            yield frozenset(choice)


def residue_checks():
    """Conditional root matching and observed gaps after projection."""
    projections = gaps = 0
    primes = {2, 3, 5}
    for shared in subsets(primes):
        for removed in subsets(shared):
            d = prod(removed)
            m = prod(shared - removed)
            for r in range(d):
                for y in range(2 * m):
                    for z in range(2 * m):
                        u, v = r + d * y, r + d * z
                        assert ((u - v) % (d * m) == 0) == ((y - z) % m == 0)
                        assert (u - r) // d == y and (v - r) // d == z
                        projections += 1
            for a in range(30):
                for b in range(30):
                    assert (d * a) % d == (d * b) % d == 0
                    loss = {p for p in shared if d * a % p == 0 and d * b % p}
                    assert loss == {p for p in shared - removed if a % p == 0 and b % p}
                    gaps += 1
    return projections, gaps


def multipliers():
    """Law of the surviving set, pointwise comparison (3), Haar cancellation."""
    laws = bounds = haar = strict = 0
    primes = {2, 3, 5, 7}
    for theta, x in product((F(1, 4), F(2, 3)), (1, 5, 30)):
        xp = {p: min(F(x), p * (1 - theta) / theta) for p in primes}
        initial = {p: theta * (1 + xp[p] / p) for p in primes}
        final = {r: F(0) for r in subsets(primes)}
        for shared in subsets(primes):
            mass = prod(initial[p] if p in shared else 1 - initial[p] for p in primes)
            norm = F(prod(1 + xp[p] / p for p in shared))
            w = {s: prod(xp[p] / p for p in s) / norm for s in subsets(shared)}
            assert sum(w.values()) == 1
            for s, weight in w.items():
                final[shared - s] += mass * weight
            baseline = {e: prod(1 + xp[p] for p in e) / norm for e in subsets(shared)}
            for first, z in baseline.items():
                for both in subsets(first):
                    suppression = prod(1 + xp[p] for p in first - both)
                    for u in (1, 2, 4, 5, 7, 11, 21, 55, 89, 167, 210, 381):
                        lhs = sum(
                            w[s] for s in subsets(both) if prod(s) <= u <= 2 * prod(s)
                        )
                        rhs = F(2, u) * z / suppression
                        assert lhs <= rhs
                        strict += 0 < lhs < rhs
                        bounds += 1

            values = [
                baseline[frozenset(p for p in shared if n % p == 0)]
                for n in range(prod(shared))
            ]
            assert sum(values) == len(values)
            haar += len(values)
        for remaining, prob in final.items():
            assert prob == theta ** len(remaining) * (1 - theta) ** len(
                primes - remaining
            )
            laws += 1
    return laws, bounds, strict, haar


def haar_projection(values, residue):
    sums = [F(0)] * residue
    for n, v in enumerate(values):
        sums[n % residue] += v
    return [sums[n % residue] / (len(values) // residue) for n in range(len(values))]


def inner(v, w):
    return sum(a * b for a, b in zip(v, w, strict=True)) / len(v)


def orthogonality():
    primes = {2, 3, 5}
    full = prod(primes) * 2
    tests = incl = dis = 0
    for j in range(16):
        g = [F((n * n + (j + 1) * n + j) % 13, 12) for n in range(full)]
        mean = sum(g) / full
        g_norm = inner(g, g)
        f = {p: [u * F((n + j) % (p + 1), p) for n, u in enumerate(g)] for p in primes}
        gp = {p: haar_projection(g, p) for p in primes}
        fp = {p: haar_projection(f[p], p) for p in primes}
        assert sum(inner(v, v) - mean**2 for v in gp.values()) <= g_norm - mean**2
        for theta in (F(1, 3), F(1, 2), F(4, 5)):
            error = F(0)
            delta = {p: F(0) for p in primes}

            for r in subsets(primes):
                prob = theta ** len(r) * (1 - theta) ** len(primes - r)
                gr = haar_projection(g, prod(r))
                error += prob * (inner(gr, gr) - mean**2)
                for p in r:
                    fr = haar_projection(f[p], prod(r))
                    increment = inner(fr, fr) - inner(fp[p], fp[p])
                    assert increment >= 0
                    delta[p] += prob * increment / theta
                    assert inner(fr, gr) >= inner(fr, fr)
                    dis += 1
            assert 0 <= error <= theta * (g_norm - mean**2)
            tests += 1
            for p in primes:
                assert 0 <= delta[p] <= theta * inner(f[p], f[p])
                incl += 1
    return tests, incl, dis


if __name__ == "__main__":
    print("residues", *residue_checks())
    print("divisors", *multipliers())
    print("projections", *orthogonality())
