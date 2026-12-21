"""Exact constants and a finite cell model with the first two Poisson moments."""

from fractions import Fraction as Q
from itertools import product
from math import prod


def constants():
    p = Q(2, 5)
    assert 2 / p == 5
    for mu, low, high, overlap in [
        (Q(53, 250), 0, 7, 0),
        (Q(53, 100), 0, 450, 7),
        (Q(53, 100), 450, 461, 7),
    ]:
        lam = mu * (1 - p)
        r, t, v = [Q(i, 100000) for i in (low, high, overlap)]
        D = 14 * t - 20 * v
        d = D - D * D / (2 * lam)
        S = mu * mu - r - r * r - mu * (mu - r) ** 2
        B = lam * (mu - t) - D / 2
        assert 2 * mu * mu < 1
        assert 0 < D < lam and 0 < d < S and B > 0
        gap = (2 * B * B / lam + d) ** 2 - 4 * S * d
        assert gap > Q(1, 200000)
        print("Packing comparison gap", gap)
    assert mu * p == Q(53, 250)
    e0 = Q(461, 100000)
    M = Q(1504, 1000)
    assert 2 * (M - Q(3, 2)) < Q(9, 100) ** 2
    assert 1 + mu - Q(3, 2) + e0 / mu < 1
    gap = e0 - (1 + mu - M + e0 / mu) ** 2 / 2 - (M - Q(3, 2))
    assert gap == Q(45059, 5618000000)
    print("Height comparison gap", gap)


def test_cells():
    # Each position of a six-cycle receives independent counts of intervals
    # of lengths one and two starting there. Both types use the same step.
    a, b = Q(53, 500), Q(53, 250)
    mu = a + 2 * b
    p, lam = b / mu, a + b
    assert (mu, p, lam) == (Q(53, 100), Q(2, 5), Q(159, 500))

    def law(z):
        w = [1 - z + z * z / 2, z - z * z, z * z / 2]
        assert min(w) > 0 and sum(w) == 1
        assert w[1] + 2 * w[2] == z
        assert w[1] + 4 * w[2] == z + z * z
        return w

    # A cell lists its independent variables by (interval length, origin).
    def right(j):
        return {(1, -j % 6), (2, (-j - 1) % 6)}

    def left(j):
        return {(1, j % 6), (2, j % 6)}

    core = right(0) | left(0)
    for cells in (
        [core, right(1), right(2), left(1), left(2)],
        [right(0), right(1), left(1), left(2)],
    ):
        assert sum(map(len, cells)) == len(set().union(*cells))
        for cell in cells:
            assert sum(a if length == 1 else b for length, _ in cell) == (
                mu if cell == core else lam
            )

    # Only five variables affect the two endpoint counts.
    laws = [law(a), law(b), law(b), law(a), law(b)]
    e = norm = mixed = variation = delta = zero = common = 0
    absent = product_mean = 0
    n = 0
    for values in product(range(3), repeat=5):
        w = prod(dist[v] for dist, v in zip(laws, values, strict=True))
        a0, before, here, a1, after = values
        y0, y1 = a0 + before, a1 + after
        x, xp = y0 + here, y1 + here
        r, rp = max(0, x - 1), max(0, xp - 1)
        assert x - xp == y0 - y1
        e += w * r
        norm += w * r * r
        mixed += w * r * here
        variation += w * (r - rp) ** 2
        delta += w * r * (y0 - y1)
        zero += w * r * (y0 - lam)
        excess = max(0, here - 1)
        z = r + rp - 5 * excess
        assert z * (z - 1) >= 0
        product_mean += w * z * (z - 1)
        common += w * excess
        absent += w * (r + rp) * (here == 0)
        n += 1
    assert norm == mu * mu - e
    assert mixed == p * mu * mu
    assert product_mean == 14 * e - variation - 20 * common - 10 * absent
    assert variation / 2 <= delta <= variation / 2 + absent
    # All finitely tested exterior cells in the first list are independent
    # of the full count at zero. In the second list only j=0 contributes
    # to the squared differences of consecutive normalized correlations.
    assert zero == lam * (mu - e) == delta
    assert norm - e * e >= mu * (mu - e) ** 2
    assert 2 * zero * zero / lam <= variation
    print("Two-length endpoint states", n)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    constants()
    test_cells()
