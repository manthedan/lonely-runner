"""Finite checks of auxiliary identities in the two-structural-label audit."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm, prod
from random import Random


def bezout(a, b):
    if b == 0:
        return (1 if a > 0 else -1, 0)
    r, s = bezout(b, a % b)
    return s, r - (a // b) * s


def layer_cases():
    cases = 0
    for a, b in product(range(-5, 6), repeat=2):
        if not a * b or gcd(a, b) != 1:
            continue
        u, v = bezout(a, b)
        assert a * u + b * v == 1
        for modulus in (2, 3, 4, 6, 8, 9):
            images = set()
            for x, y in product(range(modulus), repeat=2):
                z = (b * x - a * y) % modulus
                t = (u * x + v * y) % modulus
                assert ((v * z + a * t) % modulus, (-u * z + b * t) % modulus) == (x, y)
                images.add((z, t))
                for h in range(modulus):
                    assert (b * (x + a * h) - a * (y + b * h)) % modulus == z
                    assert (u * (x + a * h) + v * (y + b * h)) % modulus == (
                        t + h
                    ) % modulus
                    cases += 1
            assert len(images) == modulus**2
    return cases


def exceptional_rows():
    cases = 0
    for p in (2, 3, 5, 7, 11, 13):
        for a, b in product(range(p), repeat=2):
            if a == b == 0:
                continue
            bad = sum(j == 0 or (a * j + b) % p == 0 for j in range(p))
            assert bad <= 2
            zeros = sum(
                (a * x + b * y) % p == 0 for x, y in product(range(p), repeat=2)
            )
            assert zeros == p
            assert (zeros - 1) * p <= 2 * (p * p - 1)
            cases += p * p
    return cases


def pair_cases():
    """Lengths are computed at the exact mesh 1/(N*lcm(x,y))."""
    cases = 0
    K = 3
    for n in (13, 29, 61):
        for x, y in product(range(1, 32), repeat=2):
            g = gcd(x, y)
            a, b = x // g, y // g
            H = max(a, b)
            den = n * lcm(x, y)
            r = K * (a + b) // n + 1
            for l, h, j, k in (
                (-K, K, -K, K),
                (-3, -2, 1, 3),
                (-2, 1, -1, 2),
                (0, 2, 0, 0),
            ):
                raw = distinct = 0
                for z in range(-r, r + 1):
                    m = max(0, min(h * b, n * z + k * a) - max(l * b, n * z + j * a))
                    raw += m * g
                    if z != 0:
                        distinct += m * g
                assert distinct * n * n <= 4 * K * K * den
                assert (raw - distinct) * n * H <= 2 * K * den
                assert abs(raw * n * n - den * (h - l) * (k - j)) * H <= 4 * K * n * den
                cases += 1
    return cases


def elections():
    cases = 0
    rng = Random(673)
    for _ in range(36):
        S = [v for v in range(1, 34) if rng.randrange(3)]
        for J in (1, 3, 7, 100):
            for v in S:
                divisors = {v // gcd(v, u) for u in S if u < v and v // gcd(v, u) <= J}
                for n in range(-v, v + 1):
                    direct = int(
                        not any(
                            (n * u) % v == 0 for u in S if u < v and v // gcd(v, u) <= J
                        )
                    )
                    at_n = {q for q in divisors if n % q == 0}
                    assert direct == prod(1 - int(n % q == 0) for q in divisors)
                    total = 0
                    t = Fraction(37 * n + 1 + (n % 3), 37 * v)
                    e = 37 * (v * t - n)
                    assert 1 <= e <= 3
                    for s in range(len(at_n) + 1):
                        for subset in combinations(at_n, s):
                            q = lcm(*subset)
                            assert v % q == n % q == 0
                            assert 37 * ((v // q) * t - (n // q)) == e / q
                            total += (-1) ** s
                    assert total == direct
                    cases += 1
    return cases


def thinning():
    cases = 0
    for a, b in product(range(1, 6), repeat=2):
        for i, j in product(range(a), range(b)):
            # Separate coins even when a label occurs in both active lists.
            success = sum(
                left.bit_count() == 1
                and left & (1 << i) != 0
                and right.bit_count() == 1
                and right & (1 << j) != 0
                for left, right in product(range(1 << a), range(1 << b))
            )
            assert success == 1
            cases += 1 << (a + b)
    return cases


if __name__ == "__main__":
    for f in (layer_cases, exceptional_rows, pair_cases, elections, thinning):
        print(f.__name__, f())
