"""Exact samples for the bridge argument."""

from collections import Counter
from itertools import product
from math import prod


def bridge():
    triples = repetitions = nonzero = 0
    for x, y, z in [
        ((1, 3, 5), (1, 4), (2, 5, 8)),
        ((2, 4), (1, 3, 6), (3, 5, 7)),
        ((1, 4, 6), (4, 7, 9), (5, 7, 8)),
    ]:
        for a, b, c in product(range(1, 5), range(-4, 0), range(1, 5)):
            atom = Counter(a * i + b * j + c * k for i, j, k in product(x, y, z))
            sol = atom[0]
            triples += 1
            nonzero += sol > 0
            hist = Counter({0: 1})
            for h in (1, 2, 3):
                temp = Counter()
                for s, m in hist.items():
                    for t, n in atom.items():
                        temp[s + t] += m * n
                hist = temp
                sizes = prod(
                    len(set(map(sum, product(u, repeat=h + 1)))) for u in (x, y, z)
                )
                total = (len(x) * len(y) * len(z)) ** h
                assert len(hist) * sol <= sizes
                assert sum(hist.values()) == total
                assert sum(v * v for v in hist.values()) * len(hist) >= total**2
                repetitions += 1
    assert nonzero > 0
    print("bridge coefficients, populated, repeated", triples, nonzero, repetitions)


if __name__ == "__main__":
    bridge()
