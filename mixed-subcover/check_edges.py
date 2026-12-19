"""Replay the boundary inequalities. Python 3.10+ with assertions enabled."""

from fractions import Fraction as Q
from itertools import pairwise, product
from math import comb
from pathlib import Path
from runpy import run_path
from sys import argv

ROOT = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parent.parent


def bernstein(samples):
    n = len(samples) - 1
    values = samples.copy()
    ans = [Q(0)] * (n + 1)
    for j in range(n + 1):
        # Newton basis in z = n x
        if j == 0:
            newton = [Q(1)]
        else:
            temp = newton + [Q(0)]
            newton = [(n * temp[k - 1] - (j - 1) * temp[k]) / j for k in range(j + 1)]
        for k, a in enumerate(newton):
            for i in range(k, n + 1):
                ans[i] += values[0] * a * Q(comb(i, k), comb(n, k))
        values = [b - a for a, b in pairwise(values)]
    for i, s in enumerate(samples):
        assert (
            sum(a * comb(n, j) * i**j * (n - i) ** (n - j) for j, a in enumerate(ans))
            == s * n**n
        )
    return ans


def controls(fn, degrees, box=None):
    if box is None:
        box = [(Q(0), Q(1)) for _ in degrees]
    keys = list(product(*(range(n + 1) for n in degrees)))
    table = {
        key: fn(*(a + (b - a) * j / n for (a, b), j, n in zip(box, key, degrees)))
        for key in keys
    }

    for axis, n in enumerate(degrees):
        for key in keys:
            if key[axis]:
                continue
            ids = [key[:axis] + (i,) + key[axis + 1 :] for i in range(n + 1)]
            table.update(zip(ids, bernstein([table[k] for k in ids]), strict=True))
    return table


def upper(m, t):
    return (2 - t) ** 3 - 6 * (m - 1) * (2 - m - t)


def high(x, y, z):
    h = Q(2, 5) * x
    g = 1 - h
    m = 1 + h * y
    r = h * (1 - y) * z
    # Scaled square parameter A = h a.
    A = 1 + h * (Q(3, 2) + (1 - y) * (1 - z))
    lo = -(y + (1 - y) * z) * A**2
    lo += 2 * (A - h) * m**2
    lo += (3 * A - Q(9, 4) * h) * m * r - h * m * r**2 / 4

    lo += g * (-2 * m + 2 * m**2 + 2 * m * r - r**2) - 2 * m**2 * r
    return lo - upper(m, r + g)


def corner(x, y, z):
    h = Q(2, 5) * x
    g = 1 - h
    m = 1 + h * y
    r = h * (1 - y) * (3 + z) / 4
    lo = h * (16 - 16 * m + 6 * m**2 - 16 * r + 10 * m * r - m * r**2 / 3)
    lo += g * (-2 * m + 2 * m**2 + 2 * m * r - r**2) - 2 * m**2 * r
    return lo - upper(m, r + g)


def tight(s, cap, restrict):
    def check(x, y, z):
        m = 1 + s * x
        r = s * (1 - x) * y
        g = (cap - r if restrict else cap) * z
        lo = 9 * m**2 * (1 - g - r) + 2 * g * m * (m - 1)
        lo -= 30 * (1 - g) * ((m - 1) * (1 - r) + m * r**2 / 2)
        return lo - upper(m, 1 - s + r)

    return check


def coupling():
    code = ROOT / "coupled-mass/check_coupled.py"
    check = run_path(str(code))
    cards = check["read"]()
    assert len(cards) == 7
    for _, a, b, _ in cards:
        for row in [a, b]:
            for coeff, term in zip(row[:-1], check["ORDERS"], strict=True):
                if sum(j >= 3 for j in term) == 2:
                    assert coeff <= 0
    main = [cards[j] for j in (0, 3, 3, 4)]
    knots = [Q(0), Q(4, 25), Q(1, 3), Q(19, 40), Q(5, 9)]
    for i, (p, row, second, _) in enumerate(main):
        l, u = knots[i : i + 2]
        assert p[2] <= l < u <= p[3]
        b = (1 + l, Q(3, 2), l, u, p[4], p[5])
        margin = check["parameters"](b, row, second)
        assert margin > 0
        print("Coupled extension", l, u, margin)
    for p, _, _, _ in cards:
        assert p[5] <= (Q(2, 5) if p[3] <= Q(4, 25) else Q(11, 40))


def main():
    unit = (Q(0), Q(1))
    for box in [
        [(Q(0), Q(9, 10)), unit, unit],
        [unit, unit, (Q(0), Q(3, 4))],
    ]:
        values = controls(high, (4, 3, 3), box)
        assert min(values.values()) >= 0
        pos = min(c for (i, j, k), c in values.items() if i > 0)
        assert pos > 0
        print("High", len(values), pos)
    values = controls(corner, (4, 3, 3), [(Q(9, 10), Q(1)), unit, unit])
    assert min(values.values()) > 0
    print("Corner", len(values), min(values.values()))
    for s, cap, restrict in [
        (Q(2, 5), Q(4, 25), False),
        (Q(11, 40), Q(5, 9), True),
        (Q(1, 5), Q(3, 5), False),
    ]:
        values = controls(tight(s, cap, restrict), (4, 3, 1))
        lower = min(values.values())
        assert lower > 0
        print("Tight", s, len(values), lower)
    coupling()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
