"""Finite checks for Short relations and concentration on grids."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm


def height(*steps):
    return max(steps) // gcd(*steps)


def divisors(n):
    return [k for k in range(1, n + 1) if n % k == 0]


def plane_checks():
    cases = 0
    for a, b, c in product(range(1, 14), repeat=3):
        d = height(a, b, c)
        assert max(height(*p) for p in combinations((a, b, c), 2)) ** 2 >= d
        shell = Counter()
        for x, y in product(range(-8, 9), repeat=2):
            z, rem = divmod(-a * x - b * y, c)
            if x and y and z and not rem and abs(z) <= 8:
                shell[max(abs(x), abs(y), abs(z))] += 1
        s = min(shell, default=9)
        hits = 0
        for t in range(1, 9):
            hits += shell[t]
            if s > t:
                assert not hits
            else:
                # At most (1+6ts/d) lines, each with at most 3t/s points.
                assert hits * s * d <= 3 * t * d + 18 * t * t * s
            cases += 1
    return cases


def step_checks():
    cases = 0
    for steps in product(range(1, 9), repeat=3):
        for factors in product(*(divisors(x) for x in steps)):
            modified = tuple(x // k for x, k in zip(steps, factors, strict=True))
            assert height(*steps) <= max(factors) * height(*modified)
            a, b, c = modified
            h = lcm(*factors)
            lifted = [
                u * (h // k) for u, k in zip((c, c, -a - b), factors, strict=True)
            ]
            assert sum(u * v for u, v in zip(lifted, steps, strict=True)) == 0
            assert max(map(abs, lifted)) <= h * max(c, a + b)
            assert all(lifted)
            cases += 1
    for a, u in product(range(1, 26), repeat=2):
        v = a * u
        for ell in divisors(v):
            new_step = a // gcd(a, ell)
            inner, rem = divmod(u, ell // gcd(a, ell))
            assert rem == 0 and new_step * inner * ell == v
            for h in range(1, 20):
                assert (h % inner == 0) == (new_step * h % (v // ell) == 0)
                cases += 1
    return cases


def positive_checks():
    cases = 0
    for v in range(1, 100):
        for q in divisors(v):
            mu = {}
            for d in divisors(q):
                mu[d] = int(d == 1) - sum(mu[k] for k in mu if d % k == 0)
            # Rational test cutoff, checking the exact divisor identity.
            coef = {d: m * (8 - d) ** 2 for d, m in mu.items() if d < 8}
            square = defaultdict(int)
            for (d, x), (e, y) in product(coef.items(), repeat=2):
                square[(v // q) * lcm(d, e)] += x * y
            for n in range(v):
                mark = sum(c for ell, c in square.items() if n % ell == 0)
                if n % (v // q):
                    assert mark == 0
                else:
                    b = n // (v // q)
                    assert mark == sum(c for d, c in coef.items() if b % d == 0) ** 2
                    if gcd(b, q) == 1:
                        assert mark == 49**2
                cases += 1
    return cases


def covariance_checks():
    cases = 0
    for period in range(2, 23):
        for triple in product(range(1, 5), repeat=3):
            rows = [
                [(d * t + 2 * d * d + 1) % 7 for t in range(period)] for d in triple
            ]
            sums = [sum(row) for row in rows]
            centered = [
                [period * x - s for x in row] for s, row in zip(sums, rows, strict=True)
            ]
            lhs = period**3 * sum(x * y * z for x, y, z in zip(*rows, strict=True))
            rhs = period * sums[0] * sums[1] * sums[2]
            for r, s, t in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
                rhs += sums[t] * sum(
                    x * y for x, y in zip(centered[r], centered[s], strict=True)
                )
            rhs += sum(x * y * z for x, y, z in zip(*centered, strict=True))
            assert lhs == rhs
            cases += 1
    return cases


def loss_checks():
    cases = 0
    for g, b in product(range(1, 85), repeat=2):
        g0 = g // gcd(g, b)
        assert g0 // gcd(g0, b) == g // gcd(g, b * b)
        for v in range(g, 97, g):
            h = v // g0
            exc = sum(gcd(n, v) != gcd(n, h) for n in range(v))
            prob = Fraction(0)
            for p in divisors(g0):
                if len(divisors(p)) != 2:
                    continue
                power = p
                while h % power == 0:
                    power *= p
                assert v % power == 0 and b % power != 0
                prob += Fraction(1, power)
            assert Fraction(exc, v) <= prob
            cases += 1
    return cases


if __name__ == "__main__":
    for checker in (
        plane_checks,
        step_checks,
        positive_checks,
        covariance_checks,
        loss_checks,
    ):
        print(checker.__name__, checker())
