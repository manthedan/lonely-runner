"""Verify the integer comparison and the surplus bounds in turnover.md."""

from fractions import Fraction as F
from itertools import product

V1 = (22, -22, -16, 7, 3, -6, 16, -28)
V2 = tuple(F(x, 3) for x in (52, -52, -44, 19, 15, -8, 38, -60))


def falling(n):
    return n * (n - 1)


def capped(n):
    return falling(n) * min(8, max(0, n - 2))


def dot(v, lvec):
    return sum(x * y for x, y in zip(v, lvec, strict=True))


def check_states(v):
    assert v[1] <= 0 and v[2] <= 0 and v[5] <= 0 and v[7] <= 0
    assert v[3] <= 8 and v[4] <= 8 and v[6] <= 16
    tight = 0
    for a, b, c in product(range(11), repeat=3):
        j = a + b
        k = a + c
        twice = (
            2,
            2 * a,
            b + c,
            2 * falling(a),
            falling(b) + falling(c),
            2 * b * c,
            a * (b + c),
            (j == 0) + (k == 0),
        )
        slack = capped(j) + capped(k) - dot(v, twice)
        assert slack >= 0, (a, b, c, slack)
        tight += int(slack == 0)
    return tight


def check_surplus(v, direction):
    s = d = F(7, 20)
    split = F(291, 200)
    for const, quadratic in [
        (F(".247"), 0),
        (F(".01344"), 8 * F(".0138")),
        (F(".128"), 8 * F(".00685")),
    ]:
        # Compare the lower and target polynomial at the split.
        def gap(h, const=const, quadratic=quadratic):
            x = h - d
            terms = (1, x, d, x**2, d**2, d**2, x * d, s**2 / 2)
            return dot(v, terms) - (2 - s) ** 3 - const - quadratic * h**2

        value = gap(split)
        slope = (gap(split + 1) - gap(split - 1)) / 2
        second = gap(split + 1) + gap(split - 1) - 2 * value
        assert value > 0 and slope * direction > 0 and second > 0
        print("slack", value, "slope", slope, "second difference", second)


if __name__ == "__main__":
    for v, direction in ((V1, -1), (V2, 1)):
        print("states", 11**3, "tight", check_states(v))
        check_surplus(v, direction)
