"""Rounding, truncation and complete-residue estimates at finite sizes."""

from fractions import Fraction
from itertools import product
from math import gcd, prod


def selections():
    primes = (2, 3, 5, 7, 11, 13, 17)
    masks = tuple(range(1 << len(primes)))
    numbers = [prod(p for i, p in enumerate(primes) if mask >> i & 1) for mask in masks]
    tests = 0
    for bound in (113, 512, 8191, 65536):
        exact = [0] * len(masks)
        for x in range(1, bound + 1):
            mask = sum(1 << i for i, p in enumerate(primes) if x % p == 0)
            exact[mask] += 1
        for s in masks:
            powers = [val for val in masks if val & s == 0]
            model = Fraction(1, numbers[s]) * prod(
                Fraction(p - 1, p) for i, p in enumerate(primes) if not s >> i & 1
            )
            integer = Fraction(exact[s], bound)
            finite = independent = Fraction(0)
            terms = 0
            for degree in range(len(primes) + 2):
                group = [numbers[s | q] for q in powers if q.bit_count() == degree]
                count = Fraction(sum(bound // n for n in group), bound)
                expected = sum(Fraction(1, n) for n in group)
                assert 0 <= (-1) ** degree * (integer - finite) <= count
                assert 0 <= (-1) ** degree * (model - independent) <= expected
                assert abs(finite - independent) * bound <= terms
                terms += len(group)
                finite += (-1) ** degree * count
                independent += (-1) ** degree * expected
                tests += 1
            assert integer == finite and model == independent
    print(f"{tests} inclusion-exclusion and rounding checks")


def minors():
    full = partial = 0
    for m in range(1, 40):
        for j, k in product(range(-4, 5), repeat=2):
            if j == k == 0:
                continue
            bound = m * gcd(j, k, m)
            assert (
                sum((x * k - y * j) % m == 0 for x in range(m) for y in range(m))
                == bound
            )
            full += 1
            for side in (m, m + 1, 2 * m - 1):
                span = range(-side, side + 1)
                # Group complete residue classes so the two coordinates may
                # have unequal counts when the side ends inside a block.
                freq = [len([x for x in span if x % m == r]) for r in range(m)]
                count = sum(
                    freq[x] * freq[y]
                    for x in range(m)
                    for y in range(m)
                    if (x * k - y * j) % m == 0
                )
                assert count * m * m <= 4 * len(span) ** 2 * bound
                partial += 1
    print(f"{full} full and {partial} partial determinant counts")


if __name__ == "__main__":
    selections()
    minors()
