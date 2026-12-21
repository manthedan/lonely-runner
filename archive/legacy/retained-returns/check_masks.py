"""Exact checks on numerator masks, averaged marks and conditional covariances."""

from collections import Counter
from fractions import Fraction
from math import gcd
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def primes(n):
    for p in range(2, n + 1):
        if n % p == 0:
            yield p
            while n % p == 0:
                n //= p


def masks(speeds, rng):
    """Elect by a random priority, then discard some centers by gcd tests."""
    seen = set()
    result = {}
    for v in rng.sample(sorted(speeds), len(speeds)):
        ban = [p for p in primes(v) if rng.randrange(4) == 0]
        a = []
        for n in range(v):
            den = v // gcd(n, v)
            a.append(int(den not in seen and all(n % p for p in ban)))
        result[v] = a
        seen.update(v // gcd(n, v) for n in range(v))
    return result


def test_covariance(v, a, q, n0, g, rng, counts):
    # Prescribe the original congruence. The remaining shift is b modulo v.
    mods = [d for d in range(2, v + 1) if v % d == 0 and gcd(q, d) == 1]
    if not mods:
        return
    # B asks to avoid these matches. Some use the same tower.
    roots = [rng.randrange(v), rng.randrange(v)]
    tests = [
        (d, rng.choice(roots) % d) for d in rng.sample(mods, rng.randint(1, len(mods)))
    ]
    center = [(n0 + a * b) % v for b in range(v)]
    mark = [g[n] for n in center]
    allowed = [all(b % d != t for d, t in tests) for b in range(v)]
    excess = v * sum(x * y for x, y in zip(allowed, mark)) - sum(allowed) * sum(mark)
    errors = sum(
        1
        for d, t in tests
        for p in primes(d)
        for b in range(t, v, d)
        if center[b] % p == 0
    )
    # Marks here are c times the conditional means.
    assert excess <= v * errors * max(g)
    counts["covariances"] += 1
    counts["positive excesses"] += excess > 0


def test_list(c, speeds, rng, counts):
    # Frequencies not in the retained sublist can suppress original winners.
    vs = [c * v for v in speeds]
    vs = set(vs + rng.sample(range(1, c * max(speeds)), 3))
    f = masks(vs, rng)
    profiles = {}
    for v in speeds:
        mask = f[c * v]
        g = [sum(mask[n::v]) for n in range(v)]
        profiles[v] = g
        assert sum(g) == sum(mask)
        for i in range(v):
            for j in range(v):
                if gcd(j, v) % gcd(i, v) == 0:
                    assert g[j] <= g[i]
                    counts["lift comparisons"] += 1
        b, s = rng.randrange(1, 31), rng.randrange(1, 20)
        slope = Fraction(v * b, s)
        a, q = slope.numerator, slope.denominator
        by_den = {}
        for k in range(q * v):
            m0 = -k * pow(a, -1, q) % q
            n0 = (k + m0 * a) // q
            assert q * n0 == k + m0 * a
            average = sum(g[(n0 + a * j) % v] for j in range(v))
            den = q * v // gcd(k, q * v)
            assert by_den.setdefault(den, average) == average
            counts["projected centers"] += 1
            if k < v:
                test_covariance(v, a, q, n0, g, rng, counts)
    for v in speeds:
        for n in range(v):
            aligned = [u for u in speeds if u * n % v == 0]
            assert sum(profiles[u][u * n // v] for u in aligned) <= c
            counts["shared lift tests"] += 1


def main():
    counts = Counter()
    rng = Random(77)
    for _ in range(250):
        test_list(rng.randint(2, 24), rng.sample(range(1, 21), 9), rng, counts)
    assert counts["positive excesses"] > 0
    for k in sorted(counts):
        print(k, counts[k])


if __name__ == "__main__":
    main()
