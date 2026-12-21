"""Exact finite checks of prime-product averages and thinning identities."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, gcd, lcm, prod


def lane(label, modulus):
    return label % modulus, label // modulus


def subset_checks():
    steps = 0
    comparisons = 0
    for base in ((2, 2, 3, 5), (2, 3, 5, 3, 3, 2), (7, 5, 5, 3, 5, 2)):
        n = len(base)
        sets = [Counter() for _ in base]
        ordered = [Counter() for _ in base]
        for x in (-1245, -1, 0, 44, 1379):
            for order in permutations(range(n)):
                transformed = x
                modulus = 1
                residue = 0
                for j, i in enumerate(order):
                    digit, transformed = lane(transformed, base[i])
                    residue += digit * modulus
                    modulus *= base[i]
                    assert (residue, transformed) == lane(x, modulus)
                    ordered[j][residue, transformed, modulus] += 1
                    steps += 1
            for j in range(n):
                for part in combinations(base, j + 1):
                    d = prod(part)
                    a, y = lane(x, d)
                    sets[j][a, y, d] += 1
        for A, B in zip(sets, ordered):
            for key in A.keys() | B.keys():
                assert A[key] * B.total() == B[key] * A.total()
                comparisons += 1
    print("Lane steps and subset weights", steps, comparisons)


def agreement_checks():
    checks = 0
    large = 0
    for n in range(2, 37):
        for m in range(n + 1):
            for j in range(1, n + 1):
                prob = Fraction(comb(n - m, j), comb(n, j))
                assert prob <= Fraction(n - m, n) ** j
                checks += 1
    dictionary = (2, 2, 2, 3, 3, 5, 7)
    for j in range(1, len(dictionary) + 1):
        tests = list(map(prod, combinations(dictionary, j)))
        modulus = lcm(*tests)
        assert modulus == prod(
            p ** min(j, count) for p, count in Counter(dictionary).items()
        )
        for x in range(modulus):
            for y in (0, 3, 14, 16, 25):
                agreed = [d for d in tests if (x - y) % d == 0]
                missed = sum((x - y) % p != 0 for p in dictionary)
                assert len(agreed) <= comb(len(dictionary) - missed, j)
                assert (x - y) % lcm(*agreed) == 0
                assert gcd(x - y, modulus) % lcm(*agreed) == 0
                large += 1
    print("Avoidance bounds and prime powers", checks, large)


def thinning_checks():
    checks = 0
    inversions = 0
    for theta, z in product((Fraction(1, 10), Fraction(2, 3), Fraction(1)), repeat=2):
        for population in range(10):
            r = 1 - theta + theta * z
            actual = sum(
                theta ** sum(e) * (1 - theta) ** (population - sum(e)) * z ** sum(e)
                for e in product(range(2), repeat=population)
            )
            assert actual == r**population
            checks += 1

            for power in range(population + 1):
                coefficient = sum(
                    comb(population, observed)
                    * theta**observed
                    * (1 - theta) ** (population - observed)
                    * comb(observed, power)
                    * (theta - 1) ** (observed - power)
                    / theta**observed
                    for observed in range(power, population + 1)
                )
                assert coefficient == int(power == population)
                inversions += 1
    print("Disclosure averages and inversions", checks, inversions)


def influence_checks():
    truncations = 0
    comparisons = 0
    n = 7
    for shifts in range(3, 6):
        for limit in range(1, 5):
            size = 2**shifts
            counts = Counter()
            supports = [
                [
                    i
                    for i in range(n)
                    if ((7 * t + i * (i + 2)) % n + t + 2 * i) % (n + 3) <= (t % n)
                ]
                for t in range(size)
            ]
            for support in supports:
                counts.update(support[:limit])
            assert counts.total() <= size * limit
            assert sum(v * v for v in counts.values()) <= size * limit * max(
                counts.values()
            )
            results = {}
            for bits in product(range(2), repeat=n):

                def statistic(s, bits=bits):
                    return 1 << (n - sum(bits[i] for i in s))

                low = sum(statistic(s) for s in supports if len(s) <= limit)
                actual = sum(map(statistic, supports))
                high = sum(statistic(s[:limit]) for s in supports)
                assert low <= actual <= high
                results[bits] = low, high
                truncations += 1

            for bits, value in results.items():
                for i in range(n):
                    flipped = bits[:i] + (1 - bits[i],) + bits[i + 1 :]
                    for x, y in zip(value, results[flipped]):
                        assert abs(x - y) <= counts[i] * 2**n
                        comparisons += 1
    print("Count truncations and bit changes", truncations, comparisons)


if __name__ == "__main__":
    subset_checks()
    agreement_checks()
    thinning_checks()
    influence_checks()
