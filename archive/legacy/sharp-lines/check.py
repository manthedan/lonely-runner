"""Exact checks for primitive cuts, residue lines and reverse tests."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import gcd


def line(x, q):
    a = next(t for t in x if t % q)
    inv = pow(a, -1, q)
    return tuple(t * inv % q for t in x)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def primitive(x):
    g = gcd(*x)
    assert g > 0
    if next(a for a in x if a) < 0:
        g = -g
    return tuple(t // g for t in x)


def sigma(q, d):
    return min(max(a, abs((d * a + q // 2) % q - q // 2)) for a in range(1, q))


def rectangle(radii):
    for x in product(*(range(-r, r + 1) for r in radii)):
        if any(x) and next(t for t in x if t) > 0:
            yield x


def projected():
    cases = raw = kept = collisions = line_count = 0
    for q, radii, M in (
        (17, (8, 6), 1),
        (23, (9, 7), 1),
        (31, (7, 7), 2),
        (29, (7, 6, 5), 2),
        (19, (7, 5, 3), 1),
        (37, (9, 8, 4), 2),
        (17, (7, 5, 3, 2), 1),
        (23, (5, 4, 3, 2), 2),
    ):
        assert 2 * M * radii[0] < q
        small_primes = [p for p in (2, 3, 5, 7) if p <= M]
        for mode in range(2):
            cases += 1
            fibers = defaultdict(list)
            all_lines = set()
            primitive_lines = set()
            for x in rectangle(radii):
                if (
                    mode
                    and sum(
                        Fraction(t * t, r * r) for t, r in zip(x, radii, strict=True)
                    )
                    > 1
                ):
                    continue
                raw += 1
                label = line(x, q)
                all_lines.add(label)
                if gcd(*x) == 1:
                    primitive_lines.add(label)
                assert line(primitive(x), q) == label
                if x[-1] == 0 or gcd(*x[-2:]) > M:
                    continue
                if any(all(t % p == 0 for t in x) for p in small_primes):
                    continue
                assert gcd(*x) == 1
                kept += 1
                fibers[label].append(x)
            assert all_lines == primitive_lines
            line_count += len(fibers)
            excess = 0
            for fiber in fibers.values():
                for x, y in combinations(fiber, 2):
                    collisions += 1
                    excess += 1
                    det = x[-1] * y[-2] - x[-2] * y[-1]
                    assert det != 0 and det % q == 0
                    d = y[-1] * pow(x[-1], -1, q) % q
                    assert all((a * d - b) % q == 0 for a, b in zip(x, y, strict=True))
                    s = sigma(q, d)
                    assert s <= radii[-1] and q <= 2 * s * radii[-2]
            assert (
                sum(map(len, fibers.values())) - excess <= len(fibers) <= len(all_lines)
            )
    assert collisions > 0
    print("Projections", cases, raw, kept, line_count, collisions)


def hyperplanes(r, q):
    lines = {line(x, q) for x in product(range(q), repeat=r) if any(x)}
    assert len(lines) == (q**r - 1) // (q - 1)
    return sorted(lines)


def reverse():
    cases = tests = survive = special = 0
    for radii in ((2, 0), (7, 0), (3, 2), (2, 1, 0), (3, 2, 1), (2, 2, 1, 1)):
        r = len(radii)
        vectors = list(rectangle(radii))
        prim = {primitive(x) for x in vectors}
        for q in (2, 3, 5, 7):
            total = Counter()
            multiple = any(not any(t % q for t in x) for x in vectors)
            for h in hyperplanes(r, q):
                cases += 1
                hits = [x for x in vectors if dot(h, x) % q == 0]
                tests += len(vectors)
                survive += len(hits)
                primitive_hits = [x for x in prim if dot(h, x) % q == 0]
                total.update(primitive_hits)
                assert bool(hits) == (multiple or bool(primitive_hits))
                special += int(bool(hits) and not primitive_hits)
            for x in prim:
                assert total[x] == (q ** (r - 1) - 1) // (q - 1)
    assert special > 0
    print("Reverse", cases, tests, survive, special)


def independent():
    cases = events = 0
    for r, q in ((2, 3), (3, 2), (3, 3)):
        lines = hyperplanes(r, q)
        for incident in (False, True):
            pairs = [
                (h, l)
                for h, l in product(lines, repeat=2)
                if (dot(h, l) % q == 0) == incident
            ]
            assert len(set(Counter(h for h, _ in pairs).values())) == 1
            assert len(set(Counter(l for _, l in pairs).values())) == 1
            for i in range(3):
                tests = [set(lines[:2]), set(lines[-3:])]
                first = second = count = 0
                for (_, l), (_, u) in product(pairs, repeat=2):
                    count += 1
                    x = l in tests[0] or i == 0
                    y = u in tests[1] or i == 1
                    first += x
                    second += x and y
                p0 = Fraction(len(tests[0]), len(lines)) if i != 0 else Fraction(1)
                p1 = Fraction(len(tests[1]), len(lines)) if i != 1 else Fraction(1)
                assert Fraction(first, count) == p0
                assert Fraction(second, count) == p0 * p1
                cases += 1
                events += count
    print("Flags", cases, events)


if __name__ == "__main__":
    projected()
    reverse()
    independent()
