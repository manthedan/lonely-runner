"""Finite divisor and harmonic tests for comparable projected directions."""

from collections import Counter
from fractions import Fraction
from itertools import pairwise, product
from math import gcd, isqrt, lcm, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def suitable(a, h):
    prev = 1
    for d in range(2, a + 1):
        if a % d == 0:
            if d > 2 * prev:
                break
            prev = d
            if d >= h:
                return True
    return prev >= h


def divisor_choices():
    families = [[3, 5, 7], [11, 13, 17, 19], [23, 29, 31, 37]]
    b = 8
    choices = [b * prod(ps) for ps in product(*families)]
    assert all(suitable(d, d) for d in choices)
    norm = lcm(*choices)
    first = sum(Fraction(1, d) for d in choices)
    second = sum(Fraction(1, lcm(d, e)) for d, e in product(choices, repeat=2))
    f = g = Fraction(1, b)
    for group in families:
        s = sum(Fraction(1, p) for p in group)
        f *= s
        g *= s + s * s - sum(Fraction(1, p * p) for p in group)
    assert (f, g) == (first, second)
    total = 0
    for a in range(1, 2001):
        divisors = [d for d in range(1, a + 1) if a % d == 0]
        for h in [2, 3, 5, 8, 13, 21, a]:
            reference = divisors[-1] >= h and all(
                d >= h or q <= 2 * d for d, q in pairwise(divisors)
            )
            assert suitable(a, h) == reference
            if reference:
                for run in range(4, 4 * h + 1):
                    assert any(run <= 4 * d <= 2 * run for d in divisors)
                    total += 1
    assert (norm * first).denominator == 1
    assert (norm * second).denominator == 1
    return len(choices), len(choices) ** 2, total


def sample(m, h):
    n = 2 * m**2
    limit = h**2
    t = n // (100 * limit)
    dilations = [a for a in range(t, 2 * t) if suitable(a, h)]
    assert dilations
    primes = [
        p
        for p in range((h + 1) // 2, h + 1)
        if all(p % q for q in range(2, isqrt(p) + 1))
    ]
    assert min(primes) > 2
    q = prod(primes) << (3 * limit - 1).bit_length()
    base = 1 << (m**6 - 1).bit_length()
    odd = isqrt(2 * base**2)
    odd += 1 - odd % 2
    labels = {}
    counts = Counter()
    groups = []
    omitted = shared = 0
    for i, j in product(range(1 - m, m), repeat=2):
        w = base * i + odd * j
        if w <= 0 or gcd(i, j) != 1:
            continue
        r = (m - 1) // max(abs(i), abs(j))
        u = Fraction(limit * w, base * m)
        assert r * u <= 3 * limit
        values = {}
        if u >= 1:
            options = [p for p in primes if w % p]
            d = 1
            if u >= h and 2 * len(options) >= len(primes):
                d = min(options, key=lambda p: counts[p])
                counts[d] += 1
            while 2 * d <= u:
                d *= 2
            assert q % d == 0
            values[1] = q * w // d
        elif h * u >= 1:
            values = {
                div: q * w * div for div in range(1, 2 * h + 1) if 1 <= div * u <= 2
            }
            assert values
        else:
            omitted += 1
        for div, v in values.items():
            assert v not in labels
            assert q * base * m <= limit * v <= 2 * q * base * m
            labels[v] = w, div
        shared += len(values) * (len(values) - 1)
        groups.append((w, r, values))
    assert len(labels) <= n
    assert max(labels) <= 2 * min(labels)

    arr = sorted(labels)
    pairs = 0
    for idx, v in enumerate(arr):
        for jump in [1, 7, 30]:
            z = arr[(idx + jump) % len(arr)]
            w, d = labels[v]
            ww, dd = labels[z]
            if w != ww:
                assert gcd(w, ww) <= n
                assert (q * d * dd * gcd(w, ww)) % gcd(v, z) == 0
                assert (max(v, z) // gcd(v, z)) ** 3 > n**4
                pairs += 1

    removed = set(arr[::137])
    seen = {}
    terms = retained = alternate = 0
    for w, r, values in groups:
        drop = not values or bool(removed.intersection(values.values()))
        for j, a in product(range(1, r + 1), dilations):
            f = q * a * j * w
            assert seen.setdefault(f, w) == w
            terms += 1
            if drop:
                continue
            div = next(d for d in values if a % d == 0)
            v = values[div]
            assert v not in removed and f % v == 0
            assert 1 <= f // v < n // 3
            retained += 1
            alternate += div > 1
    return len(labels), omitted, shared, pairs, terms, retained, alternate


if __name__ == "__main__":
    print("Prime choices, second moment pairs, divisor intervals", divisor_choices())
    stats = [sample(104, 5), sample(152, 7)]
    print(
        "Labels, omitted directions, shared and cross pairs, terms, kept, alternatives",
        tuple(map(sum, zip(*stats))),
    )
