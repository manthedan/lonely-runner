"""Exact constants for direct replacements. Run python3 -IB check_direct.py."""

from fractions import Fraction as F
from itertools import product
from math import factorial, floor, gcd, prod

if not __debug__:
    raise RuntimeError("Enable assertions")

SIGMA = F(41, 100)
A0 = F(197, 200)
C1, C2 = F(1025, 10000), F(1385, 10000)


def comparisons():
    # Bound log 2 = 2 arctanh(1/3) by a finite sum and a geometric tail.
    approx = 2 * sum(F(1, (2 * k + 1) * 3 ** (2 * k + 1)) for k in range(8))
    upper = approx + F(9, 4 * 17 * 3**17)
    assert F(2, 3) < approx < upper < F(693148, 10**6)
    assert sum(F(6**k, factorial(k)) for k in range(8)) > 164

    def b(m, t):
        return t * (F(m, 2) - upper) / ((m - t) * 3 * upper)

    assert SIGMA / A0 < F(1, 2)
    assert b(2, 2 * SIGMA) > C1
    for m in range(2, 69):
        t = 1 - min(SIGMA / A0, SIGMA * (m - 1) * (1 / A0 - 1))
        assert b(m, t) > C2
    assert t == 1 - SIGMA / A0
    print("68 dyadic comparisons passed")


def moments():
    powers = [2, 3, 5, 8, 12, 18, 24, 32, 42, 50, 65, 80, 100, 135, 180]
    primes = [p for p in range(2, 501) if all(p % d for d in range(2, p))]
    small = [p for p in primes if p <= 23]
    precision = 10**16
    bounds = {}
    for r in powers:
        moment = F(500 - r, 500 - 2 * r) * prod(
            1 + (F(p, p - 1) ** r - 1) / p for p in primes if p > 23
        )
        bounds[r] = F(1 + floor(moment * precision), precision)

    total = [F(0), F(0)]
    probability = F(0)
    for bits in product((False, True), repeat=len(small)):
        local = prod(F(1 if bit else p - 1, p) for bit, p in zip(bits, small))
        probability += local
        psi = prod(F(p - 1, p) for bit, p in zip(bits, small) if bit)
        for i, c in enumerate((C1, C2)):
            cost = min(u / (40 * c * psi) ** r for r, u in bounds.items())
            total[i] += local * F(1 + floor(cost * precision), precision)
    assert probability == 1
    e1, e2 = F(13, 1000), F(9, 10**6)
    assert total[0] < e1 and total[1] < e2
    assert F(1, 400) + 12 * e2 / (1 - A0) + e1 < F(1, 40)
    print("512 prime subsets, both probability bounds and final inequality passed")


def rows():
    tests = 0
    for modulus in range(1, 101):
        units = [x for x in range(modulus) if gcd(x, modulus) == 1]
        accumulated = [0] * modulus
        for d in range(1, modulus + 1):
            row = [0] * modulus
            for gamma in units:
                row[(d * gamma) % modulus] += 1
            g = gcd(d, modulus)
            count = sum(gcd(x, modulus) == g for x in range(modulus))
            for x, mult in enumerate(row):
                assert mult * count == len(units) * (gcd(x, modulus) == g)
                accumulated[x] += mult
                tests += 1
        assert accumulated == [len(units)] * modulus
    print(f"{tests} residue counts passed")


if __name__ == "__main__":
    comparisons()
    moments()
    rows()
