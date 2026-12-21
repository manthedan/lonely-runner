"""Finite checks for recording and replacing hit patterns."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm


def keep(v, n, labels):
    return all((n * w) % v for w in labels if w < v)


def check_records():
    """Count selected pairs by all small records and compare individually."""
    modulus = 53
    bucket = (5, 7)
    second = (11, 13, 17, 19)
    family = [p * r * s for p in bucket for r, s in combinations(second, 2)]
    active = sorted(set(bucket + second))
    labels = (1, 2, 3, 5, 7, 11, 13, 15, 17, 21, 22, 35, 195)
    trials = changes = repeats = 0
    # t=a/modulus, |vt-n|<1/2, with different errors per speed
    for a, q in product(range(-105, 106), family):
        rows = {}
        for p in active:
            if q % p:
                continue
            ps = bucket if p in bucket else second
            b = q // p
            for v in labels:
                m = (v * b * a + modulus // 2) // modulus
                x = v * b * a - m * modulus
                if abs(x) * min(ps) > 25 or not keep(v, m, labels):
                    continue
                indices = [j for j, p2 in enumerate(ps) if b % p2]
                selected = [
                    j
                    for j in indices
                    if -12 + v % 11 <= ps[j] * x <= 25 - v % 7
                    and all(b % r or m % r for r in active if r < ps[j])
                ]
                # The code needs only the two endpoints.
                if selected:
                    assert selected == [
                        j for j in indices if selected[0] <= j <= selected[-1]
                    ]
                    if ps.index(p) in selected:
                        assert v not in rows
                        rows[v] = p * m
        for v in labels:
            trials += 1
            n = (v * q * a + modulus // 2) // modulus
            y = v * q * a - n * modulus
            actual = -12 + v % 11 <= y <= 25 - v % 7
            if v in rows:
                assert n == rows[v] and actual and gcd(n, q) > 1
                r = min(p for p in active if not q % p and not n % p)
                assert keep(v, n // r, labels)
                changes += not keep(v, n, labels)
            if actual and gcd(n, q) > 1 and keep(v, n, labels):
                assert v in rows
                repeats += sum(not q % p and not n % p for p in active) > 1
    assert changes and repeats
    print(f"{trials:,} label tests, {changes:,} switches, {repeats:,} repeated primes")


def check_bessel():
    """Exhaust small electorates, use their common periods directly."""
    labels = (1, 2, 3, 4, 5, 6, 10, 12, 15, 30)
    primes = (2, 3, 5)
    length = lcm(*labels, *primes)
    trials = 0
    for size in range(1, len(labels) + 1):
        for speeds in combinations(labels, size):
            total = Fraction()
            masks = [[keep(v, n, speeds) for n in range(length)] for v in speeds]
            for p in primes:
                lost = sum(
                    row[n] - row[p * n % length] for row in masks for n in range(length)
                )
                cross = sum(
                    row[n] * (1 - p * (n % p == 0))
                    for row in masks
                    for n in range(length)
                )
                assert cross == lost >= 0
                total += p * Fraction(lost, length * size * p) ** 2
            assert total <= 1
            trials += 1
    print(f"{trials:,} exact Bessel bounds")


def check_thinning():
    labels = (1, 2, 3, 4, 5, 6, 10)
    trials = 0
    for a, sign, z in product(range(61), (1, -1), (Fraction(1, 3), Fraction(3, 5))):
        pairs = [(v, (sign * v * a) % 61) for v in labels if (sign * v * a) % 61 <= 16]
        value = Fraction()
        for size in range(len(labels) + 1):
            for speeds in combinations(labels, size):
                raw = [v for v, y in pairs if v in speeds]
                retained = [
                    v
                    for v, y in pairs
                    if v in speeds and keep(v, (sign * v * a - y) // 61, speeds)
                ]
                assert bool(raw) == bool(retained)
                if not retained:
                    value += (1 - z) ** size * z ** (len(labels) - size)
                trials += 1
        assert value == z ** len(pairs)
    print(f"{trials:,} thinned elections")


def check_patterns():
    # Support of a conditional law on three signed-index bits.
    trials = 0
    for subset in range(1, 1 << 8):
        support = [x for x in range(8) if (subset >> x) & 1]
        weights = [x + 1 for x in support]
        chosen = min(support, key=int.bit_count)
        assert chosen.bit_count() * sum(weights) <= sum(
            x.bit_count() * w for x, w in zip(support, weights, strict=True)
        )
        for line in range(1, 8):
            if all(x & line for x in support):
                assert chosen & line
            trials += 1
    print(f"{trials:,} line-pattern comparisons")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check_records()
    check_bessel()
    check_thinning()
    check_patterns()
