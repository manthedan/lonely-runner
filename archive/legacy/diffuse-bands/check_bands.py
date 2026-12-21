"""Finite arithmetic checks for local clock trimming and polynomial images."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import isqrt


def valuation(s, p):
    v = 0
    while s % p == 0:
        v += 1
        s //= p
    return v


@cache
def orders(n):
    return {d for a in range(1, isqrt(n) + 1) if n % a == 0 for d in (a, n // a)}


def witness(labels, primes):
    if len(labels) <= 1:
        return True
    for v in labels:
        if not any(
            all(valuation(v, p) < valuation(w, p) for w in labels if w != v)
            for p in primes
        ):
            return False
    return True


def local_rank(labels, primes):
    return max(
        size
        for size in range(1, len(primes) + 1)
        if any(
            max(part) <= 2 * min(part) and witness(part, primes)
            for part in combinations(labels, size)
        )
    )


def check_clocks(labels, primes, base, stretch, counts):
    assert all(base <= p < 2 * base for p in primes)
    blocks = 2 + (stretch - 1).bit_length()
    rank = local_rank(labels, primes)
    # Use radii multiplied by N. One can represent each positive coordinate
    # cell by its greatest event endpoint, keeping both endpoints if needed.
    shared = {}
    for s in labels:
        for p in primes:
            for d in orders(p * s):
                shared.setdefault(d, []).append((p, s))
    for d, raw in shared.items():
        cutoff = max([Q(0)] + [Q(1, base * s) for s in labels if s % d == 0])
        endpoints = {Q(1, p * s) for p, s in raw}
        for u in endpoints:
            if u <= cutoff:
                continue
            users = {}
            for p, s in raw:
                if Q(1, stretch * p * s) <= u <= Q(1, p * s):
                    users[p] = s
            speeds = list(users.values())
            assert speeds and len(set(speeds)) == len(users)
            assert max(speeds) <= 2 * stretch * min(speeds)
            assert all(
                valuation(s, p) < valuation(t, p)
                for p, s in users.items()
                for q, t in users.items()
                if q != p
            )
            assert len(speeds) <= rank * blocks
            counts[f"trimmed endpoints read {len(users)} times"] += 1


def check_polynomials(counts):
    # Coefficients of 1, x, y, x*y, x^2 and y^2.
    for p in (2, 3, 5, 7):
        for coefficients in product(range(-1, 2), repeat=6):
            if not any(coefficients):
                continue
            degree = 2 if any(coefficients[3:]) else int(any(coefficients[1:3]))
            for a, b in [(2, 3), (4, 5), (7, 6)]:
                bad = 0
                for x, y in product(range(1, a + 1), range(1, b + 1)):
                    u, v, w, j, k, l = coefficients
                    value = p**2 * (
                        u + v * x + w * y + j * x * y + k * x * x + l * y * y
                    )
                    bad += value % (p**3) == 0
                alpha = max(Q((size + p - 1) // p, size) for size in (a, b))
                assert Q(bad, a * b) <= degree * alpha
                counts["polynomial boxes"] += 1


def main():
    counts = Counter()
    for stretch in [2, 3, 5, 8]:
        check_clocks([1, 7, 11, 13, 91, 143, 286], [11, 13], 8, stretch, counts)
        primes = [17, 19, 23, 29]
        z = 17 * 19 * 23 * 29
        labels = [z // p for p in primes] + [2 * z // 17, 4 * z // 19, 7 * z // 23]
        check_clocks(labels, primes, 16, stretch, counts)
    check_polynomials(counts)
    assert counts["trimmed endpoints read 4 times"]
    for key in sorted(counts):
        print(key, counts[key])


if __name__ == "__main__":
    main()
