"""Finite tests for the simultaneous prime observation. Keep assertions on."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod


def determinant(rows):
    if len(rows) == 2:
        (a, b), (c, d) = rows
        return a * d - b * c
    (a, b, c), (d, e, f), (g, h, i) = rows
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def marking():
    totals = rows_seen = conditional = 0
    for r, primes in [(2, [2, 3, 5, 7, 11]), (3, [2, 3, 5])]:
        for p in primes:
            rows = list(product(range(p), repeat=r))
            counts = Counter()
            vanish = Counter()
            for matrix in product(rows, repeat=r):
                if determinant(matrix) % p != 1:
                    continue
                counts[matrix[0]] += 1
                if not matrix[1][0]:
                    vanish[matrix[0]] += 1
                totals += 1
            assert len(counts) == p**r - 1 and len(set(counts.values())) == 1
            rows_seen += len(counts)
            for z, count in counts.items():
                assert (p - 1) * vanish[z] <= count
                if r == 2:
                    assert p * vanish[z] == (count if z[0] else 0)
                else:
                    forbidden = p if not z[0] else 1
                    assert vanish[z] * (p**r - p) == count * (p ** (r - 1) - forbidden)
                conditional += count
            assert sum(not z[0] for z in counts) == p ** (r - 1) - 1
    return totals, rows_seen, conditional


def perpendicular():
    # Unit disk, prescribed length d, perpendicular spacing p/d.
    # Round each square root up and compare with 3.14159 < pi.
    scale = 10**6
    bounds = terms = empty = 0
    for d in range(1, 601):
        for p in (1, 2, 3, 5, 7, 17, 43, 89, 251, 613):
            total = 0
            for k in range(p, d, p):
                square = (d * d - k * k) * scale**2
                root = isqrt(square) + 1
                assert (root - 1) ** 2 <= square < root**2
                total += 4 * root
                terms += 1
            assert 100000 * p * total <= 314159 * d**2 * scale
            assert (total == 0) == (d <= p)
            bounds += 1
            empty += int(total == 0)
    return bounds, terms, empty


def simultaneous():
    dim = (2, 3, 4)
    primes = (2, 3, 5, 7, 11, 13)
    h = sum(F(1, p) for p in primes)
    weights = {}
    tests = counts = 0
    for r in dim:
        rate = {}
        for p in primes:
            rows = [row for row in product(range(p), repeat=r) if any(row)]
            rate[p] = F(sum(not row[0] for row in rows), len(rows))
            assert rate[p] == F(p ** (r - 1) - 1, p**r - 1)
            counts += len(rows)
        for p in primes:
            q_rest = [q for q in primes if q != p]
            law = Counter()
            for mask in product((False, True), repeat=len(q_rest)):
                mass = prod(
                    rate[q] if hit else 1 - rate[q] for q, hit in zip(q_rest, mask)
                )
                law[sum(mask)] += mass
                tests += 1
            mean = sum(n * value for n, value in law.items())
            variance = sum((n - mean) ** 2 * value for n, value in law.items())
            assert sum(law.values()) == 1 and mean < h and variance < h
            weights[r, p] = rate[p]
    for b in range(1, 5):
        for dims in product(dim, repeat=b):
            weighted = sum(
                F(p**b, p) * prod(weights[r, p] for r in dims) for p in primes
            )
            assert 0 < weighted < h
            tests += 1
    k = F(297156, 10**6)
    assert 2 * k * (1 + k) ** 2 < 1 and (1 - k) ** 2 < 4 * F(1235, 10000)
    return counts, tests


if __name__ == "__main__":
    print("markings", *marking())
    print("perpendicular", *perpendicular())
    print("simultaneous", *simultaneous())
