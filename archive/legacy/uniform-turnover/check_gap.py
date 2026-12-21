"""Exact finite checks for the product bound and the dyadic averaging proof."""

from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt, lcm


def primes(n):
    return [
        p
        for p in range(2, n + 1)
        if n % p == 0 and all(p % q for q in range(2, isqrt(p) + 1))
    ]


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def table(v, a, f):
    """Mean mask after fixing all valuations at the primes dividing a."""
    outer = v
    while (d := gcd(outer, a)) > 1:
        outer //= d
    means = {
        d: Q(sum(f(d * gcd(j, outer)) for j in range(outer)), outer)
        for d in divisors(a)
    }
    alpha = Q(sum(f(gcd(j, v)) for j in range(v)), v)
    cost = Q(1)
    for p in primes(a):
        cost *= 1 + Q(1, p * (p - 1))
    assert sum(means[gcd(j, a)] for j in range(a)) <= a * alpha * cost
    return means


def local_product(v, w):
    g = gcd(v, w)
    a, b = v // g, w // g
    modulus = lcm(v, w)
    common = [p for p in primes(g) if a % p and b % p]
    factors = []
    for n in range(modulus):
        factor = Q(1)
        for p in common:
            if n % p == 0:
                factor *= Q(p, p - 1) ** 2
        factors.append(factor)
    samples = 0
    for cutoff in (1, 2, 3):

        def f(d, cutoff=cutoff):
            return d <= cutoff

        def h(d, cutoff=cutoff):
            return d <= 2 * cutoff and d % 3 != 0

        F = table(v, a, f)
        G = table(w, b, h)
        entries, survivors = [0] * modulus, [0] * modulus
        for j, k in product(range(v), range(w)):
            n = (a * k - b * j) % modulus
            entries[n] += 1
            survivors[n] += f(gcd(j, v)) and h(gcd(k, w))
        for n in range(modulus):
            assert entries[n] == g
            assert Q(survivors[n], g) <= F[gcd(n, a)] * G[gcd(n, b)] * factors[n]
            samples += 1
    return samples


def window(values):
    prefix = [0]
    for x in values * 4:
        prefix.append(prefix[-1] + x)

    def sum_window(t, a, b):
        return prefix[t + b] - prefix[t + a]

    return sum_window


def dyadic(speeds):
    """Half-open cell sums for the same scaled interval inclusions as in §2."""
    N = 16
    period = N * lcm(*speeds)
    tests = 0
    for j in range(2, 6):
        fast = [v for v in speeds if v >= 2**j]
        if not fast:
            continue

        def expanded(factor, fast=fast):
            counts = [0] * period
            for v in fast:
                radius = factor * period // (N * v)
                for k in range(v):
                    q = v // gcd(k, v)
                    if any(w < v and w % q == 0 for w in speeds):
                        continue
                    center = k * (period // v)
                    for cell in range(center - radius, center + radius):
                        counts[cell % period] += 1
            return window(counts)

        Y = expanded(1)
        h = 2 * period // (N * (2**j))
        for F in (2, 4, 8):
            P = expanded(F)
            Q1 = expanded(max(F // 4, 1))
            width = F * h
            for t in range(period):
                s = Y(t, width, 2 * width)
                assert s * F <= P(t, 0, 3 * width)
                if F >= 4:
                    assert s * (F // 4) >= Q1(t, 5 * width // 4, 7 * width // 4)
                assert Y(t, 2 * width, 4 * width) == (
                    Y((t + width) % period, width, 2 * width)
                    + Y((t + 2 * width) % period, width, 2 * width)
                )
                tests += 1
    return tests


def thinning():
    N = 17
    weights = [Q(1, 3), Q(1), Q(3, 7), Q(4, 5), Q(1, 4), Q(0)]
    speeds = [1, 3, 5, 11, 17, 97]
    trials = 0
    for L in range(1, 101):
        x = [Q(2, N) * min(Q(v, L), 1) for v in speeds]
        mean = sum(w * a for w, a in zip(weights, x))
        first = second = 0
        for bits in product((0, 1), repeat=len(x)):
            prob = Q(1)
            s = 0
            for bit, w, a in zip(bits, weights, x):
                prob *= w if bit else 1 - w
                s += a * bit
            first += prob * s
            second += prob * s * s
        assert mean == first
        assert second <= mean**2 + 2 * mean / N
        tail = Q(2, N) * sum(w for w, v in zip(weights, speeds) if v >= L)
        nxt = Q(2, N) * sum(w * min(Q(v, 2 * L), 1) for w, v in zip(weights, speeds))
        assert nxt <= (mean + tail) / 2
        trials += 1
    return trials


def main():
    ordinary = range(1, 27)
    powers = (12, 16, 24, 27, 32, 36, 45, 48, 60, 72, 96, 120)
    samples = sum(
        local_product(v, w)
        for dims in (ordinary, powers)
        for v, w in product(dims, repeat=2)
    )
    windows = sum(
        dyadic(speeds)
        for speeds in (
            (1, 2, 3, 4, 5, 6, 8, 12, 16, 24, 32, 48),
            (3, 4, 8, 12, 16, 24, 32, 48),
            (1, 5, 6, 8, 10, 12, 15, 24, 30, 32),
        )
    )
    print("product bound residue tests", samples)
    print("two-scale averaging tests", windows)
    print("random sublist moments and dyadic tail bounds", thinning())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
