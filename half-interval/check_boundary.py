"""Small exact checks for half.md and angular.md. Run python3 -IB check_boundary.py."""

from fractions import Fraction
from functools import lru_cache
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Enable assertions")


def rough_lifts():
    modulus = 4 * 3 * 5 * 7
    units = [x for x in range(modulus) if gcd(x, modulus) == 1]
    sums = {
        (m, h): {(m * a + h * b) % modulus for a in units for b in units}
        for m in range(1, 26)
        for h in (1, 2)
    }
    tests = 0
    for (m, h), possible in sums.items():
        if m % 2 == 0 and h == 2:
            continue
        for k in range(modulus):
            if gcd(m, k, modulus) > 1:
                continue
            if h != 1 + (m % 2) * (k % 2):
                continue
            # m = 1 is used only for even k and the upper-band column h = 1.
            if m == 1 and k % 2:
                continue
            assert (h < m or h == m == 1) and k in possible
            tests += 1
    print(f"{tests} lifts with both coordinates units passed")


@lru_cache(None)
def phi(n):
    return sum(gcd(n, d) == 1 for d in range(1, n + 1))


def divisible_rows():
    tests = 0
    for threshold in range(1, 9):
        dilation = 2 * lcm(*range(1, threshold + 1))
        for n in range(1, 26):
            m = n * dilation
            for g in range(1, n + 1):
                if m % g:
                    continue
                count = sum(gcd(m, r) == g for r in range(1, n + 1))
                # Bound (8) after clearing denominators at gcd(J,nL) = g.
                assert count * phi(m) <= n * phi(m // g)
                tests += 1
    print(f"{tests} dilated row estimates passed")


@lru_cache(None)
def mobius(n):
    if n == 1:
        return 1
    return -sum(mobius(d) for d in range(1, n) if n % d == 0)


def fourier():
    periods = columns = 0
    for N in range(2, 49):
        # Unnormalized Ramanujan sums over one complete system of units.
        orders = [N // gcd(k, N) for k in range(N)]
        coefficients = [mobius(d) * (phi(N) // phi(d)) for d in orders]
        for k, coefficient in enumerate(coefficients):
            assert coefficient == sum(
                d * mobius(N // d) for d in range(1, N + 1) if N % d == k % d == 0
            )
        for t in range(1, N):
            B = orders[t]
            for shift in range(N):
                assert sum(coefficients[(shift - n * t) % N] for n in range(B)) == 0
                periods += 1

        for q in range(1, 49):
            tau = sum(q % d == 0 for d in range(1, q + 1))
            weight = [Fraction(0)] * N
            for t, B in enumerate(orders):
                weight[(q * t) % N] += Fraction(1, gcd(q, B))
            assert max(weight) <= tau
            columns += len(weight)
    print(f"{periods} complete periods and {columns} reciprocal weights passed")


def crossings():
    tests = 0
    for q0 in range(1, 11):
        for n0 in range(-q0, q0 + 1):
            for q in range(1, 16):
                for n in range(-q, q + 1):
                    k = q0 * n - q * n0
                    assert k % gcd(q, n) == 0
                    # Compare the two coefficients of the linear forms in v.
                    for sign in (-1, 1):
                        a = (2 * q0 + 1) * q - (2 * q + sign) * q0
                        b = (2 * q0 + 1) * n - (2 * q + sign) * n0
                        assert (a == b == 0) == (q == q0 and n == n0 and sign == 1)
                        if sign == 1:
                            assert (2 * a, b) == (2 * (q - q0), 2 * k + n - n0)
                        tests += 1
    print(f"{tests} angular crossing comparisons passed")


if __name__ == "__main__":
    rough_lifts()
    divisible_rows()
    fourier()
    crossings()
