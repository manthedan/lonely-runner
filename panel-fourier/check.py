"""Exact checks for the additive sampling and election calculations."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from random import Random


def vectors(p, dim):
    return tuple(product(range(p), repeat=dim))


def linear(x, y, a, b, p):
    return tuple((a * u + b * v) % p for u, v in zip(x, y, strict=True))


def multiples(x, p):
    return {linear(x, x, i, 0, p) for i in range(1, p)}


def check_small_differences():
    checks = 0
    for p, dim in [(2, 3), (3, 2), (5, 1), (7, 1)]:
        elements = vectors(p, dim)
        for mask in range(1, 1 << len(elements)):
            subset = [x for i, x in enumerate(elements) if mask >> i & 1]
            diff = Counter(linear(x, y, 1, -1, p) for x, y in product(subset, repeat=2))
            if 2 * len(diff) < 3 * len(subset):
                assert all(2 * value > len(subset) for value in diff.values())
                assert all(
                    linear(x, y, 1, -1, p) in diff for x, y in product(diff, repeat=2)
                )
                assert len(diff) in {p**i for i in range(dim + 1)}
            checks += 1
    return checks


def check_projective_counts():
    rng = Random(90371)
    checks = 0
    for p in [2, 3, 5]:
        points = sorted({min(multiples(x, p)) for x in vectors(p, 3) if any(x)})
        triangles = set()
        for x, y in product(points, repeat=2):
            if x != y:
                for a in range(1, p):
                    z = min(multiples(linear(x, y, 1, a, p), p))
                    triangles.add((x, y, z))
        assert len(triangles) == len(points) * (len(points) - 1) * (p - 1)
        masks = list(range(1 << len(points))) if p == 2 else [0, (1 << len(points)) - 1]
        masks += [rng.getrandbits(len(points)) for _ in range(88)]
        for mask in masks:
            sample = {x for i, x in enumerate(points) if mask >> i & 1}
            reps = {v for x in sample for v in multiples(x, p)}
            count = sum(
                linear(x, y, 1, 1, p) in reps for x, y in product(reps, repeat=2)
            )
            theta = sum(
                x in sample and y in sample and z in sample for x, y, z in triangles
            )
            assert count == (p - 1) * (theta + (p - 2) * len(sample))
            checks += 1
    return checks


def bit_law(bits, primes):
    return prod(F(1 if bit else p - 1, p) for bit, p in zip(bits, primes, strict=True))


def check_coupling(primes, lower):
    total = sum(lower.values())
    if not total:
        return 0
    joint = {((), ()): F(1)}
    for i, p in enumerate(primes):
        new = Counter()
        for (old, top), weight in joint.items():
            prefix = {k: w for k, w in lower.items() if k[:i] == old}
            a = F(sum(w for k, w in prefix.items() if k[i]), sum(prefix.values()))
            assert 0 <= a <= F(1, p)
            for x, y, mass in [(1, 1, a), (0, 1, F(1, p) - a), (0, 0, 1 - F(1, p))]:
                if mass:
                    new[(old + (x,), top + (y,))] += weight * mass
        joint = new
    low = Counter()
    high = Counter()
    for (x, y), weight in joint.items():
        assert all(a <= b for a, b in zip(x, y, strict=True))
        low[x] += weight
        high[y] += weight
    for x in product(range(2), repeat=len(primes)):
        assert low[x] == F(lower[x], total)
        assert high[x] == bit_law(x, primes)
    return 1


def check_marks():
    primes = (2, 3, 5)
    digits = vectors(2, len(primes))
    checks = 0
    for mask in range(1, 1 << len(digits)):
        allowed = {x for i, x in enumerate(digits) if mask >> i & 1}
        if any(
            y not in allowed and all(a <= b for a, b in zip(y, x, strict=True))
            for x in allowed
            for y in digits
        ):
            continue
        lower = Counter({x: bit_law(x, primes) for x in allowed})
        checks += check_coupling(primes, lower)

    # A genuine election, including powers above the first tested digit.
    rng = Random(7013)
    for _ in range(80):
        v = rng.randrange(2, 161)
        competitors = rng.sample(range(1, v), min(12, v - 1))
        lower = Counter()
        for n in range(v * prod(primes)):
            if not any((n * w) % v == 0 for w in competitors):
                lower[tuple(int(n % p == 0) for p in primes)] += 1
        checks += check_coupling(primes, lower)

        def win(n, v=v, competitors=competitors):
            return int(all(w % (v // gcd(v, n)) != 0 for w in competitors))

        for p in primes:
            left = sum(win(p * n) for n in range(v))
            right = sum(win(n) for n in range(v * p) if n % p == 0)
            assert left == right <= sum(win(n) for n in range(v))
    return checks


def check_averaging():
    primes = (2, 3, 5, 7)
    length = prod(primes)
    rng = Random(93815)
    checks = 0
    for _ in range(450):
        test = [rng.randint(-10, 10) for _ in range(length)]
        second = F(sum(x * x for x in test), length)
        mean = F(sum(test), length)
        deviation = [F(p * sum(test[::p]), length) - mean for p in primes]
        assert sum(a * a / p for a, p in zip(deviation, primes, strict=True)) <= second
        checks += 1
    for a, cap, part in product(range(21), repeat=3):
        if part <= a:
            assert a * max(part - cap, 0) <= part * max(a - cap, 0)
            checks += 1
    return checks


if __name__ == "__main__":
    print("small differences", check_small_differences())
    print("projective counts", check_projective_counts())
    print("monotone couplings", check_marks())
    print("averaging and trimming", check_averaging())
