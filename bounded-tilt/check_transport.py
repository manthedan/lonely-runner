"""Finite checks for centered valuation counts and the transport computation."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def coordinates(primes, point):
    centered = sum(int(a > 0) - Q(int(a >= 0), p) for p, a in zip(primes, point))
    units = sum(Q(int(a == 0), p) for p, a in zip(primes, point))
    return centered, units


def moments():
    checks = 0
    for p in (2, 3, 5, 7, 11, 13, 23):
        for k in range(15):
            # The atom at k+2 represents the full remaining geometric tail.
            masses = [Q(p - 1, p ** (j + 1)) for j in range(k + 2)]
            masses.append(Q(1, p ** (k + 2)))
            assert sum(masses) == 1
            first = second = deviation = deviation2 = 0
            for j, mass in enumerate(masses):
                a = j - k
                d, u = coordinates((p,), (a,))
                e = int(a == 1) - u
                first += mass * d
                second += mass * d * d
                deviation += mass * e
                deviation2 += mass * e * e
                checks += 1
            assert first == deviation == 0
            assert second == Q(p - 1, p ** (k + 2)) <= Q(1, p)
            assert deviation2 == Q(p * p - 1, p ** (k + 3)) <= Q(2, p)
    print(checks, "weighted valuation atoms")


def polynomial(x, y):
    return x * x + x * y + y * y


def move(point, i, step):
    return tuple(v + step * (j == i) for j, v in enumerate(point))


def weight(primes, point):
    return prod(Q(p) ** (-x) for p, x in zip(primes, point))


def transport():
    edges = cross = 0
    for primes in combinations((2, 3, 5, 7, 11), 3):
        for point in product(range(-2, 4), repeat=len(primes)):
            x, y = coordinates(primes, point)
            ones = sum(a == 1 for a in point)
            upper = sum(a > 0 for a in point)
            assert ones <= upper
            for i, p in enumerate(primes):
                target = move(point, i, -1)
                v = point[i]
                a, b = coordinates(primes, target)
                # With counting weights p^{-v}, the backward shift has
                # adjoint p^{-1} times the forward shift.
                assert weight(primes, point) == weight(primes, target) / p
                assert move(target, i, 1) == point
                assert (v == 1) == (target[i] == 0)
                dx = Q(int(v == 0), p) - int(v == 1)
                dy = Q(int(v == 1) - int(v == 0), p)
                assert (a - x, b - y) == (dx, dy)
                remainder = polynomial(dx, dy)
                linear = dx * (2 * x + y) + dy * (x + 2 * y)
                assert polynomial(a, b) - polynomial(x, y) == linear + remainder
                edges += 1
                for j in range(len(primes)):
                    if i != j:
                        for step in (-1, 1):
                            assert target[j] == point[j]
                            assert move(target, j, step) == move(
                                move(point, j, step), i, -1
                            )
                            cross += 1
    print(edges, "weighted shift and Taylor comparisons")
    print(cross, "distinct-prime commutations")


if __name__ == "__main__":
    moments()
    transport()
