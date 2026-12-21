"""Arithmetic for the averaged drift. Run python3 -IB check_drift.py."""

from fractions import Fraction as F
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def check_products():
    P = 2000
    primes = [p for p in range(2, P + 1) if all(p % d for d in range(2, p))]
    C = prod(1 + F(1, (p - 1) ** 2) for p in primes)
    T = prod(1 + F(p - 2, p * ((p - 1) ** 2 + 1)) for p in primes[1:])
    upper = F(P - 1, P - 2)
    assert C * upper < F(283, 100) and T * upper < F(1162, 1000)
    # 2^omega(m)/phi(m) <= 12 m^(-2/3).
    assert 8 * 11**2 <= (11 - 1) ** 3
    assert prod(F(8 * p**2, (p - 1) ** 3) for p in [2, 3, 5, 7]) <= 12**3
    assert F(7, 10) * 17 / 2 + 1 <= 7
    assert (12 * 7 * 30) ** 3 <= 2**34
    C = F(283, 100)
    b = F(66, 25)
    assert C * (F(3, 4) * F(1162, 1000) + F(3, 2) / 30) < b
    assert F(11, 20) - F(14, 100) * C > F(9, 100)
    assert (F(11, 20) - F(14, 100) * b) / 2 > F(9, 100)
    print("Euler products, large moduli and drift constants passed")


def finite():
    limit = 2**17
    W = 10**6
    phi = list(range(limit))
    omega = [1] * limit
    weights = [W] * limit
    for p in range(2, limit):
        if phi[p] != p:
            continue
        a, b = p - 2, (p - 1) ** 2 + 1
        for k in range(p, limit, p):
            phi[k] -= phi[k] // p
            omega[k] *= 2
            weights[k] += (weights[k] * a + b - 1) // b
    count = 0
    for m in range(2, limit):
        if 7 * 30 * omega[m] <= phi[m]:
            continue
        count += 1
        sums = [0, 0]
        for h in range(1, m):
            if gcd(h, m) == 1:
                sums[h % 2] += h * weights[h]
        z = sum(sums)
        num = 3 * z if m % 2 == 0 else 2 * (z + max(sums))
        assert 283 * num <= 264 * 4 * W * (m * phi[m] // 2), m
    print(f"All moduli below {limit} passed, {count} by direct residue summation")


def finish():
    for z in (F(1, 2), F(1)):
        assert F(1, 128) + (1 + F(600, 9)) * F(61, 100000) * z * z < z / 20
    print("Both final vertices passed")


if __name__ == "__main__":
    check_products()
    finite()
    finish()
