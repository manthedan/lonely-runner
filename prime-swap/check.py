"""Exact checks for the frequency interchange. Python 3.10+."""

from fractions import Fraction as F
from itertools import product
from math import prod


def blocks():
    elected = sites = 0
    for m in range(1, 75):
        for d in range(1, 3 * m + 1):
            winners = [v for v in range(m + 1, 2 * m + 1) if v % d == 0]
            assert bool(winners) == (d <= 2 * m)
            if winners:
                assert winners[0] == d * (m // d + 1)
                assert F(winners[0], m) <= 2
                elected += 1
    for p in (2, 3, 5, 7, 11, 29):
        a = F(1, p)
        c = (1 - a) / (1 + a)
        assert c * (1 + 2 * a / (1 - a)) == 1
        for j in range(-12, 13):
            # (6) from the local denominator and Haar valuations.
            e = max(-j, 0)
            above = 1 if e else (1 - a) * a**j
            raw = (1 - a) * a**e * (1 - a) ** (e > 0)
            assert raw * above / (1 - a * a) == c * a ** abs(j)
            # Jacobian of T_p from (7).
            assert a ** (2 * (j < 0) + abs(j + 1) - abs(j)) == a
            sites += 1
    return elected, sites


def local(p, z):
    # Rational specializations of Laurent identities, with z = zeta.
    # Work in x = r/w, removing the square root r from each entry.
    a = F(1, p)
    ratio = (1 - a / z) / (1 - a * z)
    diagonal = (1 - 2 * a + a * z) / (1 - a * z)
    other = (1 - z) * (1 - a) / (1 - a * z)

    def coeff(m):
        if not m:
            return diagonal
        return other * (a / z) ** max(-m, 0)

    def entry(j, k):
        # D_jk divided by r^|j-k|.
        common = min(abs(j), abs(k)) if j * k > 0 else 0
        return z**common * (diagonal if j == k else other)

    recurrence = entries = vectors = 0
    for m in range(-16, 17):
        lhs = (1 + a / z) * coeff(m) - coeff(m - 1) - a / z * coeff(m + 1)
        rhs = ratio * ((1 + a * z) * (m == 0) - z * (m == 1) - a * (m == -1))
        assert lhs == rhs
        recurrence += 1
    for j, k in product(range(-8, 9), repeat=2):
        basis = z ** (max(k, 0) - min(j, 0))
        assert entry(j, k) == basis * coeff(j - k) * a ** min(j - k, 0)
        # Both sides use the same removed power of r.
        left = z ** (j < 0) * entry(j + 1, k)
        right = z ** (k - 1 >= 0) * entry(j, k - 1)
        assert left == right
        assert (j + 1 == k) == (j == k - 1)
        entries += 1
    for j in range(-8, 9):
        # Sum the two tails outside [-9,9] exactly.
        image = F(0)
        for k in range(-10, 11):
            power = abs(j - k) + abs(k) - abs(j)
            assert power % 2 == 0
            factor = 1 if abs(k) < 10 else 1 / (1 - a)
            image += entry(j, k) * a ** (power // 2) * factor
        assert image == 1
        vectors += 1
    return recurrence, entries, vectors


def interchange():
    tests = [
        local(p, z)
        for p, z in product(
            (2, 3, 5, 7, 11), map(F, (1, -1, "2/3", "3/2", "-5/4", "-4/5"))
        )
    ]
    return tuple(map(sum, zip(*tests)))


def kernel():
    cutoff = 3
    primes = (2, 3, 5, 7, 11)
    choices = []
    tests = 0
    for p in primes:
        a = F(1, p)
        c = (1 - a) / (1 + a)
        scale = (1 + a) if p <= cutoff else 1
        by_type = []
        for diagonal in (False, True):
            if diagonal:
                numerator = ((1 - 2 * a) / c, a / c)
                coeff = [(1 - 2 * a) / c]
                coeff.extend(2 * (1 + a) * a**n for n in range(1, 13))
            else:
                numerator = (scale, -scale)
                coeff = [scale]
                coeff.extend(-scale * (1 - a) * a ** (n - 1) for n in range(1, 13))
            for n, weight in enumerate(coeff):
                lhs = weight - (a * coeff[n - 1] if n else 0)
                assert lhs == (numerator[n] if n < 2 else 0)
                assert abs(weight) <= scale
                tests += 1
            by_type.append(coeff)
        choices.append(by_type)
    total = 0
    cap = prod(1 + F(1, p) for p in primes if p <= cutoff)
    for types in product(range(2), repeat=len(primes)):
        values = [choice[t] for choice, t in zip(choices, types)]
        seen = set()
        for powers in product(range(4), repeat=len(primes)):
            d = prod(p**e for p, e in zip(primes, powers))
            assert d not in seen
            seen.add(d)
            coeff = prod(v[e] for v, e in zip(values, powers))
            assert abs(coeff) <= cap
            total += 1
    return tests, total


def signs():
    # Cyclic model of (19) with one coefficient, shift b and psi = delta_t.
    # Track the Fourier sum by multiplicities of the m-th roots of unity.
    tests = active = 0
    for m in (2, 3, 5, 7):
        freqs = list(product(range(m), repeat=2))
        for s, a, v, w, b, t in product(range(m), repeat=6):
            bins = [0] * m
            for tau, sigma in freqs:
                output = tau * (s - v) + sigma * v
                swapped = sigma * (a - w) + tau * w
                phase = swapped - output - (sigma - tau) * (b + t)
                bins[phase % m] += 1
            expected = (s == a) and ((s - v - w - b) % m == t)
            assert bins == ([m * m] + [0] * (m - 1) if expected else [m] * m)
            tests += 1
            active += expected
    return tests, active


if __name__ == "__main__":
    print("blocks", *blocks())
    print("interchange", *interchange())
    print("Euler coefficients", *kernel())
    print("Fourier signs", *signs())
