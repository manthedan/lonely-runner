"""Exact finite checks for the fixed-margin argument."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import floor, gcd, lcm, prod


def branches():
    """Equation (9) and uniqueness at a label and a branch."""
    tests = crossings = wrapped = 0
    fractions = sorted({Fraction(a, e) for e in range(1, 8) for a in range(-1, e + 2)})
    for p in range(1, 23):
        for i in range(-1, p + 1):
            table = []
            for f in fractions:
                a, e = f.as_integer_ratio()
                d = p // gcd(p, a + e * i)
                b = ((f + i) / p).numerator
                assert ((f + i) / p).denominator == e * d
                assert (p // d * b - a) % e == 0
                if p // d > 1:
                    assert (i + a * pow(e, -1, p // d)) % (p // d) == 0
                table.append((a, e, d))
                tests += 1
                wrapped += i < 0 or i == p
            for (a, e, d), (ap, ep, dp) in combinations(table, 2):
                assert a * ep != ap * e
                assert (d * dp * (a * ep - ap * e)) % p == 0
                crossings += 1
    return tests, crossings, wrapped


def lifts():
    """Common preimages (12) through (14), retaining gcds and carries."""
    cases = shifts = projected = overlap = 0
    for labels in [(4, 6, 10), (5, 6, 7), (6, 9, 14), (4, 8, 12), (8, 10, 21)]:
        total = prod(labels)
        modulus = lcm(*labels)
        # Shared prime factors are 2 or 3.
        rough = []
        for p in labels:
            while p % 2 == 0:
                p //= 2
            while p % 3 == 0:
                p //= 3
            rough.append(p)
        length = prod(rough)
        for idx, branches in enumerate(product(*(range(p) for p in labels))):
            j = next(
                j
                for j in range(length)
                if all((j - i) % r == 0 for i, r in zip(branches, rough))
            )
            j += length * (idx % (total // length))
            y = Fraction((7 * idx + 1) % 23, 23)
            u = (y + j) / total
            # Choose an independently rounded approximant to force nontrivial gcds.
            k = 1 + idx % 79
            approx = Fraction(round(u * k), k)
            n, e0 = approx.as_integer_ratio()
            g = gcd(e0, total)
            overlap += g != 1
            f = total * approx - j
            a, e = f.as_integer_ratio()
            assert e * g == e0
            assert g * (a + e * j) == total * n
            w = [Fraction(j - i, p) % 1 for i, p in zip(branches, labels)]
            x = [(y + i) / p for i, p in zip(branches, labels)]
            for p, i, h, t, r0 in zip(labels, branches, w, x, rough):
                assert (total // p * u - h) % 1 == t
                assert (p // r0) % h.denominator == 0
                assert h.denominator * (j - i) % p == 0
                d = p // gcd(p, a + e * i)
                assert (g * h.denominator) % d == 0
                shifts += h != 0
            for q in (2, 5, 13):
                z = q * y % 1
                b = [(q * t) % 1 for t in x]
                v = q * u % 1
                jp = floor(v * total)
                assert v == (z + jp) / total
                residues = []
                for p, r, h in zip(labels, b, w):
                    assert p * r % 1 == z
                    assert (total // p * v - r - q * h) % 1 == 0
                    residue = p * (r + q * h) - z
                    assert residue.denominator == 1
                    residues.append(int(residue) % p)
                # All admissible lifts form precisely one residue class mod lcm.
                if idx < 5:
                    assert [
                        i
                        for i in range(total)
                        if all(i % p == r for p, r in zip(labels, residues))
                    ] == list(range(jp % modulus, total, modulus))
                assert all(jp % p == r for p, r in zip(labels, residues))
                projected += 1
            cases += 1
    return cases, shifts, projected, overlap


def common():
    """Cauchy over common denominators with different reductions and offsets."""
    trials = unequal = proper = 0
    for w in range(3, 25):
        res = 100 * w * w + 1
        cells = defaultdict(Counter)
        for e in range(1, w + 1):
            for i in range(w // e + 1):
                for a in range(e):
                    if gcd(a, e) > 1:
                        continue
                    # Exact offsets in cell units, including both signs.
                    u = max(1, i)
                    u0 = 2 ** (u.bit_length() - 1)
                    for sign in {1, -1} if i else {1}:
                        cell = Fraction(a, e) + Fraction(sign * i, res)
                        cells[e, u0][cell] += 1
        locations = [c for row in cells.values() for c in row]
        assert len(locations) == len(set(locations))
        exact = bound = volume = 0
        for m in range(1, w + 1):
            allowed = Counter()
            for (e, u), row in cells.items():
                if m % e or m * u > w:
                    continue
                for cell in row:
                    gap = abs(m * cell - round(m * cell))
                    if gap * res <= w:
                        allowed[e, u] += 1
                        proper += m != e
            actual = sum(abs(m * c - round(m * c)) * res <= w for c in locations)
            assert sum(allowed.values()) == actual
            trials += actual
            unequal += sum(
                v * v2
                for (e, _), v in allowed.items()
                for (f, _), v2 in allowed.items()
                if e != f
            )
            exact += actual**2
            bound += len(allowed) * sum(v * v for v in allowed.values())
        for (e, u), row in cells.items():
            volume += len(row) ** 2 * (w // (e * u))
        lmax = max(
            sum(m % e == 0 and m * u <= w for e, u in cells) for m in range(1, w + 1)
        )
        assert exact <= bound <= lmax * volume
    return trials, unequal, proper


def entropy():
    """Exact integer products for the entropy chain in Closure §1."""
    tests = tight = 0
    # Enumerate bipartite label supports on three rows of common degree two.
    for supports in product(combinations(range(4), 2), repeat=3):
        for m in (1, 2, 3):
            sample = []
            for x in range(3):
                for labels in product(supports[x], repeat=m + 1):
                    p = labels[0]
                    # Bin+class. Deliberate collisions at a fixed label.
                    image = x if len(set(supports)) == 1 else (p * x + x) % 4
                    sample.append((x, image, *labels))
            total = len(sample)

            def info(keys, sample=sample, total=total):
                """Exponentiate total times entropy to clear probabilities."""
                cnt = Counter(tuple(s[i] for i in keys) for s in sample)
                return Fraction(total**total, prod(v**v for v in cnt.values()))

            def cond(left, right):
                return info(left + right) / info(right)

            qs = tuple(range(3, 3 + m))
            all_labels = (2,) + qs
            # H(P | Q) >= H(P | Q,Y) and the chain-rule lower bound.
            a = cond((2,), qs)
            b = cond((2,), (1,) + qs)
            lower = info((0,) + all_labels) / (
                info((1,)) * cond((3,), (1,)) ** m * cond((0,), (1, 2))
            )
            assert a >= b >= lower
            assert info(all_labels) >= a ** (m + 1)
            tight += a == b == lower
            tests += 1
    return tests, tight


def products():
    """Alternating denominator paths, including imprimitive physical rows."""
    tests = changes = branches = 0
    for e, d in product(range(2, 14), range(1, 4)):
        scale = 6
        adjacency = defaultdict(list)
        for b in range(e * d):
            if gcd(b, e * d) != 1:
                continue
            for zx in (-2, -1, 0, 1, 2):
                for p in range(scale, 2 * scale):
                    if p % d or gcd(p // d, e) != 1:
                        continue
                    x0 = Fraction(b, e * d)
                    y0 = p * x0 % 1
                    zy = round(Fraction(zx * p, scale))
                    assert y0.denominator == e
                    i = floor(p * x0)
                    assert p // gcd(p, y0.numerator + e * i) == d
                    y = (y0.numerator, zy)
                    x = (b, zx)
                    adjacency["y", y].append((p, x))
                    adjacency["x", x].append((p, y))
        for start in (key for side, key in adjacency if side == "y"):
            for seed in range(12):
                current = start
                a = b = 1
                bound = Fraction(0)
                for i in range(6):
                    opts = adjacency["y", current]
                    p, x = opts[(seed + i * 7) % len(opts)]
                    opts = adjacency["x", x]
                    q, nxt = opts[(seed * 5 + i) % len(opts)]
                    changes += p != q
                    branches += len(opts) > 1
                    old = a
                    a *= p // d
                    b *= q // d
                    bound = (q // d) * bound + old * Fraction(p + q, 2 * d)
                    assert (a * nxt[0] - b * start[0]) % e == 0
                    assert abs(a * nxt[1] - b * start[1]) <= bound
                    current = nxt
                tests += 1
    return tests, changes, branches


if __name__ == "__main__":
    assert __debug__
    print("branches", *branches())
    print("lifts", *lifts())
    print("common", *common())
    print("entropy", *entropy())
    print("paths", *products())
