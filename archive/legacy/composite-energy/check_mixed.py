"""Exact checks for the two-list reciprocal order estimate."""

from collections import defaultdict
from fractions import Fraction
from math import gcd


def divisor_weight(n):
    """tau(n^2) / n."""
    remaining = n
    count = 1
    for p in range(2, n + 1):
        if remaining == 1:
            break
        e = 0
        while remaining % p == 0:
            remaining //= p
            e += 1
        count *= 2 * e + 1
    return Fraction(count, n)


def order_bands():
    """Check (2) on the whole torsion circle for bounded cutoffs."""
    bands = points = terms = 0
    for ratio in range(2, 10):
        harmonic = sum(Fraction(1, j) for j in range(1, ratio + 1))
        for twice_cutoff in range(1, 45 // ratio + 1):
            points_in_band = [
                Fraction(a, b)
                for b in range(twice_cutoff // 2 + 1, ratio * twice_cutoff // 2 + 1)
                for a in range(b)
                if gcd(a, b) == 1
            ]
            kernel = defaultdict(Fraction)
            for u in points_in_band:
                for v in points_in_band:
                    kernel[(u + v) % 1] += Fraction(1, u.denominator * v.denominator)
                    terms += 1
            for x, weight in kernel.items():
                # For integer R, decompose U<b<=RU into at most R blocks
                # [k n,(k+1)n) with n=floor(U)+1 and k=1,...,R.
                assert weight <= harmonic * divisor_weight(x.denominator)
                points += 1
            bands += 1
    return bands, points, terms


def prime_powers():
    """Compute the exact local convolution and the omitted infinite tail."""
    tests = levels = 0
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        n = p
        while n <= 256:
            orders = [n // gcd(n, t) for t in range(n)]
            last = Fraction(1)
            for d in sorted(set(orders)):
                raw = divisor_weight(d)
                modified = min(Fraction(1), raw)
                assert modified <= last
                assert raw == modified or (p == 2 and d in (2, 4))
                assert 2 * raw <= 3 * modified
                last = modified
                levels += 1
            for w, d in enumerate(orders):
                total = sum(
                    Fraction(1, e * orders[(w - t) % n]) for t, e in enumerate(orders)
                )
                full = total + Fraction(1, p * n)
                j = 0
                while p**j < d:
                    j += 1
                assert full == Fraction(p + 2 * j * (p - 1) + 1, p * d)
                if d > 1:
                    assert full <= divisor_weight(d)
                tests += 1
            n *= p
    return tests, levels


def end_ranges():
    """Test both extremes on sets of every size, with cardinality-free weights."""
    tests = 0
    for n in range(2, 81):
        orders = [n // gcd(n, t) for t in range(n)]
        for f in (
            [int(x == 0) for x in range(n)],
            [int(x % 3 == 0) for x in range(n)],
            [(x**2 + 5 * x + 1) % 7 for x in range(n)],
        ):
            a2 = sum(f) ** 2
            b = sum(x * x for x in f)
            # Sort by n times the convolution. Every prefix maximizes
            # the full sum for its cardinality inside this finite group.
            totals = [
                sum(w * (n // orders[(y - x) % n]) for x, w in enumerate(f))
                for y in range(n)
            ]
            prefix = defaultdict(int)
            for s, y in enumerate(
                sorted(range(n), key=totals.__getitem__, reverse=True), 1
            ):
                for x, w in enumerate(f):
                    d = orders[(y - x) % n]
                    prefix[d] += w * (n // d)
                low = sum(v for d, v in prefix.items() if d * d * a2 <= s * b)
                high = sum(v for d, v in prefix.items() if d * d * b > s * a2)
                assert low * low <= n * n * s * b
                assert high * high <= n * n * s * b
                tests += 1
    return tests


if __name__ == "__main__":
    print("Bands, distinct outputs and terms", *order_bands())
    print("Prime-power outputs and modified levels", *prime_powers())
    print("Pairs of end ranges", end_ranges())
