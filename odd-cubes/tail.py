"""Exact tail estimate for the odd-order matching argument."""

from fractions import Fraction
from itertools import product
from math import isqrt, prod


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def main():
    head = (7, 11, 13, 17, 19, 23)
    assert head == tuple(p for p in range(7, 24) if is_prime(p))
    cutoff = 3000
    tail = sum(Fraction(1, p * p) for p in range(24, cutoff + 1) if is_prime(p))
    tail += Fraction(1, cutoff)
    t = Fraction(9, 1000)
    assert tail < t

    total = weight = Fraction(0)
    for mask in product((0, 1), repeat=len(head)):
        w = prod(Fraction(1 if b else p - 1, p) for p, b in zip(head, mask))
        weight += w
        r = Fraction(1, 6) - sum(Fraction(b, p) for p, b in zip(head, mask))
        bound = Fraction(1)
        if r > 0:
            bound = min(bound, t / r)
        if r > Fraction(1, 24):
            bound = min(bound, t * t / (r * (r - Fraction(1, 24))))
        total += w * bound

    assert weight == 1
    assert total < Fraction(1, 10)
    # The extra loss for a common prime power of exponent beyond four.
    assert Fraction(1, 7**5) + Fraction(1, 4 * 7**4) < Fraction(1, 1000)
    assert Fraction(8, 15) * (Fraction(899, 1000) - Fraction(11, 42)) > Fraction(1, 3)
    print("64 masks verified. The tail probability is less than 1/10.")


if __name__ == "__main__":
    main()
