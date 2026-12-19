"""Representative words and exact p-adic time changes."""

from fractions import Fraction
from itertools import product
from math import gcd


def mod_digits(x, p, width):
    assert gcd(x.denominator, p) == 1
    return x.numerator * pow(x.denominator, -1, p**width) % p**width


def check(p):
    cells = carries = shifted = trials = 0
    for n in range(1, 5):
        size = p**n
        assert set(range(size)) == {
            j + p * t for j in range(p) for t in range(size // p)
        }
        for n0 in range(n + 1):
            for i, j in product(range(size), range(p**n0)):
                # Multiply the representatives by p^n before adding.
                num = i + j * p ** (n - n0)
                carry, r = divmod(num, size)
                assert 0 <= r < size and carry in (0, 1)
                assert (num - r) % size == 0
                carries += carry
                shifted += 1
        for k in range(1, n + 1):
            m = p**k
            for a in range(3):
                parent = p ** (n - k)
                for i in range(size * p**a):
                    x = Fraction(i, size)
                    preimage = m * x
                    assert preimage == Fraction(i, parent)
                    assert (i + size * p**a) == i + parent * p ** (a + k)
                    assert (
                        mod_digits((preimage - Fraction(i % parent, parent)), p, a + k)
                        == i // parent
                    )
                    cells += 1
    # For a slow table, verify equality after changing the shift by
    # p^K times any integer while the tag valuation is at least -K.
    for K in (0, 1, 2, 3):
        for e, j, num in product(range(-K, 4), range(1, 12), range(1, 9)):
            tag = Fraction(p) ** e * num
            correction = j * p**K * tag
            assert correction.denominator == 1
            trials += 1
    return cells, shifted, carries, trials


print("time cells, translated blocks, carries, slow lifts")
print(*map(sum, zip(*(check(p) for p in (2, 3, 5)))))
