"""Finite checks for projections, marks and level congruences."""

from collections import Counter
from fractions import Fraction
from functools import cache, lru_cache
from itertools import combinations, product
from math import gcd, prod
from random import Random

if not __debug__:
    raise RuntimeError("Use assertions")


@cache
def divisors(n):
    assert n > 0
    return tuple(i for i in range(1, n + 1) if n % i == 0)


@cache
def primes(n):
    return tuple(i for i in divisors(n) if len(divisors(i)) == 2)


def rational_label(g, v):
    common = gcd(g, v)
    return v // common, g // common


@cache
def marks(v, seed):
    # Four nested divisor ideals, with interactions among all prime coordinates.
    rng = Random(91 * v + seed)
    generators = rng.choices(divisors(v), k=4)
    return tuple(
        sum(all(m % q for q in generators[:j]) for j in range(5)) for m in range(v)
    )


@lru_cache(maxsize=5000)
def projected(g, v, m, seed):
    a, d = rational_label(g, v)
    f = marks(v, seed)
    return tuple(
        f[((m + a * j) // d) % v] if (m + a * j) % d == 0 else 0 for j in range(g)
    )


def single_means():
    count = 0
    for g, v in product(range(1, 45), range(1, 56)):
        a, d = rational_label(g, v)
        assert gcd(a, d) == 1 and v * d == g * a
        f = marks(v, 0)
        values = {}
        total = 0
        for m in range(a):
            reduced = gcd(a, m)
            lifts = projected(g, v, m, 0)
            z = sum(lifts)
            assert z == values.setdefault(reduced, z)
            assert sorted(lifts) == sorted(projected(g, v, m - a, 0))
            total += z
            count += 1
        assert total == sum(f)
        for x in divisors(a):
            assert all(values[y] >= values[x] for y in divisors(x))
    return count


def common_lifts(rng):
    counts = Counter()
    for _ in range(45000):
        g = rng.randint(2, 110)
        # Both common integral steps and reduced rational entries.
        if rng.randint(0, 1):
            g = rng.choice((5, 7, 11, 13, 25, 35, 49, 55, 77, 91))
            v = [g * rng.randint(1, 14) for _ in range(3)]
        else:
            g = rng.choice((6, 12, 18, 24, 30, 60, 72, 90, 105, 108, 120))
            denominators = [1, 1, 1]
            for p in primes(g):
                index = rng.randrange(3)
                q = p
                while g % q == 0:
                    denominators[index] *= p
                    if rng.randint(0, 1):
                        break
                    q *= p
            v = []
            for d0 in denominators:
                choices = [a0 for a0 in range(1, 14) if gcd(a0, d0) == 1]
                v.append((g // d0) * rng.choice(choices))
        a, d = zip(*(rational_label(g, x) for x in v))
        if any(gcd(d[i], d[j]) > 1 for i, j in combinations(range(3), 2)):
            continue
        m = [rng.randint(-20, 20) for _ in range(3)]
        displacements = [
            a[i] * m[j] - a[j] * m[i] for i, j in combinations(range(3), 2)
        ]
        if not all(displacements):
            continue
        lifts = [projected(g, v[i], m[i], i) for i in range(3)]
        common = sum(prod(row) for row in zip(*lifts)) * g**2
        independent = prod(map(sum, lifts))
        lower = Fraction(1)
        upper = Fraction(1)
        for p in primes(g):
            if prod(d) % p == 0:
                upper *= Fraction(p, p - 1) ** 2
                counts["denominator_primes"] += 1
            elif prod(displacements) % p == 0:
                upper *= Fraction(p, p - 1) ** 3
                counts["displacement_primes"] += 1
            else:
                counts["regular_primes"] += 1
            if prod(d) == 1:
                lower *= Fraction(max(0, p - 3) * p**2, (p - 1) ** 3)
        assert common <= independent * upper
        counts["upper"] += 1
        if prod(d) == 1:
            assert common >= independent * lower
            counts["lower"] += 1
            counts["nontrivial_lower"] += int(lower > 0)
            counts["positive_correlation"] += int(common > independent)
            counts["negative_correlation"] += int(common < independent)
    return counts


def overlap(i, j):
    return max(0, min(i[1], j[1]) - max(i[0], j[0]))


def pair_kernels(rng):
    count = 0
    for _ in range(2000):
        g, v, w = (rng.randint(1, 30) for _ in range(3))
        a, d = rational_label(g, v)
        b, e = rational_label(g, w)
        h = gcd(a, b)
        assert gcd(a * e, b * d) == h * gcd(d, e)
        if gcd(d, e) != 1:
            continue
        reduced_a, reduced_b = a // h, b // h
        assert reduced_a * e == v // gcd(v, w)
        assert reduced_b * d == w // gcd(v, w)
        n = rng.randint(10, 80)
        i, j = [sorted(rng.sample(range(-4, 5), 2)) for _ in range(2)]
        for delta in range(-4, 5):
            # Compare one unfolding times h real lifts with its signed kernel.
            x = next(x for x in range(a) if (reduced_b * x + delta) % reduced_a == 0)
            y = (reduced_b * x + delta) // reduced_a
            iv = [Fraction(n * x + d * t, n * a) for t in i]
            iu = [Fraction(n * y + e * t, n * b) for t in j]
            mapped = [Fraction(reduced_b * d * t - n * delta, reduced_a * e) for t in i]
            assert h * n**2 * overlap(iv, iu) == Fraction(
                n * d * e, reduced_b * d
            ) * overlap(mapped, j)
            count += 1
    return count


def level_congruences(rng):
    count = 0
    for modulus in range(1, 16):
        for _ in range(35):
            coeffs = [rng.randint(-9, 9) for _ in range(3)]
            if gcd(*coeffs) != 1:
                continue
            counts = Counter()
            for x, y, z in product(range(modulus), repeat=3):
                level = (coeffs[0] * x + coeffs[1] * y + coeffs[2] * z) % modulus
                for d in divisors(gcd(x, modulus)):
                    counts[level, d] += 1
            for d, level in product(divisors(modulus), range(modulus)):
                s = gcd(d, coeffs[1], coeffs[2])
                expected = modulus**2 * s // d if level % s == 0 else 0
                assert counts[level, d] == expected
                count += 1
    return count


def main():
    rng = Random(1857)
    print("single projected marks", single_means())
    print("joint comparisons", dict(common_lifts(rng)))
    print("pair kernels", pair_kernels(rng))
    print("level congruences", level_congruences(rng))


if __name__ == "__main__":
    main()
