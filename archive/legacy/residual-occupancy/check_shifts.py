"""Clearing several prime-coordinate shifts and bounding shared centers."""

from fractions import Fraction as F
from itertools import product
from math import gcd, lcm


def val(x, p):
    if x == 0:
        return float("inf")
    if isinstance(x, F):
        return val(x.numerator, p) - val(x.denominator, p)
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def transformed():
    tests = hits = 0
    for h, q, shift2, shift3 in product(
        range(1, 7),
        [F(1, 2), F(2, 3), F(3, 2), F(5, 6)],
        [F(0), F(3, 4)],
        [F(0), F(-2, 3)],
    ):
        d = lcm(
            q.denominator, (q * h * shift2).denominator, (q * h * shift3).denominator
        )
        m = int(d * q * h)
        assert m == d * q * h
        gamma = next(
            j
            for j in range(d)
            if val(j - m * shift2, 2) >= val(d, 2)
            and val(j - m * shift3, 3) >= val(d, 3)
        )
        for b, n in product(range(d), range(m)):
            z = F(n, m)
            base = q * h * (b - z)
            # At primes other than 2 and 3 integrality holds automatically.
            direct = (
                val(base + q * h * shift2, 2) >= 0
                and val(base + q * h * shift3, 3) >= 0
            )
            cleared = (n - m * b - gamma) % d == 0
            assert direct == cleared
            t = F(7, 11)
            assert m * (t - b) - (n - m * b) == d * q * h * (t - z)
            tests += 1
            hits += direct
    print("transformed centers", tests, "joint residues", hits)


def shared():
    tests = incidences = 0
    for p in (2, 3, 5):
        for j in range(1, 4):
            for d, h in product(range(1, 9), range(1, 9)):
                v = p ** (j + val(h, p) + val(d, p))
                v *= 7
                # dh*z integral and v*z=n imply p^j divides n.
                step = v // gcd(v, d * h)
                assert step % p**j == 0
                for n in range(0, v, step):
                    assert (d * h * n) % v == 0 and n % p**j == 0
                    incidences += 1
                assert v // step <= v // p**j
                tests += 1
    print("valuation cuts", tests, "shared incidences", incidences)


if __name__ == "__main__":
    transformed()
    shared()
