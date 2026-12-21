"""Finite checks for the common-step assignment argument."""

from collections import Counter
from itertools import product
from math import gcd, lcm


def differences():
    n = admitted = classes = 0
    for q, r in product(range(1, 26), repeat=2):
        D = q * r
        g = gcd(q, r)
        residues = Counter((r * a - q * b) % D for a, b in product(range(q), range(r)))
        assert residues == Counter({j: g for j in range(0, D, g)})
        n += D
        classes += len(residues)
        for num in range(1, 8):
            # Radius num/17 < 1/2.
            pairs = sum(
                c for j, c in residues.items() if j and min(j, D - j) * 17 <= num * D
            )
            assert pairs == 2 * g * (num * D // (17 * g))
            assert pairs * 17 <= 2 * num * D
            admitted += pairs
    print("Differences", n, classes, admitted)


def arcs():
    tests = coincidences = 0
    for q, r in product(range(1, 15), repeat=2):
        D = 3 * q * r
        for u, v in product(range(1, 5), repeat=2):
            # Radii u/17, v/17.
            u, v = u * D, v * D
            L = 17 * D
            covered = 0
            for a, b in product(range(q), range(r)):
                h = (a * (L // q) - b * (L // r)) % L
                if not h:
                    continue
                distance = min(h, L - h)
                w = min(2 * u, 2 * v, u + v - distance)
                covered += max(0, w)
                coincidences += w > 0
            assert covered * L <= 8 * q * u * r * v
            tests += 1
    print("Overlaps", tests, coincidences)


def chain():
    checks = 0
    for a, b, c in product(range(1, 31), repeat=3):
        D = lcm(a, b, c)
        d = gcd(a, b, c)
        assert lcm(D // a, D // b, D // c) == D // d
        for Q in (5, 13, 47, 89):
            moduli = sum(q % D == 0 for q in range(Q, 2 * Q + 1))
            assert D * moduli <= 2 * Q
            checks += 1
    print("Steps", checks)


def costs():
    cases = empty = 0
    for q, m in product(range(1, 81), range(1, 50)):
        e = q // gcd(q, m)
        assert e * m % q == 0
        assert len({m * a % q for a in range(q)}) == e
        for N, h in ((31, 5), (47, 9), (113, 7)):
            V = [v for v in range(1, N * h + 1) if gcd(q, v) * m <= q]
            divisors = [b for b in range(1, q + 1) if q % b == 0]
            for b in divisors:
                if any(v % b == 0 for v in V):
                    assert b * m <= q
                else:
                    empty += 1
                cases += 1
    print("Divisors", cases, empty)


if __name__ == "__main__":
    assert __debug__
    differences()
    arcs()
    chain()
    costs()
