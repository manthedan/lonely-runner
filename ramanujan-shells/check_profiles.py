"""Exact finite checks for the short expansion and prime projection arguments."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, gcd, prod
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).with_name("check.py")))
c, divisors, factors, mu, phi = (
    base[name] for name in ("c", "divisors", "factors", "mu", "phi")
)


def check_difference():
    count = 0
    for t in range(1, 1801):
        # Integer step labels keep this test exact. Their role is additive
        # under multiplication in the squarefree finite difference.
        steps = {p: len(str(p)) + p % 7 for p, _ in factors(t)}
        weight = lambda x: F(1, 1 + x * x) if x < 18 else F(0)
        mob = sum(
            mu(d) * weight(sum(steps[p] * e for p, e in factors(d)))
            for d in divisors(t)
        )
        values = [weight(j) for j in range(sum(steps.values()) + 1)]
        for h in steps.values():
            values = [a - b for a, b in zip(values, values[h:])]
        assert len(values) == 1 and values[0] == mob
        full = sum(e * steps[p] for p, e in factors(t))
        if full:
            # Test (4) at x_p/C = steps[p]/full.
            total = F(0)
            for d in divisors(t):
                k = len(factors(d))
                total += F(factorial(k), 2**k) * prod(
                    F(steps[p], full) for p, _ in factors(d)
                )
            assert total <= 2
        count += 1
    return count


def check_expansion():
    count = 0
    for q in range(1, 115):
        cutoff = lambda d: F(1, d + 2) if d < 8 else F(0)
        g = {t: sum(mu(d) * cutoff(d) for d in divisors(t)) for t in divisors(q)}
        for h in range(67):
            full = sum(
                (q // d) * mu(d) * cutoff(d) for d in divisors(q) if h % (q // d) == 0
            )
            reduced = sum(c(r, h) * g[q // r] for r in divisors(q))
            assert full == reduced
            count += 1
    return count


def check_shifts():
    count = 0
    for q in range(1, 60):
        for s in range(1, 31):
            if gcd(q, s) != 1:
                continue
            images = sorted(
                (a * s - j * q) % (q * s)
                for a in range(q)
                if gcd(q, a) == 1
                for j in range(s)
                if gcd(s, j) == 1
            )
            assert images == [i for i in range(q * s) if gcd(i, q * s) == 1]
            count += 1
    return count


def check_transform():
    windows = ((2, 3, 7), (5, 11, 13))
    primes = tuple(p for window in windows for p in window)
    k = 3
    terms = [r for r in product(range(k + 1), repeat=2) if sum(r) <= k]
    coefficients = {r: (r[0] - 2) * (r[1] + 1) + 1 for r in terms}
    eligible = {}
    for degree in range(k + 1):
        for ps in combinations(primes, degree):
            r = tuple(sum(p in window for p in ps) for window in windows)
            eligible[prod(ps)] = coefficients[r]
    count = collisions = 0
    seen = defaultdict(list)
    for v in range(1, 51):
        gamma = defaultdict(F)
        for d, coeff in eligible.items():
            if gcd(d, v) == 1:
                for s in divisors(d):
                    gamma[s] += F(coeff, d)
        for s in gamma:
            for t, w in seen[s * v]:
                small, large = sorted((s, t))
                owner = v if small == s else w
                assert owner % (large // gcd(s, t)) == 0
                collisions += 1
            seen[s * v].append((s, v))
        for h in range(1, 129):
            omega = tuple(
                sum(h % p == 0 and v % p != 0 for p in window) for window in windows
            )
            polynomial = sum(
                coeff * prod(comb(z, rj) for z, rj in zip(omega, r))
                for r, coeff in coefficients.items()
            )
            expansion = sum(
                coeff for d, coeff in eligible.items() if h % d == 0 and gcd(v, d) == 1
            )
            shifted = sum(value * c(s, h) for s, value in gamma.items())
            assert polynomial == expansion == shifted
            count += 1
    assert collisions
    return count, collisions


def check_poisson():
    count = 0
    for L in (F(1, 5), F(1), F(7, 2), F(21)):
        for r in range(7):
            for s in range(7):
                # Identity in n, then take expectation of binom(n,j).
                coefficients = defaultdict(int)
                for i in range(min(r, s) + 1):
                    coefficients[r + s - i] = comb(r + s - i, i) * comb(
                        r + s - 2 * i, r - i
                    )
                for n in range(r + s + 3):
                    assert comb(n, r) * comb(n, s) == sum(
                        a * comb(n, j) for j, a in coefficients.items()
                    )
                expectation = sum(
                    a * L**j / factorial(j) for j, a in coefficients.items()
                )
                kernel = sum(
                    L**i
                    / factorial(i)
                    * L ** (r - i)
                    / factorial(r - i)
                    * L ** (s - i)
                    / factorial(s - i)
                    for i in range(min(r, s) + 1)
                )
                assert expectation == kernel
                count += 1
    return count


if __name__ == "__main__":
    for test in (
        check_difference,
        check_expansion,
        check_shifts,
        check_transform,
        check_poisson,
    ):
        print(test.__name__, test())
