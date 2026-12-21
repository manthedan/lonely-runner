"""Integer diagnostics for arbitrary reduced rows."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import ceil, floor, gcd, lcm


@cache
def phi(n):
    return sum(gcd(k, n) == 1 for k in range(n))


def local():
    """(4) on complete periods for both numerators."""
    height = 24
    periods = branches = allowed = shared = diagonal = 0
    for q, r in product(range(1, height + 1), repeat=2):
        c = gcd(q, r)
        a, b = q // c, r // c
        good = Counter()
        all_pairs = Counter()
        period = lcm(q, r)
        for n, m in product(range(q), range(r)):
            d = (a * m - b * n) % period
            branches += 1
            all_pairs[d] += 1
            if gcd(q, n) == gcd(r, m) == 1:
                allowed += 1
                assert gcd(d, a * b) == 1
                good[d] += 1
        for d in range(1, period + 1):
            periods += 1
            shared += c > 1
            diagonal += q == r
            assert all_pairs[d % period] == c
            assert (
                good[d % period] * q * r * phi(a * b) * phi(d)
                <= c * phi(q) * phi(r) * a * b * d
            )
    print(
        "CRT, solutions, primitive, shared, same",
        periods,
        branches,
        allowed,
        shared,
        diagonal,
    )


def order(q, p):
    j = 0
    while q % p == 0:
        j += 1
        q //= p
    return j


def hits(q, t, width):
    return range(ceil(q * t - width), floor(q * t + width) + 1)


def laws(rows, p):
    classes = defaultdict(list)
    reduced = {}
    for q, w in rows.items():
        j = order(q, p)
        classes[j].append((q, w))
        for e in range(j + 1):
            b = q // (p**e)
            reduced[b] = max(reduced.get(b, F(0)), w / (p**e))
    return classes, reduced


def primitive(rows, t):
    return {F(n, q) for q, w in rows.items() for n in hits(q, t, w) if gcd(n, q) == 1}


def raw(level, t, p):
    return [
        F(n, q)
        for q, w in level
        for n in hits(q, t, w)
        if gcd(n, q // p ** order(q, p)) == 1
    ]


def measures(rows, p):
    pieces = defaultdict(F)
    target = defaultdict(F)
    for q, w in rows.items():
        j = order(q, p)
        core = q // p**j
        mean = 2 * w * phi(core) / core
        for d in range(j + 2):
            b = p * q // p**d
            measured = F(2 * w * phi(b), p**d * b)
            assert measured <= mean / p**d
            pieces[d] += measured
            target[d] += mean / p**d
    assert all(pieces[d] <= target[d] for d in pieces)
    assert sum(pieces.values()) == sum(
        2 * w * phi(q // p ** order(q, p)) / (q // p ** order(q, p))
        for q, w in rows.items()
    )


def projected():
    unions = raw_size = dups = shifts = split = translated = 0
    for p in (2, 3, 5):
        for case in (0, 1):
            rows = {q: F((q * 7 + 2) % 11 + 1, 4 + 31 * case) for q in range(1, 13)}
            classes, reduced = laws(rows, p)
            measures(rows, p)
            for t in [F(i, 29) for i in range(29)]:
                union = set()
                for j, level in classes.items():
                    values = raw(level, t, p)
                    assert len(set(values)) == len(values)
                    raw_size += len(values)
                    dups += len(union.intersection(values))
                    union.update(values)
                    moved = raw(level, t + F(1, p**j), p)
                    assert {z - F(1, p**j) for z in moved} == set(values)
                    translated += len(moved)

                    means = Counter()
                    for k in range(p):
                        v = t + F(k, p ** (j + 1))
                        for q, w in level:
                            u = q // p**j
                            for n in hits(q, v, w):
                                if gcd(n, u) == 1:
                                    means[(q, p * n - k * u)] += 1
                                    shifts += 1
                    expected = Counter()
                    for q, w in level:
                        for m in hits(p * q, t, p * w):
                            if gcd(m, q // p**j) == 1:
                                expected[(q, m)] += 1
                                d = j + 1 - order(F(m, p * q).denominator, p)
                                assert 0 <= d <= j + 1
                                split += d > 0
                    assert means == expected and all(v == 1 for v in expected.values())
                assert union == primitive(reduced, t)
                assert union >= primitive(rows, t)
                unions += 1
    print(
        "unions, raw hits, duplicates, shifts, reduced, translations",
        unions,
        raw_size,
        dups,
        shifts,
        split,
        translated,
    )


def units(m):
    return [r for r in range(m) if gcd(r, m) == 1]


def dilation():
    forward = imprimitive = pairs = checks = inverses = wide = 0
    for p in (2, 3, 5):
        rows = {q: F(q * 7 % 13 + 1, 7) for q in range(1, 11)}
        classes, _ = laws(rows, p)
        for t in [F(i, 19) for i in range(19)]:
            assigned = set()
            for j in sorted(classes, reverse=True):
                old = set(raw(classes[j], t, p)) - assigned
                assigned.update(old)
                for r in units(p**j):
                    s = p * t + F(r, p**j)
                    new = {}
                    for z in old:
                        q = z.denominator * p ** (j - order(z.denominator, p))
                        assert q in rows
                        image = p * z + F(r, p**j)
                        assert image.denominator == q
                        assert abs(s - image) * q <= p * rows[q]

                        assert image not in new
                        new[image] = z
                        forward += 1
                        imprimitive += z.denominator != q
                        wide += abs(s - image) >= 1
                        possible = 0
                        options = units(p**j)
                        for v, k in product(options, range(p)):
                            origin = (image - F(v, p**j) + k) / p
                            good = q % origin.denominator == 0
                            assert good == (
                                (image.numerator - v * (q // p**j) + k * q) % p == 0
                            )
                            possible += good
                            checks += 1
                        assert 0 < (p - 1) * possible <= p * len(options)
                        inverses += possible
                    for a, b in combinations(new, 2):
                        d = lcm(a.denominator, b.denominator)
                        assert d * (a - b) == p * d * (new[a] - new[b])
                        assert (d * (a - b)) % p == 0
                        pairs += 1
    print(
        "forward, imprimitive, pairs, inverse tests, allowed, wide",
        forward,
        imprimitive,
        pairs,
        checks,
        inverses,
        wide,
    )


if __name__ == "__main__":
    local()
    projected()
    dilation()
