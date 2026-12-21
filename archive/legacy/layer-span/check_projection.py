"""Exact checks for the projected layer argument."""

import runpy
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def load_rank():
    path = Path("rank-cutoff/check_rank.py")
    return runpy.run_path(
        str(
            next(
                p / path
                for p in Path(__file__).resolve().parents
                if (p / path).is_file()
            )
        )
    )


def certificates():
    rank = load_rank()
    aux = rank["aux"]
    cards = aux["read"]()
    assert len(cards) == 7
    for i, ((_, left, right, _), cap) in enumerate(
        zip(cards, rank["cuts"], strict=True), 1
    ):
        total = left[-1] + right[-1]
        assert total > 0 and 1 <= cap <= 9
        costs = []
        for row in (left, right):
            a = 0
            for h, q in zip(aux["ORDERS"], row[:-1], strict=True):
                if len(h) == 3:
                    assert min(h) < 3 <= max(h)
                    if h[1] < 3:
                        a = max(a, -q)
                    if q > 0:
                        assert 1 in h and 2 in h
            costs.append(a)
        assert sum(costs) <= 11 * total
        print(f"Certificate {i}, negative costs {costs}, scale {total}")
    for j in range(3):
        l, r = rank["edges"][j : j + 2]
        grid = [l + (r - l) * i / 3 for i in range(4)]
        margin = rank["aux"]["bernstein"](
            [rank["demand"](j, t) - Q(80, 30000) * (1 - t) for t in grid]
        )
        assert min(margin) > 0
        print(f"Interval {j + 1}, minimum coefficient {min(margin)}")
    assert 18 * 127 + 30000 < 32768


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


def geometry():
    directions = [p for p in product(range(-3, 4), repeat=2) if any(p)]
    n = 0
    for triple in combinations(directions, 3):
        square = sum(
            Q(dot(a, b) ** 2, dot(a, a) * dot(b, b)) for a, b in combinations(triple, 2)
        )
        assert square >= Q(3, 4)
        n += 1
    print(f"Gram inequality on {n} projected triples")
    # Outside columns (x,s) and (y,t) with scalar, nonzero projected coordinate.
    # The remaining coordinates of a core completion must be parallel to t*x-s*y.
    points = list(product(range(-1, 2), repeat=2))
    outside = [(x, s) for x in points for s in (-2, -1, 1, 2)]
    cases = 0
    for (x, s), (y, t) in combinations(outside, 2):
        v = tuple(t * a - s * b for a, b in zip(x, y, strict=True))
        if not any(v):
            continue
        options = [u for u in points if any(u) and s * det(y, u) - t * det(x, u) == 0]
        assert all(det(a, b) == 0 for a, b in combinations(options, 2))
        cases += 1
    print(f"Unique core direction on {cases} independent outside pairs")


if __name__ == "__main__":
    certificates()
    geometry()
