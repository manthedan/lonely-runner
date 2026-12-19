"""Exact rational bounds for two unrestricted prime powers."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, pairwise
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

PRIMES = (2, 3, 5, 7, 11, 13, 17)
HEIGHT = 128
TARGET = F(189, 250)


def prime(n):
    return n >= 2 and all(n % i for i in range(2, n))


def mobius(n):
    sign = 1
    for i in range(2, n + 1):
        if n % i == 0:
            n //= i
            if n % i == 0:
                return 0
            sign *= -1
    assert n == 1
    return sign


def parameters(p, q):
    if (p, q) == (2, 3):
        return 30, 43, F(1)
    if (p, q) == (2, 5):
        return 27, 41, F(1)
    if p == 2:
        return 23 if q < 13 else 22, 0, F(1)
    if p == 3:
        return 21 if q == 5 else 20 if q == 7 else 19, 0, F(1)
    if p == 5:
        return 19, 0, F(1)
    return 18, 0, F(15, 16)


def test_weights(p, q):
    """Return the demand and jumps of the combined weight divided by c."""
    T, ell, scale = parameters(p, q)
    c = F((p - 1) * (q - 1), p * q)
    if ell:
        assert prime(ell) and ell > T and ell > q and ell > 31
    cut = sorted(
        {F(T, j) for j in range(1, T + 1)} | {F(j, 2) for j in range(2, 2 * T + 1)}
    )
    jumps = defaultdict(F)
    demand = F(0)
    for a, b in pairwise(cut):
        t = (a + b) / 2
        base = (
            max(
                F(0),
                sum(
                    (
                        F(mobius(d), d)
                        for d in range(1, 1 + T // t)
                        if gcd(d, p * q) == 1
                    ),
                    F(0),
                ),
            )
            * scale
        )
        k = min(15, int(t))
        gain = 0
        if ell and 2 * t > ell:
            assert k == 15
            gain = (ell - 1) // 2 - k
            jumps[a / ell] += base * gain / ell
            jumps[b / ell] -= base * gain / ell
        jumps[a] += base
        jumps[b] -= base
        demand += c * base * (k + gain) * (1 / a - 1 / b)
    assert sum(jumps.values()) == 0
    return c, demand, sorted((x, z) for x, z in jumps.items() if z)


def check_tail(c, jumps):
    # Between consecutive knots the nonnegative weight divided by t decreases.
    variation = 2 * sum(z / x for x, z in jumps if z > 0)
    integral = value = F(0)
    for (a, step), (b, _) in pairwise(jumps):
        value += step
        assert value >= 0
        width = (b - a) / 8
        for j in range(8):
            x = a + j * width
            integral += value * width * (1 / x + 1 / (x + width)) / 2
    upper = c * integral + 2 * variation / HEIGHT
    assert upper < 1, upper
    return upper


def check_low(p, q, jumps):
    limit = int(HEIGHT * jumps[-1][0])
    scale = lcm(*(z.denominator for _, z in jumps)) * lcm(*range(1, limit + 1))
    changes = defaultdict(int)
    for x, z in jumps:
        num = z.numerator * (scale // z.denominator)
        for r in range(1, int(HEIGHT * x) + 1):
            if gcd(r, p * q) == 1:
                assert num % r == 0
                changes[r / x] -= num // r
    value = 0
    for y in sorted(changes):
        assert 0 < y <= HEIGHT
        value += changes[y]
        assert 0 <= value <= scale, (p, q, y, F(value, scale))
    return len(changes)


def main():
    assert PRIMES == tuple(p for p in range(2, 19) if prime(p))
    assert F(801, 1000) * F(18, 19) > TARGET
    minimum = F(1)
    maximum = F(0)
    regions = 0
    pairs = list(combinations(PRIMES, 2))
    for p, q in pairs:
        c, demand, jumps = test_weights(p, q)
        assert demand > TARGET, (p, q, demand)
        regions += check_low(p, q, jumps)
        maximum = max(maximum, check_tail(c, jumps))
        minimum = min(minimum, demand)
    print("Prime pairs and distinct breakpoints", len(pairs), regions)
    print("Minimum demand", minimum)
    print("Largest tail bound in millionths, rounded up", -(-maximum * 10**6 // 1))


if __name__ == "__main__":
    main()
