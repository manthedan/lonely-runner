"""Diagnostics for the projective large sieve."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import exp, gcd, lcm, pi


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


def restrictions():
    equal = missing = fibers = 0
    for d in range(1, 27):
        f, _ = decompose(d)
        for g in divisors(d):
            q = d // g
            for a, b in set(points(g).values()):
                h = gcd(b, g)
                k = g // h
                s = a * pow(b // h, -1, k) % k
                # Basis A=[(k,0),(s,h)], of determinant g.
                values = {}
                for x, y in product(range(d), repeat=2):
                    v = (k * x + s * y, h * y)
                    if gcd(*v, d) > 1:
                        continue
                    assert gcd(x, y, q) == 1
                    reduced = reduce_dir(q, (x, y))
                    val = f[reduce_dir(d, v)]
                    assert values.setdefault(reduced, val) == val
                    equal += 1
                for uv in set(points(q).values()):
                    if uv not in values:
                        assert gcd(g, q) > 1
                        values[uv] = 0
                        missing += 1
                for p in prime_set(q):
                    totals = Counter()
                    for uv, val in values.items():
                        totals[reduce_dir(q // p, uv)] += val
                    assert not any(totals.values())
                    fibers += len(totals)
    print("Changed variables, forced zeros, fibers", equal, missing, fibers)


def errors():
    total = trials = 0
    for d, e in product(range(1, 61), repeat=2):
        terms = Counter()
        for c1, c2, h in product(divisors(d), divisors(e), divisors(gcd(d, e))):
            c = c1 * c2
            val = mobius(c) * mobius(h)
            if val == 0:
                continue
            a, b = lcm(h, c1), lcm(h, c2)
            assert a * b == h * h * (c // gcd(c, h))
            assert a <= h * c and b <= h * c
            terms[c] += val
            total += 1

        for n in range(1, 13):
            assert sum(v for c, v in terms.items() if n % c == 0) == (
                gcd(d, e) == gcd(d * e, n) == 1
            )
            trials += 1
    print("Signed changes, coprimality tests", total, trials)


def psi(r):
    z = pi * r * r
    return (2 * z - 1) * exp(-z)


def radial():
    sample = 0
    for m in range(1, 128):
        r = m / 48
        lhs = sum(psi(r * n) for n in range(1, 500))
        rhs = 0.5 - 2 * pi / (r**3) * sum(
            n * n * exp(-pi * (n / r) ** 2) for n in range(1, 60)
        )
        assert lhs > 0 and (r > 1 or lhs > 0.2)
        assert abs(lhs - rhs) < 2e-13
        sample += 1
    print("Radial evaluations", sample)


@cache
def primitive_test(d):
    return decompose(d)[0]


def signed_norm(d, e, c, t):
    def f(g, v):
        return float(primitive_test(g).get(points(g).get((v[0] % g, v[1] % g)), 0))

    n = int(10 / c + 1)
    return sum(
        psi(c * ((x + t * y) ** 2 + y * y) ** 0.5) * f(d, (x, y)) * f(e, (x, y))
        for x, y in product(range(-n, n + 1), repeat=2)
        if x or y
    )


def signs():
    trials = 0
    for d, e in product(range(1, 9), repeat=2):
        q = d * e
        if q == 1 or q > 32 or gcd(d, e) > 1:
            continue
        for w in (q / 2, q * 1.6):
            lhs = signed_norm(d, e, w ** (-0.5), 0.25)
            rhs = -w / q * signed_norm(d, e, w**0.5 / q, 0.25)
            assert abs(lhs - rhs) < 2e-9
            trials += 1
    print("Gaussian duality evaluations", trials)


if __name__ == "__main__":
    restrictions()
    errors()
    radial()
    signs()
