"""Exact arithmetic checks for rational assignments in multiplier graphs."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations
from math import gcd

PRIMES = (2, 3, 5, 7, 11, 13)


def mod(f, p):
    return f.numerator * pow(f.denominator, -1, p) % p


def branches():
    lifts = assigned = smaller = negative = 0
    for p, r, s in permutations(PRIMES, 3):
        for d in range(2, 14):
            if d % p == 0:
                continue
            for h in range(1, d):
                if gcd(h, d) != 1:
                    continue
                u = Fraction(h, d)
                y = r * s * u % 1
                x1, x2 = s * u % 1, r * u % 1
                k1, k2 = r * x1 // 1, s * x2 // 1
                assert r * x1 - k1 == s * x2 - k2 == y
                m = k1 + r * ((k2 - k1) * pow(r, -1, s) % s)
                assert (y + m) / (r * s) == u
                j, v = divmod(p * u, 1)
                z = r * s * v % 1
                lifts += 1
                for shift in (-2, 0, 1):
                    candidate = v + Fraction(p * shift, d)
                    assert mod(candidate, p) == -j % p
                    values = []
                    for a, b, x in ((r, s, x1), (s, r, x2)):
                        branch, cell = divmod(p * x, 1)
                        ell = b * u // 1
                        ell2 = b * v // 1
                        assert b * v - ell2 == cell
                        assert b * j == branch + p * ell - ell2
                        f = b * candidate - ell2
                        assert mod(f, p) == -branch % p
                        lam = a * cell // 1
                        assert a * cell - lam == z
                        values.append(a * f - lam)
                        fx = (f + branch) / p
                        assert fx.denominator == f.denominator
                        assert fx == x + Fraction(b * shift, d)
                        smaller += f.denominator < d
                        negative += fx < 0
                    assert values[0] == values[1]
                    assigned += 1
    print("lifts", lifts, assigned, smaller, negative)


def products():
    P = 7
    paths = endpoints = coincidences = lattice_pairs = 0
    for d in range(1, 17):
        for n in range(d):
            if gcd(n, d) != 1:
                continue
            target = Counter()
            f0 = Fraction(n, d)
            for seq in permutations((p for p in PRIMES if d % p), 4):
                a, b, c, e = seq
                m = n * a * pow(b, -1, d) % d
                k = m * c * pow(e, -1, d) % d
                f1, f2 = Fraction(m, d), Fraction(k, d)
                assert f0.denominator == f1.denominator == f2.denominator
                assert (a * f0 - b * f1) % 1 == (c * f1 - e * f2) % 1 == 0
                A, B = a * c, b * e
                assert gcd(A, B) == 1 and (A * n - B * k) % d == 0
                target[k] += 1
                u0 = Fraction(n - 5, d)
                h1, h2, h3, h4 = [Fraction(x % 3 - 1, 5) for x in seq]
                u1 = (a * u0 + P * (h1 - h2)) / b
                u2 = (c * u1 + P * (h3 - h4)) / e
                assert A * u0 - B * u2 == P * (c * (h2 - h1) + b * (h4 - h3))
                paths += 1
            for k, multiplicity in target.items():
                count = sum(
                    (i * n - j * k) % d == 0 for i in range(d) for j in range(d)
                )
                assert count == d
                lattice_pairs += count
                endpoints += 1
                coincidences += multiplicity > 1
    print("products", paths, endpoints, coincidences, lattice_pairs)


def ambiguity():
    total = pairs = determinants = noncoprime = 0
    for x in (77, 233, 887, 3001):
        for width in (1, 2, 3, 5):
            for d in range(1, 20):
                for e in range(1, 20):
                    g = gcd(d, e)
                    total += 1
                    multiplicities = Counter()
                    for a in range(-d, 2 * d + 1):
                        if gcd(a, d) != 1:
                            continue
                        for b in range(-e, 2 * e + 1):
                            delta = a * e - b * d
                            if (
                                not delta
                                or abs(delta) * x > 2 * width * d * e
                                or gcd(b, e) != 1
                            ):
                                continue
                            assert delta % g == 0
                            multiplicities[delta] += 1
                            lo = max(
                                0,
                                (a * x + d - 1) // d - width,
                                (b * x + e - 1) // e - width,
                            )
                            hi = min(x - 1, (a * x) // d + width, (b * x) // e + width)
                            if lo <= hi:
                                assert hi - lo + 1 <= 2 * width + 1
                                pairs += hi - lo + 1
                                noncoprime += g > 1
                    determinants += len(multiplicities)
                    assert max(multiplicities.values(), default=0) <= 3 * g + 1
                    assert x * sum(multiplicities.values()) <= 16 * width * d * e
    print("ambiguity", total, determinants, pairs, noncoprime)


def product_cells():
    # q b and pq x can round to different bins. The product defines z.
    y_scale, q_scale = 121, 13
    by_g, by_r = defaultdict(set), defaultdict(set)
    pairs = wraps = 0
    for d in range(2, 30):
        for h in range(d):
            if gcd(h, d) != 1:
                continue
            x = Fraction(h, d)
            for i in (-1, 0, 2):
                fx = x + Fraction(i, d)
                for p, q in permutations((p for p in PRIMES if d % p), 2):
                    z = round(p * q * x * q_scale) % q_scale
                    g = p * q * fx - round(p * q * x - Fraction(z, q_scale))
                    for s, r in ((p, q), (q, p)):
                        b = round(s * x * y_scale) % y_scale
                        center = Fraction(b, y_scale)
                        branch = round(s * x - center)
                        f = s * fx - branch
                        assert mod(f, s) == -branch % s
                        lam = round(r * center - Fraction(z, q_scale))
                        assert g == r * f - lam
                        assert mod(g, r) == -lam % r
                        by_g[z, g].add((r, b))
                        by_r[z, r, mod(g, r)].add(b)
                        wraps += f < 0 or f >= 1
                    pairs += 1
    max_bins = max(map(len, by_r.values()))
    assert max_bins <= 2 + y_scale // (2 * q_scale)
    # Check all common vertices of classes with distinct rational values.
    intersections = 0
    memberships = defaultdict(list)
    for (z, g), vertices in by_g.items():
        for r, b in vertices:
            for h in memberships[z, r, b]:
                diff = g.numerator * h.denominator - h.numerator * g.denominator
                assert diff and diff % r == 0
                intersections += 1
            memberships[z, r, b].append(g)
    print("cells", pairs, wraps, len(by_g), max_bins, intersections)


def margins():
    cases = excluded = by_bound = boundary = 0
    m = 60
    for t in range(m // 4, m // 3 + 1):
        for c in range(t, m + 1):
            for D in range(m - t - c + 1):
                rho = t + c + D
                for e in range(D + 1):
                    cases += 1
                    cp = min(m, c + m // 3 - t)
                    l = m - t - (cp - c)
                    k = 3 * m
                    s = k - t + c + e - l
                    g = 2 * (l + rho) - s
                    tests = (
                        c + 3 * t + 2 * D - e - 4 * m // 3,
                        rho - t - m // 2,
                        t + rho + 2 * c - 13 * m // 6,
                    )
                    if cp * 18 > max(30 * m - 72 * t, 19 * m - 30 * t):
                        assert min(tests) > 0
                        by_bound += 1
                    if min(tests) == 0:
                        boundary += 1
                    if min(tests) > 0:
                        excluded += 1
                        assert 3 * g > 10 * m - 3 * k
                        assert 3 * (8 * m - 2 * g - k) - 8 * m <= 5 * m
                        assert rho > 2 * m // 3 and 2 * rho > m + t
                        assert k + m - t - rho < 2 * m + 2 * c
                        assert 6 * (3 * m - t - rho - 2 * c) < 5 * m
    print("margins", cases, excluded, by_bound, boundary)


if __name__ == "__main__":
    branches()
    products()
    ambiguity()
    product_cells()
    margins()
