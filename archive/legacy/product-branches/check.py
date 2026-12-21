"""Exact finite checks for projective digits over products of primes."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod


def subsets(xs):
    for i in range(len(xs) + 1):
        yield from combinations(xs, i)


def lifts():
    """Digit restrictions for every subproduct of 2*3*5."""
    primes = (2, 3, 5)
    d = prod(primes)
    positions = 0
    incidences = 0
    nonprimitive = 0
    pairs = 0
    for a, b in ((0, 1), (1, 4), (8, 13), (10, 11)):
        points = [
            (v, n)
            for v in range(1, 340)
            if gcd(v, d) == 1
            for n in range(v + 1)
            if abs(a * v - n * b) * 5 <= 2 * b
        ]
        for coords in subsets(primes):
            q = prod(coords)
            for j in range(q):
                positions += 1
                hits = []
                for v, n in points:
                    g = gcd(v, n)
                    condition = all((n // g + (v // g) * j) % p == 0 for p in coords)
                    n1 = (n + j * v + q // 2) // q
                    assert condition == (abs((a + j * b) * v - n1 * b * q) * 5 <= 2 * b)
                    if condition:
                        incidences += 1
                        nonprimitive += int(g > 1)
                        assert g == gcd(v, n1)
                        hits.append((v, n))
                for (v, n), (w, m) in combinations(hits, 2):
                    det = v * m - w * n
                    assert det % (q * gcd(v, n) * gcd(w, m)) == 0
                    if det:
                        pairs += 1
    return positions, incidences, nonprimitive, pairs


def indicators():
    """Check dense branch tables and repeated-prime exclusions."""
    branching = (3, 4, 6, 8)
    scale = prod(branching)
    samples = list(product(*(range(n) for n in branching)))
    assert len(samples) == scale
    tables = 0
    pairs = 0
    checks = 0
    for seed in range(1, 12):
        matches = {
            (i, k): {
                (a, b)
                for a in range(branching[i])
                for b in range(branching[k])
                if (a * (k + seed) + b * (seed + i) + a * b + i * k) % 7 < seed % 6 + 1
            }
            for i in (0, 1)
            for k in (2, 3)
        }
        polynomials = {}
        disjoint = 0
        for sample in samples:
            vals = {}
            successful = []
            for (i, k), table in matches.items():
                value = sum(
                    (branching[i] * (a == sample[i]) - 1)
                    * (branching[k] * (b == sample[k]) - 1)
                    for a, b in table
                )
                vals[i, k] = value * (scale // branching[i] // branching[k])
                if (sample[i], sample[k]) in table:
                    successful.append((i, k))
            polynomials[sample] = vals
            dd = sum(1 for x, y in product(successful, repeat=2) if not set(x) & set(y))
            disjoint += dd
            pairs += len(successful) ** 2
            if len(successful) > 0:
                m = max(Counter(a for x in successful for a in x).values())
                assert dd >= len(successful) * (len(successful) - 2 * m)
                checks += 1

        assert disjoint == sum(
            len(matches[x]) * len(matches[y])
            for x, y in product(matches, repeat=2)
            if not set(x) & set(y)
        )
        for x, y in combinations(matches, 2):
            assert sum(values[x] * values[y] for values in polynomials.values()) == 0
            tables += 1
        products = [
            tuple(
                vals[x] * vals[y]
                for x, y in combinations(matches, 2)
                if not set(x) & set(y)
            )
            for vals in polynomials.values()
        ]
        for slot in range(4):
            projected = Counter()
            for s, (v, w) in zip(samples, products, strict=True):
                projected[s[:slot] + s[slot + 1 :]] += v + w
            assert all(val == 0 for val in projected.values())
    return tables, pairs, checks


def exponents():
    """Worst corner estimates in (7), (11), (12) and the freeze step."""
    corners = 0
    for gamma in (Fraction(0), Fraction(2, 5)):
        for u in (Fraction(0), Fraction(1, 1000)):
            assert Fraction(383, 1000) - gamma <= Fraction(77, 100) * (
                Fraction(1003, 2000) - gamma - 2 * u
            )
            corners += 1
    ratios = 0
    for beta in range(1001):
        # units u/1000, include endpoints
        bound = max(beta, 2 * beta - 230)
        assert 10 * bound <= 19 * beta
        if beta <= 100:
            assert bound == beta
        if beta >= 500:
            bound = max(beta + 385, 2 * beta - 230, (4 * beta - 230) // 2)
            assert bound <= 2 * beta - 115
            assert 10 * bound <= 19 * beta
        ratios += 1
    assert 115 * 96 > 40 * 100
    return corners, ratios


def intervals():
    """Certification at the shortest allowed groups with varied retained sizes."""
    lengths = 0
    for delta in (
        Fraction(999, 1000),
        Fraction(1, 2),
        Fraction(1, 10),
        Fraction(1, 10**12),
    ):
        m1 = int(10**14 / delta**2) + 1
        assert delta / 100 > Fraction(20, m1)
        for i in range(5):
            mi = m1 * 1000**i
            for m in (int(mi * delta / 101), mi // 7, mi):
                step = Fraction(2, 1000 * mi**2)
                maxstep = Fraction(1005, 1000 * mi)
                for r in (m // 3, (2 * m + 2) // 3):
                    assert r * (m - r) * step > 2 * maxstep
                assert 0 < (m + 2) // 3 * maxstep < Fraction(49 * m, 100 * mi)
                assert Fraction((2 * m) // 3, mi) > Fraction(51 * m, 100) * maxstep
                lengths += 1
    return lengths


if __name__ == "__main__":
    print("Lifted points", lifts())
    print("Tables", indicators())
    print("Exponent bounds", exponents())
    print("Lengths", intervals())
