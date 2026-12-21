"""Exact diagnostics for composite projective tests."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd, lcm, prod


@cache
def divisors(q):
    return tuple(a for a in range(1, q + 1) if q % a == 0)


@cache
def mobius(q):
    return 1 if q == 1 else -sum(mobius(d) for d in divisors(q) if d != q)


@cache
def prime_set(q):
    return frozenset(d for d in divisors(q) if len(divisors(d)) == 2)


@cache
def points(q):
    reps = {}
    for a, b in product(range(q), repeat=2):
        if gcd(a, b, q) == 1 and (a, b) not in reps:
            for u in range(q):
                if gcd(u, q) == 1:
                    reps[(a * u % q, b * u % q)] = (a, b)
    return reps


def reduce_dir(q, v):
    return points(q)[v[0] % q, v[1] % q]


def test(q):
    # Integer test with no built-in cancellation.
    return {
        u: ((5 * u[0] + 7 * u[1] + u[0] * u[1] + 1) % 17) - 7
        for u in sorted(set(points(q).values()))
    }


def decompose(q):
    f = test(q)
    means = {}
    for d in divisors(q):
        size = Counter(reduce_dir(d, u) for u in f)
        assert set(size) == set(points(d).values())
        assert len(set(size.values())) == 1
        sums = Counter()
        for u, z in f.items():
            sums[reduce_dir(d, u)] += z
        means[d] = {v: F(sums[v], n) for v, n in size.items()}

    layers = {}
    fibers = 0
    for d in divisors(q):
        layers[d] = {
            u: sum(mobius(d // r) * means[r][reduce_dir(r, u)] for r in divisors(d))
            for u in means[d]
        }
        for p in prime_set(d):
            totals = Counter()
            for u, z in layers[d].items():
                totals[reduce_dir(d // p, u)] += z
            assert not any(totals.values())
            fibers += len(totals)
    for u, z in f.items():
        assert z == sum(h[reduce_dir(d, u)] for d, h in layers.items())
    for x in product(range(q), repeat=2):
        total = F(0)
        for d, h in layers.items():
            if gcd(d, *x) == 1:
                total += h[reduce_dir(d, x)] * sum(
                    mobius(b)
                    for b in divisors(q)
                    if gcd(d, b) == 1 and all(y % b == 0 for y in x)
                )
        assert total == f.get(points(q).get(x), 0)
    return layers[q], fibers


def fourier(q, f):
    # Each coefficient of the finite Fourier sum evaluated by its unit orbit.
    m = lcm(*(z.denominator for z in f.values()))
    g = {v: int(z * m) for v, z in f.items()}
    ram = [sum(d * mobius(q // d) for d in divisors(q) if x % d == 0) for x in range(q)]
    count = nonunit = 0
    for a, b in product(range(q), repeat=2):
        lhs = sum(z * ram[(a * u + b * v) % q] for (u, v), z in g.items())
        rhs = q * g.get(points(q).get((-b % q, a)), 0)
        assert lhs == rhs
        count += 1
        nonunit += gcd(a, b, q) > 1
    return count, nonunit


def cells(c):
    checked = 0
    for a, b in set(points(c).values()):
        h = gcd(b, c)
        d = c // h
        s = a * pow(b // h, -1, d) % d
        # Columns (d,0),(s,h) form a basis of determinant c.
        residues = {(a * k % c, b * k % c) for k in range(c)}
        assert len(residues) == d * h == c
        for x, y in product(range(c), repeat=2):
            inside = y % h == 0 and (x - (y // h) * s) % d == 0
            assert inside == ((x, y) in residues)
            checked += 1
        for n in range(2, 10):
            if gcd(c, n) > 1:
                continue
            rows = {
                reduce_dir(n, ((d * x + s * y) % n, h * y % n))
                for x, y in set(points(n).values())
            }
            assert rows == set(points(n).values())
    return checked


def color_check():
    total = shared = 0
    for moduli in product(range(6, 13), repeat=4):
        colors = Counter(p for q in moduli for p in prime_set(q))
        parts = []
        private = []
        for q in moduli:
            m = 1
            for p in prime_set(q):
                if colors[p] > 1:
                    while q % p == 0:
                        q //= p
                        m *= p
            parts.append(m)
            private.append(q)
        b = prod(parts)
        assert all(b % (p * p) == 0 for p in prime_set(b))
        assert prod(private) * b == prod(moduli)
        assert all(gcd(m, b) == 1 for m in private)
        pairs = [(p, i) for i, m in enumerate(private) for p in prime_set(m)]
        assert len({p for p, _ in pairs}) == len(pairs)

        successful = sum(
            all(y == position for y, (_, position) in zip(z, pairs))
            for z in product(range(4), repeat=len(pairs))
        )
        weight = prod(4 ** len(prime_set(m)) for m in private)
        assert successful * weight == 4 ** len(pairs)
        total += 1
        shared += b > 1 and len(pairs) > 0
    return total, shared


def main():
    fibers = transforms = nonunit = tests = 0
    for q in range(1, 37):
        f, n = decompose(q)
        fibers += n
        m, r = fourier(q, f)
        transforms += m
        nonunit += r
        tests += cells(q)
    print("fibers", fibers, "Fourier", transforms, "nonprimitive", nonunit)
    print("sublattice", tests)
    total, shared = color_check()
    print("color tests", total, "mixed", shared)


if __name__ == "__main__":
    main()
