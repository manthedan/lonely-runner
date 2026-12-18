"""Rational-interval checks for fixed residues, tiny windows and winner masks."""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd


def lifts(v, q, N, I):
    # All n of the chosen signed speed, at original time in [0,q].
    for n in range(min(v * q, 0) - 1, max(v * q, 0) + 2):
        left, right = sorted((n + F(x, N)) / v for x in I)
        left, right = max(F(0), left), min(F(q), right)
        if left < right:
            yield n, left / q, right / q


def periodic(v, q, r, N, I):
    # Translated intervals directly on the unit circle in tau.
    for m in range(min(v, 0) - 2, max(v, 0) + 3):
        left, right = sorted((m + F(r, q) + F(x, q * N)) / v for x in I)
        left, right = max(0, left), min(1, right)
        if left < right:
            yield m * q + r, left, right


def intervals():
    checked = overlaps = 0
    N = 71
    for q in range(1, 6):
        pool = {}
        for v in range(-6, 13):
            if not v:
                continue
            for I in [(-3, 3), (-2, 1), (1, 2), (-5, -2)]:
                data = list(lifts(v, q, N, I))
                for r in range(q):
                    part = [z for z in data if z[0] % q == r]
                    assert part == list(periodic(v, q, r, N, I))
                    length = F(I[1] - I[0], N * q)
                    assert sum(y - x for _, x, y in part) == length
                    if I in [(-2, 1), (1, 2)]:
                        pool[v, I, r] = length, part
                    checked += 1
        for a, b in combinations(pool, 2):
            v, w = a[0], b[0]
            length, P = pool[a]
            width, Q = pool[b]
            overlap = sum(
                max(0, min(y, t) - max(x, s)) for _, x, y in P for _, s, t in Q
            )
            H = max(abs(v), abs(w)) // gcd(v, w)
            assert abs(overlap - length * width) * N * H <= F(6, q)
            overlaps += 1
    print("Shifted interval tests", checked, "pair overlaps", overlaps)


def narrow():
    cases = central = 0
    N = 13
    for a, b, c in product(range(1, 5), repeat=3):
        for x, y in [(5, 7), (8, 9), (9, 11)]:
            if (a * x + b * y) % c:
                continue
            z = (a * x + b * y) // c
            for m, left, right in lifts(x, 2, N, (-1, 1)):
                for n, bottom, top in lifts(y, 2, N, (-1, 1)):
                    if min(right, top) <= max(left, bottom):
                        continue
                    for k, lo, hi in lifts(z, 2, N, (-1, 1)):
                        if min(right, top, hi) > max(left, bottom, lo):
                            assert a * m + b * n == c * k
                            central += 1
            cases += 1
    print("Tiny windows", cases, "central triple tests", central)


def elections():
    tests = 0
    for mask in range(1, 2**10):
        S = [i + 1 for i in range(10) if mask >> i & 1]
        for v in S:
            for n in range(v):
                expected = min(w for w in S if (w * n) % v == 0) == v
                reject = any(
                    (v * p) % q == 0 and v * p // q in S
                    for q in range(2, v + 1)
                    if n % q == 0
                    for p in range(1, q)
                    if gcd(p, q) == 1
                )
                assert expected != reject
                tests += 1
    print("Election tests", tests)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    intervals()
    narrow()
    elections()
