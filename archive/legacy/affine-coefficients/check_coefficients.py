"""Exact finite illustrations for the coefficient and single-marker arguments."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def homogeneous_restrictions():
    # Every binary homogeneous polynomial of degree h, sampled on two axes.
    tests = 0
    for p in (2, 3, 5):
        lines = [(1, a) for a in range(p)] + [(0, 1)]
        for h in range(1, 5):
            monomials = {
                x: [x[0] ** i * x[1] ** (h - i) % p for i in range(h + 1)]
                for x in lines
            }
            counts = {pair: Counter() for pair in combinations(lines, 2)}
            for coefficients in product(range(p), repeat=h + 1):
                values = {
                    x: sum(a * b for a, b in zip(coefficients, row)) % p
                    for x, row in monomials.items()
                }
                for pair, ctr in counts.items():
                    ctr[tuple(values[x] for x in pair)] += 1
                    tests += 1
            for ctr in counts.values():
                assert len(ctr) == p**2
                assert set(ctr.values()) == {p ** (h - 1)}
    print(tests, "pairs of homogeneous restrictions")


def changes_of_parameter():
    # Pullback at a/b reads degree h at level m from level m b^h.
    tests = 0
    for a, b in product(range(-5, 6), range(1, 6)):
        if not a or gcd(a, b) != 1:
            continue
        for m, h in product(range(1, 8), range(1, 6)):
            scale = Fraction(a, b) ** h
            for c in (Fraction(-2, 7), Fraction(1, 3), Fraction(7, 2)):
                for shift in range(-3, 4):
                    original = c + shift * m * b**h
                    image = original * scale
                    assert image % m == (c * scale) % m
                    assert ((image % (m * abs(a) ** h)) / scale) % m == original % m
                    tests += 1
    print(tests, "changes of line parameter")


def numerators():
    # Times theta=k/37 with 0 <= k < 37 b and new time theta/b.
    # Encode all errors over a common integral denominator to avoid rounding.
    scale = 11
    tests = moments = 0
    for b in range(1, 8):
        w = (2, 3, 5, 6, 9, 10, 15, 18, 30)
        scaled = tuple(b * x for x in w)
        for k in range(37 * b):

            def winners(speeds, q, k):
                out = []
                for v in speeds:
                    n = (2 * k * v + q) // (2 * q)
                    err_num = scale * (k * v - q * n)
                    if abs(err_num) > q:
                        continue
                    if all((u * n) % v for u in speeds if u < v):
                        out.append((n, Fraction(err_num, q)))
                return out

            old = winners(w, 37, k)
            new = winners(scaled, 37 * b, k)
            assert old == new
            for v in range(-12, 13):
                if not v:
                    continue
                n = (2 * k * v + 37) // 74
                n2 = (2 * k * v + 37 * b) // (74 * b)
                e = scale * (k * v - 37 * n)
                e2 = scale * (k * v - 37 * b * n2)
                old_hit = abs(e) <= 37 and n % b == 0
                new_hit = abs(e2) <= 37  # radius 1/b at theta/b
                assert old_hit == new_hit
                if old_hit:
                    assert n == b * n2 and e == e2
                    moments += len(old) * (len(old) - 1)
                tests += 1
    assert moments > 0
    print(tests, "numerator tests,", moments, "ordered-pair contributions")


if __name__ == "__main__":
    homogeneous_restrictions()
    changes_of_parameter()
    numerators()
