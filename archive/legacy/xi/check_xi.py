"""Exact examples of congruences, completions and auxiliary labels."""

from itertools import combinations, product
from math import gcd

if not __debug__:
    raise RuntimeError("run this file without -O")


def primitive_forms():
    forms = windows = 0
    for a, b in combinations(range(1, 12), 2):
        if gcd(a, b) > 1:
            continue
        u = pow(b, -1, a)
        v = (b * u - 1) // a
        for m in range(1, 15):
            shifts = [(a * j, b * j) for j in range(m)]
            for s, t in product(range(m), repeat=2):
                if gcd(s, t, m) > 1:
                    continue
                q = gcd(a * s + b * t, m)
                count = 0
                for d in range(1, 12):
                    through = sum(
                        (s * (u * d + x) + t * (v * d + y)) % m == 0 for x, y in shifts
                    )
                    assert through == (q if d % q == 0 else 0)
                    count += through
                    assert count == (d // q) * q <= d
                    windows += 1
                forms += 1
    print("primitive forms", forms, "prefixes", windows)


def line_cases():
    examples = cases = 0
    for a, b in combinations(range(1, 15), 2):
        m = b - a
        for subset in range(1 << (m - 1)):
            ds = [d for d in range(1, m) if (subset >> (d - 1)) & 1]
            possible = [any((n * d) % m == 0 for d in ds) for n in range(m)]
            for i, j in product(range(m), repeat=2):
                tests = any(((m - d) * i + d * j) % m == 0 for d in ds)
                assert tests == possible[(j - i) % m]
                cases += 1
            examples += 1
    print("anchor pairs with completion sets", examples, "numerator tests", cases)


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


def triple(a, b, c):
    return det(b, c), det(c, a), det(a, b)


def vector_examples():
    tests = projections = 0
    scale = 10**21 + 17
    for speeds in combinations(range(1, 11), 3):
        for marks in product(range(-3, 4), repeat=3):
            a, b, c = vectors = list(zip(speeds, marks))
            coeff = triple(a, b, c)
            if 0 in coeff:
                continue
            g = gcd(*coeff)
            h, j, k = [x // g for x in coeff]
            y = [scale * v + z for v, z in vectors]
            assert h * y[0] + j * y[1] + k * y[2] == 0
            tests += 1
            for i in range(3):
                p = (i + 1) % 3
                assert abs(det(vectors[i], vectors[p])) % gcd(y[i], y[p]) == 0
                assert max(y[i], y[p]) // gcd(y[i], y[p]) > 10**18
                projections += 1
    print("vector equations", tests, "reduced pairs", projections)


def marked_groups():
    groups = numerator_pairs = 0
    for a, b in combinations(range(1, 7), 2):
        for s, t in product(range(-2, 3), repeat=2):
            m = abs(a * t - b * s)
            if not m:
                continue
            classes = {}
            for i, j in product(range(m), repeat=2):
                # adjugate invariants of the numerator vector
                key = (t * i - s * j) % m, (a * j - b * i) % m
                classes.setdefault(key, []).append((i, j))
                numerator_pairs += 1
            assert len(classes) == m
            shifts = {
                ((a * k + s * r) % m, (b * k + t * r) % m)
                for k, r in product(range(m), repeat=2)
            }
            for pairs in classes.values():
                i, j = pairs[0]
                assert {((u - i) % m, (v - j) % m) for u, v in pairs} == shifts
                assert len(pairs) == m
                for c in ((1, 0), (2, 1), (5, -3)):
                    r, s1, _ = triple((a, s), (b, t), c)
                    results = {(r * u + s1 * v) % m for u, v in pairs}
                    assert len(results) == 1
            groups += 1
    print("marked groups", groups, "numerator pairs", numerator_pairs)


primitive_forms()
line_cases()
vector_examples()
marked_groups()
