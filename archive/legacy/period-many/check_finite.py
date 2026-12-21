"""Finite arithmetic checks for finite.md. No numerical dependencies."""

from fractions import Fraction as F
from itertools import combinations, product
from math import ceil
from random import Random


def ordered_pairs(items):
    return sum(2 * x * y for x, y in combinations(items, 2))


def ordered_triples(items):
    return sum(6 * x * y * z for x, y, z in combinations(items, 3))


def symmetric(items):
    m = sum(items)
    d = 2 - m
    assert m <= 2 and all(0 <= x <= F(1, 2) for x in items)
    v = sum(x * x for x in items)
    w = sum(x**3 for x in items)
    base = 12 - 12 * m + 5 * ordered_pairs(items) - ordered_triples(items)
    assert base == v - 2 * w + d * (4 - 3 * v - d + d * d)
    assert v <= 1 - d / 2
    for i, x in enumerate(items):
        L = 6 - sum((5 - m + x + y) * y for j, y in enumerate(items) if i != j)
        assert L == d + d * d + (1 + 2 * d) * x + 2 * x * x - v
        assert max(0, -L) <= 1 - 2 * x
        assert (1 + x) * max(0, -L) <= 1
        assert v <= 1 - x + 2 * x * x
    assert base >= v - 2 * w + d * (1 + d / 2 + d * d)


def asymmetric(r, items):
    assert 0 < r < F(1, 2)
    assert all(0 <= x <= r for x in items)
    lam = sum(items)
    d = 1 + r - lam
    assert d >= 0
    v = sum(x * x for x in items)
    w = sum(x**3 for x in items)
    D = r * (1 + r) - v
    J = r * v - w
    k = ceil(1 / r) if 3 * r < 1 else (3 if D <= 3 * r - 1 else 4)
    H, K = k * (k + 1), 2 + (2 * k - 3) * r

    def G(p, m):
        return (
            p * H * (1 - m)
            - 2 * (1 - p) * m
            + (2 + (2 * k - 3) * p) * (m * m - v)
            - (m**3 - 3 * m * v + 2 * w)
        )

    assert G(r, lam) == (
        r * H * (1 - lam)
        - 2 * (1 - r) * lam
        + K * ordered_pairs(items)
        - ordered_triples(items)
    )
    assert G(1, lam) > G(r, lam)
    assert G(r, lam) >= G(r, 1 + r) + 2 * d / 3
    assert (
        G(r, 1 + r)
        == -(k * r - 1) * ((k - 1) * r - 1) + ((2 * k - 4) * r - 1) * D + 2 * J
    )
    assert G(r, 1 + r) >= 2 * J
    assert r * H + 2 * (1 - r) - K * K / 3 - 3 * r * (1 + r) >= F(2, 3)
    for i, x in enumerate(items):

        def weight(pairs, singles, x=x, i=i):
            return singles - 2 * sum(
                (pairs - lam + x + y) * y for j, y in enumerate(items) if j != i
            )

        whole = weight(2 * k - 1, H)
        other = weight(2, 2)
        L = r * whole + (1 - r) * other
        assert whole > other
        assert L == r * H + 2 * (1 - r) - 2 * K * (lam - x) + 2 * (
            (lam - x) ** 2 - v + x * x
        )
        end = r * (k - 1) * (k - 2) - (2 * (2 * k - 3) * r + 4 * x) * (r - x) + 2 * D
        assert L >= end
        assert L >= -(r - x)
        if k >= 4:
            assert L > 0


def main():
    count = 0
    for k, n in product(range(3, 41), range(80)):
        assert (1 - n) * (n - k) * (n - k - 1) == (
            k * (k + 1) * (1 - n) + (2 * k - 1) * n * (n - 1) - n * (n - 1) * (n - 2)
        )
        assert -n * (n - 2) * (n - 3) == -2 * n + 2 * n * (n - 1) - n * (n - 1) * (
            n - 2
        )
        count += 1

    random = Random(13289)
    for i in range(600):
        sizes = [random.randrange(1, 51) for _ in range(random.randrange(3, 14))]
        items = [F(n, 100) for n in sizes]
        symmetric(items) if sum(items) <= 2 else symmetric(items[:4])
        r = F(random.randrange(1, 50), 100)
        pieces = []
        while sum(pieces) < 1 + r and len(pieces) < 15:
            x = F(random.randrange(1, int(r * 100) + 1), 100)
            pieces.append(min(x, 1 + r - sum(pieces)))
        asymmetric(r, pieces)
        count += 2
    for i in range(3, 21):
        asymmetric(F(1, i), [F(1, i)] * (i + 1))
        count += 1
    asymmetric(F(1, 3), [F(1, 6)] * 8)
    asymmetric(F(1, 3), [F(1, 4)] * 5)
    count += 2
    print(f"{count} exact checks passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
