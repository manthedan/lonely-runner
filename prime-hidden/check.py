"""Finite checks for the real-profile and hidden-coordinate arguments."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod


def projection_profiles():
    # Fixed real gaps need not determine the marks.
    primes = (2, 3, 5, 7)
    m = prod(primes)
    units = [x for x in range(m) if gcd(x, m) == 1]
    marks = [(units[i] * x + i * i) % m for x in range(m) for i in range(4)]
    n = len(marks)
    assert len(set(Counter(marks).values())) == 1
    tests = errors = 0
    for gap in range(1, 56):
        records = [(marks[i], marks[(i + gap) % n]) for i in range(n)]
        for keep in (primes[:1], primes[1:3], primes):
            groups = {}
            for x, y in records:
                key = tuple((x - y) % p == 0 for p in keep)
                groups.setdefault(key, []).append((x, y))
            for key, pairs in groups.items():
                b = Q(len(pairs), n)
                bessel = Q(0)
                for p in primes:
                    a = Counter(x % p for x, y in pairs)
                    bprime = Counter(x % p for x, y in pairs if (x - y) % p == 0)
                    retained = Counter()
                    for x, y in records:
                        if (x - y) % p:
                            continue
                        j = x % p
                        new = (x - j) // p, (y - j) // p
                        agreement = tuple(
                            q == p or (new[0] - new[1]) % q == 0 for q in keep
                        )
                        if agreement == key:
                            retained[j] += 1
                    assert retained == bprime
                    bessel += sum((Q(p * a[j], n) - b) ** 2 for j in range(p)) / p
                    cost = sum(a[j] * (a[j] - bprime[j]) for j in range(p))
                    loss = Q(p * cost, n * len(pairs))
                    assert loss <= 1 - Q(sum(bprime.values()), len(pairs))
                    tests += p
                    errors += cost > 0
                assert bessel <= b - b * b
    assert errors > 0
    print("projected profile residues", tests, "nonzero restriction losses", errors)


def density_norms():
    # Input locations have unit volume, pulled-back output locations volume d.
    total = sharp = 0
    for d in (2, 3, 4):
        for data in product(range(3), repeat=3 * d):
            matrix = [data[i * d : (i + 1) * d] for i in range(3)]
            old = sum(sum(row) ** 2 for row in matrix)
            new = [d * sum(row[j] ** 2 for row in matrix) for j in range(d)]
            assert sum(new) <= old * d
            assert (sum(new) == old * d) == all(
                sum(a > 0 for a in row) <= 1 for row in matrix
            )
            total += 1
            sharp += sum(new) == old * d
    print("density norm inequalities", total, "equalities", sharp)


def level_sets():
    primes = (2, 3, 5)
    modulus = prod(primes) ** 2
    cells = [
        (x, (x * x + x + 1) % 7, (17 * y + x) % modulus)
        for x in range(7)
        for y in range(modulus)
    ]
    levels = Counter(w for x, w, r in cells)
    comparisons = 0
    for d in range(1, modulus + 1):
        if modulus % d:
            continue
        sub = Counter((r % d, w) for x, w, r in cells)
        for w, size in levels.items():
            for j in range(d):
                assert sub[j, w] * d == size
                comparisons += 1
    print("residue and level comparisons", comparisons)


def tube_checks():
    # Cyclic windows in integer time. Every good pair supplies a long common
    # interval of reference origins at nearby displacements.
    n = 9
    comparisons = 0
    for bits in product(range(2), repeat=n):
        points = [i for i, bit in enumerate(bits) if bit]
        if not points:
            continue
        prev = {x: (x - points[j - 1]) % n or n for j, x in enumerate(points)}
        ref = [min((x - t) % n for x in points) + t for t in range(3 * n)]
        for tau in range(1, 6):
            good = [x for x in points if prev[x] >= tau]
            for gap, count in Counter((y - x) % n for x in good for y in good).items():
                for a in range(-(tau // 2), tau // 2 + 1):
                    t = gap + a
                    freq = sum(ref[i + t] - ref[i] == gap for i in range(n, 2 * n))
                    assert freq >= (tau - abs(a)) * count
                    comparisons += 1
    print("reference gap comparisons", comparisons)


def jacobians():
    checks = 0
    for d in range(1, 81):
        for r in range(1, 7):
            for a in range(1, 41):
                for b in range(1, 8):
                    det = Q(a, b)
                    real = det / d ** (r - 1)
                    finite = Q(d**r, 1) / det
                    assert finite * real == d
                    checks += 1
    print("volume comparisons", checks)


if __name__ == "__main__":
    projection_profiles()
    density_norms()
    level_sets()
    tube_checks()
    jacobians()
