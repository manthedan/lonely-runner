"""Exact finite checks of the prime projections and affine common centers."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def local_maps(p, e):
    """Use a mod 1 in p^(-1) Z, l mod p integral, and v/p=e mod p."""

    def average(f):
        sums = [0] * p
        for (a, line), value in f.items():
            sums[(line - a * e) % p] += value
        return {key: Fraction(sums[(key[1] - key[0] * e) % p], p) for key in f}

    def select(f):
        return {key: value if key[1] == 0 else 0 for key, value in f.items()}

    def diff(f, g):
        return {key: value - g[key] for key, value in f.items()}

    def components(f):
        a_part = average(f)
        remainder = diff(f, a_part)
        l_part = select(remainder)
        if e:
            l_part = {
                key: Fraction(value * p, p - 1)
                for key, value in diff(l_part, average(l_part)).items()
            }
        return a_part, l_part, diff(remainder, l_part)

    return components


def dot(f, g, p):
    return Fraction(sum(value * g[key] for key, value in f.items()), p)


def check_local():
    cases = 0
    for p in (2, 3, 5, 7):
        square = list(product(range(p), repeat=2))
        zero = dict.fromkeys(square, 0)
        for e in range(p):
            split = local_maps(p, e)
            for key in square:
                f = zero | {key: 1}
                for i, part in enumerate(split(f)):
                    for j, twice in enumerate(split(part)):
                        assert twice == (part if i == j else zero)
                        cases += 1

            f = {key: int(key[0] == 0) for key in square}
            components = split(f)
            assert all(dot(a, b, p) == 0 for a, b in combinations(components, 2))
            a_mass = Fraction(1, p)
            l_mass = a_mass if e else a_mass * (1 - a_mass)
            assert [dot(a, a, p) for a in components] == [
                a_mass,
                l_mass,
                1 - a_mass - l_mass,
            ]
            # Inverse Fourier transforms of the three ideal local vectors.
            ideal = [
                dict.fromkeys(square, a_mass),
                {key: f[key] * int(key[1] == 0) for key in square},
                {key: (f[key] - a_mass) * int(key[1] != 0) for key in square},
            ]
            errors = [
                {key: a[key] - b[key] for key in square}
                for a, b in zip(components, ideal)
            ]
            assert sum(dot(v, v, p) for v in errors) <= Fraction(4, p**2)
    return cases


def check_weights():
    primes = (2, 3, 5, 7, 11, 13, 17, 19)
    total = Fraction(0)
    root_total = Fraction(0)
    root_bound = Fraction(99, 70)
    assert root_bound**2 > 2 and root_bound < Fraction(3, 2)
    patterns = 0
    for states in product((0, 1, 2), repeat=len(primes)):
        factors = [p for p, state in zip(primes, states) if state]
        weight = prod(
            Fraction(1, p) if state else Fraction((p - 1) ** 2, p**2)
            for p, state in zip(primes, states)
        )
        total += weight
        root_total += weight * (root_bound / 2) ** len(factors)
        patterns += 1
    assert total == prod(1 + Fraction(1, p**2) for p in primes)
    assert root_total == prod(
        Fraction((p - 1) ** 2, p**2) + root_bound / p for p in primes
    )
    return patterns


def real_centers(base, group, dilate, shift):
    result = {}
    for multiplier in group:
        speed = base * multiplier
        for n in range(dilate * speed):
            if any(
                n % (multiplier // gcd(multiplier, h)) == 0
                for h in group
                if h < multiplier
            ):
                continue
            center = (Fraction(n, speed) - shift) / dilate % 1
            assert center not in result
            result[center] = multiplier
    return result


def finite_centers(base, group, dilate, shift, modulus):
    result = {}
    offset = base * shift.numerator * (modulus // shift.denominator)
    for i in range(modulus):
        coordinate = dilate * i + offset
        for multiplier in sorted(group):
            if (coordinate * multiplier) % modulus == 0:
                result[i] = multiplier
                break
    return result


def pair_counts(first, second):
    counts = {}
    for center in first.keys() & second.keys():
        pair = (first[center], second[center])
        counts[pair] = counts.get(pair, 0) + 1
    return counts


def check_centers():
    cases = 0
    shifts = (Fraction(0), Fraction(1, 2), Fraction(-2, 3), Fraction(1, 5))
    for base, group in product(range(1, 10), ((1, 2), (2, 3, 5), (2, 4, 7))):
        for j, k in product(range(1, 4), repeat=2):
            for b, d in product(shifts, repeat=2):
                modulus = lcm(
                    j * b.denominator * lcm(*group),
                    k * d.denominator * lcm(*group),
                )
                real = pair_counts(
                    real_centers(base, group, j, b),
                    real_centers(base, group, k, d),
                )
                finite = pair_counts(
                    finite_centers(base, group, j, b, modulus),
                    finite_centers(base, group, k, d, modulus),
                )
                assert real == {key: base * value for key, value in finite.items()}
                cases += 1
    return cases


if __name__ == "__main__":
    print("Local projection identities", check_local())
    print("Allocation patterns", check_weights())
    print("Affine common-center laws", check_centers())
