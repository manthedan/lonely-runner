"""Finite tests of center weights and angle-dependent divisor selection."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, lcm


def multiplicities():
    """Check (3) and weight transfer with two simultaneous growth factors."""
    checked = changed = 0
    for old in product(range(4), repeat=3):
        T = sum(old) - max(old)
        if T == 0:
            continue
        for increments in product(range(5), repeat=3):
            new = [a + b for a, b in zip(old, increments)]
            T1 = sum(new) - max(new)
            Z = max(Fraction(sum(new), sum(old)), Fraction(T1, T))
            for a, b in zip(old, new):
                assert b <= Z * a + Z**2 * T
                if not a:
                    continue
                for W in range(T // 2 + 1, T + 1):
                    assert max(W, b) <= (Z + 2 * Z**2) * max(W, a)
                    checked += 1
                    changed += max(old) == a and max(new) != b
    return checked, changed


def hits(a, q, M):
    rows = {}
    for v in range(1, 27):
        n = (2 * a * v + q) // (2 * q)
        if M * abs(a * v - q * n) <= q:
            rows[v] = Fraction(n, v)
    return rows


def lifts():
    angles = tested = failures_without_units = 0
    for q in (43, 44):
        for a in range(q):
            projected = hits(a, q, 4)
            counts = Counter(projected.values())
            for D in range(2, 7):
                for d in range(D, 2 * D):
                    for j in range(d):
                        source = hits(a + q * j, d * q, 8 * D)
                        enlarged = hits(a + q * j, d * q, 2 * D)

                        enlarged_counts = Counter(enlarged.values())
                        for v, c in source.items():
                            cp = projected[v]
                            assert cp == d * c - j
                            if gcd(v, d) > 1:
                                failures_without_units += (
                                    counts[cp] > enlarged_counts[c]
                                )
                                continue
                            assert cp.denominator == c.denominator
                            assert counts[cp] <= enlarged_counts[c]
                            assert all(
                                enlarged[w] == c
                                for w in projected
                                if projected[w] == cp
                            )
                            tested += 1
                        angles += 1
    assert failures_without_units > 0
    return angles, tested, failures_without_units


def outside_part(m, w):
    a = m
    while (h := gcd(a, w)) != 1:
        a //= h
    return a


def maxprime(m):
    p = 1
    for i in range(2, m + 1):
        while m % i == 0:
            p = i
            m //= i
    return p


def choosing():
    """Exact comparison of the maximum in (5) with the sum over eligible pairs."""
    choices = instances = pairs = 0
    for data in (
        {x: x % 3 for x in range(1, 13)},
        {x: min(x % 7, 2) for x in range(3, 19)},
        {x: min(x % 11, 2) for x in range(7, 16)},
    ):
        counts = Counter(data.values())
        W = len(data) - max(counts.values())
        den = lcm(*counts.values())
        weight = {v: min(den, den * W // counts[c]) for v, c in data.items()}
        assert sum(weight.values()) <= 2 * den * W
        assert all(
            sum(weight[v] for v in data if data[v] != c) >= den * W for c in counts
        )
        cross = Counter()
        for x, y in product(data, repeat=2):
            if data[x] != data[y]:
                cross[x * y] += weight[x] * weight[y]
        assert sum(cross.values()) >= (den * W) ** 2

        for m in range(4, 130):
            P = maxprime(m)
            for T in range(2, min(25, m) + 1):
                ds = [d for d in range(1, T + 1) if P * d >= T and m % d == 0]
                masses = [sum(cross[w] for w in cross if gcd(d, w) == 1) for d in ds]
                eligible = 0
                for w, c in cross.items():
                    if outside_part(m, w) >= T:
                        assert any(gcd(w, d) == 1 for d in ds)
                        eligible += c
                        pairs += 1
                assert eligible <= sum(masses) <= len(ds) * max(masses)
                choices += len(ds)
                instances += 1
    return instances, choices, pairs


if __name__ == "__main__":
    assert __debug__
    print("multiplicities", *multiplicities())
    print("lifts", *lifts())
    print("choosing", *choosing())
