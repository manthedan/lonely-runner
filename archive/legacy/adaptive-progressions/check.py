"""Finite checks for progressions chosen after a random dilation."""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations, product
from math import gcd
from random import Random

if not __debug__:
    raise RuntimeError("Use assertions")

SIZES = ((19, 73), (25, 131), (31, 193), (43, 389))


def centered(x, p):
    return min(x % p, (-x) % p)


@cache
def divisors(x):
    return tuple(j for j in range(1, x + 1) if x % j == 0)


def check_quotients():
    cells = tests = winners = 0
    rng = Random(833138)
    for n, p in SIZES:
        assert n * n <= 5 * p and 4 * p <= n * n
        assert len(divisors(p)) == 2
        k = p // n
        assert 2 * k * k < p
        units = range(1, p)
        labels = [
            set(range(1, n + 1)),
            {j * j % p for j in range(1, n + 1)},
            set(rng.sample(units, n)),
            set(rng.sample(units, n // 2)),
        ]
        for index, original in enumerate(labels):
            b = original.union(p - a for a in original)
            quotient = {r * pow(a, -1, p) % p for r in range(1, k + 1) for a in b}
            if index == 0:
                assert len(quotient) == p - 1
            classes = {centered(a, p) for a in original}
            owners = {}
            for a in classes:
                banned = {
                    v
                    for v in range(2, k + 1)
                    if any(
                        gcd(u, v) == 1 and a * u * pow(v, -1, p) % p in b
                        for u in range(1, v)
                    )
                }
                retained = set()
                for r in range(1, k + 1):
                    x = centered(a * pow(r, -1, p), p)
                    minimal = all(x * j % p not in b for j in range(1, r))
                    assert minimal == (not banned.intersection(divisors(r)))
                    cells += 1
                    if minimal:
                        assert x not in owners
                        owners[x] = (a, r)
                        retained.add(r)
                        assert retained.issuperset(divisors(r))
                        winners += 1
            assert len(owners) * 2 == len(quotient)
            for y in units:
                hits = {y * a % p for a in b}
                for e in range(1, n):
                    test = any(e * j in hits for j in range(1, k + 1))
                    assert test == (y * pow(e, -1, p) % p in quotient)
                    assert test == (centered(e * pow(y, -1, p), p) in owners)
                    tests += 1
    return cells, winners, tests


def check_pairs():
    rng = Random(535951)
    cases = 0
    for n, p in SIZES:
        units = range(1, p)
        b = set(rng.sample(units, 2 * n))
        pairs = [(a, z) for a, z in product(b, repeat=2) if (a * 17 + z) % 17 < 5]

        def ratios(pairs, p=p):
            return Counter(a * pow(z, -1, p) % p for a, z in pairs)

        mult = ratios(pairs)
        all_mult = ratios(product(b, repeat=2))
        energy = sum(m * m for m in all_mult.values())
        for h in (1, 2, n // 2, n):
            d = rng.choice(units)
            c = rng.randrange(p)
            window = {(c + d * i) % p for i in range(1, h * (p // n) + 1)} - {0}
            iw = ratios(product(window, repeat=2))
            observed = sum(
                y * a % p in window and y * z % p in window
                for y in units
                for a, z in pairs
            )
            assert observed == sum(m * iw[t] for t, m in mult.items())
            diff = observed * (p - 1) - len(pairs) * len(window) ** 2
            sq = sum(((p - 1) * iw[t] - len(window) ** 2) ** 2 for t in units)
            assert diff**2 <= energy * sq
            cases += (p - 1) * len(pairs)
    return cases


def check_products():
    count = records = 0
    for t in range(2, 50):
        k = 2 * t + 1
        scales = range(t // 2 + 1, t + 1)
        # Compare the first law and a harmonic mixture over smaller divisors.
        small = range(1, t // 2 + 1)
        first = Counter(e * r for e in scales for r in range(1, k + 1))
        harmonics = sum(Fraction(1, d) for d in small)
        second = Counter()
        for d in small:
            for m in range(d, t * k + 1, d):
                second[m] += Fraction(1, d * ((t * k) // d)) / harmonics
        assert sum(second.values()) == 1
        for m, mass in first.items():
            assert mass <= sum(d in scales for d in divisors(m))
            assert second[m] * (t * k) * harmonics >= sum(
                d in small for d in divisors(m)
            )
        for e, r in product(scales, range(1, k + 1)):
            a0, b0 = divisors(e), divisors(r)
            assert len(divisors(gcd(e, r))) * len(divisors(e * r)) >= len(a0) * len(b0)
            used = set()
            for d in divisors(e * r):
                if d not in scales:
                    continue
                a = e // gcd(e, d)
                b = d // gcd(e, d)
                assert a in a0 and b in b0 and a < 2 * b and b < 2 * a
                assert e // a * b == d and (a, b) not in used
                used.add((a, b))
                records += 1
            count += 1
    return count, records


def check_progressions():
    total = planar = line = samples = 0
    for n, p in SIZES[:2]:
        # An affine lattice translated by a and a selection of its points.
        for h in (2, 4, 8):
            q = h * (p // n)
            for a in range(0, p, 5):
                for b in range(1, p):
                    pts = [
                        (j, (a + b * j) % p)
                        for j in range(1, n + 1)
                        if 1 <= (a + b * j) % p <= q
                    ]
                    total += 1
                    if len(pts) < 3:
                        continue
                    (i, u), (j, v) = pts[:2]
                    if any((j - i) * (w - u) != (k - i) * (v - u) for k, w in pts):
                        sums = {
                            (j1 + j2, u1 + u2)
                            for (j1, u1), (j2, u2) in product(pts, repeat=2)
                        }
                        assert (len(sums) - 2) * p <= 8 * n * q
                        planar += 1
                    else:
                        for (i, u), (j, v), (k, w) in combinations(pts, 3):
                            g = gcd(v - u, w - u)
                            r, s = (v - u) // g, (w - u) // g
                            assert max(abs(r), abs(s)) <= n
                            assert r * (k - i) == s * (j - i)
                            samples += 1
                        line += 1
    return total, planar, line, samples


def check_triples():
    total = planar = line = 0
    p, q, n = 73, 36, 19
    limit = 4
    labels = range(1, n + 1)
    for a, b, c in permutations(labels, 3):
        cases = defaultdict(set)
        for y in range(1, p):
            u, v, w = (t * y % p for t in (a, b, c))
            if max(u, v, w) > q or gcd(u, v) > limit:
                continue
            g = gcd(v - u, w - u)
            i, j = (v - u) // g, (w - u) // g
            if max(abs(i), abs(j)) > n:
                continue
            total += 1
            assert (g * i * a - (b - a) * u) % p == 0
            assert (j * (b - a) - i * (c - a)) % p == 0
            assert (g, u) not in cases[i, j]
            cases[i, j].add((g, u))
        for (i, j), choices in cases.items():
            g0, u0 = next(iter(choices))
            if all(g * u0 == g0 * u for g, u in choices):
                assert len(choices) <= limit
                line += 1
            else:
                assert (len(choices) - 1) * p <= 2 * q * (q // max(abs(i), abs(j)))
                planar += 1
    return total, planar, line


if __name__ == "__main__":
    print("Cells, winners and quotient tests", check_quotients())
    print("Ordered pair tests", check_pairs())
    print("Products and divisor assignments", check_products())
    print("Progressions, planar sets, lines and aligned triples", check_progressions())
    print("Dilated triples, planar cases and line cases", check_triples())
