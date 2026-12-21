"""Exact checks of shared atoms, mass splitting and unit-shift counting."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import gcd, isqrt, lcm


def subsets(values):
    for n in range(len(values) + 1):
        yield from combinations(values, n)


def valuation(s, p):
    result = 0
    while s % p == 0:
        s //= p
        result += 1
    return result


@cache
def divisors(n):
    small = [i for i in range(1, isqrt(n) + 1) if n % i == 0]
    return small + [n // i for i in small if i**2 != n]


@cache
def phi(n):
    return n - sum(phi(d) for d in divisors(n) if d != n)


def atoms(labels, factor=1):
    widths = {}
    for s in labels:
        for d in divisors(s):
            widths[d] = max(widths.get(d, 0), Q(1, s * factor))
    return widths


def mass(widths):
    # Measured in units of 2/N.
    return sum(phi(d) * width for d, width in widths.items())


def irredundant(labels, primes):
    witnesses = set()
    for p in primes:
        counts = [valuation(s, p) for s in labels]
        if counts and counts.count(min(counts)) == 1:
            witnesses.add(labels[counts.index(min(counts))])
    return len(witnesses) == len(labels)


def check_atoms(labels, primes, base, counts):
    assert base <= min(primes)
    for subset in subsets(labels):
        original = atoms(subset)
        mass0 = mass(original)
        assert mass0 <= len(subset)
        for p in primes:
            for h in range(1, max(valuation(s, p) for s in labels) + 2):
                low = [s for s in subset if s % p**h]
                high = [s for s in subset if s % p**h == 0]
                diff = mass(atoms(low)) + mass(atoms(high)) - mass0
                assert 0 <= diff <= Q(len(high), p)
                counts["mass splits"] += 1

        rank = max(len(a) for a in subsets(subset) if irredundant(a, primes))
        trimmed = atoms(subset, base)
        assert mass(trimmed) == mass0 / base
        users = Counter()
        for p in primes:
            clock = atoms([p * s for s in subset])
            assert mass(clock) == mass0
            for d, width in clock.items():
                if width > trimmed.get(d, 0):
                    users[d] += 1
        assert max(users.values(), default=0) <= rank
        for a in users.values():
            counts[f"orders read {a} times"] += 1
        counts["systems"] += 1


def check_mesh(counts):
    for p, h in [(2, 1), (2, 2), (2, 4), (3, 2), (5, 1)]:
        q = p**h
        for v in range(1, 16):
            if v % q == 0:
                continue
            for w in range(1, 16):
                if w % q == 0:
                    continue
                d = lcm(v, w)
                m = q // gcd(q, d)
                assert m >= p
                mod = m * d
                observed = Counter(
                    (a * (mod // q) + i * (mod // v) - j * (mod // w)) % mod
                    for a in range(q)
                    if a % p
                    for i in range(v)
                    for j in range(w)
                )
                expected = gcd(v, w) * phi(q) // phi(m)
                assert observed == Counter({k: expected for k in range(mod) if k % p})
                counts["unit-shift meshes"] += 1


def main():
    counts = Counter()
    check_atoms([1, 2, 3, 4, 6, 8, 10, 15, 30], [2, 3, 5, 7], 2, counts)
    check_atoms([11, 13, 91, 121, 143, 169], [11, 13], 8, counts)
    primes = [17, 19, 23, 29]
    product = 17 * 19 * 23 * 29
    check_atoms([1, 17, 23] + [product // p for p in primes], primes, 16, counts)
    check_mesh(counts)
    assert counts["orders read 4 times"]
    for key in sorted(counts):
        print(key, counts[key])


if __name__ == "__main__":
    main()
