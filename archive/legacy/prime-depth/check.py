"""Exact finite diagnostics for prime-depth."""

from collections import Counter
from fractions import Fraction
from itertools import product


def fiber():
    # 2 label values, 2 quotient cells, 2 possible fiber values in each.
    checks = equal = relabel = 0
    for weights in product(range(4), repeat=8):

        def w(y, z, t, weights=weights):
            return weights[4 * y + 2 * z + t]

        if not sum(weights[:4]) or sum(weights[:4]) != sum(weights[4:]):
            continue
        raw = conditioned = Fraction(0)
        independent = True
        for z in range(2):
            rows = [tuple(w(y, z, t) for t in range(2)) for y in range(2)]
            independent &= rows[0][0] * rows[1][1] == rows[1][0] * rows[0][1]
            cols = [sum(col) for col in zip(*rows, strict=True)]

            # Collision probability times the mass in the cell.
            def cost(row):
                if not sum(row):
                    return Fraction(0)
                return Fraction(sum(v * v for v in row), sum(row))

            raw += cost(cols)
            conditioned += sum(map(cost, rows))
            for y in range(2):
                assert cost(rows[y]) == cost(tuple(reversed(rows[y])))
                relabel += 1
        assert conditioned >= raw
        assert independent == (conditioned == raw)
        checks += 1
        equal += int(independent)
    print("collisions, equality, relabelings", checks, equal, relabel)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def ann(sub, g, d):
    return frozenset(t for t in g if all(dot(t, a) % d == 0 for a in sub))


def duals():
    groups = tests = nonfree = 0
    for p, n in [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (5, 1)]:
        d = p**n
        g = list(product(range(d), repeat=2))
        possibilities = {ann((a, b), g, d) for a, b in product(g, repeat=2)}
        for kernel in possibilities:
            chars = ann(kernel, g, d)
            assert len(kernel) * len(chars) == len(g)
            assert ann(chars, g, d) == kernel
            groups += 1
            nonfree += int(len(kernel) not in [1, d, d * d])
            for j in range(1, n + 1):
                # Reduction of tests of conductor p**j. Every lift gives the same answer.
                b = p**j
                for a in product(range(b), repeat=2):
                    valid = all(dot(a, t) % b == 0 for t in kernel)
                    assert valid == (tuple(x * (d // b) for x in a) in chars)
                    tests += 1
    print("dualities, reduced tests, intermediate sizes", groups, tests, nonfree)


def digits():
    examples = vanishing = base_checks = 0
    for p in (2, 3, 5, 7):
        g = list(product(range(p), repeat=2))
        lines = [(1, i) for i in range(p)] + [(0, 1)]
        for v in lines:
            normal = (-v[1], v[0])
            for a in g[1:]:
                valid = not dot(v, a) % p
                vanishing += int(valid)
                for z in range(p):
                    histogram = Counter(
                        dot(a, x) % p for x in g if dot(x, normal) % p == z
                    )
                    assert len(histogram) == (1 if valid else p)
                    assert sum(histogram.values()) == p
                    base_checks += 1
                if valid:
                    # Lift the normal and prescribe its first digit.
                    scalar = next(
                        i for i in range(1, p) if tuple(i * u % p for u in normal) == a
                    )
                    prev = a
                    for n in range(2, 6):
                        lifted = tuple(scalar * u % (p**n) for u in normal)
                        assert dot(lifted, v) % p**n == 0
                        assert tuple(u % p ** (n - 1) for u in lifted) == prev
                        prev = lifted
                examples += 1
    print(
        "linear forms, compatible forms, quotient cells",
        examples,
        vanishing,
        base_checks,
    )


if __name__ == "__main__":
    fiber()
    duals()
    digits()
