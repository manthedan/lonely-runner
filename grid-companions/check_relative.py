"""Exact finite checks of the primitive affine incidence and the prime lift."""

from itertools import product
from math import gcd, isqrt, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def is_prime(n):
    return n > 1 and all(n % i for i in range(2, isqrt(n) + 1))


def two_primes(modulus):
    primes = []
    for n in range(1 + modulus, 10000, modulus):
        if is_prime(n):
            primes.append(n)
            if len(primes) == 2:
                return primes
    raise AssertionError("Insufficient primes in test range")


def representative(modulus, a, b, row):
    # Coordinates of K eta in the original level frame, K in Gamma(modulus).
    x, y = row
    y += b * modulus * x
    x += a * modulus * y
    return x, y


def offsets():
    # Terms in (6) through (8) are measured in lattice coordinates.
    # The target uses its own frame. J_p then takes (x,y) to (x,p*y).
    classes = tilings = reconstructions = 0
    for layer, level in product(range(1, 7), (1, 2, 3, 5)):
        modulus = layer * level
        p, q = two_primes(modulus)
        divisors = [s for s in range(2, layer + 1) if is_prime(s) and layer % s == 0]
        expected = modulus**2
        for s in divisors:
            assert expected % (s * s) == 0
            expected = expected // (s * s) * (s * s - 1)
        primitive = 0
        for eta in product(range(modulus), repeat=2):
            if gcd(*eta, layer) != 1:
                continue
            primitive += 1
            # Pick arbitrary integral lifts of the prescribed residues.
            a, b = eta
            j, n = a - 2 * modulus, b + 3 * modulus
            assert gcd(j, n, layer) == 1
            for denominator in (4, 5):
                cells = set()
                period = denominator * modulus
                for x, y in product(range(denominator), repeat=2):
                    # D*u = D*(j,n)+ l*m*(x,y) at Y=m*(x,y)/D.
                    u = denominator * j + modulus * x
                    v = denominator * n + modulus * y
                    assert (u - denominator * a) % modulus == 0
                    assert (v - denominator * b) % modulus == 0
                    cells.add((u % period, v % period))
                    for r in (1, p, q):
                        assert (j % modulus, r * n % modulus) == eta
                        assert gcd(j, r * n, layer) == 1
                        c, d = representative(modulus, r + x, y - r, eta)
                        # After inversion the difference lies in mL_r.
                        assert (u - denominator * c - modulus * x) % period == 0
                        assert (r * v - denominator * d - modulus * r * y) % period == 0
                        reconstructions += 1
                assert len(cells) == denominator**2
                tilings += 1
        assert primitive == expected
        classes += primitive
    print(
        "Primitive classes, offset tilings, reconstructions",
        classes,
        tilings,
        reconstructions,
    )


def prime_lift():
    checks = 0
    for primes in ((2, 3), (3, 5, 7), (2, 5, 11, 13), (3, 7, 11, 17)):
        period = prod(primes)
        for factor in (1, 2, 3):
            size = factor * period
            centered = [0] * size
            for p in primes:
                preimages = [0] * size
                for j in range(size):
                    preimages[(p * j) % size] += 1
                for k, count in enumerate(preimages):
                    assert count == p * (k % p == 0)
                    centered[k] += (count - 1) * (period // p)
                    checks += 1
            assert sum(centered) == 0
            variance = sum((p - 1) * (period // p) ** 2 for p in primes)
            assert sum(x * x for x in centered) == size * variance
    print("Prime lift multiplicities", checks)


if __name__ == "__main__":
    offsets()
    prime_lift()
