"""Check the exact index and energy identities on finite examples."""

from collections import Counter
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def energy(values):
    counts = Counter(a + b for a, b in product(values, repeat=2))
    return sum(r * r for r in counts.values())


def sparse():
    primes = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
    translated = nonproper = 0
    for p in primes:
        R = 4 * p * p
        T = {2 * p * x + (x * x) % p for x in range(p)}
        assert len(T) == p and 2 * max(T) < R
        assert energy(T) == 2 * p * p - p
        for M in (1, 2, 3, 4):
            S = {R * a + t for a, t in product(range(M), T)}
            assert len(S) == M * p
            assert energy(S) == energy(range(M)) * energy(T)
            for D in (2, 3, 7):
                planar = {1 + D * j for j in S}
                assert len(planar) == M * p
                assert energy(planar) == energy(S) <= 2 * M**3 * p * p
                translated += 1
                if p > 13:
                    continue
                # Use small M independently of D for the finite digit identity.
                box = {
                    a + M * b + 8 * M * M * D * j
                    for a, b, j in product(range(1, M + 1), range(M), S)
                }
                assert len(box) == M**3 * p
                assert energy(box) == energy(range(M * M)) * energy(S)
                assert p * energy(box) <= 2 * len(box) ** 3
                nonproper += 1
    print(f"{translated} translated sets and {nonproper} nonproper boxes")


def axis():
    tests = 0
    for N in range(3, 56):
        # The interval union, with both lifts at the boundary of [0,1].
        segments = sorted(
            (F(N * j - 1, N * v), F(N * j + 1, N * v))
            for v in range(1, N + 1)
            for j in range(v + 1)
        )
        end = 0
        for a, b in segments:
            assert a <= end
            end = max(end, b)
        assert end >= 1
        tests += 1
    print(f"{tests} exact interval covers on the unshifted axis")


if __name__ == "__main__":
    sparse()
    axis()
