"""Finite checks for conditional projection onto the phase of Gt."""

from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")


def separated_counts():
    checks = 0
    for G, g, m, l in product(
        (1, 2, 4, 6, 10, 30, 37, 45, 64, 101, 143),
        (1, 2, 3, 6, 7, 15, 30, 64, 103, 157),
        (1, 2, 6, 9),
        (1, 3, 7),
    ):
        order = G // gcd(G, g)
        order //= gcd(order, m * l)
        digits = [l * m * g * h % G for h in range(G)]
        for N, radius in ((4, 1), (8, 3), (11, 1), (13, 4), (19, 7)):
            tests = sum(N * N * min(x, G - x) <= radius * G for x in digits)
            assert tests == (1 + 2 * (radius * order // (N * N))) * (G // order)
            assert N * N * (tests * order - G) <= 2 * radius * G * order
            checks += 1
    print("Phase separation counts", checks)
    translated = 0
    for G, g, lm, a, h in product(
        (11, 30, 45, 64, 101), (1, 2, 3, 4, 6, 7), (1, 3, 8), (1, 2, 5), (-6, 0, 7)
    ):
        q = G // gcd(G, g)
        # A translated phase with denominator 13 G.
        for radius in (1, 3):
            digits = [(h - 13 * a * g * lm * x) % (13 * G) for x in range(G)]
            tests = sum(100 * min(x, 13 * G - x) <= radius * 13 * G for x in digits)
            assert 100 * tests * q <= 2 * radius * G * q + 100 * G * lm * a
            translated += 1
    print("Translated phase counts", translated)


def projection():
    pairs = projections = 0
    for G, scale, m in product((1, 6, 7, 20, 27, 101), (13, 23), (1, 2, 5)):
        M = G * scale
        # An integral test with two periodic factors on the mesh m*j/M.
        vals = [((j * m + 2) % 7 - 3) * (((17 * j + 7) % M) % 11 - 5) for j in range(M)]
        # Compare the fibers of Gt mod m with the translation average.
        fibers = [[] for _ in range(M)]
        for j, val in enumerate(vals):
            fibers[(G * j) % M].append(val)
        sums = [sum(row) for row in fibers]
        assert all(len(row) in {0, G} for row in fibers)
        acc = 0
        for j in range(M):
            s = sum(vals[(j + h * scale) % M] for h in range(G))
            assert s == sums[(G * j) % M]
            acc += vals[j] * s
        assert acc == sum(x * x for x in sums)
        pairs += M * G
        projections += 1
    print("Conditional projections", projections, "ordered pairs", pairs)


if __name__ == "__main__":
    separated_counts()
    projection()
