"""Verify the endpoint example, its two prices, and the averaged thresholds."""

from fractions import Fraction as F
from itertools import pairwise


def check():
    if not __debug__:
        raise RuntimeError("Use assertions.")
    # Sets are pulled back from residues modulo five. Costs are affine in
    # lambda, so checking at both extremes below determines the entire line.
    g = set(range(5))
    e = {0, 1, 4}
    a, b = g, {0}
    c, d = {0}, {0, 2, 3}

    def pairs(x, y):
        return [(i, j) for i in x for j in y if (i or j) and (i + j) % 5 in e]

    assert {pow(2, i, 5) for i in range(4)} == g - {0}
    assert 2 * 6 == 12
    u = {2 * i % 5 for i, j in pairs(a, b)}
    differences = {(j - i) % 5 for i, j in pairs(a, b)}
    assert u == {2, 3} and differences == {1, 4}
    assert c <= g - u and d <= g - differences and not pairs(c, d)
    for mass in (0, 1):
        unit = F(1 - mass, 4)

        def cost(s, mass=mass, unit=unit):
            return mass * (0 in s) + unit * len(s - {0})

        score = sum(map(cost, (a, b, c, d))) - 2
        assert score == F(5 * mass - 1, 2)

    base = F(1, 5)
    bounds = [
        (F(376, 625), F(1, 4)),
        (F(16, 25), F(7, 27)),
        (F(33, 50), F(4, 15)),
        (F(18, 25), F(3, 11)),
        (F(4, 5), F(1, 3)),
        (F(1), F(1, 3)),
    ]
    gain = F(0)
    for (x, y), (u, v) in pairwise(bounds):
        assert x < u and base <= y <= v <= F(1, 3)
        gain += (u - x) * (y - base)
    assert gain == F(73489, 1856250)
    assert base**2 - gain == F(761, 1856250)
    assert gain / base == F(73489, 371250)
    assert F(4, 15) - F(1, 4) == F(1, 60)
    assert F(4, 15) - F(7, 27) == F(1, 135)
    recovered = (F(16, 25) - F(78, 125)) / 60 + (F(33, 50) - F(16, 25)) / 135
    assert recovered + gain - base**2 == F(1, 206250)
    print("Verified the two-row obstruction and both averaging bounds.")


if __name__ == "__main__":
    check()
