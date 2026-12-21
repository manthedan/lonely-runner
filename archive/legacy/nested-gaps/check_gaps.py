"""Finite checks of adjacency, dyadic splitting and dual inequalities."""

from fractions import Fraction as F
from itertools import pairwise, product


def gaps():
    copies = edges = bridges = 0
    for size in range(1, 8):
        for colors in product(range(4), repeat=size):
            positions = tuple(i * i + 3 * i for i in range(size))
            for d in (1, 2, 4):
                copies += d
                for r in range(d):
                    kept = [x for x, c in zip(positions, colors) if c % d == r]
                    for x, y in pairwise(positions):
                        if x in kept and y in kept:
                            edges += 1
                            assert kept.index(y) == kept.index(x) + 1
                for h in range(1, 8):
                    counted = 0
                    for r in range(d):
                        kept = [x for x, c in zip(positions, colors) if c % d == r]
                        counted += sum(
                            2 * (y - x) > d * h and y - x <= d * h
                            for x in kept
                            for y in kept
                        )
                    close = sum(
                        colors[i] % d == colors[j] % d
                        and 0 < positions[j] - positions[i] <= d * h
                        and all(colors[k] % d != colors[i] % d for k in range(i + 1, j))
                        for i in range(size)
                        for j in range(i + 1, size)
                    )
                    assert counted <= size * close
                    bridges += 1
    print(
        "class copies",
        copies,
        "inherited adjacencies",
        edges,
        "short-pair bounds",
        bridges,
    )


def K(t, c, beta):
    if t > 1:
        return F(0)
    s = r = F(0)
    i = 0
    while t * 2**i <= 1:
        s += (2 * beta) ** i
        r += (4 * beta) ** i
        i += 1
    return max(F(0), r * t - c * s)


def dual():
    equalities = majorants = 0
    for beta in F(1, 2), F(1, 4):
        for c in (F(i, 16) for i in range(1, 16)):
            for t in (F(i, 512) for i in range(1, 1025)):
                lhs = K(t, c, beta) - 2 * beta * K(2 * t, c, beta)
                if t <= 1:
                    assert K(t, c, beta) == max(0, t - c + 2 * beta * K(2 * t, c, beta))
                    equalities += 1
                for q in (F(1, 10), F(2, 5), F(3, 4), F(7, 8)):
                    assert lhs + max(1, (1 - c) / (1 - q)) * max(0, t - q) >= t - c
                    majorants += 1
    print("dual recursions", equalities, "length majorants", majorants)


if __name__ == "__main__":
    gaps()
    dual()
