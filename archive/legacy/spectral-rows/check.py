"""Exact finite checks for rank two from integer multiples in a large spectrum."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, gcd, isqrt


def check_boxes():
    """Translation and fiber inequalities underlying the lattice growth formula."""
    checks = 0
    for dimension in (1, 2, 3):
        for steps in product(range(1, 5), repeat=dimension):
            for lengths in product((1, 2), repeat=dimension):
                values = Counter(
                    sum(x * u for x, u in zip(point, steps))
                    for point in product(*(range(-m, m + 1) for m in lengths))
                )
                doubled = Counter(
                    sum(x * u for x, u in zip(point, steps))
                    for point in product(*(range(-2 * m, 2 * m + 1) for m in lengths))
                )
                assert max(values.values()) <= doubled[0]
                assert sum(values.values()) <= doubled[0] * len(values)
                assert values[0] * len(values) <= sum(doubled.values())
                checks += 1
    print("Box growth checks", checks)


def check_projection():
    """Project away a rational relation, checking exact and approximate marks."""
    count = 0
    for a, b, c in product(range(1, 5), repeat=3):
        for r, s, t in product((1, 2), repeat=3):
            # z in the scaled coefficient lattice, v the integral value functional.
            v = a * r, b * s, c * t
            relation = Q(b, r), Q(-a, s), Q(0)
            norm = sum(x * x for x in relation)
            for i, j, k in product(range(-2, 3), repeat=3):
                z = Q(i, r), Q(j, s), Q(k, t)
                scaling = sum(x * y for x, y in zip(z, relation)) / norm
                projection = tuple(x - scaling * y for x, y in zip(z, relation))
                assert sum(x * y for x, y in zip(projection, relation)) == 0
                value = sum(x * y for x, y in zip(projection, v))
                assert value == a * i + b * j + c * k
                # Change the third coefficient to give a second integral mark.
                mark = v[0], v[1], t
                value_mark = sum(x * y for x, y in zip(projection, mark))
                assert value_mark == a * i + b * j + k
                count += 1
    print("Rational projection checks", count)


def check_alignment():
    count = nonzero = 0
    for b, bp in product(range(1, 8), repeat=2):
        d = gcd(b, bp)
        r, n = b // d, bp // d
        for index in range(19):
            j, s = divmod(index * b, 19)
            k, t = divmod(index * bp, 19)
            ell = n * j - r * k
            assert r * t == n * s + 19 * ell
            for q, u, v in product(range(1, 4), range(1, 6), range(1, 6)):
                z1 = (q * t * u + 9) // 19
                z2 = (q * t * v + 9) // 19
                j1, j2 = r * z1 - ell * q * u, r * z2 - ell * q * v
                det = j1 * v - j2 * u
                assert det == r * (z1 * v - z2 * u)
                solutions = [
                    m
                    for m in range(r)
                    if (j1 + n * m * q * u) % r == 0 and (j2 + n * m * q * v) % r == 0
                ]
                assert j % r in solutions
                assert len(solutions) == gcd(r, q * gcd(u, v))
                count += 1
                nonzero += det != 0
    print("Branch counts", count, "with nonzero determinant", nonzero)


def factors(n):
    result = Counter()
    for divisor in range(2, isqrt(n) + 1):
        while n % divisor == 0:
            result[divisor] += 1
            n //= divisor
    if n > 1:
        result[n] += 1
    return result


def mobius(n):
    exponents = factors(n)
    return 0 if max(exponents.values(), default=0) > 1 else (-1) ** len(exponents)


def divisors(n):
    return [j for j in range(1, n + 1) if n % j == 0]


def check_kernel():
    """Treat logarithms of distinct primes as formal independent coordinates."""
    count = 0
    data = range(1, 251)
    ds = {n: divisors(n) for n in data}
    mu = {n: mobius(n) for n in data}
    logarithm = {n: factors(n) for n in data}
    for n in data:
        for cutoff in (1, 2, 5, 12, 30):
            for prime in logarithm[n]:

                def mangoldt(m, p=prime):
                    return int(len(logarithm[m]) == 1 and p in logarithm[m])

                actual = mangoldt(n)
                short = int(n <= cutoff) * actual
                for d in ds[n]:
                    if d <= cutoff:
                        short += mu[d] * logarithm[n // d][prime]
                        short -= mu[d] * sum(
                            mangoldt(t) for t in ds[n // d] if t <= cutoff
                        )
                    else:
                        short += mu[d] * sum(
                            mangoldt(t) for t in ds[n // d] if t > cutoff
                        )
                assert short == actual
                count += 1
    print("Formal prime-logarithm identities", count)

    count = 0
    for b in range(1, 41):
        for threshold in range(1, b + 1):
            alpha = {
                a: sum(mu[a // e] for e in ds[a] if b // e <= threshold) for a in ds[b]
            }
            assert all(not v or b // a <= threshold for a, v in alpha.items())
            for m in range(1, 2 * b + 1):
                mask = sum(v for a, v in alpha.items() if m % a == 0)
                assert mask == (b // gcd(b, m) <= threshold)
                count += 1
        for g in ds[b]:
            for m in range(1, 2 * b + 1):
                mask = sum(mu[d] for d in ds[b // g] if m % (d * g) == 0)
                assert mask == (gcd(m, b) == g)
                count += 1
    print("Divisibility and exact gcd masks", count)


def check_examples():
    count = 0
    for k in range(2, 41):
        length, row = k**3, k**2
        step = 10 * length * row
        shift, times = length * k, k // 2
        assert times * length < shift
        assert times * shift + times * length < step
        assert 2 * length * step == 20 * length * length * row
        count += 1
    print("Separated translated sum intervals", count)

    count = 0
    for points in combinations(tuple(product(range(3), repeat=2)), 5):
        sums = {(0, 0)}
        for j in range(1, 7):
            sums = {(a + c, b + d) for a, b in sums for c, d in points}
            assert len(sums) >= comb(j - 1, 2) * (len(points) - 2)
            count += 1
    print("Planar sumset comparisons", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O or -OO")
    check_boxes()
    check_projection()
    check_alignment()
    check_kernel()
    check_examples()
