"""Two endpoint tables, product estimate and final rational comparison."""

import sys
from fractions import Fraction as F
from math import isqrt, prod
from pathlib import Path


def endpoint(p):
    n = 1 << p
    mask = n - 1
    size = n * n
    total = 3 * (p - 1) // 2
    w = [j.bit_count() + ((p - 3) // 2) * (j & 1) for j in range(n)]
    assert w[mask] == total and 3 * w[1] == total

    loss, cost, left, right, pure = [], [], [], [], []
    for a in range(n):
        for b in range(n):
            d = u = u2 = 0
            for i in range(p):
                if a >> i & 1:
                    u2 |= 1 << (2 * i % p)
                    for j in range(p):
                        if b >> j & 1 and (i or j):
                            d |= 1 << ((j - i) % p)
                            u |= 1 << (2 * i % p)
            loss.append(w[a] + w[b] - total)
            cost.append(w[d])
            left.append(size - 1 - u * n - d)
            right.append(size - 1 - d * n - u)
            pure.append(size - 1 - d * n - u2)

    arrows = {}
    for i in range(4, 12):
        first = 2 * i if i < 7 else 26 - 2 * i
        corner = left if i < 7 else right if i < 11 else pure
        assert 4 <= first and first + 1 < 14
        arrows[i] = (first, corner)

    def slack_box(table):
        z = [x - y for x, y in zip(table, loss)]
        stride = 1
        while stride < size:
            for a in range(0, size, 2 * stride):
                for j in range(a, a + stride):
                    z[j + stride] = min(z[j + stride], z[j])
            stride *= 2
        return z

    values = {i: ([total] * size if i < 12 else cost[:]) for i in range(4, 14)}
    for step in range(100):
        slack = {i: slack_box(v) for i, v in values.items()}
        stable = True
        for i, (f, corner) in arrows.items():
            z = [min(x, y) for x, y in zip(slack[f], slack[f + 1])]
            new = [min(x, z[j]) for x, j in zip(values[i], corner)]
            if new != values[i]:
                values[i] = new
                stable = False
        if stable:
            break
    slack = {i: slack_box(v) for i, v in values.items()}
    for i, row in values.items():
        for j, x in enumerate(row):
            assert max(0, loss[j]) <= x <= total
            if i >= 12:
                assert x <= cost[j]
            else:
                f, corner = arrows[i]
                for k in (f, f + 1):
                    assert x <= slack[k][corner[j]]
    print("Prime", p, "states", size * 10, "passes", step + 1)


def product(path):
    # Maximum ordinary effect on multiples at the cap.
    rates = {}
    for line in Path(path).read_text().splitlines():
        p, h, k, t = map(int, line.split())
        assert h < k < p * h
        rates[p] = max(rates.get(p, 0), F(t, p * h + t))
    assert sorted(rates) == [
        11,
        13,
        17,
        19,
        23,
        29,
        31,
        37,
        41,
        43,
        47,
        53,
        59,
        61,
        67,
        97,
        131,
        263,
    ]
    assert rates[263] > F(29, 100)
    primes = [p for p in range(11, 10001) if all(p % q for q in range(2, isqrt(p) + 1))]

    def factor(p):
        L = rates[max(q for q in rates if q <= p)]
        return 1 + 1 / (L * p * (p - 1))

    R = prod(1 + F(1, p * (p - 1)) for p in primes) / (1 - F(1, 10000))
    S = prod(factor(p) for p in primes) / (1 - F(1, 2900))
    assert R < 1 + F(1, 30)
    assert S < 1 + F(18, 125)
    print("Excess factors bounded by 1/30 and 18/125")


def arithmetic():
    W, g, e, sigma = F(24, 35), F(7, 13), F(1, 30), F(18, 125)
    C = F(8, 5)
    r = W / 3
    k = F(1, 2) - (F(1, 2) - r) * e
    assert k > sigma * r
    t = sigma * (C - 1 - r) / (k - sigma * r)
    P = 1 + r - r * t
    z = g - r / (1 - r)
    assert 0 < z * k < r
    h = P + z * k * t
    assert P > 1
    for p, rp in ((5, F(2, 7)), (7, F(4, 15))):
        q = P - 3 * (C - P) / (p - 3)
        assert 0 < q < 1 and g >= rp / (1 - rp)
        h += (q - rp) / (1 - rp) / (p - 1)
    bound = W * h
    assert bound > 1
    print("Lower bound on H/D", bound, float(bound))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    endpoint(5)
    endpoint(7)
    product(sys.argv[1])
    arithmetic()
