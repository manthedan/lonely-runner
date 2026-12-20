"""Exact checks for centers and simultaneous strips."""

from collections import Counter
from itertools import combinations, product
from math import gcd, lcm


def overlap():
    """Equation C4 on a common integer mesh, counting interval lengths."""
    cases = unequal = 0
    for q, r in product(range(1, 11), repeat=2):
        size = 8 * lcm(q, r)
        shifts = Counter(
            (i * (size // q) - j * (size // r)) % size
            for i in range(q)
            for j in range(r)
        )
        assert len(shifts) == lcm(q, r)
        assert set(shifts.values()) == {gcd(q, r)}
        for h, k in product(range(1, 13), repeat=2):
            if 2 * max(h, k) > size:
                continue
            left = {a % size for a in range(-h, h)}
            total = 0
            for displacement, count in shifts.items():
                if not displacement:
                    continue
                right = {(b + displacement) % size for b in range(-k, k)}
                total += count * len(left & right)
                unequal += count
            assert size * total <= 8 * q * r * h * k
            cases += 1
    print("overlap cases, unequal numerators", cases, unequal)


def hits():
    counts = thresholds = 0
    for labels in combinations(range(1, 10), 4):
        weights = Counter(abs(x - y) for x, y in combinations(labels, 2))
        n = len(labels)
        for q in range(1, 21):
            for b in range(q):
                if gcd(b, q) != 1:
                    continue
                for h in range(1, min(4, (q + 1) // 2 + 1)):
                    errors = {v: min(v * b % q, -v * b % q) for v in weights}
                    direct = sum(
                        max(0, h - min((x - y) * b % q, (y - x) * b % q))
                        for x, y in product(labels, repeat=2)
                    )
                    via_differences = n * h + 2 * sum(
                        multiplicity * max(0, h - errors[v])
                        for v, multiplicity in weights.items()
                    )
                    assert direct == via_differences
                    assert direct <= n * h + 2 * n * h * sum(
                        err <= h for err in errors.values()
                    )
                    counts += 1
        for q in range(1, 15):
            for cutoff in range(1, 13):
                mass = sum(v % q == 0 and v <= cutoff for v in weights)
                assert q * mass <= cutoff
                thresholds += 1
    print("tent counts, center cutoffs", counts, thresholds)


def modular():
    tested = zeros = 0
    for x, y, z, a, b in product(
        range(1, 15), range(2, 15), range(1, 13), range(1, 8), range(-7, 8)
    ):
        g = gcd(y, z)
        if not b or (a * x + b * y) % z:
            continue
        c = -(a * x + b * y) // z
        if c == 0:
            zeros += 1
            continue
        modulus = y // g
        assert (-g * c - a * x * pow(z // g, -1, modulus)) % modulus == 0
        assert gcd(a, g * c) <= g * gcd(a, c)
        tested += 1
    print("modular checks, zero cases", tested, zeros)


def double_section():
    images = covers = 0
    for q, a, b, c in product(range(1, 7), range(1, 9), range(1, 9), [-5, -2, 1, 3]):
        for h in (2, 4, 9, 12):
            labels = range(h)
            hist = Counter(a * x + b * y for x, y in product(labels, repeat=2))

            g = gcd(a, b)
            bound = 1 + (h - 1) * g // max(a, b)
            assert max(hist.values()) <= bound
            assert len(hist) * bound >= h * h
            images += 1
            base = {q * t for t in hist}
            all_labels = range(1, 50)
            disjoint = set()
            shifts = []
            for z in all_labels:
                offer = {u + c * z for u in base}
                if not offer.intersection(disjoint):
                    shifts.append(z)
                    disjoint.update(offer)
            assert len(disjoint) == len(shifts) * len(base)
            diff = {u - v for u, v in product(base, repeat=2)}
            for z in all_labels:
                anchor = next(z0 for z0 in shifts if c * (z - z0) in diff)
                assert (z - anchor) % (q // gcd(q, c)) == 0
                assert abs(c * (z - anchor)) <= q * (a + b) * (h - 1)
                covers += 1
    print("two-list images, third-list covers", images, covers)


def scales():
    level = joint = ties = 0
    for size in (4, 8, 12, 16):
        for r1 in range(1, size + 1):
            for r2 in range(r1 + 1):
                for r3 in range(r2 + 1):
                    r = [r1, r2, r3]
                    if size - 3 * r1 >= size - sum(r):
                        assert len(set(r)) == 1
                    level += 1
                    for j in (1, 2):
                        i = 3 - j
                        lo = r1 - size
                        hi = -r1 - r[i] - size + sum(r)
                        if lo <= hi:
                            assert lo == hi and r[j] == r1
                            ties += 1
                    g1, g2, g3 = (size - ri for ri in r)
                    for beta in range(size + 1, 2 * size + 2):
                        for ell in range(beta - size - g1, size - g2 - g3 + 1):
                            low = 2 * size + ell + g3 - g1
                            high = 3 * size - beta + ell + g1 + g2 + g3
                            if low <= high:
                                assert 4 * beta <= 7 * size
                                joint += 1
    print("level exclusions, forced ties, strip parameters", level, ties, joint)


if __name__ == "__main__":
    hits()
    modular()
    overlap()
    double_section()
    scales()
