"""Exact line and character counts for the shared dual frequency estimate."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import prod


@cache
def lines(d, p):
    return tuple(
        (0,) * first + (1,) + tail
        for first in range(d)
        for tail in product(range(p), repeat=d - first - 1)
    )


def pairing(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


@cache
def annihilators(freq, p):
    return frozenset(
        i for i, x in enumerate(lines(len(freq), p)) if pairing(x, freq) % p == 0
    )


def test_one(counts):
    for d in [2, 3, 4]:
        for p in [2, 3, 5]:
            assert len(lines(d, p)) == (p**d - 1) // (p - 1)
            for freq in product(range(p), repeat=d):
                n = len(annihilators(freq, p))
                if any(freq):
                    assert n * (p - 1) == p ** (d - 1) - 1
                    assert n * p <= len(lines(d, p))
                else:
                    assert n == len(lines(d, p))
                counts["linear forms"] += 1


def test_two(counts):
    for d in [2, 3]:
        for p, q in combinations([2, 3, 5, 7], 2):
            freqs = {f for f in product(range(-2, 3), repeat=d) if any(f)}
            good = set()
            bound = Q(0)
            for f in freqs:
                p_set, q_set = annihilators(f, p), annihilators(f, q)
                good.update(product(p_set, q_set))
                denominator = prod(u for u in (p, q) if any(x % u for x in f))
                bound += Q(1, denominator)
                counts["dual vectors"] += 1
            observed = Q(len(good), len(lines(d, p)) * len(lines(d, q)))
            assert observed <= bound
            counts["pairs of prime lines"] += len(lines(d, p)) * len(lines(d, q))


def test_characters(counts):
    # Uniform exponent multiplicities certify cancellation of the product
    # of one character and the conjugate of another when modes differ.
    for d, modulus in [(2, 7), (3, 5)]:
        grid = list(product(range(modulus), repeat=d))
        for diff in product(range(-2, 3), repeat=d):
            exponents = Counter(pairing(diff, y) % modulus for y in grid)
            if any(diff):
                assert set(exponents.values()) == {modulus ** (d - 1)}
                assert len(exponents) == modulus
            else:
                assert exponents == {0: len(grid)}
            counts["frequency differences"] += 1


def main():
    counts = Counter()
    test_one(counts)
    test_two(counts)
    test_characters(counts)
    for key in sorted(counts):
        print(key, counts[key])


if __name__ == "__main__":
    main()
