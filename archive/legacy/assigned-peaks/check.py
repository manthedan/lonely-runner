"""Exact finite checks for the rational assignment estimates."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd


def branches():
    cases = matched = multiple = lifts = 0
    for m, q in product(range(1, 13), range(1, 15)):
        g = gcd(q, m)
        for den in range(2, 16):
            for num in range(den):
                # All integral n with |q s - n| <= 3/4.
                for n in range(q * num // den, q * num // den + 2):
                    if 4 * abs(q * num - n * den) > 3 * den:
                        continue
                    cases += 1
                    js = [j for j in range(m) if (n + q * j) % m == 0]
                    assert len(js) == (g if n % g == 0 else 0)
                    matched += bool(js)
                    multiple += len(js) > 1
                    for j in js:
                        a = (n + q * j) // m
                        assert Fraction(num + den * j, den * m) - Fraction(
                            a, q
                        ) == Fraction(q * num - n * den, den * m * q)
                        lifts += 1
    print("Branches", cases, matched, multiple, lifts)


def lattice():
    records = full_rank = same_line = 0
    for Q, Y in product(range(1, 15), (7, 13, 31, 67, 149, 223)):
        for u in range(1, 6):
            for j in range(19):
                # |q| <= 2Q, |q j/19 - n| <= Q u/Y.
                bound = Q * u * 19
                points = [
                    (q, n)
                    for q in range(Q, 2 * Q + 1)
                    for n in range(
                        (q * j * Y - bound + 19 * Y - 1) // (19 * Y),
                        (q * j * Y + bound) // (19 * Y) + 1,
                    )
                ]
                if not points:
                    continue
                records += 1
                b = Fraction(points[0][1], points[0][0])
                if any(n * b.denominator != q * b.numerator for q, n in points):
                    full_rank += 1
                    # Triangulate ±points and 0. At least 2|points| cells.
                    assert len(points) * Y <= 8 * Q**2 * u
                else:
                    same_line += 1
                    assert all(q % b.denominator == 0 for q, n in points)
                    assert len(points) * b.denominator <= 2 * Q
                    assert abs(b - Fraction(j, 19)) <= Fraction(u, Y)
    print("Lattice", records, full_rank, same_line)


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def cost():
    families = totals = 0
    for M, Q in product(range(1, 15), range(1, 21)):
        for skip in (1, 2, 3, 4):
            D = range(Q, 2 * Q + 1, skip)
            pairs = sum(gcd(m, Q) for m in range(M, M * 2 + 1))
            assert pairs <= 2 * M * len(divisors(Q))
            good = [e for e in range(1, 2 * Q + 1) if sum(q % e == 0 for q in D) >= M]
            assert len(good) * M <= sum(len(divisors(q)) for q in D)
            assert sum(good) * M <= 2 * Q * len(good)
            families += 1
            totals += len(good)
    print("Cost", families, totals)


def sampling():
    families = comparisons = tails = 0
    choices = list(product(range(1, 6), range(1, 6)))
    for fam in combinations(choices, 3):
        rounded = {}
        for q, u in fam:
            rounded[q] = max(rounded.get(q, 0), 1 << (u - 1).bit_length())
        raw = sum(q * u for q, u in fam)
        assert sum(q * u for q, u in rounded.items()) <= 2 * raw
        assert len(rounded) ** 2 <= 2 * raw
        families += 1
        for t in range(43):

            def covered(family, t=t):
                # X=43 and t represents the angle t/43.
                return any(min((q * t) % 43, (-q * t) % 43) <= q * u for q, u in family)

            assert not covered(fam) or covered(rounded.items())
            comparisons += 1
    for K, r in product(range(1, 21), range(1, 14)):
        for b in range(1, K + 1):
            numerator = sum(
                comb(K, j) * r**j * (13 - r) ** (K - j) for j in range(b, K + 1)
            )
            assert numerator <= comb(K, b) * r**b * 13 ** (K - b)
            tails += 1
    print("Sampling", families, comparisons, tails)


if __name__ == "__main__":
    assert __debug__
    branches()
    lattice()
    cost()
    sampling()
