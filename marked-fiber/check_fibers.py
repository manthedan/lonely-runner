"""Exact finite diagnostics for marked-fiber, 18 Dec 2026."""

from fractions import Fraction as F
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def torsion():
    count = primitive = 0
    for a in range(1, 8):
        for b in range(1, 8):
            if gcd(a, b) != 1:
                continue
            for D in range(1, 6):
                L = a * b * D
                for v in range(1, 9):
                    if gcd(L, v) != 1:
                        continue
                    for n in range(L):
                        source = [h for h in range(L) if (n - h * v) % (b * D) == 0]
                        target = [h for h in range(L) if (n - h * v) % (a * D) == 0]
                        assert (len(source), len(target)) == (a, b)
                        for h in source:
                            n1 = a * ((n - h * v) // b) + h * v
                            assert (n1 - h * v) % (a * D) == 0
                            assert (n - n1) % D == 0
                            assert n == b * ((n1 - h * v) // a) + h * v
                            assert gcd(v, n) == gcd(v, n1)
                            for u in range(1, 8):
                                assert gcd(v, u, n) == gcd(v, u, n1)
                                primitive += 1
                        count += 1
    print(f"{count} affine source and target fibers, {primitive} content tests")


def dot(a, b, m):
    return sum(x * y for x, y in zip(a, b)) % m


def hecke():
    tests = pairs = 0
    for p, k in [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (5, 1), (7, 1)]:
        m = p**k
        for n in [2, 3]:
            points = list(product(range(m), repeat=n))
            admissible = [w for w in points if gcd(m, *w) == 1]
            for u in product(range(-2, 3), repeat=n):
                if not any(u):
                    continue
                count = sum(dot(w, u, m) == 0 for w in admissible)
                assert F(count, len(admissible)) <= F(gcd(m, *u), m) / (1 - F(1, p**n))
                tests += 1
            if n == 3 and m > 5:
                continue
            # Supermodule residue span and its annihilator, the dual submodule.
            sub = {w: {u for u in points if dot(w, u, m) == 0} for w in admissible}
            sup = {
                w: {tuple(r * v % m for v in w) for r in range(m)} for w in admissible
            }
            for x in admissible:
                for h in range(k + 1):
                    scaled = {tuple(p**h * v % m for v in u) for u in sup[x]}
                    small = 0
                    for y in admissible:
                        by_sup = scaled <= sup[y]
                        by_sub = all(dot(z, x, m) * p**h % m == 0 for z in sub[y])
                        assert by_sup == by_sub
                        small += by_sup
                        pairs += 1
                    assert F(small, len(admissible)) <= F(p**h, m) / (1 - F(1, p**n))
    print(f"{tests} row congruences, {pairs} dual module containment tests")


if __name__ == "__main__":
    torsion()
    hecke()
