"""Finite checks for the two kinds of pullback and the proportional case."""

from itertools import combinations, product
from math import gcd


def simultaneous():
    tests = pulls = 0
    m = 7
    for p in (2, 3, 5, 11, 13, 17):
        for a, b in product(range(-6, 7), repeat=2):
            if not a or not b or gcd(a, b, p) == p:
                continue
            for n, l in product(range(-5, 6), repeat=2):
                det = (a * l - b * n) // gcd(a, b)
                lifts = [
                    s
                    for s in range(p)
                    if not ((n - s * m * a) % p or (l - s * m * b) % p)
                ]
                assert len(lifts) == int(det % p == 0)
                tests += 1
                for s in lifts:
                    r = (n - s * m * a) // p
                    t = (l - s * m * b) // p
                    assert (a * t - b * r) * p == det * gcd(a, b)
                    pulls += 1
    print("Anchor pairs", tests, "simultaneous lifts", pulls)


def shifts():
    checks = 0
    for p in (2, 3, 5, 11):
        seen = {}
        for j, k in product(range(-5, 6), repeat=2):
            v = 9 * j + 2 * k
            if not v % p:
                continue
            for s, n in product(range(p), range(-7, 8)):
                x, y, z = p * j, p * n + s * 7 * v, p * k
                c = gcd(x, y, z)
                if v < 0:
                    c = -c
                line = (x // c, y // c, z // c)
                assert seen.setdefault(line, s) == s
                checks += 1
    print("Rational shifts", checks)


def pullbacks():
    primes = (2, 3, 5, 11)
    groups = {}
    counts = [0, 0]
    for p in primes:
        groups[p] = {}
        for j, n, k in product(range(-13, 14), range(-9, 10), range(-1, 2)):
            if gcd(j, n, k) != 1:
                continue
            v = 9 * j + 2 * k
            for s in range(p):
                u = (p * j, n - s * 7 * v, p * k)
                c = gcd(*u)
                assert c in (1, p)
                counts[c == p] += 1
                if c == 1:
                    key = min(u, tuple(-x for x in u))
                    groups[p].setdefault(key, []).append((j, k))
    collisions = 0
    for p, q in combinations(primes, 2):
        for key in groups[p].keys() & groups[q].keys():
            for (j, k), (i, l) in product(groups[p][key], groups[q][key]):
                assert j % q == i % p == k == l == 0
                collisions += 1
    assert collisions
    print("Primitive and divisible pullbacks", *counts)
    print("Proportional pairs across primes", collisions)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    simultaneous()
    shifts()
    pullbacks()
