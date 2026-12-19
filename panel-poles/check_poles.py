"""Checks for fixed prime powers in divisibility triangles."""

from fractions import Fraction
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Use assertions")


def divisibility():
    cases = 0
    for q in range(1, 201):
        divs = [r for r in range(1, q + 1) if q % r == 0]
        for k, c in product(range(1, 61), repeat=2):
            count = sum(k % (q // r) == 0 and gcd(q, c) == r for r in divs)
            assert count == (k * c % q == 0)
            cases += 1
    return cases


def powers():
    cases = 0
    for p in (2, 3, 5, 7):
        for a in range(8 if p == 2 else 6):
            for e in range(a + 1):
                gap = a - e
                v = p**a * (p + 1)
                for n in range(1, 13):
                    for level in range(4, a + 1):
                        if n % p ** (level // 2 - 1) == 0:
                            continue
                        hits = 0
                        for j in range(p**e):
                            new = p * n + j * (v // p**e)
                            if new % p**level == 0:
                                hits += 1
                                assert gap < level // 2
                            else:
                                assert gcd(p**level * n, v) % gcd(new, v) == 0
                            assert gcd(new, p + 1) == gcd(n, p + 1)
                            cases += 1
                        assert Fraction(hits, p**e) ** 2 <= Fraction(1, p**level)
    return cases


if __name__ == "__main__":
    print(divisibility(), "divisibility partitions")
    print(powers(), "prime-power shifts")
