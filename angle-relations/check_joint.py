"""Exact tests of the joint Fourier law and the completion window."""

from functools import cache
from itertools import product
from math import gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Enable assertions when running the finite checks.")


@cache
def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


@cache
def phi(n):
    return sum(gcd(i, n) == 1 for i in range(n))


@cache
def ramanujan(n, m):
    # Sum over all divisors is the full n-th root sum.
    return (n if m % n == 0 else 0) - sum(
        ramanujan(d, m) for d in divisors(n) if d != n
    )


def mark(e):
    x, y, z = e
    return (x * y + 2 * y * z + 3 * z * x + x + z * z) % 7


def coefficients(k):
    orders = list(product(*(divisors(n) for n in k)))
    transform = {}
    for d in orders:
        transform[d] = sum(
            mark(e) * prod(ramanujan(n // g, n // r) for n, g, r in zip(k, e, d))
            for e in orders
        )
    assert sum(prod(phi(r) for r in d) * transform[d] ** 2 for d in orders) == prod(
        k
    ) * sum(mark(e) ** 2 * prod(phi(n // g) for n, g in zip(k, e)) for e in orders)
    return transform


def test_joint():
    tables = entries = levels = 0
    for m in (4, 6, 8, 10, 12):
        for k in product(divisors(m), repeat=3):
            if lcm(*k) != m or min(k) < 2:
                continue
            f = coefficients(k)
            tables += 1
            points = [
                (*p, mark(tuple(gcd(x, n) for x, n in zip(p, k))))
                for p in product(range(m), repeat=3)
            ]
            for a, b, c in product((1, 2, -3, 4, -6), repeat=3):
                if gcd(a, b, c) != 1:
                    continue
                sums = [0] * m
                for x, y, z, w in points:
                    sums[(a * x + b * y + c * z) % m] += w
                entries += len(points)
                pred = [0] * m
                for h in divisors(m):
                    d = tuple(h // gcd(v, h) for v in (a, b, c))
                    assert lcm(*d) == h
                    for j in range(m):
                        pred[j] += ramanujan(h, j) * f.get(d, 0)
                assert [z * prod(k) for z in sums] == [z * m * m for z in pred]
                levels += m
    print("joint tables", tables, "residue triples", entries, "levels", levels)


def test_window():
    tests = admissible = nontrivial = 0
    for window in ((2, 3, 4), (4, 5, 6), (6, 8, 9), (4, 8, 12), (8, 10, 15)):
        period = lcm(*window)
        for h in range(1, 13):
            B = 6 * h * period
            for g in divisors(B):
                # The left side before subtracting j is uniform on multiples of g.
                for j in (-3, -2, -1, 1, 2, 3):
                    tests += 1
                    n = [(v - j) // h for v in range(0, B, g) if (v - j) % h == 0]
                    a = gcd(g, h)
                    if j % a:
                        assert not n
                        continue
                    admissible += 1
                    assert len(n) * h == (B // g) * a
                    step = g // a
                    b = gcd(n[0], step)
                    assert j % b == 0 and all(gcd(t, step) == b for t in n)
                    nontrivial += int(b > 1)
                    eligible = {
                        d // gcd(d, b)
                        for d in window
                        if gcd(d // gcd(d, b), step // b) == 1
                    }
                    ordinary = sum(
                        any(v % d == 0 for d in eligible) for v in range(period)
                    )
                    actual = sum(any(v % d == 0 for d in window) for v in n)
                    assert ordinary * len(n) == actual * period
    print(
        "completion tests",
        tests,
        "admissible",
        admissible,
        "nontrivial gcd",
        nontrivial,
    )


if __name__ == "__main__":
    test_joint()
    test_window()
