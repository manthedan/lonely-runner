"""Exact comparisons for kernels on torsion groups and dilation averages."""

from collections import defaultdict
from math import gcd, prod
from random import Random


def components(n):
    """Prime and prime power pairs."""
    p = 2
    while n > 1:
        h = 1
        while n % p == 0:
            h *= p
            n //= p
        if h > 1:
            yield p, h
        p += 1


def local_checks():
    """Use q=3/2, delta=1/2, and entries proportional to h_i^2."""
    source = Random(271828)
    levels = kernels = 0
    for n in range(2, 130):
        fac = list(components(n))
        if len(fac) != 1:
            continue
        p, _ = fac[0]
        orders = [n // gcd(t, n) for t in range(n)]
        denoms = sorted(set(orders))
        for run in range(5):
            h = [source.randrange(5) for _ in range(n)]
            h[0] = (1, 2, 3, n, n**3)[run]
            a = [x * x for x in h]
            z = sum(x**3 for x in h)
            # Multiply each level's form by its denominator.
            total = sum(
                x * y * (n // orders[(i - j) % n])
                for i, x in enumerate(a)
                for j, y in enumerate(a)
            )
            partial = 0
            lifted = 0
            for d in denoms:
                sums = [0] * (n // d)
                for i, x in enumerate(a):
                    sums[i % (n // d)] += x
                current = sum(x * x for x in sums)
                coefficient = n // d - n // (p * d)
                lifted += coefficient * current
                if d > 1:
                    large = {i for i, x in enumerate(h) if d * x**6 > z**2}
                    assert len(large) ** 2 <= d
                    light = sum(
                        x * y
                        for i, x in enumerate(a)
                        if i not in large
                        for j, y in enumerate(a)
                        if j not in large and orders[(i - j) % n] == d
                    )
                    heavy = current - partial - light
                    assert (
                        0
                        <= light
                        <= d * sum(x * x for i, x in enumerate(a) if i not in large)
                    )
                    # 2 d^(-1/4) after normalizing the q-norm to 1.
                    assert 0 <= heavy and heavy**12 <= 2**12 * d**9 * z**16
                    levels += 1
                partial = current
            assert total == lifted
            kernels += 1
    return levels, kernels


def dilations():
    """Merge weighted labels and compare with the product decomposition."""
    crt = averages = 0
    for n in range(2, 161):
        factors = list(components(n))
        for i in range(n):
            assert n // gcd(n, i) == prod(d // gcd(d, i) for p, d in factors)
            crt += 1
        f = [(i * i + 2 * i + 3) % 11 for i in range(n)]
        q = sum(x * y * gcd(n, i - j) for i, x in enumerate(f) for j, y in enumerate(f))
        cumulative = 0
        for a in range(1, 2 * n + 1):
            masses = defaultdict(int)
            for i, x in enumerate(f):
                masses[a * i % n] += x
            cumulative += sum(x * x for x in masses.values())
            assert cumulative * n <= q * a
            if a % n == 0:
                assert cumulative * n == q * a
            averages += 1
    return crt, averages


def sharpness():
    """Sum the row with first endpoint 0 in a primorial subgroup."""
    n = numerator = 1
    for i, p in enumerate((2, 3, 5, 7, 11, 13, 17), 1):
        n *= p
        numerator *= 2 * p - 1
        assert sum(gcd(n, t) for t in range(n)) == numerator
    return i, n


if __name__ == "__main__":
    print("Prime power levels and coset forms", *local_checks())
    print("Product orders and dilation averages", *dilations())
    print("Primorial rows and largest size", *sharpness())
