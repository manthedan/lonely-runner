"""Finite checks for the prime coloring, overlap and interval implications."""

from itertools import product
from math import gcd, lcm, prod


def split(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            n //= p
            out[p] = out.get(p, 0) + 1
        p += 1
    if n > 1:
        out[n] = 1
    return out


def color():
    checks = 0
    for red in product((False, True), repeat=4):
        primes = (2, 3, 5, 7)
        red = {p for p, r in zip(primes, red) if r}
        vals = [n for n in range(1, 50) if set(split(n)).issubset(primes)]
        bluepart = {
            n: prod(p**e for p, e in split(n).items() if p not in red) for n in vals
        }
        for b in vals:
            for c in vals:
                assert gcd(b, c) <= bluepart[b] * (c // bluepart[c])
                checks += 1
    print("color checks", checks)


def repeated():
    checks = 0
    for a, b, c in product(range(1, 31), repeat=3):
        n = a * b * c
        h = gcd(b * c, a * c, a * b)
        assert h * lcm(a, b, c) == n
        assert h <= prod(p ** (2 * (e // 2)) for p, e in split(n).items())
        checks += 1
    print("repeated-prime checks", checks)


def overlap():
    # Model a full four-dimensional binary input product. Every truth table
    # is determined by the common intersection of all its determining sets.
    bits = 4
    allmask = (1 << bits) - 1
    tests = []
    for omitted in range(allmask + 1):
        masks = []
        for i in range(bits):
            if (omitted >> i) & 1:
                masks.append(
                    (1 << i, sum(1 << j for j in range(16) if (j >> i) & 1 == 0))
                )
        tests.append(masks)
    count = 0
    for f in range(1 << 16):
        possible = [
            om
            for om, masks in enumerate(tests)
            if not any(mask & (f ^ (f >> step)) for step, mask in masks)
        ]
        union = 0
        for om in possible:
            union |= om
        assert union in possible
        count += len(possible)
    print("intersection tests", count)


def interval():
    gaps = blocks = 0
    n = 48
    for a in range(1, n + 1):
        for s in range(1, 2 * a + 1):
            k = (n - a) // s + 1
            for nu in range(1, n + 1):
                if a + k * s >= n + nu:
                    assert s >= nu
                gaps += 1
    for nu in range(1, n + 1):
        for beta in range(1, nu):
            for gamma in range(1, nu - beta):
                for ey in range(beta + 1):
                    for ez in range(gamma + 1):
                        assert ey + ez < nu
                        blocks += 1
    print("first crossings", gaps, "small blocks", blocks)


color()
repeated()
overlap()
interval()
