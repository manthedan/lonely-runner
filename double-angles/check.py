"""Exact finite calculations for the two simultaneous preimages proof."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import floor, gcd, lcm, prod


def rough(a):
    """Throw away the two small primes 2 and 3."""
    for p in (2, 3):
        while a % p == 0:
            a //= p
    return a


def preimages():
    """Divisor compression at rows and bins, with signed branch choices."""
    rows = bins = 0
    for d in range(1, 15):
        for q in range(1, 15):
            for a in range(q):
                if gcd(a, q) != 1:
                    continue
                for j in range(d):
                    x0 = Fraction(a + j * q, d * q)
                    assert d * q % x0.denominator == 0
                    assert (d * x0) % 1 == Fraction(a, q)
                    rows += 1
                    for p in (d, 3 * d, 7 * d):
                        x = x0 + Fraction(1, 2**16)
                        idx = floor(p * x)
                        y = p * x - idx
                        z = (y + idx % d) / d
                        assert 0 <= z < 1 and d * z % 1 == y
                        assert ((p // d) * x - z).denominator == 1
                        bins += 1
    return rows, bins


def lift():
    """Project a fine left cell and a coarse image through both multipliers."""
    cases = overlap = projections = nonunit = 0
    for p1, p2 in [(10, 14), (12, 15), (20, 21), (35, 33), (22, 65)]:
        sigma = p1 * p2
        a, b = rough(p1), rough(p2)
        assert gcd(a, b) == 1
        den = a * b
        for k, (i1, i2) in enumerate(product(range(-1, p1 + 1), range(-1, p2 + 1))):
            j = (i1 + a * ((i2 - i1) * pow(a, -1, b))) % den + den * (
                k % (sigma // den)
            )
            assert 0 <= j < sigma
            y = Fraction((7 * k + 1) % 29, 29)
            u = (y + j) / sigma
            q = 1 + k % 31
            z = (q * y) % 1
            v = (q * u) % 1
            jp = floor(sigma * v)
            assert v == (z + jp) / sigma
            etest = 1 + (k % 97)
            approximation = Fraction(round(etest * u), etest)
            e = approximation.denominator
            for p, i in ((p1, i1), (p2, i2)):
                r = sigma // p
                x = (y + i) / p
                w = Fraction(j - i, p)
                assert (p // rough(p)) % w.denominator == 0
                assert x == r * u - w
                x0 = r * approximation - w
                g = gcd(e, r)
                assert p * x0 - i == sigma * approximation - j
                assert ((e // g) * w.denominator) % x0.denominator == 0
                assert (x0 + w) % 1 == (r * approximation) % 1
                image = (q * x) % 1
                assert (r * v) % 1 == (image + q * w) % 1
                assert ((p * (image + q * w) - z) - jp) % p == 0
                overlap += g > 1
                nonunit += w.denominator > 1
                projections += 1
            cases += 1
    assert overlap and nonunit
    return cases, overlap, projections, nonunit


def centered_paths():
    """Check (18), (19), (24), keeping every defect and its partial factors."""
    records = lost = full = partial = both = 0
    for p1, p2, r1, r2 in [
        (10, 14, 22, 26),
        (20, 21, 33, 13),
        (12, 22, 35, 17),
        (6, 4, 35, 143),
        (15, 12, 77, 13),
        (5, 7, 11, 1),
    ]:
        assert prod(map(rough, (p1, p2, r1, r2))) == lcm(*map(rough, (p1, p2, r1, r2)))
        for e in (1, 2, 3, 4, 5, 6, 7, 11, 13, 17, 25, 35, 121, 143):
            x = Fraction(1, e) if e > 1 else Fraction(0)
            i1, i2 = floor(p1 * x), floor(p2 * x)
            for j1, j2 in product(range(r1), range(r2)):
                u1 = (p1 * x - i1 + j1) / r1
                u2 = (p2 * x - i2 + j2) / r2
                assert 0 <= u1 < 1 and 0 <= u2 < 1
                a, b = p2 * r1, p1 * r2
                c = p1 * (i2 - j2) - p2 * (i1 - j1)
                assert a * u1 - b * u2 == c and rough(gcd(a, b)) == 1
                m = lcm(u1.denominator, u2.denominator)
                m0 = m * gcd(p1, p2)
                assert m0 % e == 0
                b1, b2 = (gcd(m0 // e, rough(r)) for r in (r1, r2))
                assert m0 % (e * b1 * b2) == 0
                both += b1 == rough(r1) and b2 == rough(r2)
                for u, p, r, i, j, defect, other in (
                    (u1, p1, r1, i1, j1, b1, b2),
                    (u2, p2, r2, i2, j2, b2, b1),
                ):
                    mod = rough(r) // defect
                    assert u.denominator % defect == 0
                    assert (e * r) % u.denominator == 0
                    assert m0 % (u.denominator * other) == 0
                    assert gcd(e, mod) == 1 and gcd(p, mod) == 1
                    assert (p * x.numerator - e * (i - j)) % mod == 0
                    lost += mod == 1
                    full += defect == 1
                    partial += mod > 1 and defect > 1
                records += 1
    assert min(partial, both) > 0
    return records, lost, full, partial, both


def directions():
    """Lift a nonnegative test to its mean and primitive components in (23)."""
    cases = terms = identities = 0
    for primes in [(2,), (3, 5), (2, 3, 5), (5, 7, 11)]:
        count = len(primes)
        sizes = [p + 1 for p in primes]
        cells = list(product(*(range(n) for n in sizes)))
        for sparse in (False, True):
            data = {
                x: (int(i == 3) if sparse else (i**2 + 9 * i + 5) % 13)
                for i, x in enumerate(cells)
            }
            restored = Counter()
            scale = prod(sizes)
            for keep in product([False, True], repeat=count):
                # Each map is scaled by the size of the current coordinate.
                values = data.copy()
                for i, (k, n) in enumerate(zip(keep, sizes)):
                    sums = Counter()
                    for x, v in values.items():
                        sums[x[:i] + x[i + 1 :]] += v
                    new = {}
                    for x, v in values.items():
                        val = sums[x[:i] + x[i + 1 :]]
                        new[x] = n * v - val if k else val
                    values = new
                restored.update(values)
                for i, k in enumerate(keep):
                    sums = Counter()
                    for x, v in values.items():
                        if k:
                            sums[x[:i] + x[i + 1 :]] += v
                        else:
                            assert v == values[x[:i] + (0,) + x[i + 1 :]]
                    assert not any(sums.values())
                smaller = [
                    v
                    for x, v in values.items()
                    if all(k or y == 0 for k, y in zip(keep, x))
                ]
                dropped = prod(n for k, n in zip(keep, sizes) if not k)
                assert sum(map(abs, smaller)) * dropped <= scale * (
                    2 ** sum(keep)
                ) * sum(data.values())
                if all(keep):
                    assert sum(v * v for v in smaller) <= scale**2 * sum(
                        v * v for v in data.values()
                    )
                terms += 1
            for x, v in data.items():
                assert restored[x] == scale * v
                identities += 1
            cases += 1
    return cases, terms, identities


def digit_walk(start, steps):
    """Compose affine equations in their traversal order."""
    u = start
    a, b, c = 1, 1, 0
    for p, r, j in steps:
        i = floor(p * u)
        v = p * u - i
        u = (v + j) / r
        a, b, c = p * a, r * b, p * c + b * (j - i)
        assert b * u == a * start + c
    return u, a, b, c


def digits():
    """Elimination at a shared endpoint, including nonunit determinants."""
    paths = pairs = agreements = singular = 0
    for den in range(5, 24):
        for num in range(1, den):
            u = Fraction(num, den)
            first = None
            for k in range(1, 15):
                steps = []
                for i in range(10):
                    # Each left-to-left step interchanges u and 1-u.
                    p = 1 + (k + i) * den
                    r = (2 * k + 1 + i) * den - 1
                    new = (1 - u) if i % 2 == 0 else u
                    steps.append((p, r, floor(r * new)))
                end, a, b, c = digit_walk(u, steps)
                assert end == u
                paths += 1
                if first is None:
                    first = (a, b, c)
                    continue
                a0, b0, c0 = first
                delta = a * b0 - a0 * b
                gamma = c0 * b - c * b0
                assert delta and Fraction(gamma, delta) == u
                pairs += 1
                p = steps[0][0]
                branch = floor(p * u)
                v = (p * u) % 1
                for mod in [5, 7, 11, 13, 17, 19, 23, 29, 31, 35]:
                    if gcd(mod, den) > 1:
                        continue

                    def digit(w, mod=mod):
                        return w.numerator * pow(w.denominator, -1, mod) % mod

                    assert (b * digit(end) - a * digit(u) - c) % mod == 0
                    assert (delta * digit(u) - gamma) % mod == 0
                    assert (delta * digit(v) - p * gamma + branch * delta) % mod == 0
                    singular += gcd(delta, mod) > 1
                    agreements += 1
    assert singular
    return paths, pairs, agreements, singular


def exponents():
    """Verify gap bounds and the endpoint in the comparison 5s-1."""
    checks = boundary = 0
    for i in range(1, 21):
        s = Fraction(i, 100)
        nu = 3 - s
        for p0 in (1, 1 - s / 3, 1 - s / 6):
            for alpha in (0, 1):
                gamma = nu - p0
                chi = alpha + 2 * p0
                beta0 = 3 * p0 - nu
                t0 = max(alpha - p0, beta0)
                assert 0 <= t0 <= s and p0 - t0 >= 1 - s
                for p in (p0, (p0 + gamma / 2) / 2, gamma / 2):
                    if p < p0 - t0:
                        continue
                    beta = 2 * p - gamma
                    t = t0 - (p0 - p)
                    b = max(2 * t, beta)
                    assert b == max(2 * t0, beta0) - 2 * (p0 - p)
                    assert 0 <= b <= 2 * s
                    assert 4 * b < gamma and chi + 2 * b < 4 * p
                    assert chi + 4 * b - gamma - 3 * p <= 9 * s - 2 < 0
                    assert 2 * b + p - gamma <= 5 * s - 1 <= 0
                    assert 10 * min(b, Fraction(1, 5)) < 2 * gamma + 2 * p - chi
                    boundary += 2 * b + p == gamma
                    checks += 1
    assert boundary
    return checks, boundary


if __name__ == "__main__":
    for test in (preimages, lift, centered_paths, directions, digits, exponents):
        print(test.__name__, test())
