"""Exact finite checks for common differences and ray tests."""

from itertools import product
from math import gcd


def check_autocorrelations():
    # Exact Fourier coefficients on (Z/2)^3, normalized by one common factor.
    g = range(8)
    signs = [[(-1) ** (int(h & a).bit_count()) for h in g] for a in g]
    autocorrelations = []
    for mask in range(1 << 8):
        bits = [(mask >> a) & 1 for a in g]
        values = [sum(bits[x] * bits[x ^ h] for x in g) for h in g]
        fourier = [sum(row[h] * values[h] for h in g) for row in signs]
        assert fourier == [sum(row[h] * bits[h] for h in g) ** 2 for row in signs]
        autocorrelations.append(values)
    products = tails = 0
    for first, second in product(autocorrelations, repeat=2):
        # A non-invertible endomorphism in the second difference.
        values = [first[h] * second[h & 3] for h in g]
        coeff = [sum(row[h] * values[h] for h in g) for row in signs]
        assert min(coeff) >= 0 and sum(coeff) == 8 * values[0]
        # Normalized coefficients are coeff / 8^3.
        assert coeff[0] * 8 >= (first[0] * second[0]) ** 2
        products += 1
        ranked = sorted(coeff, reverse=True)
        for j in range(1, 8):
            assert j * sum(x * x for x in ranked[j:]) <= 8**6
            tails += 1
    return products, tails


def check_rational_differences():
    comparisons = successes = 0
    for side in (1, 2, 3, 4):
        indices = range(-side, side + 1)
        for a, b in product(range(1, 9), repeat=2):
            if gcd(a, b) > 1:
                continue
            modulus = (2 * b + a + 2) * side + 1
            while gcd(modulus, b) > 1:
                modulus += 1
            multiply = a * pow(b, -1, modulus)
            for x, y, z in product(indices, repeat=3):
                in_group = (z - x - multiply * y) % modulus == 0
                assert in_group == (b * (z - x) == a * y)
                comparisons += 1
                successes += in_group
    return comparisons, successes


def check_marker_law():
    # Condition on a unit vertical coordinate at the selected primes.
    # The horizontal weight is a nonconstant function of two residues.
    choices = [(2,), (3,), (5,), (2, 3), (2, 3, 5)]
    tests = 0
    for primes in choices:
        modulus = 1
        for p in primes:
            modulus *= p
        scalars = range(modulus)
        units = sum(gcd(l, modulus) == 1 for l in scalars)
        for j, k in product(scalars, repeat=2):
            weight = int((j**2 + j * k + k) % 7 <= 2)
            count = 0
            for l in scalars:
                if any(l % p == 0 for p in primes):
                    continue
                assert gcd(j, k, l, modulus) == 1
                count += weight
                for q in primes:
                    assert l % q
                tests += 1
            assert count == units * weight
    return tests


def check_substitution():
    # Exact matching for rationally reindexed polynomial phases.
    comparisons = 0
    for n in [i for i in range(-6, 7) if i]:
        domain = list(product(range(-4, 5), repeat=2))
        image = {(n * j, n * k) for j, k in domain}
        bound = 4 * abs(n)
        box = range(-bound, bound + 1)
        assert image == {
            (j, k) for j, k in product(box, repeat=2) if not (j % n or k % n)
        }
        for x, y in image:
            j, k = x // n, y // n
            for modulus in (2, 3, 7, 12):
                recovered = (n * x + x * y + y**2) % (n**2 * modulus)
                assert recovered == n**2 * ((j + j * k + k**2) % modulus)
                comparisons += 1
    return comparisons


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    print("autocorrelation products and tails", *check_autocorrelations())
    print("rational shifts and solutions", *check_rational_differences())
    print("primitive marker incidences", check_marker_law())
    print("polynomial substitutions", check_substitution())
