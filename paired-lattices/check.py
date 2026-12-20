"""Exact finite checks for aggregate projection and reversed paths."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations
from math import gcd, lcm


def square():
    """Two coprime tests at the same preimage equal one coarse collision."""
    branches = diagonal = cross = cells = 0
    primes = (2, 3, 5, 7)
    for d in (23, 30, 42, 60, 105):
        bins = {n for n in range(d) if (n * n + 3) % 11 < 8}
        pre = defaultdict(dict)
        coarse = defaultdict(list)
        for p in primes:
            for n in bins:
                coarse[p * n % d].append((p, n))
                for i in range(p):
                    f = Fraction(n + i * d, p * d)
                    assert p not in pre[f]
                    pre[f][p] = n
                    branches += 1
        collision = set()
        for f, rec in pre.items():
            diagonal += len(rec)
            for p, q in permutations(rec, 2):
                key = (q, rec[p], p, rec[q])
                assert (q * rec[p] - p * rec[q]) % d == 0
                assert key not in collision
                collision.add(key)
        pair = {
            (q, n, p, m)
            for rows in coarse.values()
            for q, n in rows
            for p, m in rows
            if p != q
        }
        assert collision == pair
        assert sum(len(row) ** 2 for row in pre.values()) == len(pair) + sum(
            primes
        ) * len(bins)
        cross += len(pair)
        cells += len(pre)
    assert branches == diagonal
    print("Preimage cells, diagonal and cross terms", cells, diagonal, cross)


def projection():
    """Recover the two auxiliary rows from two unrestricted items."""
    primes = (2, 3, 5)
    systems = (7, 11, 13)
    legs = nonzero = bins = merged = 0
    for d in (10, 21):
        selected = {n for n in range(d) if (n * n + 1) % 7 < 5}
        groups = defaultdict(set)
        for i in range(d):
            allowed = [p for p in primes if p * i % d in selected]
            slots = Counter()
            predicted = 0
            for p in allowed:
                for q in primes:
                    if q == p:
                        continue
                    y, star = p * i % d, q * i % d
                    assert p * star % d == q * y % d
                    items = set()
                    inverse = {}
                    for r in systems:
                        for a in range(r):
                            x = Fraction(star + a * d, r * d)
                            b = p * x % 1
                            if b.denominator != 1 and b.numerator % 5 == 0:
                                continue
                            assert (r, b) not in inverse
                            inverse[r, b] = x
                            items.add((r, b))
                    predicted += len(allowed) * len(items) ** 2

                    for r1, r2 in permutations(systems, 2):
                        prod = r1 * r2
                        den = prod * d
                        for n in range(i, den, d):
                            u = p * n % den
                            end = q * n % den
                            assert (u % d, end % d) == (y, star)
                            x1, x2 = (Fraction(r * end, den) % 1 for r in (r2, r1))
                            a1, a2 = (r1, p * x1 % 1), (r2, p * x2 % 1)
                            if a1 not in items or a2 not in items:
                                continue
                            assert (inverse[a1], inverse[a2]) == (x1, x2)
                            slots[p, q, a1, a2] += 1
                            iz, v = divmod(q * u, den)
                            jp, v2 = divmod(p * end, den)
                            assert v == v2
                            z = -((jp - iz) * pow(q, -1, p) % p)
                            assert p * n == u - z * den
                            assert p * (q * n // den) == iz - jp - q * z
                            groups[n, prod].add(p)
                            nonzero += z != 0
                            legs += 1
            assert all(value == 1 for value in slots.values())
            assert len(allowed) * sum(slots.values()) <= predicted
            bins += int(bool(slots))
        for (n, _), labels in groups.items():
            assert all(p * n % d in selected for p in labels)
            merged += len(labels) >= 2
    print(
        "Weighted cells, legs, nonzero residues, repeated cells",
        bins,
        legs,
        nonzero,
        merged,
    )


def reverse():
    """Include rational paths with all possible exception patterns."""
    primes = (2, 3, 5, 7)
    patterns = Counter()
    first = {}
    both = count = rank = 0
    for den in (1, 2, 5, 6, 11, 13, 17):
        for n in range(den):
            if gcd(n, den) != 1:
                continue
            for q1, p1, q2, p2 in permutations(primes, 4):
                for i1 in range(q1):
                    for i2 in range(q2):
                        j1, k1 = divmod(p1 * (n + i1 * den), q1 * den)
                        j2, k2 = divmod(p2 * (n + i2 * den), q2 * den)
                        y1 = Fraction(k1, q1 * den)
                        y2 = Fraction(k2, q2 * den)
                        c1 = q1 * j1 - p1 * i1
                        c2 = q2 * j2 - p2 * i2
                        assert p1 * n == (q1 * y1 + c1) * den
                        assert p2 * n == (q2 * y2 + c2) * den

                        a, b, c = p2 * q1, p1 * q2, p1 * c2 - p2 * c1
                        assert gcd(a, b) == 1 and a * y1 - b * y2 == c
                        a0, b0, c0 = first.setdefault((y1, y2), (a, b, c))
                        det = b * a0 - a * b0
                        if det:
                            assert det * y1 == c0 * b - c * b0
                            assert det * y2 == c0 * a - c * a0
                            rank += 1
                        m = lcm(y1.denominator, y2.denominator)
                        assert m % den == 0
                        ex = ((m // den) % q1 == 0, (m // den) % q2 == 0)
                        patterns[ex] += 1
                        if not ex[0]:
                            assert m % q1 and (n + i1 * den) % q1 == 0
                        if not ex[1]:
                            assert m % q2 and (n + i2 * den) % q2 == 0
                        if all(ex):
                            assert y1.denominator % q1 == y2.denominator % q2 == 0
                            assert (
                                m % (q1 * y2.denominator)
                                == m % (q2 * y1.denominator)
                                == 0
                            )
                            both += 1
                        count += 1
    assert len(patterns) == 4
    print("Reversed paths, paired exceptions, independent records", count, both, rank)


if __name__ == "__main__":
    square()
    projection()
    reverse()
