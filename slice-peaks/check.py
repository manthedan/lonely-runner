"""Finite checks for the translated progression estimate."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, lcm


def lifts():
    denominators = multiple = trials = 0
    for g, q in product(range(1, 27), range(1, 34)):
        for a in range(q):
            if gcd(a, q) > 1:
                continue
            factors = Counter()
            for j in range(g):
                numerator = a + q * j
                c = gcd(numerator, g * q)
                assert c == gcd(numerator, g) and gcd(c, q) == 1
                assert Fraction(numerator, q * g).denominator == q * g // c
                factors[c] += 1
                denominators += 1
                multiple += c > 1
            assert all(m <= g // c for c, m in factors.items())
            for k in range(1, g + 1):
                if g % k == 0 and gcd(k, q) == 1:
                    assert (
                        sum(hits for c, hits in factors.items() if not c % k) == g // k
                    )
                    trials += 1
    print("Lifts", denominators, multiple, trials)


def spacing():
    tests = branches = 0
    for R, n, d in product(range(2, 9), range(1, 11), range(1, 8)):
        phases = Counter()
        for r in range(R, 2 * R):
            if gcd(r, n) > 1:
                continue
            for a in range(d * r):
                if gcd(a, d * r) > 1:
                    continue
                value = Fraction((a * n) % r, r)
                assert value.denominator == r
                phases[value] += 1
                branches += 1
        assert max(phases.values(), default=0) <= d
        row = sorted(phases)
        if not row:
            continue
        for x, y in zip(row, row[1:] + [row[0] + 1], strict=True):
            assert 4 * R * R * (y - x) >= 1
            tests += 1
    print("Spacing", tests, branches)


def branch_square():
    checks = killed = costs = 0
    for g, b, d in product(range(1, 31), range(1, 15), range(1, 16)):
        c = g // gcd(g, b)
        h = c // gcd(c, d)
        for difference in range(-11, 12):
            active = not (b * d * difference) % g
            assert active == (not difference % h)
            if not active:
                # Complete sum of roots of unity, equal multiplicities.
                counts = Counter((b * d * difference * j) % g for j in range(g))
                root_step = gcd(g, b * d * difference)
                assert counts == Counter({x: root_step for x in range(0, g, root_step)})
                killed += 1
            checks += 1
        for L in range(1, 10):
            groups = Counter(n % h for n in range(L, 2 * L))
            assert max(groups.values()) * h <= L + h
            costs += 1
    print("Branches", checks, killed, costs)


def square():
    tests = equations = choices = 0
    for N, M, parts in product(range(2, 17), range(1, 10), range(1, 5)):
        r = Counter(
            v - w for v, w in product(range(N), repeat=2) if v % parts == w % parts
        )
        assert max(r.values()) <= N and sum(r.values()) <= N**2
        multipliers = [m for m in range(-M, M + 1) if m]
        frequencies = Counter()
        for m, x in product(multipliers, r):
            frequencies[m * x] += r[x]
        zero = 4 * M * M * N * N
        lhs = sum(c * c for c in frequencies.values())
        rhs = zero
        for m, x in product(multipliers, r):
            if not x:
                continue
            for n in multipliers:
                if (m * x) % n:
                    continue
                y = -m * x // n
                rhs += r[x] * r[y]
                choices += 1
        assert lhs == rhs
        equations += lhs
        tests += 1
    print("Squares", tests, choices, equations)


def cutoff():
    triples = grids = 0
    for x, y, z in product(range(1, 35), repeat=3):
        assert x // gcd(x, y, z) == lcm(x // gcd(x, y), x // gcd(x, z))
        triples += 1
    for b, g, q in product(range(1, 30), range(1, 13), range(1, 33)):
        indices = [x for x in range(-23, 24) if not (b + g * x) % q]
        if not indices:
            continue
        h = gcd(q, g)
        assert b % h == 0 and gcd(b, g) % h == 0
        assert all((x - indices[0]) % (q // h) == 0 for x in indices)
        assert len(indices) * q <= q + 46 * gcd(g, b)
        grids += 1
    print("Cutoff", triples, grids)


if __name__ == "__main__":
    assert __debug__
    lifts()
    spacing()
    branch_square()
    square()
    cutoff()
