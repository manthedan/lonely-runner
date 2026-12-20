"""Finite checks for the preparation and the rational-center comparison."""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod
from random import Random


def divisors(n):
    return [t for t in range(1, n + 1) if n % t == 0]


def valuation(v, p):
    e = 0
    while v % p == 0:
        e += 1
        v //= p
    return e


def coloring():
    tests = splits = 0
    primes = (2, 3, 5, 7, 11, 13)
    for labels in product(range(1, 14), repeat=3):
        gcds = [gcd(u, v) for u, v in combinations(labels, 2)]
        targets = []
        for p in primes:
            vals = sorted(valuation(v, p) for v in labels)
            a, b, c = vals
            assert prod(gcds) % p**b == 0
            assert valuation(prod(gcds), p) == 2 * a + b
            targets.append(p**b)
            # Tail probabilities and mandatory colors at one prime.
            allowed = F()
            for e in range(c + 1):
                weight = F(1, p ** (2 * e))
                if e < c:
                    weight -= F(1, p ** (2 * (e + 1)))
                for j in range(3):
                    ok = all(v <= e or j == k for k, v in enumerate(vals))
                    assert not ok or b <= e
                    if ok:
                        allowed += weight / 3
                    splits += 1
            assert allowed >= F(1, 3 * p ** (2 * b))
        assert all(prod(targets) % d == 0 for d in gcds)
        tests += 1
    return tests, splits


def reduced_rows():
    tests = nontrivial = 0
    for x, y in product(range(2, 17), repeat=2):
        for b, c in product(range(-8, 0), range(1, 9)):
            for z in range(1, 12):
                if (b * y + c * z) % x:
                    continue
                a = -(b * y + c * z) // x
                if a == 0 or gcd(a, b, c) > 1:
                    continue
                assert x % gcd(b, c) == 0
                d = gcd(x, c)
                assert d <= gcd(b, c) * gcd(x, y)
                db = gcd(d, b)
                dy = d // db
                assert y % dy == 0
                xx, yy = x // d, y // dy
                bb, cc = b // db, c // d
                assert gcd(xx, cc) == 1
                u = gcd(xx, yy)
                assert z % u == 0
                r = xx // u
                if r == 1:
                    continue
                ell = -pow(yy // u, -1, r)
                g = gcd(bb, cc)
                top, bottom = bb // g, cc // g
                assert gcd(top, bottom) == 1 and gcd(bottom, r) == 1
                assert (top - bottom * ell * (z // u)) % r == 0
                assert abs(c) == bottom * d * g
                tests += 1
                nontrivial += max(d, u, g) > 1
    return tests, nontrivial


def mobius(n):
    factors = 0
    for p in range(2, n + 1):
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            factors += 1
    return (-1) ** factors


def strips():
    rng = Random(9347)
    full = line = ram = 0
    divs = {q: divisors(q) for q in range(1, 41)}
    mob = {q: mobius(q) for q in divs}
    for _ in range(2500):
        y = rng.randrange(3, 60)
        z = rng.randrange(1, y + 1)
        m = rng.randrange(2, 7)
        h = rng.randrange(1, 24)
        q = rng.randrange(1, 41)
        # Integer points with |i|,|j|<=m and |i y+j z|<=m h
        values = {
            (i, j): i * y + j * z
            for i, j in product(range(-m, m + 1), repeat=2)
            if abs(i * y + j * z) <= m * h
        }
        total = 0
        for d in divs[q]:
            lattice = [(i, j) for (i, j), s in values.items() if s % d == 0]
            index = d // gcd(d, y, z)
            assert {s % index for s in (i * y + j * z for i, j in lattice)} == {0}
            a, b = next(((i, j) for i, j in lattice if i or j), (0, 0))
            determinants = [a * j - b * i for i, j in lattice]
            assert all(t % index == 0 for t in determinants)
            if any(determinants):
                assert (len(lattice) - 2) * index * y <= 8 * m * m * h
                full += 1
            else:
                assert len(lattice) <= 2 * m + 1
                primitive = {
                    (i // gcd(i, j), j // gcd(i, j)) for i, j in lattice if i or j
                }
                assert len(primitive) <= 2
                line += 1
            total += d * len(lattice)
        estimate = 0
        for s in values.values():
            cq = sum(d * mob[q // d] for d in divs[q] if s % d == 0)
            g = gcd(s, q)

            def phi(t):
                return sum(gcd(i, t) == 1 for i in range(1, t + 1))

            assert cq * phi(q // g) == mob[q // g] * phi(q)
            estimate += abs(cq)
            ram += 1
        assert estimate <= total
        assert total * y <= len(divs[q]) * (
            8 * m * m * h * gcd(q, y, z) + q * (2 * m + 1) * y
        )
    return full, line, ram


def overlap():
    tests = equal = 0
    for q, r in product(range(1, 25), repeat=2):
        for den in (5, 11, 50, 192, 997):
            dists = [(a * r - b * q) % (q * r) for a, b in product(range(q), range(r))]
            near = sum(0 < min(t, q * r - t) * den <= q * r for t in dists)
            assert den * near <= 2 * q * r
            tests += 1
            centers = {
                (a, b)
                for a, b in product(range(q), range(r))
                if gcd(a, q) == 1 and gcd(b, r) == 1 and a * r == b * q
            }
            assert not centers or q == r
            equal += len(centers)
    return tests, equal


def exponents():
    checks = 0
    for m in range(1, 26):
        alpha = F(m, 100)
        for i in range(1, 101):
            p = F(i, 100)
            if p < 2 * alpha or p + 6 * alpha >= 2:
                continue
            theta = alpha / 20
            assert theta - alpha < 0
            assert 4 * theta + 2 * alpha < 1
            assert 5 * theta + 3 * alpha < 1
            tau = min(2 - 6 * alpha - p, 1 - 3 * alpha) / 8
            # h=N^p, t=[L], D'=N^z, with R and B nonnegative.
            unit = 6400
            for scale, r, s in product(range(1, 5), range(4), range(1, 5)):
                # Exact exponents in units of 1/6400.
                t = 16 * m * scale
                row = t * r // 4
                step = (t - row) * s // 4
                branch = t - row - step
                threshold = 32 * i + t + int(unit * tau)
                assert unit * tau == int(unit * tau)
                k = (threshold - row + step - 1) // step
                z = row + k * step
                assert k > 0 and z <= threshold + t
                X, K = unit + 64 * i + t, 64 * i + 2 * t
                assert 3 * K < 2 * X
                assert K - 2 * z - k * branch < 0
                assert K + z - 2 * row - X - k * branch < 0
                assert 2 * z - row - X < 0
                checks += 1
    return checks


if __name__ == "__main__":
    print("Prime patterns and assignments:", *coloring())
    print("Reduced rows, nontrivial divisions:", *reduced_rows())
    print("Rank two, lower rank, Ramanujan sums:", *strips())
    print("Overlap bounds, equal centers:", *overlap())
    print("Exponent and path checks:", exponents())
