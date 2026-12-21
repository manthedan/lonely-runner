"""Integral projection, content, residual factors and auxiliary primes."""

from collections import Counter
from itertools import combinations
from math import gcd

primes = (2, 3, 5, 7, 11)
counts = Counter()


def run(x, y, d, U, F):
    J = gcd(d, x)
    D = d // J
    choices = []
    for A in range(1, 7):
        for B in range(1, 7):
            m = U * A * x + F * B * y
            if m % d:
                continue
            for S in range(1, 5):
                if m % (d * S) or gcd(U * A, F * B, d * S) > 1:
                    continue
                z = m // (d * S)
                if z in (x, y):
                    continue
                w = 1 + (A + B + S) % 5
                choices.append((A, B, S, z, w))
    if len(choices) < 2:
        return
    ordered = Counter()
    for A, B, S, z, w in choices:
        for p in primes:
            if d * B % p:
                ordered[p] += w * w
    for left, right in combinations(choices, 2):
        A, B, S, z, w = left
        a, b, s, Z, v = right
        K = A * b - a * B
        for p in primes:
            if K % p == 0 and d * B * b % p:
                ordered[p] += 2 * w * v
        if not K:
            counts["proportional"] += 1
            assert gcd(U * A, F * B) * a == gcd(U * a, F * b) * A
            continue
        assert U * K % D == 0
        X, Y, W = U * K // D, -J * b * S, J * B * s
        assert X * x + Y * z + W * Z == 0
        h = gcd(X, Y, W)
        assert (J * gcd(B, b) * gcd(S, s) * gcd(b, s) * gcd(B, S)) % h == 0
        assert (Y // h) % (S // gcd(S, h)) == 0
        assert (W // h) % (s // gcd(s, h)) == 0
        counts["pairs"] += 1
        counts["content>1"] += h > 1
        counts["J>1"] += J > 1
        counts["U loss"] += gcd(U, D) > 1

        # Check every forced divisor before and after removal of the content.
        for p in primes:
            if K % p == 0 and d % p:
                factor = U * p // gcd(U, D)
                assert X % factor == 0
                assert (X // h) % (factor // gcd(h, factor)) == 0
                counts["forced"] += 1
                counts["repeated prime"] += U % p == 0
    for p in primes:
        residues = Counter()
        for A, B, S, z, w in choices:
            if d * B % p:
                residues[(A * pow(B, -1, p)) % p] += w
        assert ordered[p] == sum(u * u for u in residues.values())
        assert p * ordered[p] >= sum(residues.values()) ** 2
        counts["residue sums"] += 1


for x in range(1, 13):
    for y in range(1, 14):
        if x == y:
            continue
        for d in (2, 3, 4, 6, 10):
            for U in (1, 2, 3):
                for F in (1, 2, 3):
                    run(x, y, d, U, F)
assert len(counts) == 8 and min(counts.values()) > 0
for k, n in sorted(counts.items()):
    print(k, n)
