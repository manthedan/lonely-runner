"""Exact arithmetic for the case in which seven divides the row index."""

from fractions import Fraction as Q
from itertools import product

TABLE = {
    "111": {0, 2},
    "112": {1},
    "113": {0},
    "122": {0},
    "123": set(),
    "133": {4},
    "222": {3, 7},
    "223": {2},
    "233": {7},
    "333": {0, 6},
}


def defects(a, b, c):
    # Doubled principal defects for all ordered triples of distances.
    forbidden = {(-x - y - z) % 7 for x, y, z in product((0, a), (0, b), (0, c))}
    values = {
        (2 * j + a + b + c - 21 + 7) % 14 - 7 for j in range(7) if j not in forbidden
    }
    assert set(map(abs, values)) == TABLE["".join(map(str, sorted((a, b, c))))]
    return {Q(e, 2) for e in values}


def check():
    if not __debug__:
        raise RuntimeError("Use assertions.")
    ds = (1, 2, 3)
    units = (1, 2)
    table = {abc: defects(*abc) for abc in product(ds, repeat=3)}
    for a, b, c in product(ds, units, units):
        values = table[a, b, c].copy()
        if b == c == 2:
            values &= table[a, 1, 1]
        assert all(2 * abs(v) <= 5 - a - b - c for v in values)

    for d in ds:
        limit = Q(3 - d, 2)
        assert 4 * limit + Q(14, 5) < 7
    assert (2 - Q(2, 11)) / 7 == Q(20, 77) > Q(1, 4)
    print("Verified 27 distance triples and the two-step estimate.")


if __name__ == "__main__":
    check()
