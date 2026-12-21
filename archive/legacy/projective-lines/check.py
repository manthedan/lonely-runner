"""Finite checks for slopes in an affine lattice at several places."""

from fractions import Fraction as F
from itertools import product


def real_ratios():
    checked = signs = marks = 0
    rows = [(F(i, 7), F(20 + j, 20)) for i in range(-2, 4) for j in range(1, 20, 3)]
    for (s, h), (v, b) in product(rows, repeat=2):
        if s * b == v * h or h == b:
            continue
        x, y = s / h, v / b
        for a in (F(-2), F(-1), F(1, 7), F(1, 2), F(3, 4), F(2), F(3)):
            g = (1 - a) * h + a * b
            if not 1 < g < 2:
                continue
            z = ((1 - a) * s + a * v) / g
            R = (z - x) / (y - x)
            assert R == a * b / g and R / (1 - R) == a * b / ((1 - a) * h)
            checked += 1
            signs += int(a < 0)
        delta = b - h
        assert y - x == (v - s - delta * x) / b
        marks += 1
    return checked, signs, marks


def local_ratios():
    tests = divisions = shifts = 0
    for p in (2, 3, 5, 7, 11):
        q = p**3
        for h, b in product(range(2 * p), repeat=2):
            for s, t in ((2, 5), (7, 11), (1, 1), (0, p)):
                u = 1 + p * h
                v = 1 + p * b
                x = s * pow(u, -1, q) % q
                y = t * pow(v, -1, q) % q
                assert x % p == s % p and y % p == t % p
                for c in (1, p, 2 * p - 1):
                    assert (s + c + c * p * h) * pow(u, -1, q) % q == (x + c) % q
                    shifts += 1
                for n, d in ((-1, 1), (3, 1), (1, p), (p + 1, p)):
                    if (b - h) * n % d or (t - s) * n % d:
                        continue
                    a = h + (b - h) * n // d
                    w = 1 + p * a
                    z = (s + (t - s) * n // d) * pow(w, -1, q) % q
                    assert d * w == (d - n) * u + n * v
                    assert (d * w * (z - x) - n * v * (y - x)) % q == 0
                    tests += 1
                    divisions += d == p
    return tests, divisions, shifts


def poles():
    rows = columns = separations = 0
    for p in (2, 3, 5, 7):
        vectors = list(product(range(p), repeat=2))[1:]
        for a, b in vectors:
            zeros = [(x, y) for x, y in vectors if (a * x + b * y) % p == 0]
            assert len(zeros) * (p + 1) == len(vectors)
            rows += 1
            columns += len(vectors)
            for c, d in vectors:
                if (a * d - b * c) % p:
                    for x, y in zeros:
                        assert (c * x + d * y) % p
                        separations += 1
    return rows, columns, separations


def segments():
    # Double count occupied terms from starts or from translates on a finite torus.
    starts = terms = large = 0
    m = 19
    for phase, n, d, e in product(range(7), range(3, 8), (1, 3, 4), (-1, 0, 1)):
        cell = set(range(8))
        D = {2, 3, 4, 5}
        B = {e * j for j in range(-n, n + 1)}
        expanded = {(h + r) % m for h in D for r in B}
        chosen = {(s, (5 * s + phase) % m) for s in range(m) if s % 4}
        f = [
            sum(
                ((s + j * d) % m, (h + j * e) % m) in chosen and (h + j * e) % m in D
                for j in range(n)
            )
            for s, h in product(cell, expanded)
        ]
        g = sum(h in D and (s - j * d) % m in cell for s, h in chosen for j in range(n))
        assert sum(f) == g
        large += sum(x >= 3 for x in f)
        starts += len(f)
        terms += g
    return starts, terms, large


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    print("real", *real_ratios())
    print("local", *local_ratios())
    print("poles", *poles())
    print("segments", *segments())
