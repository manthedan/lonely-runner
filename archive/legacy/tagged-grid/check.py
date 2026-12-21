"""Finite tests for Tagged Grid. Uses only the Python standard library."""

from fractions import Fraction as F
from functools import cache
from itertools import product
from math import factorial, gcd, lcm, prod


@cache
def divisors(n):
    return tuple(i for i in range(1, n + 1) if not n % i)


def cross(a, b):
    return tuple(a[i - 2] * b[i - 1] - a[i - 1] * b[i - 2] for i in range(3))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def pairs():
    pairs = displacements = missing = 0
    for v, w in product(range(1, 19), repeat=2):
        g = gcd(v, w)
        a, b = v // g, w // g
        height = max(a, b)
        for ell in range(-height, height + 1):
            # Fixing the first numerator modulo a determines the second
            # numerator on the chosen lift once ell is specified.
            choices = [n for n in range(a) if (ell + b * n) % a == 0]
            assert len(choices) == 1
            x = choices[0]
            y = (ell + b * x) // a
            assert v * y - w * x == g * ell
            for k in range(g):
                assert a * (y + k * b) - b * (x + k * a) == ell
            displacements += 1
        for d in range(1, 20):
            proper = [j for j in range(-height, height + 1) if j and not j % d]
            assert len(proper) == 2 * (height // d)
            missing += not proper
        pairs += 1
    return pairs, displacements, missing


def menus():
    slots = (((2, 3), (5, 7)), ((11, 13), (17, 19)), ((23, 29), (31, 37)))
    products = [[prod(t) for t in product(*parts)] for parts in slots]
    ds = [d for pack in products for d in pack]
    assert len(ds) == len(set(ds))
    lam = sum(F(1, d) for d in ds)
    moment = sum(F(1, lcm(d, e)) for d, e in product(ds, repeat=2))
    var = moment - lam**2
    bound = 0
    cross_terms = 0
    for i, parts in enumerate(slots):
        first = [sum(F(1, p) for p in primes) for primes in parts]
        assert prod(first) == sum(F(1, d) for d in products[i])
        bound += prod(x + x * x for x in first)
        for j in range(i):
            for d, e in product(products[i], products[j]):
                assert gcd(d, e) == 1
                cross_terms += 1
    assert 0 < var <= bound
    cutoffs = (1, 37, 659, 1250, 4207, 65536)
    multiples = 0
    for t in cutoffs:
        marks = [sum(n % d == 0 for d in ds) for n in range(1, t + 1)]
        assert sum(marks) == sum(t // d for d in ds)
        assert sum(z * z for z in marks) == sum(
            t // lcm(d, e) for d, e in product(ds, repeat=2)
        )
        error = sum((z - lam) ** 2 for z in marks)
        assert abs(error - t * var) <= len(ds) ** 2 + 2 * lam * len(ds)
        assert sum(abs(z - lam) for z in marks) ** 2 <= t * error
        multiples += sum(marks)
    return len(ds), cross_terms, len(cutoffs), multiples


@cache
def coarea(y, q):
    h = max(y)
    hi = tuple(max(y[i - 1], y[i - 2]) for i in range(3))
    r = tuple(F(z, h) for z in hi)
    yp = tuple(v // d for v, d in zip(y, q))
    gp = gcd(*yp)
    quota = prod(q)
    bs = tuple(quota // d for d in q)
    us = tuple(F(hi[i], gp * bs[i]) for i in range(3))
    assert prod(bs) == quota**2
    for i in range(3):
        assert us[i] * yp[i] / h**2 == r[i] * y[i] / (h * gp * quota)
    assert gp**2 * prod(us) / h**3 * (gp * quota) == prod(r) / quota
    return yp, gp, bs


def normals():
    scale_count = normals = allowed = excluded = rejected = shared = 0
    tags = (5, 7, 11, 13, 35)
    ns = ((2, -1, 3), (-5, 4, -3), (0, 2, 5), (10, -10, 15))
    for base in product(range(1, 8), repeat=3):
        if len(set(base)) < 3:
            continue
        for mult in (1, 5, 10):
            v = tuple(mult * x for x in base)
            common = gcd(*v)
            g = gcd(common, 12)
            g0 = common // g
            y = tuple(x // g0 for x in v)
            divs = tuple(gcd(x, 12) for x in v)
            assert all(x % d == 0 for x, d in zip(y, divs))
            for q in product(*(divisors(d) for d in divs)):
                yp, gp, bs = coarea(y, q)
                scale_count += 1
                for np in ns:
                    n = tuple(d * b for d, b in zip(q, np))
                    m = cross(tuple(x // common for x in v), n)
                    mp = cross(tuple(x // gp for x in yp), np)
                    assert dot(m, v) == dot(mp, yp) == 0
                    assert all(g * m[i] == gp * bs[i] * mp[i] for i in range(3))
                    if not all(m):
                        continue
                    normals += 1
                    ell = cross(v, n)[0] // gcd(v[1], v[2])
                    assert ell * gcd(v[1], v[2]) == m[0] * common
                    for d in tags:
                        before = ell % d == 0 and gcd(d, v[1] * v[2]) == 1
                        good = m[0] % d == 0 and gcd(d, m[1] * v[1] * v[2]) == 1
                        after = mp[0] % d == 0 and gcd(d, mp[1] * yp[1] * yp[2]) == 1
                        assert good == (after and gcd(d, g0) == 1)
                        assert good == (before and gcd(d, gcd(*m)) == 1)
                        allowed += good
                        rejected += before and not good
                        shared += after and not good
                        excluded += ell % d == 0 and not before
    assert min(allowed, rejected, shared, excluded) > 0
    return scale_count, normals, allowed, excluded, rejected, shared


def classes():
    planes = count = 0
    for y in product(range(1, 8), repeat=3):
        g = gcd(*y)
        a, b, c = (v // g for v in y)
        for m in product(range(-3, 4), repeat=3):
            if dot(y, m):
                continue
            planes += 1
            choices = 0
            for x in range(y[0]):
                if (m[2] + b * x) % a or (c * x - m[1]) % a:
                    continue
                n = (x, (m[2] + b * x) // a, (c * x - m[1]) // a)
                assert cross((a, b, c), n) == m
                choices += 1
            assert choices == g
            count += choices
    return planes, count


def masses():
    numerator_checks = signs = filters = 0
    for d in range(1, 61):
        coeff = {}
        for q in divisors(d):
            coeff[q] = F(1, q) - sum(coeff[a] for a in divisors(q) if a < q)
        for n in range(d):
            assert sum(c for q, c in coeff.items() if not n % q) == F(1, gcd(n, d))
            numerator_checks += 1
        assert (
            sum(c / q for q, c in coeff.items())
            == sum(F(1, gcd(n, d)) for n in range(d)) / d
        )
        signs += sum(c < 0 for c in coeff.values())
    for a, b in product(range(1, 18), repeat=2):
        for d in (5, 7, 11, 35):
            phi = sum(gcd(i, d) == 1 for i in range(d))
            accepted = sum(gcd(i * a * b, d) == 1 for i in range(d))
            assert F(accepted, d * d) == (F(phi, d * d) if gcd(a * b, d) == 1 else 0)
            assert F(accepted, d * d) <= F(1, d)
            filters += 1
    return numerator_checks, signs, filters


def steps():
    comparisons = 0
    for g, k in product(range(1, 61), range(1, 6)):
        f = factorial(k)
        b = g // gcd(g, f)
        for scale in range(f, f + 3):
            for q in divisors(f):
                assert g // gcd(g, q) % b == 0
                assert scale * g <= scale**2 * b
                comparisons += 1
    return comparisons


if __name__ == "__main__":
    for test in (pairs, menus, normals, classes, masses, steps):
        print(test.__name__, test())
