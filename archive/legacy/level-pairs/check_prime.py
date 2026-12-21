"""Small exact tests for the level summation and the color exchange."""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Enable assertions.")


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def cross(x, y):
    a, b, c = x
    d, e, f = y
    return (b * f - c * e, c * d - a * f, a * e - b * d)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def levels():
    vectors = sorted(product(range(-5, 6), repeat=3), key=lambda v: max(map(abs, v)))
    count = 0
    for v in combinations(range(1, 11), 3):
        g, m = gcd(*v), lcm(*v)
        v0 = tuple(x // g for x in v)
        a = next(u for u in vectors if dot(v, u) == 0 and gcd(*u) == 1)
        w = next(y for y in vectors if cross(v0, y) == a)
        n = next(z for z in vectors if dot(z, a) == 1)
        for level in (-1, 2):
            assert dot(a, tuple(q * level for q in n)) == level
            line_points = [
                [
                    tuple(q * level + j * t + k * x for q, t, x in zip(n, w, v0))
                    for k in range(g)
                ]
                for j in range(m)
            ]
            for d in product(*(divisors(x) for x in v)):
                r = gcd(m, *(u * t for u, t in zip(a, d)))
                expected = F(0) if level % r else F(r, d[0] * d[1] * d[2])
                counts = [
                    sum(all(u % t == 0 for u, t in zip(p, d)) for p in line)
                    for line in line_points
                ]
                assert F(sum(counts), m * g) == expected
                if expected:
                    accepted = [j for j, c in enumerate(counts) if c]
                    step = m // len(accepted)
                    assert accepted == list(range(min(accepted), m, step))
                    assert len({counts[j] for j in accepted}) == 1
                count += 1
    print("Divisor-level tests", count)


def exchange():
    checked = failures = 0
    for p, q in ((2, 3), (3, 2), (2, 5), (5, 2)):
        m = p * p * q * q
        for b, c in ((p * q, 2 * p * q), (m, p * q * q), (m, m)):
            for level in (1, -1, p * q + 1):
                src, dst = p * level, q * level
                hist = 0
                for j, k in product(range(m), repeat=2):
                    target = (dst - b * j - c * k) % m
                    assert target % q == 0 and target % p != 0
                    hist += int(target % (q * q) == 0)
                assert hist in (0, m * m // q)
                for j, k in product(range(m), repeat=2):
                    source = (src - b * j - c * k) % m
                    assert source % p == 0 and source % q != 0
                    for forbidden in (
                        (q,),
                        (p,),
                        (p * q,),
                        (p * p, q * q),
                        (p * p, q),
                        (p, q * q),
                    ):

                        def f(n, ds=forbidden):
                            return int(all(n % d for d in ds))

                        def strip(n, prime=p):
                            assert n
                            while n % prime == 0:
                                n //= prime
                            return n

                        loss = f(strip(source)) - f(q * strip(source))
                        assert loss >= 0
                        if f(source):
                            assert f(q) + loss >= 1
                            failures += loss
                        checked += 1
    print("Prime exchanges", checked, "positive charged losses", failures)


if __name__ == "__main__":
    levels()
    exchange()
