"""Small exact checks for cyclic masks, grid steps and translated groups."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, gcd, lcm, prod


def check_cubes():
    cases = 0
    for v in range(2, 18):
        # Pair independence for affine cubes also at composite moduli.
        s = 3
        points = list(product(range(2), repeat=s))
        rows = [Counter() for _ in range(28)]
        for x, a, b, c in product(range(v), repeat=4):
            vertices = [(x + i * a + j * b + k * c) % v for i, j, k in points]
            n = 0
            for i in range(8):
                for j in range(i):
                    rows[n][(vertices[i], vertices[j])] += 1
                    n += 1
        for row in rows:
            assert len(row) == v * v and set(row.values()) == {v * v}
            cases += 1
    return cases


def check_masks():
    cases = 0
    L = 1
    for H in range(1, 10):
        L = lcm(L, H)
        for v in range(1, 91):
            period = gcd(v, L)

            def mark(j, v=v):
                return (gcd(j + 7, v) + gcd(j - 2, v)) % 7

            conditional = [
                sum(mark(j) for j in range(i, v, period)) for i in range(period)
            ]
            for i in range(period):
                centered = sum(
                    mark(j) * (v // period) - conditional[i]
                    for j in range(i, v, period)
                )
                assert centered == 0
                cases += 1
    return cases


def check_steps():
    cases = 0
    for N in range(5, 18):
        for v in range(3, 27):
            P = (N * v) ** 3 + 17
            W = P // (N * v * v)
            for offset in (-P // (2 * v) - P // (N * v), 0, P // (2 * v)):
                radius = P // (N * v)
                for step in (P // v, P // v - W + 1):
                    for j in range(1, v - 1):
                        assert (
                            0 <= offset + j * step < offset + j * step + 2 * radius <= P
                        )
                        assert abs(j * step - j * P // v) <= v * W + 1
                        cases += 1
    return cases


def check_coefficients():
    cases = 0
    for j in range(1, 8):
        for v in range(3, 42):
            for N in range(4, 21):
                hi = Fraction(1, v)
                lo = hi - Fraction(1, N * v * v)
                R = hi**j - lo**j
                assert (
                    j * lo ** (j - 1) * (hi - lo) <= R <= j * hi ** (j - 1) * (hi - lo)
                )
                assert R >= Fraction(1, N * v ** (j + 1))
                assert (
                    sum(comb(j, i) * lo**i * (hi - lo) ** (j - i) for i in range(j + 1))
                    == hi**j
                )
                cases += 1
    return cases


def check_groups():
    cases = 0
    D = 2**3 * 3 * 5 * 7 * 11
    for primes in ((5, 7), (7, 11), (5, 7, 11)):
        base = D // prod(primes)
        for N in (9, 13, 18, 22):
            denominators = [
                d
                for d in range(N, 3 * N + 1)
                if D % d == 0 and sum(d % p == 0 for p in primes) == 1
            ]
            for dy in range(4):
                y = Fraction(dy, 4)
                active = {p: {} for p in primes}
                for d in denominators:
                    p = next(p for p in primes if d % p == 0)
                    phase = Fraction((d + 3) % 7, 7)
                    targets = set()
                    for j in range(d):
                        err = ((j + y) / d - phase) % 1
                        if min(err, 1 - err) <= Fraction(1, N):
                            targets.add(j)
                    active[p][d] = targets
                for residue in range(base):
                    misses = []
                    for p in primes:
                        active_cofactors = sum(
                            (residue - n) % (d // p) == 0
                            for d, targets in active[p].items()
                            for n in targets
                        )
                        good = sum(
                            all(
                                j % d not in targets for d, targets in active[p].items()
                            )
                            for j in range(residue, base * p, base)
                        )
                        assert p - good <= active_cofactors
                        misses.append(good)
                    actual = sum(
                        all(
                            j % d not in targets
                            for group in active.values()
                            for d, targets in group.items()
                        )
                        for j in range(residue, D, base)
                    )
                    assert actual == prod(misses)
                    cases += 1
    return cases


if __name__ == "__main__":
    for check in (
        check_cubes,
        check_masks,
        check_steps,
        check_coefficients,
        check_groups,
    ):
        print(f"{check.__name__}: {check()} checks")
