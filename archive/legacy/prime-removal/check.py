"""Finite arithmetic and counting checks for removal of recurring classes."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, prod


def primes_of(n):
    return [
        p for p in range(2, n + 1) if n % p == 0 and all(p % j for j in range(2, p))
    ]


def finite_weight(r, n):
    return Fraction(1, n) * prod(Fraction(p**r - p, p**r - 1) for p in primes_of(n))


def primitive_counts():
    counts = 0
    splits = 0
    for r in (2, 3, 4):
        for n in (2, 3, 4, 5, 6, 8, 9, 10, 12):
            primitive = Counter()
            for v in product(range(n), repeat=r):
                counts += 1
                if gcd(*v, n) == 1:
                    primitive[(v[0] == 0, gcd(*v[1:], n))] += 1
            successes = sum(c for (ok, _), c in primitive.items() if ok)
            assert Fraction(successes, primitive.total()) == finite_weight(r, n)
            for d in range(1, n + 1):
                if n % d == 0 and all(n // d % p == 0 for p in primes_of(d)):
                    assert d * finite_weight(r, n) == finite_weight(r, n // d)
                    splits += 1
    return counts, splits


def plane_completion():
    checks = 0
    for n in range(2, 11):
        for x, y in product(range(n), repeat=2):
            if gcd(x, y, n) != 1:
                continue
            lifts = [
                (a, b)
                for a, b in product(range(n), repeat=2)
                if (x * b - y * a) % n == 1
            ]
            assert len(lifts) == n
            d = gcd(x, n)
            for m in range(1, 2 * n + 1):
                hits = sum((k * x + m * a) % n == 0 for k in range(m) for a, b in lifts)
                assert hits == (m * d if m % d == 0 else 0)
                checks += 1
    return checks


def shell_counts():
    tests = 0
    for period in range(2, 11):
        for word in product((0, 1), repeat=period):
            for h in range(1, period):
                sizes = Counter(
                    sum(word[(i - j) % period] for j in range(h + 1))
                    for i in range(period)
                    if word[i]
                )
                seen = 0
                for bound in range(1, h + 1):
                    seen += sizes[bound]
                    assert seen * (h + 1) <= period * bound
                    tests += 1
    return tests


def multiplicity():
    tests = 0
    for d in (2, 3, 4, 5):
        for marks in product(range(d), repeat=5):
            for mask in range(16):
                times = [0]
                for i in range(4):
                    times.append(times[-1] + ((mask >> i) & 1))
                before = len(set(times))
                after = sum(
                    len({t for t, a in zip(times, marks, strict=True) if a == j})
                    for j in range(d)
                )
                assert before <= after
                if before == after:
                    assert all(
                        times[i] != times[i + 1] or marks[i] == marks[i + 1]
                        for i in range(4)
                    )
                tests += 1
    return tests


def endpoint():
    covers = 0
    tests = 0
    period = 5
    for lengths in product(range(period), repeat=period):

        def counts(trim, lengths=lengths):
            return [
                sum(
                    (t - j) % period < length - trim for j, length in enumerate(lengths)
                )
                for t in range(period)
            ]

        if not min(counts(0)):
            continue
        covers += 1
        total = sum(lengths) - period
        for trim in range(period):
            excess = sum(max(cnt - 1, 0) for cnt in counts(trim))
            earlier = 0
            pair_cost = 0
            mass = sum(min(trim, length) for length in lengths)
            for i, length in enumerate(lengths):
                for k in range(min(trim, length)):
                    ends = [lengths[(i - d) % period] - d for d in range(1, period)]
                    earlier += int(any(end > k for end in ends))
                    pair_cost += sum(0 <= end <= k for end in ends)
            assert earlier + excess == total
            assert mass - pair_cost <= earlier
            tests += 1
    return covers, tests


if __name__ == "__main__":
    print("primitive", *primitive_counts())
    print("plane", plane_completion())
    print("shells", shell_counts())
    print("multiplicity", multiplicity())
    print("endpoints", *endpoint())
