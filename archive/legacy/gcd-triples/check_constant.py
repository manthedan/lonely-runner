"""Rational certificates for every rounded constant in constant.md."""

from fractions import Fraction as F
from math import factorial, prod


def prime(n):
    return n > 1 and all(n % i for i in range(2, n))


def check_small_primes():
    primes = [p for p in range(2, 80) if prime(p)]
    assert len(primes) == 22
    factors = []
    for p in primes:
        n = 100
        while (n + 1) ** 3 <= 100**3 * p**2:
            n += 1
        assert n**3 <= 100**3 * p**2 < (n + 1) ** 3
        factors.append(F(n + 100, n - 100))
    assert prod(factors) < 1610
    assert 1610**3 < 260**4
    print("22 small prime factors have product less than 260")


def check_large_primes():
    assert not any(prime(p) for p in range(80, 83))
    t = F(1, 9)
    assert (1 + t) / (1 - t) == F(5, 4)
    assert 1 - F(4, 5) ** 4 < F(3, 5)
    a = F(261, 100)
    assert t**8 < F(1, 324) ** 3
    assert 2**8 * (2 / (1 - F(1, 324))) ** 3 < a**8
    b = F(63, 100)
    assert (1 - b / 4) ** 4 > F(1, 2)
    lo, hi = F(3, 20), F(3, 5)
    y = min(lo * (1 - lo), hi * (1 - hi))
    assert y == F(51, 400)
    assert b**8 * y**3 > (a * t) ** 8
    c, d = F(59, 100), F(9, 10)
    assert (1 + (1 - lo) / 4 - c) ** 4 > lo
    assert (1 - d) ** 4 > lo**5
    assert (3 * a / (8 * d)) ** 3 * (5 * a / (8 * c)) ** 5 < 6**3
    assert (F(48, 30) * 3) ** 3 / 50 < F(4, 3) ** 3

    # Bound exp(4/3) by Taylor through degree 8 and a geometric tail.
    x = F(4, 3)
    exp_bound = sum(x**j / factorial(j) for j in range(9)) + (
        x**9 / factorial(9) / (1 - x / 10)
    )
    assert 260 * exp_bound < 1000
    print("Large prime estimate 1 + 6 p^(-4/3), quadratic constant below 1,000")


def check_mixed_bound():
    # Exponents on M in (2), per slot for M below and above n.
    for a in (F(5, 9), F(4, 9)):
        assert abs(F(2, 3) * a - F(1, 3)) == F(1, 27)
    u = F(19, 27) ** 3
    v = F(17, 27) ** 3
    bound = F(400, 18**2) - u - v
    assert bound > 0 and bound**2 > 4 * u * v
    assert 400**9 * 1000**8 < 200_000**9
    print("Convolution factor below 400, triple constant below 200,000")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required for these checks.")
    check_small_primes()
    check_large_primes()
    check_mixed_bound()
