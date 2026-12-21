"""Exact finite tests for the slowly growing height estimates."""

from functools import cache
from itertools import product
from math import gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Enable assertions.")


@cache
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


def marks():
    """Enumerate downward closed marks and their truncated majorants."""
    count = 0
    for v in range(1, 73):
        div = divisors(v)
        for bits in product((0, 1), repeat=len(div)):
            p = dict(zip(div, bits))
            if any(p[d] > p[e] for d in div for e in divisors(d)):
                continue
            b = {}
            for d in div:
                b[d] = p[d] - sum(b[e] for e in divisors(d) if e != d)
            for cutoff in (1, 2, 3, 4, 7, 12):
                active = [d for d in div if d <= cutoff]
                coeff = {}
                for d, e in product(active, repeat=2):
                    a = lcm(d, e)
                    coeff[a] = coeff.get(a, 0) + b[d] * b[e]
                assert max(coeff) <= cutoff**2
                assert sum(map(abs, coeff.values())) <= cutoff**4
                total = 0
                for m in range(v):
                    g = gcd(v, m)
                    u = sum(c for a, c in coeff.items() if m % a == 0)
                    assert p[g] <= u <= sum(m % d == 0 for d in active) ** 4
                    if g <= cutoff or p[g]:
                        assert u == p[g]
                    total += u
                    count += 1
                assert total == sum(c * (v // a) for a, c in coeff.items())
    return count


def cross(x, y):
    return tuple(
        x[(i + 1) % 3] * y[(i + 2) % 3] - x[(i + 2) % 3] * y[(i + 1) % 3]
        for i in range(3)
    )


def mask_changes():
    count = 0
    for v in product(range(1, 19), repeat=3):
        g = gcd(*v)
        for a in product(*(divisors(x) for x in v)):
            vp = tuple(x // d for x, d in zip(v, a))
            gp = gcd(*vp)
            assert g % gp == 0 and lcm(*a) % (g // gp) == 0
            w = tuple(x // gp for x in vp)
            assert gcd(*w) == 1
            for i in range(3):
                j, k = (i + 1) % 3, (i + 2) % 3
                assert gcd(v[j], v[k]) % (gp * gcd(w[j], w[k])) == 0
            n = (-3, 2, 7)
            old = cross(tuple(x // g for x in v), tuple(x * d for x, d in zip(n, a)))
            new = cross(w, n)
            assert all(
                x * (g // gp) == y * (prod(a) // d) for x, y, d in zip(old, new, a)
            )
            count += 1
    return count


@cache
def mobius(n):
    if n == 1:
        return 1
    return -sum(mobius(d) for d in divisors(n) if d < n)


@cache
def filter_coeff(d, b):
    return sum(mobius(d // e) for e in divisors(d) if e >= b)


def filters():
    count = 0
    for c in product(range(1, 5), repeat=3):
        for m in product(range(1, 13), repeat=3):
            g = gcd(*(x * y for x, y in zip(c, m)))
            ds = [
                d
                for d in divisors(c[0] * m[0])
                if all(y % (d // gcd(d, x)) == 0 for x, y in zip(c, m))
            ]
            for b in (2, 3, 5, 8, 12):
                assert (g >= b) == sum(filter_coeff(d, b) for d in ds)
                count += 1
    return count


@cache
def ramanujan(q, t):
    return sum(d * mobius(q // d) for d in divisors(gcd(q, t)))


def centers():
    count = 0
    for q in range(1, 241):
        for w in range(1, 61):
            if gcd(w, q) != 1:
                continue
            for m in range(1, 61):
                value = sum(ramanujan(d, m * w % d) for d in divisors(q))
                assert value == q * (m % q == 0)
                count += 1
    for w in product(range(1, 13), repeat=3):
        if gcd(*w) != 1:
            continue
        for d in range(1, 51):
            for c in ((1, 1, 1), (3, 4, 8), (2, 6, 15)):
                W = tuple(x * d // gcd(y, d) for x, y in zip(w, c))
                assert d % gcd(*W) == 0
                count += 1
    return count


def square_exponents():
    """Check the necessary equalities in the weighted square argument."""
    count = 0
    for b, dy, C in product(range(13), range(-12, 13), range(1, 49)):
        if b < dy or C < 3 * b:
            continue
        for z, m in product(range(9), repeat=2):
            assert 3 * dy - b - C < 0
            if max(4 * min(-b, dy - z - 2 * m, -m), 3 * dy - b - C) >= 0:
                assert b == dy == z == m == 0
            count += 1
    return count


if __name__ == "__main__":
    for check in (marks, mask_changes, filters, centers, square_exponents):
        print(check.__name__, check())
