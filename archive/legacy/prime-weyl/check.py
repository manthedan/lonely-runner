"""Small exact checks for spectral twists, displacements and visibility."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from math import gcd, prod


def unit_tests():
    # Characters are recorded by exponents of primitive roots of unity.
    # A nonprincipal character on a full period has exactly uniform images
    # on a nontrivial cyclic group, so the root-of-unity sum is zero.
    periods = evaluations = powers = 0
    for m, g in [(3, 2), (4, 3), (5, 2), (7, 3), (9, 2), (11, 2), (13, 2), (17, 3)]:
        units = [x for x in range(m) if gcd(x, m) == 1]
        n = len(units)
        log = {pow(g, h, m): h for h in range(n)}
        assert sorted(log) == units
        prime = next(p for p in range(2, m + 1) if m % p == 0)

        def local(x, p=prime, modulus=m, logs=log):
            while x % p == 0:
                x //= p
            return logs[x % modulus]

        for a in range(1, n):
            counts = Counter(a * log[x] % n for x in units)
            d = gcd(a, n)
            assert counts == Counter({j: d for j in range(0, n, d)})
            assert len(counts) >= 2
            periods += 1
            for x in range(1, 90):
                assert (a * local(x * prime) - a * local(x)) % n == 0
                powers += 1
                for y in range(1, 37):
                    assert a * (local(x * y) - local(x) - local(y)) % n == 0
                    evaluations += 1
    print("unit tests (periods, twists, local powers)", periods, evaluations, powers)


def weyl_tests():
    relations = norms = 0
    for n in range(2, 20):
        row = [((a * a + 7 * a + 4) % 23) - 12 for a in range(n)]
        for u, t in product(range(n), repeat=2):
            for x in range(n):
                # B_u translates log coordinates by u and L_t multiplies
                # by a character. Compare exponents, with no rounding.
                lhs = t * ((x + u) % n)
                rhs = t * x + u * t
                assert (lhs - rhs) % n == 0
                relations += 1
        for u, size in product(range(n), repeat=2):
            total = sum(v * v for v in row[:size])
            shifted = sum(row[(x + u) % n] ** 2 for x in range(n) if (x + u) % n < size)
            assert total == shifted
            norms += 1
    print("Weyl relations, localized norms", relations, norms)


def agreement_tests():
    laws = valuations = 0
    for primes in [(2, 3, 5), (2, 3, 7), (3, 5, 7), (2, 3, 5, 7)]:
        n = prod(primes)
        ordin = Counter(gcd(x, y, n) for x, y in product(range(n), repeat=2))
        common = Counter(gcd(x, n) for x in range(n))
        for m in range(1, n + 1):
            if n % m == 0:
                # In product Haar a common test costs m^(-2).
                # In the homogeneous part a common test costs m^(-1).
                assert sum(w for g, w in ordin.items() if g % m == 0) == (n // m) ** 2
                assert sum(w for g, w in common.items() if g % m == 0) == n // m
                laws += 1
        for x, y in product(range(n), repeat=2):
            assert gcd(x, y, n) == gcd(x, y - x, n)
            valuations += 1
    print("agreement laws, difference tests", laws, valuations)


def covering_tests():
    # Three sites, first queried pair 0 and 1, one residual Bernoulli hit.
    # Check all laws of small denominator that always cover, in sorted order.
    rows = [v for v in product((0, 1), repeat=4) if any(v)]
    tests = feasible = uses = sharp = 0
    for n in range(1, 9):
        for law in combinations_with_replacement(rows, n):
            tests += 1
            cols = list(zip(*law))
            w = list(map(sum, cols))
            if any(
                n * sum(a * b for a, b in zip(cols[i], cols[j])) != w[i] * w[j]
                for i, j in combinations(range(4), 2)
            ):
                continue
            if w[0] == n or w[1] == n:
                continue
            if n**2 * sum(x * y * z for x, y, _, z in law) != w[0] * w[1] * w[3]:
                continue
            feasible += 1
            p, q, k, z = [F(t, n) for t in w]
            den = (1 - p) * (1 - q)
            rem = [a for i, j, a, _ in law if i == j == 0]
            assert F(len(rem), n) == den
            delta = F(sum(rem), len(rem)) - k
            assert k + delta + z >= 1
            bound = p * q * k * (1 - k) / den
            assert delta**2 <= bound
            assert max(0, 1 - k - z) ** 2 <= (bound if delta else 0)
            if k + z < 1:
                assert delta > 0
                uses += 1
                sharp += (1 - k - z) ** 2 == bound
    assert sharp
    print(
        "covering tests, feasible, corrections needed, sharp",
        tests,
        feasible,
        uses,
        sharp,
    )


def phase_tests():
    # On a finite denominator grid, an integral matrix of nonzero
    # determinant constrains the coordinate differences after observing
    # both character values. There is a genuine kernel when det is not a unit.
    comparisons = singular = trials = 0
    for n in range(2, 13):
        for a, b, c, d in product(range(-2, 3), repeat=4):
            det = a * d - b * c
            if det == 0:
                continue
            for x, y in product(range(n), repeat=2):
                trials += 1
                if (a * x + b * y) % n or (c * x + d * y) % n:
                    continue
                assert det * x % n == det * y % n == 0
                if x or y:
                    assert gcd(det, n) > 1
                    singular += 1
                comparisons += 1
    print("phase differences, constrained, nontrivial", trials, comparisons, singular)


def segment_tests():
    # A finite endpoint version of the case of mean weight one.
    checks = positive = costs = 0
    for n in range(2, 10):
        for a, b, c, d in permutations(range(n), 4):
            if a > b or c > d:
                continue
            for i, j in combinations(range(n), 2):
                checks += 1
                if all(
                    (2 * a <= k <= 2 * b) + (2 * c <= k <= 2 * d) == 1
                    for k in range(2 * i, 2 * j + 1)
                ):
                    assert (a <= i and j <= b) or (c <= i and j <= d)
                    positive += 1
        for length, gap in product(range(1, n), repeat=2):
            # Integer starts, intervals half-open. Count hits of 0 missing gap.
            tested = sum(not (x <= gap < x + length) for x in range(1 - length, 1))
            assert tested == min(length, gap) > 0
            costs += 1
    print("segments, single covers, endpoint costs", checks, positive, costs)


if __name__ == "__main__":
    unit_tests()
    weyl_tests()
    agreement_tests()
    covering_tests()
    phase_tests()
    segment_tests()
