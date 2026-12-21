"""Exact finite identities for the action on centers and the prime product."""

from fractions import Fraction as Q
from itertools import product
from math import prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def weights(primes, tilt):
    for bits in product((0, 1), repeat=len(primes)):
        q = prod(p for p, b in zip(primes, bits) if b)
        yield q, prod((tilt if b else p) / (p + tilt) for p, b in zip(primes, bits))


def measure():
    """Push a uniform numerator through an independent random multiplier."""
    checks = 0
    for primes in ((2, 3, 5), (2, 5, 7), (3, 7, 11)):
        for tilt in (Q(1, 3), Q(2, 3), Q(3, 2)):
            laws = list(weights(primes, tilt))
            assert sum(w for _, w in laws) == 1
            for modulus in [*range(1, 41), prod(primes), prod(primes) * 2]:
                density = [Q(0)] * modulus
                for q, w in laws:
                    for n in range(modulus):
                        density[(n * q) % modulus] += w
                relevant = [p for p in primes if modulus % p == 0]
                for n, d in enumerate(density):
                    assert d == prod(
                        (1 + tilt * (n % p == 0)) / (1 + tilt / p) for p in relevant
                    )
                    checks += 1
                second = sum(x * x for x in density) / modulus
                assert second == prod(
                    1 + tilt * tilt * (p - 1) / (p + tilt) ** 2 for p in relevant
                )
                assert second <= prod(1 + tilt * tilt / p for p in primes)
    print(checks, "numerator densities")


def winner(labels, clock, n, v):
    a, b = clock
    return next((w for w in labels if (a * w * n) % (b * v) == 0), None)


def comparisons():
    losses = gains = tests = 0
    for mask in range(1, 256):
        labels = [w for w in range(1, 9) if (mask >> (w - 1)) & 1]
        for v in labels:
            for n in range(6 * v):
                if winner(labels, (1, 1), n, v) != v:
                    continue
                for q in (2, 3, 5, 6, 10, 15, 30):
                    new = winner(labels, (1, 1), q * n, v)
                    assert new <= v
                    losses += int(new != v)
                    for clock in ((1, 2), (3, 2), (2, 3), (2, 1)):
                        a, b = clock
                        old = winner(labels, clock, n, v)
                        other = winner(labels, clock, q * n, v)
                        if old is not None:
                            assert other <= old
                        if old is None or old != other:
                            gains += int(other is not None)
                        else:
                            original = a * old * n // (b * v)
                            assert a * other * q * n == b * v * (q * original)
                            assert (q * original % 49 == 0) == (original % 49 == 0)
                        tests += 1
    assert losses > 0 and gains > 0
    print(tests, "clock comparisons")
    print(losses, "anchor changes and", gains, "companion gains or replacements")


def increment(p, valuation):
    return p * (valuation > 0) - (valuation >= 0)


def centering():
    """The last atom includes the entire tail of the numerator valuation."""
    checks = 0
    for p in (2, 3, 5, 7, 11, 13, 29, 41, 101):
        for k in range(17):
            mass = p ** (k + 1)
            weights = [p ** (k - j) * (p - 1) for j in range(k + 1)] + [1]
            assert sum(weights) == mass
            first = second = 0
            for j, w in enumerate(weights):
                v = j - k
                a = increment(p, v)
                assert increment(p, v - 1) - a == (v == 0) - p * (v == 1)
                assert int(k == 0) <= (v == 0) + (j > 0)
                first += w * a
                second += w * a * a
                checks += 1
            assert first == 0 and second == p * (p - 1)
            assert second <= mass * p
    print(checks, "valuation increments")


if __name__ == "__main__":
    measure()
    comparisons()
    centering()
