"""Exact comparisons for common division and original masks under projection."""

from math import gcd


def normalization():
    count = 0
    for a in range(1, 81):
        for index in range(1, 61):
            v = a * index
            for g in range(1, 101):
                if v % g:
                    continue
                d = gcd(g, a)
                assert index % (g // d) == 0
                new_index = index // (g // d)
                assert 1 <= new_index <= index
                assert a // d * new_index == v // g
                if g == 1:
                    assert new_index == index
                count += 1
    print(f"{count} assignments under common division")


def least_prime(n):
    return next(p for p in range(2, n + 1) if n % p == 0)


def projection():
    shifts = changes = 0
    # Synthetic loss D_N. The primes 2, 3, 5 have prescribed exponents.
    d = 2**2 * 3**2 * 5
    for g in range(1, 121):
        g0 = g // gcd(g, d)
        assert g0 // gcd(g0, d) == g // gcd(g, d**2)
        for v in range(g, 241, g):
            step = v // g0
            for n in range(v):
                full, reduced = gcd(n, v), gcd(n, step)
                assert gcd(n + step, step) == reduced
                shifts += 1
                if full == reduced:
                    continue
                p = least_prime(full // reduced)
                assert g0 % p == 0
                if p in (2, 3, 5):
                    exponent = 1 if p == 5 else 2
                    assert n % p ** (1 + exponent) == 0
                else:
                    assert p >= 7 and n % p == 0
                changes += 1
    assert shifts > changes > 0
    print(f"{shifts} projected numerator shifts, {changes} classified changes")


if __name__ == "__main__":
    normalization()
    projection()
