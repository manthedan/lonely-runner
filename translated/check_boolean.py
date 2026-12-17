"""Finite checks for the conditional divisibility and speed examples."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd, prod


def states(pool):
    """Subset of primes dividing a uniform residue, with integer multiplicity."""
    modulus = prod(pool)
    answer = []
    for i in range(len(pool) + 1):
        for subset in combinations(pool, i):
            answer.append((prod(subset), prod(p - 1 for p in set(pool) - set(subset))))
    assert sum(n for _, n in answer) == modulus
    return answer


def shells(first, second, r, m):
    pool = defaultdict(list)
    for subset in combinations(first, r):
        g = prod(subset)
        for extra in combinations(second, m):
            d = prod(extra)
            h = g * d
            assert h // gcd(h, prod(first)) == d
            t = 1 << (h.bit_length() - 1)
            pool[t].append((g, d))
    assert sum(map(len, pool.values())) == len(
        {g * d for row in pool.values() for g, d in row}
    )
    return pool


def check(first, second, r, m, direct=False):
    L, s = prod(first), prod(second)
    left, right = states(first), states(second)
    pool = shells(first, second, r, m)
    ratios, counts = [], []
    for t, row in sorted(pool.items()):
        hs = [g * d for g, d in row]
        assert all(t <= h < 2 * t for h in hs)
        mass = sum(F(1, h) for h in hs)
        hits = {}
        for x, _ in left:
            possible = {d for g, d in row if x % g == 0}
            hits[x] = sum(n for y, n in right if any(y % d == 0 for d in possible))
            # Lower bound from exactly m primes in the second pool.
            assert hits[x] >= sum(n for y, n in right if y in possible)
        avg = sum(F(n * hits[x], L * s) for x, n in left)
        square = sum(F(n * hits[x] ** 2, L * s**2) for x, n in left)
        assert avg**2 <= square <= avg <= mass
        ratios.append(square / mass)
        counts.append(len(hs))
        if direct:
            # Compare the CRT formula with direct enumeration of all residues.
            by_residue = [0] * L
            for z in range(L * s):
                by_residue[z % L] += any(z % h == 0 for h in hs)
            assert all(by_residue[x] == hits[gcd(x, L)] for x in range(L))
            # Projected center k/(La) and orbit shifted by j/s.
            N = 8 * max(hs)
            for a in (17, 19):
                assert gcd(a, s * L) == 1
                for k in range(L):
                    if gcd(k, a) != 1:
                        continue
                    got = 0
                    for j in range(s):
                        z = k + L * a * j
                        # Offset by T/(2N) in the numerator. Use integers only.
                        num = 2 * N * z + t
                        got += any(
                            min(num % (2 * N * h), -num % (2 * N * h)) <= h for h in hs
                        )
                    assert got == by_residue[k]
    print(
        "r",
        r,
        "m",
        m,
        "shells",
        len(pool),
        "labels",
        sum(counts),
        "max second moment / mass",
        max(ratios),
    )


if __name__ == "__main__":
    for first, second, direct in [
        ((2, 3, 5), (7, 11, 13), True),
        ((5, 7, 11, 13), (67, 71, 89, 101, 131, 149, 181, 239), False),
    ]:
        for r in (1, 2):
            for m in (1, 2):
                check(first, second, r, m, direct)
