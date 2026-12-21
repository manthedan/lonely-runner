"""Exact finite checks for Two reciprocal factors. No external packages."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd, prod


def denominators():
    count = 0
    for n in range(2, 10):
        for k in (1, 2, 3):
            for seq in product(range(1, n + 1), repeat=k):
                u = prod(seq)
                v = sum((2 * a + (-1) ** a) * (u // a) for a in seq)
                reduced = u // gcd(u, v)
                for i, x in enumerate(seq):
                    others = prod(gcd(x, y) for j, y in enumerate(seq) if j != i)
                    assert others % (x // gcd(x, reduced)) == 0
                    count += 1
    return count


def fractions():
    classes = Counter()
    for amax in (4, 6, 9):
        for t in (-19, 0, 9, 7 * 10**30 + 5):
            numerators = {a: t * a // 7 + (-1) ** a for a in range(1, amax + 1)}
            for d in range(2, 48):
                base = [a for a, r in numerators.items() if gcd(a, d * r) == 1]
                for k in (1, 2, 3):
                    groups = defaultdict(dict)
                    for seq in product(base, repeat=k):
                        u = prod(seq)
                        v = sum(numerators[a] * (u // a) for a in seq)
                        assert abs(7 * v - k * t * u) <= 14 * k * amax ** (k - 1)
                        z = sum(numerators[a] * pow(a, -1, d) for a in seq) % d
                        assert (v - z * u) % d == 0
                        groups[z].setdefault((u, v), seq)
                    for subset in groups.values():
                        x, y = next(iter(subset))
                        rank_two = any(x * v != y * u for u, v in subset)
                        if rank_two:
                            # Three vertices per triangle, area at least d/2.
                            assert d * len(subset) <= 48 * k * amax ** (2 * k - 1)
                        else:
                            for first, second in combinations(subset.values(), 2):
                                whole = prod(first + second)
                                for a in first + second:
                                    assert whole % (a * a) == 0
                        classes[1 + rank_two] += 1
    return classes[1], classes[2]


def coincidences():
    cases = 0
    for m in range(2, 16):
        for size in range(1, min(5, m) + 1):
            for p in combinations(range(m), size):
                total = 0
                for u in range(m):
                    sums = Counter((a + u * b) % m for a in p for b in p)
                    total += sum(n * n for n in sums.values())
                cnt = Counter(gcd(b - b1, m) for b in p for b1 in p)
                grouped = 0
                for e, pairs in cnt.items():
                    fibers = Counter(a % e for a in p)
                    assert max(fibers.values()) * len(fibers) <= len(
                        {(a + b) % m for a in p for b in p}
                    )
                    grouped += e * pairs * sum(n * n for n in fibers.values())
                assert total == grouped
                cases += 1
    return cases


def factor_splits():
    cases = nonunits = 0
    for x in range(3, 81):
        y = x - 1
        for i, j in product(range(1, 13), repeat=2):
            f = i * j
            e = gcd(f, x)
            q = x // e
            if q == 1:
                continue
            r, s = 3 * i - 1, 1 - 2 * j
            a, b = i * i + 7, j - 3
            for h in (1, 2, 3, 6):
                nu = h * r * s + j * a + i * b
                if nu % e:
                    continue
                z = -(nu // e) * y * pow(f // e, -1, q) % q
                assert (nu * y + f * z) % x == 0
                for e1 in range(1, i + 1):
                    if e % e1 or i % e1 or j % (e // e1):
                        continue
                    e2 = e // e1
                    ii, jj = pow(i // e1, -1, q), pow(j // e2, -1, q)
                    left = h * r * s * ii * jj + e2 * a * ii + e1 * b * jj
                    assert (left * y + e * z) % q == 0
                    cases += 1
                    nonunits += gcd(e, q) > 1
    return cases, nonunits


if __name__ == "__main__":
    print("Fraction classes by rank", fractions())
    print("Scalar counts", coincidences())
    print("Denominator divisibilities", denominators())
    print("Factor splits and nonunit cases", factor_splits())
