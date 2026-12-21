"""Finite-word conditional information inequalities in the shared shear proof."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod


def entropy(symbols):
    """Return exp(N*H) as an exact rational, N the common sample size."""
    counts = Counter(symbols)
    n = sum(counts.values())
    return Fraction(n**n, prod(x**x for x in counts.values()))


def check(n, b, rule):
    words = tuple(product((0, 1), repeat=n))
    data = []
    for w, g, f in product(words, words, (0, 1)):
        j = sum(w) % 2 if f else g[-1]
        children = tuple(
            tuple(
                ((rule >> (2 * w[t] + g[t])) & 1)
                ^ (f & (w[(t + i + 1) % n] if i % 2 else g[(t + i + 1) % n]))
                for t in range(n)
            )
            for i in range(b)
        )
        data.append((w, g, f, j, children))
    W, G, F, J, O = zip(*data)

    def h(x):
        return entropy(zip(x, F)) / entropy(F)

    def info(x, y):
        return h(x) * h(y) / h(zip(x, y))

    assert h(W) == entropy(W)
    assert info(W, G) == 1
    first = Fraction(1)
    for t in range(n):
        first *= info(
            [w[t] for w in W],
            [
                (g[t], j, tuple(child[t] for child in children))
                for g, j, children in zip(G, J, O)
            ],
        )
    second = info(W, list(zip(G, J, O)))
    third = entropy(J) * info(list(zip(W, G)), O)
    upper = (
        entropy(J)
        * h(zip(W, G))
        * prod(h(child) for child in zip(*O))
        / h(zip(W, G, O))
    )
    assert first <= second <= third <= upper
    return first < second, second < third, third < upper


for n in (2, 3, 4):
    trials = [check(n, b, rule) for b, rule in product((1, 2, 3), range(16))]
    print(
        "word length, cases, strict comparisons",
        n,
        len(trials),
        *map(sum, zip(*trials)),
    )
