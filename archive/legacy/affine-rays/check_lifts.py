"""Prime-branch and marker arithmetic, Python 3.10 or later."""

from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions for these diagnostics")


def branches():
    tested = surviving = 0
    for p in (2, 3, 5, 7):
        for v, w in product(range(1, 2 * p + 1), repeat=2):
            if v % p == w % p == 0:
                continue
            for n, m in product(range(p * p), repeat=2):
                d = v * m - w * n
                choices = [
                    s for s in range(p) if (n + s * v) % p == (m + s * w) % p == 0
                ]
                assert len(choices) == int(d % p == 0)
                tested += 1
                if not choices or d % (p * p) == 0:
                    continue
                for r in (0, 1, 2):
                    good = 0
                    V, W = v * p**r, w * p**r
                    for s in range(choices[0], p ** (r + 1), p):
                        a, b = (n + s * v) // p, (m + s * w) // p
                        assert p * (v * b - w * a) == d
                        if (V % p == 0 and a % p == 0) or (W % p == 0 and b % p == 0):
                            continue
                        assert n % gcd(a, V) == 0
                        assert m % gcd(b, W) == 0
                        good += 1
                    assert p * good >= (p - 2) * p**r
                    surviving += good
    return tested, surviving


def shifts():
    tested = 0
    for p in (2, 3, 5, 7, 11):
        for m in (0, 1, 2, 7, 31, 100):
            for r in sorted({0, m // 2, m}):
                for e, multiplier in product(range(4), range(1, 2 * p)):
                    if multiplier % p == 0:
                        continue
                    step_den = p ** (m + 1 + e)
                    Q = p ** (2 + e)
                    assert (Q * p**m) % (p * step_den) == 0
                    j = multiplier * p**e
                    for s in (0, 1, p - 1, p**r, p ** (r + 1) - 1):
                        k = s * pow(multiplier, -1, p ** (r + 1)) * p ** (m - r)
                        assert (j * k - s * (step_den // p ** (r + 1))) % step_den == 0
                        tested += 1
    return tested


def tied_markers():
    tested = 0
    for p in (2, 3, 5, 7, 11):
        for a, b in product(range(p), repeat=2):
            if not (a or b):
                continue
            solutions = [
                (x, y)
                for x, y in product(range(p), repeat=2)
                if (x or y) and (x * a + y * b) % p == 0
            ]
            assert len(solutions) == p - 1
            for x, y in solutions:
                for h, l in product(range(p), repeat=2):
                    shift = h * (x * a + y * b) // p
                    assert gcd(gcd(x, y), gcd(l + shift, p)) == 1
                    tested += 1
        for x, h, l in product(range(p), repeat=3):
            if l:
                assert (l + h * p * x) % p
                tested += 1
    return tested


def denominators():
    tested = 0
    for a, b in product(range(1, 16), repeat=2):
        if gcd(a, b) != 1:
            continue
        for x, y in product(range(16), repeat=2):
            for L in range(b, 51, b):
                if gcd(x, y, L) != 1:
                    continue
                assert gcd(a * x, a * y, b) == 1
                tested += 1
    return tested


if __name__ == "__main__":
    cases, lifts = branches()
    print(f"{cases} displacement tests and {lifts} valid prime lifts")
    print(f"{shifts()} shift congruences and {tied_markers()} tied markers")
    print(f"{denominators()} proportional denominator tests")
