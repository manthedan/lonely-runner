"""Finite diagnostics for Countable support. Run with assertions enabled."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, lcm, prod


def subsets(items):
    for k in range(len(items) + 1):
        yield from combinations(items, k)


def columns():
    h = 128
    assert comb(h, h // 2) * 100 < 8 * 2**h
    savings = [(196 * max(200, 69 * d) - 10_000 * d, d) for d in range(1, h)]
    assert min(savings) == (10572, 3)
    tested = columns = 0
    for n in (4, 6):
        signs = tuple(product((0, 1), repeat=n))
        for xi in product((-3, -2, -1, 1, 2, 3), repeat=n):
            if sum(xi):
                continue
            small = [
                sum(1 << i for i, x in enumerate(xi) if bits[i] ^ (x < 0))
                for bits in signs
                if sum(b * x for b, x in zip(bits, xi)) == 0
            ]
            assert all(x & y not in (x, y) for x, y in combinations(small, 2))
            assert len(small) <= comb(n, n // 2)
            columns += len(small)
            tested += 1
    return len(savings), tested, columns


def sieve():
    ps = (2, 3, 5, 7, 11)
    forms = terms = laws = 0
    for qs in subsets(ps):
        factors = {prod(ds): ds for ds in subsets(qs)}
        phi = {d: prod(p - 1 for p in ds) for d, ds in factors.items()}
        mu = {d: (-1) ** len(ds) for d, ds in factors.items()}
        for cap in sorted(factors):
            divs = [d for d in factors if d <= cap]
            G = sum(Fraction(1, phi[d]) for d in divs)
            y = {s: mu[s] / (G * phi[s]) for s in divs}
            coeff = {
                d: d * sum(mu[s // d] * y[s] for s in divs if s % d == 0) for d in divs
            }
            assert coeff[1] == 1
            assert all(abs(value) <= d for d, value in coeff.items())
            assert all(
                sum(coeff[d] / d for d in divs if d % s == 0) == y[s] for s in divs
            )
            quad = sum(
                coeff[d] * coeff[e] / lcm(d, e) for d, e in product(divs, repeat=2)
            )
            assert quad == 1 / G
            forms += 1
            terms += len(divs) ** 2
        Z = prod(Fraction(p + 1, p) for p in qs)
        for ds in factors.values():
            base = prod(Fraction(1 if p in ds else p - 1, p) for p in qs)
            tilt = prod(Fraction(2 if p in ds else p - 1, p + 1) for p in qs)
            assert 2 ** len(ds) * base == Z * tilt
            laws += 1
    return forms, terms, laws


def convolution():
    cases = crt = 0
    for p in (2, 3, 5, 7, 11, 13):
        for target in range(p):
            total = sum(
                (1 + (i == 0)) * (1 + (j == 0)) * (1 + ((target - i - j) % p == 0))
                for i, j in product(range(p), repeat=2)
            )
            assert total == p * p + 3 * p + 3 + (target == 0)
            cases += 1
    for d in (6, 10, 15, 30):
        ps = [p for p in (2, 3, 5) if d % p == 0]
        for slope in range(d):
            vals = Counter()
            for a, b in product(range(d), repeat=2):
                val = (a + slope * b) % d
                vals[val] += 2 ** sum(val % p == 0 for p in ps)
            for target in range(d):
                total = sum(
                    vals[x] * vals[y] * vals[(target - x - y) % d]
                    for x, y in product(range(d), repeat=2)
                )
                assert total == d**3 * prod(
                    p * p + 3 * p + 3 + (target % p == 0) for p in ps
                )
                crt += 1
    return cases, crt


def exchange():
    pool = (2, 3, 5, 7)
    arrows = shared = excluded = 0
    for eligible in subsets(pool):
        bins = {}
        for fs in subsets(eligible):
            d = prod(fs)
            bins.setdefault(d.bit_length(), []).append(d)
        for ds in bins.values():
            for d, q in product(ds, repeat=2):
                size = len(ds)
                assert Fraction(1, size * q) * Fraction(q, d) == Fraction(1, size * d)
                common = gcd(d, q)
                Q, D1 = q // common, d // common
                for ps in subsets(tuple(p for p in pool if p not in eligible)):
                    left = d * prod(ps)
                    right = q * prod(ps)
                    assert left * Q == right * D1
                    for p in pool:
                        # rank-one test on the index-p edge
                        if p in eligible:
                            source = 0 if d % p == 0 else -1
                            target = 0 if q % p == 0 else -1
                            assert source + int(Q % p == 0) == target + int(D1 % p == 0)
                            for order in range(-2, 3):
                                pulled = order + int(q % p == 0) - int(d % p == 0)
                                assert (order + target >= 0) == (pulled + source >= 0)
                        else:
                            assert (left % p == 0) == (right % p == 0)
                            assert gcd(p, q * d) == 1
                            excluded += 1
                    for j0, b in product(range(d), range(q)):
                        src = 2 * d + j0
                        tgt = (src - j0) * q // d + b
                        assert tgt % q == b
                        assert (tgt - b) * d // q + j0 == src
                        # divide by p first on each side at a fixed ineligible agreement
                        for p in ps:
                            y = (src - j0) // d
                            c = y % p
                            assert src // p - d * (y - c) // p == (d * c + j0) // p
                            assert tgt // p - q * (y - c) // p == (q * c + b) // p
                        arrows += 1
                        shared += int(d != q and common > 1)
    return arrows, shared, excluded


def differences():
    sixth = carry = diff = 0
    for d in (2, 3, 5, 6, 7, 10, 15):
        for support in ((-d, 0, 1, d + 1), (0, 1, 3, 5, 6), (-2, -1, 0, 1, 2)):
            triple = Counter(sum(t) for t in product(support, repeat=3))
            multiplicity = max(Counter(t % d for t in triple).values())
            grouped = Counter()
            for t, w in triple.items():
                grouped[t % d] += w
            bound = multiplicity * sum(w * w for w in triple.values())
            direct = sum(
                (sum(t[:3]) - sum(t[3:])) % d == 0 for t in product(support, repeat=6)
            )
            assert direct == sum(w * w for w in grouped.values()) <= bound
            sixth += 1
        for m0 in (2, 3, 5):
            for a, b in product(range(12), repeat=2):
                for u, w in product(range(d), repeat=2):
                    c = a * m0 // 12
                    f = b * m0 // 12
                    assert -(m0 - 1) <= c - f <= m0 - 1
                    # subtracting lattice representatives in both finite coordinates
                    state = (m0 * u - c) % d
                    other = (m0 * w - f) % d
                    assert (state - other) % d == (m0 * ((u - w) % d) - (c - f)) % d
                    carry += 1
        for n in range(1, d + 1):
            weights = Counter((i * i + 2 * i) % d for i in range(n))
            dist = Counter()
            for i, j in product(weights, repeat=2):
                dist[(i - j) % d] += weights[i] * weights[j]
            assert max(dist.values()) <= max(weights.values()) * n
            diff += len(dist)
    return sixth, carry, diff


if __name__ == "__main__":
    for fn in columns, sieve, convolution, exchange, differences:
        print(fn.__name__, *fn())
