"""Finite arithmetic checks for common factors on divisibility triangles."""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def determinants(v, n):
    return tuple(
        abs(v[i] * n[j] - v[j] * n[i]) // gcd(v[i], v[j])
        for i, j in combinations(range(3), 2)
    )


def part(v, p):
    out = 1
    while v % p == 0:
        out *= p
        v //= p
    return out


def lift(v, n, d, g, j):
    assert all(x % g == 0 for x in v)
    u = [d * m + j * (x // g) for x, m in zip(v, n)]
    old = determinants(v, n)
    new = determinants(v, u)
    assert new == tuple(d * y for y in old)
    assert gcd(*new) == d * gcd(*old)
    return u


def inverse(d, g, x, m):
    assert x % g == 0 and gcd(d, x // g) == 1
    qualifying = [r for r in range(d * g) if (m + r * (x // g)) % d == 0]
    assert len(qualifying) == g
    assert F(len(qualifying), d * g) == F(1, d)
    for r in qualifying:
        n = (m + r * (x // g)) // d
        assert (d * n + (-r % g) * (x // g) - m) % x == 0


def products():
    count = 0
    for d in (2, 3, 5, 6, 10, 15, 30):
        primes = [p for p in (2, 3, 5) if d % p == 0]
        for g in [1, *primes, d, 2 * d]:
            g = prod(part(g, p) for p in primes)
            for x in (7 * g, 11 * g):
                for m in range(d):
                    inverse(d, g, x, m)
                for a, b in product((1, 2, 3, 5), repeat=2):
                    if gcd(a, b) > 1:
                        continue
                    v = [13 * a * g, 17 * b * g, x]
                    n = [-2, 5, 1]
                    old = gcd(x, n[2])
                    for j in range(g):
                        u = lift(v, n, d, g, j)
                        for p in primes:
                            if x % p == 0:
                                assert (u[2] % p == 0) == (j % p == 0)
                        if gcd(j, g) == 1:
                            assert old % gcd(x, u[2]) == 0
                        count += 1
    return count


def shear(x, m, q, h):
    # In the q-lift with h=q^f, cancellation beyond gcd(qm,x)
    # occurs at most once per q choices of the next digit.
    enlarged = 0
    for j in range(h):
        new = gcd(q * m + j * (x // h), x)
        enlarged += gcd(q * m, x) % new != 0
    assert q * enlarged <= h


def divisions():
    count = 0
    for p, q in ((2, 3), (3, 2), (3, 5), (5, 3)):
        for g, h in product((1, p, p * p), (1, q, q * q)):
            for a, b in product((1, p, p**2), repeat=2):
                v = [7 * g * h * q, 11 * a * g * h, 13 * b * g * h * q]
                for t, z in product(range(p), repeat=2):
                    m = [3, -4, z]
                    n = [p * y - t * (x // g) for x, y in zip(v, m)]
                    old = determinants(v, n)
                    assert all(y % p == 0 for y in old)
                    if any(y % (p * p) == 0 for y in old):
                        continue
                    shifts = [
                        r
                        for r in range(p * g)
                        if all((y + r * (x // g)) % p == 0 for x, y in zip(v, n))
                    ]
                    assert len(shifts) == g
                    losses = [0, 0, 0]
                    for r in shifts:
                        u = [(y + r * (x // g)) // p for x, y in zip(v, n)]
                        assert determinants(v, u) == tuple(y // p for y in old)
                        for i in range(3):
                            if part(v[i], p) > g:
                                assert u[i] % p != 0
                            losses[i] += u[i] % p == 0 and v[i] % p == 0
                            w = v[i] // part(v[i], p)
                            assert gcd(w, n[i]) == gcd(w, u[i])
                            shear(v[i], u[i], q, h)
                        for j in range(h):
                            lifted = lift(v, u, q, h, j)
                            assert determinants(v, lifted) == tuple(
                                q * (y // p) for y in old
                            )
                            count += 1
                    assert all(p * total <= g for total in losses)
                    inverse(q, h, v[1], q * m[1])
    return count


def completions():
    # A uniform linear functional on a projective plane supplies
    # orthogonal centered indicators and full lines of completions.
    checked = 0
    for p in (2, 3, 5):
        vectors = list(product(range(p), repeat=3))
        rows = [v for v in vectors if next((x for x in v if x), None) == 1]
        tests = [
            {w for w in vectors if sum(x * y for x, y in zip(v, w)) % p == 0}
            for v in rows
        ]
        a = F(1, p)
        for i, j in combinations(range(len(rows)), 2):
            pair = tests[i] & tests[j]
            assert len(pair) == p
            all_hits = [k for k, s in enumerate(tests) if pair <= s]
            assert len(all_hits) == p + 1
            for s in tests:
                assert F(len(s & pair), len(vectors)) in (a**2, a**3)
            n = len(all_hits)
            # Bessel bound after including the original endpoints.
            assert n * (a**2 * (1 - a)) ** 2 == a * (1 - a) * a**2 * (1 - a**2)
            checked += 1
    return checked


def margin():
    def log_lower(y):
        v = (y - 1) / (y + 1)
        return 2 * sum(v ** (2 * i + 1) / (2 * i + 1) for i in range(8))

    e = F(1, 1000)
    b = F(2, 3) - 2 * e
    # log 2001 < 8 by 2001 < (8/3)^8 and euler's number > 8/3.
    assert F(8, 3) ** 8 > 2001
    value = -1 - 9 * e + (1 - e) * log_lower(F(3)) - 2 * (2 / (3 * b) - 1)
    assert value > F(8, 100)


if __name__ == "__main__":
    print(products(), "squarefree product lifts")
    print(divisions(), "prime exchanges")
    print(completions(), "projective pairs")
    margin()
    print("comparison margin greater than 0.08")
