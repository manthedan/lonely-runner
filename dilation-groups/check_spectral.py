"""Exact prime moments, radial normalization and boundary ratios."""

from fractions import Fraction as F
from itertools import product
from math import comb, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def local_moment(p, k):
    # Expand (p**(-1/2) * (z+1/z))**k by Fourier frequencies.
    return sum(F(comb(k, a), p ** ((k + abs(2 * a - k)) // 2)) for a in range(k + 1))


def centered(p, k):
    return sum(
        comb(k, a) * local_moment(p, a) * F(-2, p) ** (k - a) for a in range(k + 1)
    )


def check_spectral():
    primes = [x for x in range(2, 256) if all(x % d for d in range(2, x))]
    shifts = 0
    H = variance = fourth = F(0)
    for p in primes:
        for h in range(9):
            # Inner product with a shift of the geometric reference vector,
            # squared. Include the tail beyond the explicit finite sum.
            partial = sum((1 - F(1, p)) * F(1, p**n) for n in range(h + 3))
            tail = F(1, p ** (h + 3))
            assert (partial + tail) ** 2 / p**h == F(1, p**h)
            shifts += 1
        assert centered(p, 1) == 0
        v = centered(p, 2)
        assert v == F(2, p) - F(2, p * p)
        H += F(1, p)
        fourth += centered(p, 4) + 6 * variance * v
        variance += v
        assert H <= variance <= 2 * H
        assert fourth <= 16 * variance + 3 * variance**2
    print(f"{len(primes):,} prime moment calculations, {shifts:,} geometric shifts")


def check_boxes():
    primes = (2, 3, 5, 7, 11)
    cases = survivors = 0
    for l in range(1, len(primes) + 1):
        base = primes[:l]
        J = {
            prod(p**a for p, a in zip(base, row))
            for row in product(range(l + 1), repeat=l)
        }
        for shift in [(-1, 0, 1, 0, 0), (1, 1, -1, -1, 0), (2, -1, -2, 0, 1)]:
            q = prod(F(p) ** a for p, a in zip(base, shift))
            inside = sum(q * j in J for j in J)
            assert inside == prod(l + 1 - abs(a) for a in shift[:l])
            survivors += inside
            cases += 1
    print(f"{cases:,} rational translations, {survivors:,} indices retained")


if __name__ == "__main__":
    check_spectral()
    check_boxes()
