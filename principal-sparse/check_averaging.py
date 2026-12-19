"""Finite calculations for the prime identity and the offset branch."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod


def congruences(counts):
    for level, primes in [(1, [2, 3, 5]), (2, [3, 5, 7]), (3, [7, 13])]:
        period = level * prod(primes)
        for u, v in [(2, 0), (4, 0), (2, 3), (4, 2), (3, 6)]:
            speed = 2 * u + v
            length = period * speed
            harmonic = sum(Q(1, p) for p in primes)
            sum1, sum2 = Q(0), Q(0)
            for n in range(length):
                error = -harmonic
                for p in primes:
                    roots = [
                        (n + length * a) // p
                        for a in range(p)
                        if (n + length * a) % p == 0
                    ]
                    assert len(roots) == p * (n % p == 0)
                    assert all((p * z - n) % length == 0 for z in roots)
                    assert all((z - n) % level == 0 for z in roots)
                    if gcd(n, u, v) == 1:
                        assert all(gcd(z, u, v) == 1 for z in roots)
                        counts["primitive targets with a lift"] += bool(roots)
                    error += Q(len(roots), p)
                    counts["target congruences"] += 1
                sum1 += error
                sum2 += error**2
            assert sum1 == 0
            assert sum2 / length == sum(Q(p - 1, p**2) for p in primes)
            counts["CRT averages"] += 1


def branch(counts):
    # In linear lattice coordinates the two offset columns are y0/6 and
    # y1/6. The linear frame changes by I + b*e_{12} at level m*l.
    for m, layer, k in product(range(1, 5), range(1, 5), [-2, 0, 3]):
        high = m * layer
        for j, n, a, b in product(range(-2, 3), repeat=4):
            y0, y1 = (a, 2 * b - 1), (a + b, b)
            w = [
                6 * j + k * y0[0] + layer * y1[0],
                6 * n + k * y0[1] + layer * y1[1],
            ]
            eta = (j % high, n % high)
            coeff = (eta[0] + high * b * eta[1], eta[1])
            y0_lift = (y0[0] + 6 * high * a, y0[1] - 6 * high * b)
            for i in (0, 1):
                numerator = w[i] - 6 * coeff[i] - k * y0_lift[i]
                assert numerator % layer == 0
                assert (numerator // layer - y1[i]) % (6 * m) == 0
            counts["offset branches"] += 1


def main():
    counts = Counter()
    congruences(counts)
    branch(counts)
    for key in sorted(counts):
        print(key, counts[key])


if __name__ == "__main__":
    main()
