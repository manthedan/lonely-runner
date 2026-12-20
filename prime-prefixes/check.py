"""Exact finite checks for the prefix crossing argument. Python 3.10+."""

from fractions import Fraction as F
from itertools import product
from math import factorial, prod


def lowering():
    # Encode a binary-shell vector by x_S = sqrt(prod_{i in S} p_i) c_S.
    # Then r_i L_i adds an integral coefficient. The checks use real signs.
    primes = (2, 3, 5, 7, 11)
    n = len(primes)
    masks = range(1 << n)
    sizes = [s.bit_count() for s in masks]
    mass = [prod(p for i, p in enumerate(primes) if s >> i & 1) for s in masks]
    harmonic = sum(F(1, p) for p in primes)
    tests = terms = 0

    def square(c):
        return sum(w * x**2 for w, x in zip(mass, c))

    def image(c, signs):
        return [
            sum(a * c[s | (1 << i)] for i, a in enumerate(signs) if not s >> i & 1)
            for s in masks
        ]

    for signs in product((-1, 1), repeat=n):
        for bound, seed in product(range(n + 1), range(5)):
            c = [
                (int(k <= bound) * ((s**2 + seed * s + seed) % 13 - 6))
                for s, k in enumerate(sizes)
            ]
            y = image(c, signs)
            assert square(y) <= harmonic * bound * square(c)
            assert all(not y[s] for s in masks if sizes[s] >= bound)
            w = list(c)
            z = list(c)
            for i, sign in enumerate(signs):
                w = [
                    w[s] if s >> i & 1 else w[s] + sign * w[s + (1 << i)] for s in masks
                ]
                j = i + 1
                assert all(a % factorial(j) == 0 for a in y)
                z = [a + b // factorial(j) for a, b in zip(z, y)]
                y = image(y, signs)
                terms += 1
            assert w == z and not any(y)
            tests += 1
    return tests, terms


def exponents():
    caps = prices = 0
    for t in range(1, 25):
        for h, m in product(range(t + 1), repeat=2):
            # Use the upper C = t-H and AM-GM for 2 sqrt(m H).
            v = F(t - m, 2 * t)
            a = 3 * t - h + 4
            upper = (1 - v) * a + v**2 * h + v * (2 * (t - h) + m + h)
            assert upper <= a - F((t - m) ** 2, 4 * t)
            caps += 1
        for s, h in product(range(t), repeat=2):
            if h > s:
                continue
            for k in range(t - s + 1):
                earlier = 3 * s - h + 4
                later = 3 * t - h - k + 4
                assert t - later + 2 * (t - s) - k == s - earlier
                prices += 1
    return caps, prices


def crossing():
    # The scaled level is uniform on [4,8]. Child cells may share a parent
    # without refining it. Scores below already include the deterministic drift.
    widths = (8, 8, 4, 2, 2, 1)
    leaves = 16
    tests = nodes = crosses = 0
    for jumps in product((-2, 0, 3), repeat=len(widths)):
        scores = [0] * leaves
        record = [4] * leaves
        integrated = [0] * leaves
        at_nodes = 0
        weights = [i * i - 3 * i + 1 for i in range(leaves)]
        for m, jump in zip(widths, jumps):
            for start in range(0, leaves, m):
                idx = range(start, start + m)
                assert len({scores[i] for i in idx}) == 1
                assert len({record[i] for i in idx}) == 1
                gain = jump + (start // m) % 3
                new = scores[start] + gain
                old = record[start]
                # Length of the part of the level interval first crossed here.
                length = max(0, min(new, 8) - max(old, 4))
                at_nodes += length * sum(weights[i] for i in idx)
                nodes += 1
                crosses += length > 0
                for i in idx:
                    scores[i] += gain
                    record[i] = max(record[i], new)
                    integrated[i] += length
        leaves_result = [min(value, 8) - 4 for value in record]
        assert leaves_result == integrated
        assert at_nodes == sum(x * y for x, y in zip(weights, leaves_result))
        tests += 1
    return tests, nodes, crosses


def sampled():
    # Check the Banach-valued sampling step in (16) componentwise
    # for polynomials centered on an interval of length d.
    def integral(c, d):
        return sum(
            a * b * d ** (i + j + 1) / (2 ** (i + j) * (i + j + 1))
            for i, a in enumerate(c)
            for j, b in enumerate(c)
            if not (i + j) % 2
        )

    tests = 0
    for c in product((-2, 0, 1), repeat=5):
        deriv = [i * a for i, a in enumerate(c) if i]
        for j in range(1, 5):
            d = F(1, 2**j)
            assert d * c[0] ** 2 <= 2 * (integral(c, d) + d * d * integral(deriv, d))
            tests += 1
    return tests


if __name__ == "__main__":
    print("lowering bounds and factors", *lowering())
    print("capped exponents and mesh cancellations", *exponents())
    print("paths, cells and first crossings", *crossing())
    print("sampling inequalities", sampled())
