"""Finite checks for the centered-grid conditional pair calculation."""

from fractions import Fraction
from itertools import product
from math import gcd, lcm


def divisors(n):
    return [k for k in range(1, n + 1) if n % k == 0]


def mobius(n):
    value = 1
    d = 2
    while d * d <= n:
        if n % d == 0:
            n //= d
            if n % d == 0:
                return 0
            value *= -1
        d += 1
    return -value if n > 1 else value


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


def combine(a, x, b, y):
    return (a * x[0] + b * y[0], a * x[1] + b * y[1])


def member(y, x1, x2):
    d = det(x1, x2)
    assert d != 0
    return det(y, x2) % d == det(x1, y) % d == 0


def complement(a):
    m = next(i for i in range(a[0]) if (i * a[1] + 1) % a[0] == 0)
    return m, (m * a[1] + 1) // a[0]


def lattice(a, q, e, d, t):
    m = complement(a)
    generators = combine(e, a, 0, m), combine(q * t, a, q * d, m)
    assert det(*generators) == e * q * d
    return generators


def pair_parameters():
    count = 0
    for v, u, big_q in product(range(1, 23), range(1, 23), range(1, 21)):
        g = gcd(v, u)
        c = gcd(g, big_q)
        q, e = big_q // c, g // c
        a = v // g, u // g
        x, y = Fraction(v, big_q), Fraction(u, big_q)
        assert q == lcm(x.denominator, y.denominator)
        assert e == gcd(x.numerator, y.numerator)
        assert gcd(q, e) == 1
        for d in [1, 2, 5]:
            t = (v + u + d) % g
            m = combine(d, complement(a), t, a)
            assert det(a, m) == d
            j = 2 + t % 3
            k = v + u
            z = combine(k, (v, u), -big_q * j, m)
            assert z[0] % c == z[1] % c == 0
            assert member((z[0] // c, z[1] // c), *lattice(a, q, e, d, t))
            count += 1
    return count


def direction_tests():
    count = 0
    a = (5, 7)
    b = complement(a)
    for q, e, d in product(range(1, 7), range(1, 10), range(1, 8)):
        if gcd(q, e) != 1:
            continue
        for x, y in product(range(-3, 4), repeat=2):
            if gcd(x, y) != 1 or y == 0:
                continue
            z = combine(x, a, q * y, b)
            dp, yp = d // gcd(y, d), y // gcd(y, d)
            for t in range(e):
                gen = lattice(a, q, e, d, t)
                k = next(
                    k for k in range(1, e * d + 1) if member(combine(k, z, 0, a), *gen)
                )
                assert k == dp * (e // gcd(e, dp * x - q * t * yp))
                count += 1
    return count


def average_tests():
    count = 0
    for a in [(1, 2), (3, 4), (5, 3)]:
        for q, e, d in product(range(1, 6), range(1, 10), range(1, 5)):
            if gcd(q, e) != 1:
                continue
            for z in product(range(-6, 7), repeat=2):
                if z == (0, 0):
                    continue
                actual = sum(member(z, *lattice(a, q, e, d, t)) for t in range(e))
                predicted = 0
                for ell in divisors(e):
                    if z[0] % ell or z[1] % ell:
                        continue
                    y = z[0] // ell, z[1] // ell
                    for k in divisors(e // ell):
                        if member(y, *lattice(a, q, 1, d * k, 0)):
                            predicted += ell * mobius(k)
                assert predicted == actual
                count += 1
    return count


def lift_tests():
    count = 0
    a = (7, 5)
    m = complement(a)
    for q, e, d, r in product(range(1, 6), range(1, 7), range(1, 6), range(1, 7)):
        if gcd(q, e) != 1 or gcd(r, e * q * d) != 1:
            continue
        for t in range(e):
            t0 = (t * pow(r, -1, e)) % e
            small = lattice(a, q, e, d, t0)
            large = lattice(a, q, e, d * r, t)
            assert all(member(y, *small) and det(a, y) % r == 0 for y in large)
            for x, y in product(range(-2, 3), repeat=2):
                z = combine(x, a, y, m)
                assert member(z, *large) == (member(z, *small) and det(a, z) % r == 0)
                count += 1
    for r in range(1, 14):
        for z in product(range(-4, 5), repeat=2):
            freq = sum(det(a, z) % r == 0 for a in product(range(r), repeat=2))
            assert freq == r * gcd(*z, r)
            count += 1
    return count


def conductor_tests():
    count = 0
    labels = [1, 2, 5, 9, 11, 17]
    for b, d in product(range(1, 6), range(1, 31)):

        def mass(x, k, b=b):
            return sum((n - x) % (b * k) == 0 for n in labels)

        def component(x, j):
            return sum(mobius(j // k) * k * mass(x, k) for k in divisors(j))

        for x in range(b * d):
            assert sum(component(x, j) for j in divisors(d)) == d * mass(x, d)
            count += 1
        for p in divisors(d):
            if len(divisors(p)) != 2:
                continue
            base = b * d // p
            for x in range(base):
                assert sum(component(x + i * base, d) for i in range(p)) == 0
                count += 1
    return count


def sign_tests():
    """Use integer numerators for the relative sign projections in outer §6."""
    checks = 0
    labels = [1, 2, 5, 9, 11, 17, 25, 27, 28, 30]
    for b in (1, 2, 3, 6):
        tests = {}
        for j in range(2, 14):
            ks = divisors(j)
            # Scale the signed mass by j times the number of labels.
            delta = [
                sum(
                    mobius(j // k) * k * sum((n - x) % (b * k) == 0 for n in labels)
                    for k in ks
                )
                for x in range(b * j)
            ]
            sign = [(a > 0) - (a < 0) for a in delta]
            # Scale the sign test by j to clear all fiber denominators.
            f = [
                sum(mobius(j // k) * k * sum(sign[x % (b * k) :: b * k]) for k in ks)
                for x in range(b * j)
            ]
            assert sum(f[n % (b * j)] for n in labels) == sum(map(abs, delta))
            for p in ks:
                if len(divisors(p)) == 2:
                    step = b * j // p
                    assert all(sum(f[x::step]) == 0 for x in range(step))
            tests[j] = f
            checks += 1

        for i, j, k in product(range(2, 10), repeat=3):
            # A unique maximum exponent is equivalent to a drop in the lcm
            # after deleting one index.
            period = lcm(i, j, k)
            if min(lcm(i, j), lcm(i, k), lcm(j, k)) == period:
                continue
            assert (
                sum(
                    tests[i][x % (b * i)]
                    * tests[j][x % (b * j)]
                    * tests[k][x % (b * k)]
                    for x in range(b * period)
                )
                == 0
            )
            checks += 1
    return checks


def test_value(a, e, q, d, r, lifted):
    """Bounded lattice event from outer §7 on a fixed small box."""
    modulus = e * q * d
    if gcd(*a, modulus) != 1:
        return Fraction()
    m = next(
        z for z in product(range(modulus), repeat=2) if (det(a, z) - 1) % modulus == 0
    )
    residues = list(product(range(r), repeat=2)) if lifted else [a]
    total = 0
    for t in range(e):
        candidates = []
        for y in product(range(-2, 3), repeat=2):
            if y == (0, 0) or det(a, y) % (q * d):
                continue
            if (det(y, m) - q * t * (det(a, y) // (q * d))) % e == 0:
                candidates.append(y)
        total += sum(any(det(x, y) % r == 0 for y in candidates) for x in residues)
    return Fraction(total, e * len(residues))


def reassembly_tests():
    """Recombine signed weights on actual and uniformly lifted residues."""
    count = 0
    for e, q, d, r in product(range(1, 4), range(1, 4), (1, 2), (2, 3, 5)):
        if gcd(e, q) != 1 or gcd(r, e * q * d) != 1:
            continue
        for lifted in (False, True):
            left = [a for a in range(1, 13) if gcd(a, q) == 1]
            right = [a for a in range(1, 13) if gcd(a, q) == 1 and a % 5 != 1]
            values = {
                (x, y): test_value((x, y), e, q, d, r, lifted)
                for x, y in product(left, right)
            }
            original = sum(v for a, v in values.items() if gcd(*a) == 1)
            # r is prime and the common divisor is at most 12.
            relaxed = sum(v for a, v in values.items() if (r**4) % gcd(*a) == 0)
            signed = sum(
                mobius(k)
                * sum(
                    values[x, y]
                    for x in left
                    if x % k == 0
                    for y in right
                    if y % k == 0
                )
                for k in range(1, 13)
                if gcd(k, r) == 1
            )
            assert original <= relaxed == signed
            count += 1
    return count


if __name__ == "__main__":
    for check in [
        pair_parameters,
        direction_tests,
        average_tests,
        lift_tests,
        conductor_tests,
        sign_tests,
        reassembly_tests,
    ]:
        print(check.__name__, check())
