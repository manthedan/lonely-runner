"""Finite checks for Fourier sampling across a grid."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Enable assertions.")


def check_multiplicity():
    count = 0
    for r, s in product(range(1, 12), repeat=2):
        for a in range(1, 10):
            for n, m in product(range(1, 6), repeat=2):
                if gcd(n, r) > 1 or gcd(m, s) > 1:
                    continue
                counts = Counter(
                    (a * (n * i * s - m * j * r)) % (r * s)
                    for i, j in product(range(r), range(s))
                )
                image = lcm(r // gcd(a, r), s // gcd(a, s))
                assert len(counts) == image
                for size in counts.values():
                    assert size == r * s // image
                    assert size <= gcd(r, s) * gcd(a, r) * gcd(a, s)
                    count += 1
    return count


def check_determinants():
    count = 0
    for R in range(1, 29):
        pairs = [
            (n, r) for n, r in product(range(1, R + 1), repeat=2) if gcd(n, r) == 1
        ]
        weights = Counter()
        for (n, r), (m, s) in product(pairs, repeat=2):
            g = gcd(r, s)
            k = n * s - m * r
            if k == 0:
                assert (n, r) == (m, s)
            assert k % g == 0
            weights[k, g] += g
            count += 1
        assert sum(v for (k, g), v in weights.items() if k == 0) <= R**3
        for (k, g), v in weights.items():
            if k:
                assert v <= 3 * R**2
    return count


def nearest(x):
    return x - round(x)


def check_collisions():
    count = 0
    for N in (129, 173):
        for a, t in product(
            range(1, 6),
            (Fraction(1, 13), Fraction(2, 7), Fraction(3, 11), Fraction(5, 12)),
        ):
            bins = {}
            for k, m in product(range(1, 9), repeat=2):
                d = gcd(k, m)
                r, n = k // d, m // d
                for j in range(k):
                    freq = (n * a * (t + j) / r) % 1
                    bins.setdefault(int(N * freq), []).append((r, n, j))
            for values in bins.values():
                for (r, n, j), (s, m, l) in product(values, repeat=2):
                    K = n * s - m * r
                    assert abs(nearest(K * a * t)) <= Fraction(r * s, N)
                    assert (a * (n * j * s - m * l * r) - round(-K * a * t)) % (
                        r * s
                    ) == 0
                    count += 1
    return count


if __name__ == "__main__":
    print("Branch multiplicities", check_multiplicity())
    print("Reduced determinant pairs", check_determinants())
    print("Collisions", check_collisions())
