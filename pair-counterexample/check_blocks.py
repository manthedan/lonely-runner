"""Small rational and divisor identities from the block construction."""

from collections import Counter
from itertools import combinations, product
from math import gcd, prod


def run():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    primes = (2, 3, 5, 7, 11, 13)
    modulus = prod(primes)
    labels = [prod(t) for t in combinations(primes, 3)]
    values = {s: [gcd(s, q) for q in range(modulus)] for s in labels}
    for s, t in product(labels, repeat=2):
        actual = sum(x * y for x, y in zip(values[s], values[t]))
        expected = 1
        for p in primes:
            if s % p == t % p == 0:
                expected *= p * p + p - 1
            elif (s * t) % p == 0:
                expected *= 2 * p - 1
            else:
                expected *= p
        assert actual == expected
    print("Gram tests", len(labels) ** 2, "step pairs over", modulus, "residues")

    steps = [6, 7, 10, 11]
    r = len(steps)
    base = min(steps)
    energies = 0
    for length in range(2, 25):
        shifts = [10 * base * length * 4**i for i in range(r)]
        entries = [
            shifts[i] + s * a for i, s in enumerate(steps) for a in range(length)
        ]
        sums = Counter(x + y for x in entries for y in entries)
        actual = sum(z * z for z in sums.values())
        expected = upper = 0
        for s, t in product(steps, repeat=2):
            g = gcd(s, t)
            a, b = s // g, t // g
            common = sum(
                (length - abs(a * u)) * (length - abs(b * u))
                for u in range(-length, length + 1)
                if max(a, b) * abs(u) < length
            )
            expected += common * (1 if s == t else 2)
            upper += 2 * length**2 * (base + 2 * length * g)
        assert actual == expected and base * actual <= upper
        energies += 1
    print("energies", energies, "lengths")

    length, h, dilation = 5000, 2, 3
    n = r * length
    covered = reduced = total = 0
    seen = set()
    for q in range(1, 2 * base * length // (100 * h) + 1):
        score = sum(gcd(q, s) for s in steps)
        if q * (100 * h * r) > length * score:
            continue
        covered += 1
        pairs = 0
        for s in steps:
            counts = Counter(i * s % q for i in range(length))
            pairs += sum(x * (x - 1) for x in counts.values())
        assert q * (pairs + n) >= length * length * score
        assert pairs > 10 * h * (4 * n)
        for b in range(dilation * q):
            total += 1
            if gcd(b, q) != 1:
                continue
            reduced += 1
            g = gcd(b, dilation * q)
            center = (b // g, dilation * q // g)
            assert center not in seen
            seen.add(center)
    assert covered > 0
    print("arc family", covered, "denominators", reduced, "distinct of", total, "marks")


if __name__ == "__main__":
    run()
