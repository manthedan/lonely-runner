"""Exact scaling checks for projective moments and extra congruences."""

from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd


def prime(n):
    return n >= 2 and all(n % d for d in range(2, n))


@cache
def test(q, a, b):
    if gcd(q, a, b) > 1:
        return 0
    x, y = min((a * t % q, b * t % q) for t in range(q) if gcd(t, q) == 1)
    return (x * x + 3 * x * y - 2 * y + 1) % 13 - 6


def value(q, x):
    return test(q, x[0] % q, x[1] % q)


def scale():
    checks = hits = jensen = 0
    for J in (2, 7, 13):
        moduli = range(J, 2 * J + 1)
        for R in (5, 9, 12):
            primes = [r for r in range(R, 2 * R + 1) if prime(r)]
            rho = {q: F(sum(q % r != 0 for r in primes), len(primes)) for q in moduli}
            assert min(rho.values()) >= F(1, 2)
            products = set()
            for x in product(range(-9, 10), repeat=2):
                if gcd(*x) != 1:
                    continue
                f = sum(value(q, x) for q in moduli)
                lifts = []
                for r in primes:
                    y = (r * x[0], r * x[1])
                    assert gcd(*y) == r and y not in products
                    products.add(y)
                    for q in moduli:
                        assert value(q, y) == (value(q, x) if q % r else 0)
                        checks += 1
                        hits += q % r == 0 and value(q, x) != 0
                    lifts.append(sum(F(value(q, y)) / rho[q] for q in moduli))
                assert sum(lifts) == len(lifts) * f
                for k in (1, 2, 3):
                    assert sum(t ** (2 * k) for t in lifts) >= len(lifts) * f ** (2 * k)
                    jensen += 1
    return checks, hits, jensen


def exponents():
    cuts = 0
    for d in (10001, 13423, 15011):
        beta = F(1, d)
        low = F(12, 5) * beta
        for j in (low, F(1)):
            assert 1 + j + 2 * beta / (j - beta) + 2 * beta < F(5, 2)
        for i in range(1, d + 1):
            j = F(i, d)
            if j < low:
                m = 1 + int(1 / beta)
                assert m * j < F(5, 2)
                assert m * beta > 1
            else:
                k = 1 + int(1 / (j - beta))
                assert k * (j - beta) > 1
                assert 1 + j + 2 * k * beta < F(5, 2)
            cuts += 1
    return cuts


if __name__ == "__main__":
    print("scaling, masked nonzero values, Jensen", scale())
    print("exponent checks", exponents())
