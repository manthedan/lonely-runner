"""Exact diagnostics for sparse masks, one-sided level sums and chart recovery."""

from fractions import Fraction
from itertools import product
from math import gcd
from random import Random

if not __debug__:
    raise RuntimeError("Assertions required")


def valuation(n, p):
    if n == 0:
        return 10**6
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    return a


def winner(content, others, n):
    return all((v * n) % content for v in others if v < content)


def masks():
    count = losses = 0
    for p, power, m in product((2, 3, 5), range(4), (1, 7)):
        for base in (1, 2, 3, 7):
            c = base * p**power
            unit = c // p ** valuation(c, p)
            for others in ((1, c // p or c), (2, 3, 5), (7, c - 1 or c)):
                for e in range(valuation(c, p) + 1):
                    for n in range(c):
                        if not winner(c, others, n):
                            continue
                        for t in range(p):
                            y = p * n + m * p**e * t * unit
                            if not winner(c, others, y):
                                losses += 1
                                if e == 0:
                                    assert y % p == 0 and t == 0
                                elif e == 1 and (y // p) % p == 0:
                                    assert t == -n * pow(m * unit, -1, p) % p
                                elif e > 1 and n % p == 0:
                                    assert y % p**2 == 0
                                else:
                                    assert not winner(c, others, p * n)
                            count += 1
    assert count > losses > 0
    print(count, "source winners,", losses, "losses classified")


def one_sided():
    primes = (2, 3, 5, 7, 11, 13)
    common = 2 * 3 * 5 * 7 * 11 * 13
    count = 0
    for weights in product(range(3), repeat=len(primes)):
        active = [(p, w) for p, w in zip(primes, weights) if w]
        mass = sum(common // p for p, _ in active)
        mean = sum(w * common // p for p, w in active)
        total = 0
        for length in range(1, 512):
            discrepancy = common * sum(w for p, w in active if length % p == 0) - mean
            total += max(0, discrepancy)
            assert total**2 <= 3 * 2**2 * length**2 * common * mass
            count += 1
    print(count, "one-sided discrepancies")


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def minors(B):
    return tuple(det(B[(i + 1) % 3], B[(i + 2) % 3]) for i in range(3))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def volume(columns):
    return dot(minors(columns), [c[2] for c in columns])


def cramer():
    rng = Random(620019)
    checked = nonunit = 0
    while checked < 5000:
        I = rng.randrange(2, 6)
        J = rng.randrange(6, 16)
        N = rng.randrange(2, 8)
        denominator = 97
        shift = (rng.randrange(denominator), rng.randrange(denominator))

        def candidate(I=I, J=J, N=N, shift=shift, denominator=denominator):
            for _ in range(100):
                x = rng.randrange(-I, I + 1)
                y = rng.randrange(-J, J + 1)
                if x == y == 0:
                    continue
                u = dot((x, y), shift)
                z = (u + denominator // 2) // denominator
                if N * abs(u - denominator * z) <= denominator:
                    return (x, y, z)
            return (0, 0, 0)

        U = [candidate() for _ in range(3)]
        h = volume(U)
        if h == 0 or not all(minors(U)):
            continue
        d = gcd(*minors(U))
        assert h % d == 0 and abs(h) * N <= 6 * I * J
        row = candidate()
        replacement = [volume(U[:i] + [row] + U[i + 1 :]) for i in range(3)]
        assert max(map(abs, replacement)) * N <= 6 * I * J
        numerators = [Fraction(r, h) for r in replacement]
        assert tuple(dot(numerators, s) for s in zip(*U)) == row

        def phase_error(b, N=N, shift=shift, denominator=denominator):
            return N * Fraction(dot(b[:2], shift) - denominator * b[2], denominator)

        assert dot(numerators, map(phase_error, U)) == phase_error(row)
        for m in (1, 2, 3, 7):
            z = sum(r * (u[2] % (m * abs(h))) for r, u in zip(replacement, U))
            assert z % h == 0 and (z // h - row[2]) % m == 0
        checked += 1
        nonunit += abs(h) > 1

    assert nonunit
    print(checked, "Cramer reconstructions,", nonunit, "nonunit determinants")


if __name__ == "__main__":
    masks()
    one_sided()
    cramer()
