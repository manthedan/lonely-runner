"""Check determinant divisibility and the exact pushforward of finite triple scores."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, pairwise, product
from math import gcd, isqrt, lcm, prod


def primes_upto(bound):
    return tuple(
        i for i in range(2, bound + 1) if all(i % j for j in range(2, isqrt(i) + 1))
    )


def vector(speeds, numerators):
    x, y, z = speeds
    a, b, c = numerators
    g = gcd(*speeds)
    return ((y * c - z * b) // g, (z * a - x * c) // g, (x * b - y * a) // g)


def differences(speeds, numerators):
    return tuple(
        abs(x * b - y * a) // gcd(x, y)
        for (x, a), (y, b) in combinations(zip(speeds, numerators), 2)
    )


def check_divisibility(stats):
    primes = primes_upto(60)
    for speeds in combinations(range(1, 16), 3):
        for nums in product(range(5), repeat=3):
            d = differences(speeds, nums)
            if not all(d):
                continue
            k = gcd(*vector(speeds, nums))
            assert k == gcd(*d)
            stats["gcd identities"] += 1
            for (di, vi), (dj, vj) in combinations(zip(d, combinations(speeds, 2)), 2):
                assert not lcm(di, dj) % k
                for p in primes:
                    if k % p == prod(speeds) % p == 0:
                        assert (
                            di % p == prod(vi) % p == 0 or dj % p == prod(vj) % p == 0
                        )
                        stats["bad-prime pair tests"] += 1
                stats["divisibility tests"] += 1


def check_switch(n, speeds, q, stats):
    primes = primes_upto(2 * max(speeds) // n)
    endpoints = {Fraction(0), Fraction(1)}
    for v in speeds:
        for a in range(v):
            for sign in (1, -1):
                endpoints.add(Fraction(n * a + sign, n * v) % 1)
    old_mass = Counter()
    new_mass = Counter()
    sweep = Counter()
    for start, stop in pairwise(sorted(endpoints)):
        t = (start + stop) / 2
        raw = {v: round(v * t) for v in speeds if abs(v * t - round(v * t)) * n <= 1}
        if len(raw) < 3:
            continue
        for labels in combinations(raw, 3):
            nums = tuple(raw[v] for v in labels)
            if 0 in differences(labels, nums):
                continue
            old = vector(labels, nums)
            k = gcd(*old)
            factors = [p for p in primes if k % p == 0 and prod(labels) % p]
            if not factors:
                continue
            r = max(factors)
            options = [
                p for p in primes if p * q <= r <= 6 * p * q and prod(labels) % p
            ]
            if not options:
                continue
            # The pointwise cap over all unordered triples at a fixed pair is one.
            score = Fraction(1, len(raw) - 2)
            old_mass[labels] += score * (stop - start)
            # Brute force to verify existence and uniqueness of the lift.
            (j,) = [
                j
                for j in range(r)
                if all((a + j * v) % r == 0 for a, v in zip(nums, labels))
            ]
            for p in options:
                ratio = Fraction(p, r)
                center = ratio * (t + j)
                offset = int(center)
                s = center - offset
                newnums = tuple(
                    p * ((a + j * v) // r) - offset * v for a, v in zip(nums, labels)
                )
                assert all(d % p == 0 and d for d in differences(labels, newnums))
                new = vector(labels, newnums)
                assert new == tuple(i * ratio for i in old)
                assert gcd(*new) == k * ratio
                for a, b, v in zip(nums, newnums, labels):
                    assert abs(v * s - b) * q * n <= 1
                    assert v * s - b == ratio * (v * t - a)
                    assert gcd(a, v) == gcd(b, v)
                    (level,) = [i for i in range(p) if not (b + i * v) % p]
                    assert ((s + level) / ratio) % 1 == t
                    stats["one-speed inverses"] += 1
                stats["branches"] += 1
                stats["nonzero lift"] += bool(j)
                stats["wrapped time"] += bool(offset)
                stats["nontrivial gcd"] += any(
                    gcd(a, v) > 1 for a, v in zip(nums, labels)
                )
                stats["non-unit triple gcd"] += gcd(*labels) > 1
                stats["unequal pair gcds"] += (
                    len({gcd(*pair) for pair in combinations(labels, 2)}) > 1
                )
                stats["multiple options"] += len(options) > 1
                density = score / (len(options) * ratio * q**2)
                lo = ratio * (start + j) - offset
                hi = ratio * (stop + j) - offset
                # Each image interval stays on one side of zero since all
                # three image centers are distinct.
                assert 0 <= lo < hi <= 1
                new_mass[labels] += density * (hi - lo)
                for pair in combinations(labels, 2):
                    sweep[pair, lo] += density
                    sweep[pair, hi] -= density
    assert old_mass
    for labels in old_mass:
        assert old_mass[labels] == new_mass[labels] * q**2
        stats["triple integrals"] += 1
    loads = Counter()
    for pair, instant in sorted(sweep):
        loads[pair] += sweep[pair, instant]
        assert loads[pair] >= 0
        stats["largest observed pair load"] = max(
            stats["largest observed pair load"], loads[pair]
        )
    assert not any(loads.values())


if __name__ == "__main__":
    stats = Counter()
    check_divisibility(stats)
    for q in (2, 3, 5):
        check_switch(11, (41, 59, 73, 83, 89, 97, 107, 109, 127, 131, 135), q, stats)
        check_switch(
            11, (82, 94, 118, 166, 178, 194, 214, 218, 422, 434, 446), q, stats
        )
        check_switch(
            11, (37, 121, 149, 193, 207, 229, 241, 267, 309, 331, 367), q, stats
        )
    assert all(stats[name] > 0 for name in stats)
    for name in sorted(stats):
        print(name, stats[name])
