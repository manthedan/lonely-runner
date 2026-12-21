"""Finite checks of divisibility, key multiplicities and pair projections."""

from collections import Counter, defaultdict
from itertools import permutations
from math import gcd
from pathlib import Path
from runpy import run_path

sample = run_path(str(Path(__file__).with_name("check_rows.py")))["sample"]


def divisors(n):
    return [d for d in range(1, abs(n) + 1) if n % d == 0]


def groups(records):
    by_key = defaultdict(set)
    settings = defaultdict(list)
    for x, y, z, a, b, c in records:
        d = gcd(b, c)
        assert x % d == 0
        B, C = b // d, c // d
        Q = x // d
        assert (B * y + C * z) % Q == 0 and gcd(B, C) == 1
        assert z % gcd(B, Q) == 0 and y % gcd(C, Q) == 0
        for T in divisors(B):
            by_key[x, d, T * y % Q].add((T, y))
            for F in divisors(B // T):
                for E in divisors(C):
                    settings[x, d, y, T, F, E].append((z, B // (T * F), C // E))
    return by_key, settings


def key_test(by_key):
    total = 0
    records = set()
    d_big = 0
    for (x, d, k), choices in by_key.items():
        Q = x // d
        for (T, y), (U, z) in permutations(choices, 2):
            assert y != z and (T * y - U * z) % Q == 0
            a = (T * y - U * z) // Q
            assert a and a * x == d * T * y - d * U * z
            inv = (x, y, z, a, d * T, -d * U, d)
            assert inv not in records
            records.add(inv)
            total += 1
            d_big += int(d > 1)
    assert d_big > 0
    print("keys", len(by_key), "ordered collisions", total, "with d>1", d_big)


def project_test(by_key, settings):
    slopes = defaultdict(set)
    lifts = defaultdict(set)
    inversions = Counter()
    g_big = 0
    count = 0
    for (x, d, y, T, F, E), options in settings.items():
        Q = x // d
        k = T * y % Q
        g = gcd(E, Q)
        for (z, R, S), (w, U, V) in permutations(options, 2):
            assert z != w
            P, W = g * S * U, g * V * R
            assert (P * z - W * w) % Q == 0
            assert gcd(P, W) == g * gcd(R, U) * gcd(S, V)
            slopes[x, d, z, w].add((P, W))
            guess = (x, d, z, w, P, W, g, R, S, U, V, F, E)
            assert (F * R * k + E * S * z) % Q == 0
            lifts[guess].add(k)
            inversions[guess, k] += 1
            count += 1
            g_big += int(g > 1)
    for guess, ks in lifts.items():
        x, d, z, w, P, W, g, R, S, U, V, F, E = guess
        assert len(ks) <= gcd(F * R, x // d)
        for k in ks:
            assert inversions[guess, k] <= len(by_key[x, d, k])
    spacing = 0
    for (x, d, z, w), options in slopes.items():
        Q = x // d
        m = Q // gcd(Q, z)
        for (P, W), (B, C) in permutations(options, 2):
            det = P * C - W * B
            assert det % m == 0
            if det:
                spacing += 1
                assert abs(det) >= m
    assert g_big and spacing
    print("setting pairs", count, "with g>1", g_big, "spacing comparisons", spacing)


if __name__ == "__main__":
    keys, parts = groups(sample(10))
    key_test(keys)
    project_test(keys, parts)
