"""Exact checks of bin collisions, carry counts and entropy inequalities."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import prod
from random import Random


def collision(points, width):
    return sum(n * n for n in Counter((x % 12) * width // 12 for x in points).values())


def positive(a, b):
    # Sign test for a+b sqrt(3)
    return (
        a * a >= 3 * b * b
        if a >= 0 and b < 0
        else b >= 0 and (a >= 0 or 3 * b * b >= a * a)
    )


def spectrum():
    # Twice cos(2*pi*k/12) as pairs of coefficients in Q(sqrt(3)).
    tab = [(2, 0), (0, 1), (1, 0), (0, 0), (-1, 0), (0, -1), (-2, 0)]
    tab += tab[-2:0:-1]
    assert len(tab) == 12
    tests = 0
    for pts in combinations(range(12), 4):
        # Repeated values after dilation, endpoint wrap included.
        for mult in (1, 2, 3, 5):
            v = [x * mult % 12 for x in pts]
            delta = Counter((x - y) % 12 for x, y in product(v, repeat=2))
            a = b = 0
            for m in range(1, 13):
                u = sum(n * tab[m * k % 12][0] for k, n in delta.items())
                w = sum(n * tab[m * k % 12][1] for k, n in delta.items())
                assert positive(u, w)
                a, b = a + u, b + w
                if m not in (2, 3, 4, 6, 12):
                    continue
                # (24) and (25) on m bins, frequency cutoff m.
                col = collision(v, m)
                assert positive(2 * 8 * m * col - a, -b)
                assert positive(8 * (2 * len(v) ** 2 + a) - 2 * m * col, 8 * b)
                tests += 1
            assert b == 0 and a == 24 * delta[0]
    return tests


def entropy_factor(seq):
    # For s samples the entropy H of seq has exp(sH) = s^s/entropy_factor(seq).
    return prod(n**n for n in Counter(seq).values())


def dilation_averages():
    rng = Random(83816)
    families = terms = 0
    for X in (4, 5, 6, 9, 11, 12):
        for _ in range(120):
            u = rng.choices(range(X), k=rng.randrange(2, 6))
            v = rng.choices(range(X), k=rng.randrange(2, 6))
            nu, nv = len(u), len(v)
            mass = nu * nv
            base = sum(n * n for n in Counter(u).values())
            cap = max(max(Counter(m * x % X for x in v).values()) for m in range(1, X))
            sums = []
            for q in range(1, X + 1):
                cells = [(x + q * y) % X for x, y in product(u, v)]
                col = sum(n * n for n in Counter(cells).values())
                assert col**mass >= mass**mass * entropy_factor(cells)
                sums.append(col)
                terms += 1
            assert prod(sums) * X**X <= sum(sums) ** X
            # The cyclic version has no boundary loss. Parseval at exactly
            # the X-th roots gives the coefficient 1 on the cap term.
            assert sum(sums) <= mass**2 + nv * cap * (X * base - nu**2)
            families += 1
    return families, terms


def carries():
    rng = Random(87561)
    tests = prefixes = 0
    for denominator, X in product((23, 37, 121), (2, 3, 4, 7, 10)):
        for _ in range(20):
            a = rng.sample(range(1, 29), rng.randrange(4, 10))
            angles = rng.sample(range(1, denominator), 4)
            diff = {x - y for x, y in product(a, repeat=2)}

            def bins(x, w=X, denominator=denominator, angles=angles):
                return tuple((x * t % denominator) * w // denominator for t in angles)

            for i in range(1, len(angles) + 1):
                joint = Counter(bins(x)[:i] for x in a)
                assert len(joint) * max(joint.values()) <= 2**i * len(diff)
            for q in range(1, X + 1):
                u, v = zip(*product(a, repeat=2), strict=True)
                z = [x + q * y for x, y in zip(u, v, strict=True)]
                left = [bins(x) for x in u]
                right = [bins(y, X**2) for y in v]
                summed = [bins(w) for w in z]
                mass = len(u)
                for j in range(len(angles)):
                    old = [(x[:j], y[:j]) for x, y in zip(left, right, strict=True)]
                    past = [w[:j] for w in summed]
                    new = [w[j] for w in summed]
                    table = defaultdict(set)
                    for ob, p in zip(old, past, strict=True):
                        table[ob].add(p)
                    assert max(map(len, table.values())) <= 3**j
                    assert (3**j) ** mass * entropy_factor(past) * entropy_factor(
                        zip(old, new, strict=True)
                    ) >= entropy_factor(zip(past, new, strict=True)) * entropy_factor(
                        old
                    )
                    prefixes += 1
                table = defaultdict(set)
                for x, y, w in zip(left, v, summed, strict=True):
                    table[x, y].add(w)
                assert max(map(len, table.values())) <= 2 ** len(angles)
                assert 2 ** (len(angles) * mass) * entropy_factor(u) * entropy_factor(
                    summed
                ) >= entropy_factor(z) * entropy_factor(left)
                assert entropy_factor(u) == entropy_factor(v)
                tests += 1
    return tests, prefixes


if __name__ == "__main__":
    print("Exact spectra:", spectrum())
    print("Cyclic averages, Jensen terms:", *dilation_averages())
    print("Projection tests, entropy prefixes:", *carries())
