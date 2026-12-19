"""Exact heterogeneous thinning, one-root exchange and mark inversion."""

from fractions import Fraction as F
from itertools import product
from math import comb, prod


def inversion():
    tests = 0
    rates = (F(1, 4), F(1, 8), F(1, 32))
    for n in product(range(4), repeat=3):
        for w in product((F(1, 3), F(3, 5)), repeat=3):
            z = [1 - u + u * y for u, y in zip(rates, w)]
            rhs = prod(a**r for a, r in zip(z, n)) - prod(
                (1 - u) ** r for u, r in zip(rates, n)
            )
            lhs = F()
            for k in product(*(range(r + 1) for r in n)):
                probability = prod(
                    comb(a, b) * u**b * (1 - u) ** (a - b)
                    for a, b, u in zip(n, k, rates)
                )
                if any(k):
                    lhs += probability * prod(y**b for y, b in zip(w, k))
            assert lhs == rhs
            tests += 1
    print(f"{tests} mark inversion identities")


def exchange():
    checks = 0
    rates = (F(1, 4), F(1, 8), F(1, 8), F(1, 16), F(1, 32), F(1, 32))

    def mass(bits):
        return prod(u if b else 1 - u for u, b in zip(rates, bits))

    for bits in product((0, 1), repeat=len(rates)):
        eligible = [i for i, b in enumerate(bits) if b]
        for mask in product((0, 1), repeat=len(eligible)):
            changed = [i for i, flag in zip(eligible, mask) if flag]
            if not changed:
                continue
            deleted = tuple(0 if i in changed else b for i, b in enumerate(bits))
            correction = prod(rates[i] / (1 - rates[i]) for i in changed)
            assert mass(bits) == mass(deleted) * correction
            checks += 1
    print(f"{checks} exchanges of observed and hidden root tuples")


def disjoint_colors():
    n = 0
    for m in (1, 2, 3):
        rates = [F(1, 8), F(1, 16), F(1, 32), F(1, 16)]
        laws = [{} for _ in range(m)]
        for colors in product(range(m + 1), repeat=len(rates)):
            weight = prod(u if c else 1 - m * u for c, u in zip(colors, rates))
            for i, law in enumerate(laws, 1):
                flags = tuple(c == i for c in colors)
                law[flags] = law.get(flags, F()) + weight
        for law in laws:
            for flags, w in law.items():
                assert w == prod(u if f else 1 - u for f, u in zip(flags, rates))
                n += 1
    print(f"{n} exact marginals of disjoint assignments")


if __name__ == "__main__":
    inversion()
    exchange()
    disjoint_colors()
