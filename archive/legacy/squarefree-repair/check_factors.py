"""Finite arithmetic tests of the primitive row and rectangle arguments."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, prod

if not __debug__:
    raise RuntimeError("Run Python with assertions enabled.")


def direction(u, v, p):
    assert u % p or v % p
    return p if u % p == 0 else v * pow(u, -1, p) % p


def local_rows(p, t, missing):
    m = p**t
    rows = [
        (u, v)
        for u, v in product(range(m), repeat=2)
        if (u % p or v % p) and direction(u, v, p) not in missing
    ]
    assert len(rows) == (p + 1 - len(missing)) * (p - 1) * p ** (2 * t - 2)
    counts = Counter()
    denoms = Counter()
    for u, v in rows:
        denoms[gcd(u, m)] += 1
        for i, b in product(range(m), repeat=2):
            counts[i, b] += (u * i + v * b) % m == 0
    for i, b in product(range(m), repeat=2):
        g = gcd(i, b, m)
        if g == m:
            predicted = Fraction(m)
        elif direction(b // g, -i // g, p) in missing:
            predicted = Fraction(0)
        else:
            predicted = Fraction(g * p, p + 1 - len(missing))
        assert predicted == Fraction(m * counts[i, b], len(rows))
    for b in range(m):
        # Average over all first coordinates, either by direct enumeration or
        # by counting the solutions when h=gcd(u,m) divides b.
        assert sum(counts[i, b] for i in range(m)) == sum(
            h * f for h, f in denoms.items() if b % h == 0
        )
    return m, counts, denoms, len(rows)


def rectangle():
    local = []
    tests = 0
    for p, t, missing in ((2, 3, {0}), (3, 2, {1, 3}), (5, 1, {0, 4}), (7, 1, set())):
        data = local_rows(p, t, missing)
        tests += data[0] ** 2
        local.append(data)
    print("Local density tests including higher prime powers", tests)
    tests = 0
    for i, j in combinations(range(len(local)), 2):
        q, c, d, w = local[i]
        r, f, h, z = local[j]
        # Add a single fixed primitive row modulo 11, with gcd 1 or 11.
        for a0, b0 in ((4, 7), (0, 2)):
            k = gcd(a0, 11)
            total = 0
            for b in range(1, 1 + 2 * q * r):
                got = sum(
                    c[x % q, b % q] * f[x % r, b % r]
                    for x in range(q * r * 11)
                    if (a0 * x + b0 * b) % 11 == 0
                )
                want = 0
                if b % k == 0:
                    want = k * sum(
                        u * v * du * dv
                        for u, du in d.items()
                        for v, dv in h.items()
                        if b % (u * v) == 0
                    )
                assert got == want
                total += got
                assert total <= b * w * z
                tests += 1
    print("Complete first-coordinate progressions and nonzero-height prefixes", tests)


def exclusions():
    # A finite system of intersecting two-prime events and one-prime
    # exclusions. Sample directions, not vectors modulo p, since scaling by
    # units preserves the tests.
    primes = (11, 13, 17, 19)
    cuts = ({1, 11}, {2}, {0, 7}, {1, 19})
    choices = [
        tuple(x for x in range(p + 1) if x not in cut) for p, cut in zip(primes, cuts)
    ]
    bad = [(0, 1, 0, 3), (1, 2, 5, 2), (2, 3, 4, 12), (0, 2, 2, 3), (0, 3, 4, 3)]
    assert all(a in choices[i] and b in choices[j] for i, j, a, b in bad)
    parameters = [Fraction(8, primes[i] * primes[j]) for i, j, _, _ in bad]
    for i in range(len(primes)):
        factor = prod(1 - w for w, (u, v, _, _) in zip(parameters, bad) if i in (u, v))
        assert 2 * factor**2 >= 1
    samples = list(product(*choices))
    survive = [x for x in samples if all((x[i], x[j]) != (a, b) for i, j, a, b in bad)]
    assert survive
    checks = 0
    for size in range(1, len(primes) + 1):
        for sub in combinations(range(len(primes)), size):
            cnt = Counter(tuple(x[i] for i in sub) for x in survive)
            distinct = prod(len(choices[i]) for i in sub)
            assert max(cnt.values()) * distinct <= len(survive) * 2**size
            checks += distinct
    print("Finite event atoms after paired exclusions", checks)


def sieve():
    # Bonferroni bounds and their complete-period discrepancies on partial
    # progressions, including a progression with a negative initial point.
    ps = (3, 5, 7, 11, 13, 17)
    counts = 0
    for start, step in ((-31, 8), (0, 1), (26, 19)):
        sums = [0] * (1 + len(ps))
        for m in range(1, 101):
            x = start + (m - 1) * step
            fail = sum(x % p in (0, 1) for p in ps)
            for k in range(1 + len(ps)):
                sums[k] += comb(fail, k)
            exact = sum((-1) ** k * w for k, w in enumerate(sums))
            for k in range(0, len(ps), 2):
                partial = sum((-1) ** i * sums[i] for i in range(k + 1))
                assert 0 <= partial - exact <= sums[k + 1]
                counts += 1
            for k in range(1 + len(ps)):
                expected = sum(Fraction(m * 2**k, prod(t)) for t in combinations(ps, k))
                assert abs(expected - sums[k]) <= comb(len(ps), k) * 2**k
    print("Alternating inclusion-exclusion bounds", counts)


rectangle()
exclusions()
sieve()
