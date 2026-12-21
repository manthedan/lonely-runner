"""Rational checks of the arithmetic and valuation identities."""

from fractions import Fraction as Q
from itertools import product
from math import factorial, lcm, prod


def mask(speeds, w, n):
    return all((n * v) % w for v in speeds if v < w)


def check_hits():
    comparisons = removed = 0
    for selected in product((0, 1), repeat=7):
        speeds = [w for w in range(1, 8) if selected[w - 1]]
        for d in range(1, 11):
            for shift in range(d):
                covered = set()
                for w in speeds:
                    extended = 0
                    for n in range(w * d):
                        if (n - w * shift) % d:
                            continue
                        numerator = (n - w * shift) // d
                        assert Q(n, w) == d * Q(numerator, w) + shift
                        larger = mask(speeds, w, numerator)
                        original = mask(speeds, w, n)
                        assert larger >= original
                        if larger:
                            center = Q(n, w)
                            assert center not in covered
                            covered.add(center)
                            extended += 1
                        removed += larger - original
                        comparisons += 1
                    # The extended count has frequency 1/d of the old one.
                    assert extended == sum(mask(speeds, w, n) for n in range(w))
    assert removed > 0
    return comparisons, removed


def check_weight():
    count = 0
    primes = (2, 3, 5)
    degree = 2
    modulus = prod(p**degree for p in primes)
    for size in (Q(1, 5), Q(1, 2), Q(1), Q(3, 2)):
        coefficients = {}
        for powers in product(range(degree + 1), repeat=len(primes)):
            d = prod(p**j for p, j in zip(primes, powers))
            coefficients[d] = prod(size**j / factorial(j) for j in powers)
        first = second = Q(0)
        for n in range(modulus):
            weight = sum(c for d, c in coefficients.items() if n % d == 0)
            factored = prod(
                sum(size**j / factorial(j) for j in range(degree + 1) if n % p**j == 0)
                for p in primes
            )
            assert weight == factored
            first += weight
            second += weight**2
            count += 1
        assert first / modulus == sum(c / d for d, c in coefficients.items())
        assert second / modulus == sum(
            a * b / lcm(d, e)
            for d, a in coefficients.items()
            for e, b in coefficients.items()
        )
    return count


def check_compression():
    count = 0
    for p in (2, 3, 5, 7, 11, 13, 17, 23, 101, 103, 1009):
        # On integral shells use Haar weights, collecting all e >= 4.
        weights = [Q(p - 1, p ** (e + 1)) for e in range(4)] + [Q(1, p**4)]
        assert sum(weights) == 1
        for a, b, c in product(range(-5, 6), repeat=3):
            # Values on shells -2, -1 and the whole integral ball.
            values = {-2: a, -1: b, **dict.fromkeys(range(6), c)}
            # The operator below is 2 sqrt(p) times X on integral shells.
            changed = [p * values[e - 1] + values[e + 1] for e in range(5)]
            average = sum(x * u for x, u in zip(changed, weights))
            defect = sum((x - average) ** 2 * u for x, u in zip(changed, weights)) / (
                4 * p
            )
            assert defect == Q(p - 1, 4 * p) * (b - c) ** 2
            # Exact error bound in (10), since shell -1 has volume p-1.
            norm_squared = (p**2 - p) * a**2 + (p - 1) * b**2 + c**2
            assert p * (4 * defect - c**2) ** 2 <= norm_squared**2
            count += 1
    return count


if __name__ == "__main__":
    print("numerator comparisons and proper removals", *check_hits())
    print("exponential weight residues", check_weight())
    print("valuation compressions", check_compression())
