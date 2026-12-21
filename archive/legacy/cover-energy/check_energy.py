"""Exact finite checks for the cover, energy, and second projection arguments."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd


def project(value, scale):
    integer = round(scale * value)
    return divmod(integer, scale)


def assignments():
    """Prime pairs, products, bin branches, and intersections."""
    labels = (11, 13, 17, 19, 23, 29, 31, 37)
    y_scale, q_scale = 397, 103
    bin_values = defaultdict(dict)
    classes = defaultdict(set)
    counts = Counter()
    vertices = defaultdict(set)
    pair_counts = Counter()
    edges = 0
    for d in range(5, 51):
        for a in range(1, d):
            if gcd(a, d) != 1:
                continue
            row = Fraction(a, d)
            hits = {}
            for p in labels:
                if d % p == 0:
                    continue
                integer, b = project(row * p, y_scale)
                f = p * row - integer
                assert f.denominator == d
                assert (f.numerator + d * integer) % p == 0
                assert bin_values[b].setdefault(d, f) == f
                hits[p] = (integer, b, f)
                edges += 1
            for p, q in permutations(hits, 2):
                i, b, f = hits[p]
                j, b2, f2 = hits[q]
                h, z = project(row * p * q, q_scale)
                l = round(Fraction(q * b, y_scale) - Fraction(z, q_scale))
                l2 = round(Fraction(p * b2, y_scale) - Fraction(z, q_scale))
                assert i * q + l == j * p + l2 == h
                g = q * f - l
                assert g == p * f2 - l2 and g.denominator == d
                assert (g.numerator + l * d) % q == (g.numerator + l2 * d) % p == 0
                classes[z, g].add((q, b))
                vertices[z].add((q, b))
                counts[z, g] += 1
                pair_counts[z, q, b, p, b2] += 1

    # Bin comparisons
    determinants = 0
    for values in bin_values.values():
        for (d, f), (e, g) in combinations(values.items(), 2):
            delta = f.numerator * e - g.numerator * d
            assert delta and delta % gcd(d, e) == 0
            assert y_scale * abs(delta) <= d * e
            determinants += 1
    overlaps = 0
    sizes = Counter()
    maximum = max(pair_counts.values())
    for (z, g), group in classes.items():
        assert counts[z, g] <= maximum * len(group) ** 2
        for q, b in group:
            sizes[z, q, b] += 1
            assert sizes[z, q, b] <= len(bin_values[b])
            overlaps += sizes[z, q, b] - 1
    small = large = checks = 0
    for z, all_vertices in vertices.items():
        support = {g: group for (z1, g), group in classes.items() if z1 == z}
        incidence = Counter()
        for g, group in support.items():
            for q, b in group:
                incidence[q, b] += 1
                g0 = bin_values[b][g.denominator]
                assert (g0 * q - g).denominator == 1
            if len(group) ** 2 <= len(all_vertices):
                small += counts[z, g]
            else:
                large += counts[z, g]
        assert sum(incidence.values()) ** 2 <= len(all_vertices) * sum(
            i * i for i in incidence.values()
        )
        for v, i in incidence.items():
            assert i == sizes[(z, *v)]
        for (g, first), (g2, second) in combinations(support.items(), 2):
            delta = g.numerator * g2.denominator - g2.numerator * g.denominator
            assert delta
            for q, b in first & second:
                assert delta % q == 0
                checks += 1
    assert (
        determinants
        and overlaps == checks > 0
        and small
        and large
        and small + large == sum(counts.values())
    )
    print(
        "assignments",
        edges,
        determinants,
        len(classes),
        overlaps,
        small,
        large,
        maximum,
    )


def paths():
    """Alternating four labels, with exact fractions and signed residuals."""
    labels = (11, 13, 17, 19, 23)
    p0 = 17
    y = 397
    x = p0 * y
    count = nonzero = outside = 0
    products = set()
    for d in (1, 5, 7, 9):
        rows = defaultdict(list)
        bins = defaultdict(list)
        for a, u in product(range(d), range(-7, 8)):
            if abs(u) < 4 or gcd(a, d) > 1:
                continue
            row = (a, u)
            for p in labels:
                i, b = project((Fraction(a, d) + Fraction(u, x)) * p, y)
                key = (b, p * a - i * d)
                rows[row].append((key, p))
                bins[key].append((row, p))
        for first, edges in rows.items():
            a, u = first
            for bin1, p in edges:
                for middle, q in bins[bin1]:
                    if q == p:
                        continue
                    for bin2, r in rows[middle]:
                        if r in (p, q):
                            continue
                        for (end, v), s in bins[bin2]:
                            if s in (p, q, r):
                                continue
                            left, right = p * r, q * s
                            assert gcd(left, right) == 1
                            assert (left * a - right * end) % d == 0
                            residual = left * u - right * v
                            assert abs(residual) <= (r + q) * p0
                            nonzero += residual != 0
                            outside += abs(residual) > p0 * p0
                            products.add((d, first, end, v, left, right))
                            count += 1
    assert nonzero and outside
    print("paths", count, len(products), nonzero, outside)


def convolution(f, g):
    return [
        sum(f[x] * g[(y - x) % len(f)] for x in range(len(f))) for y in range(len(f))
    ]


def dot(f, g):
    return sum(a * b for a, b in zip(f, g, strict=True))


def frequencies():
    """Use formal coefficients with exponents reduced modulo the group order."""
    n = 19
    multipliers = (5, 6, 7, 8, 9)
    checked = cases = strict = 0
    for mask in range(1, 1 << 8):
        rows = [x + 1 for x in range(8) if mask >> x & 1]
        # Each image has mass m in the analogue of (7).
        majorant = [
            sum(m for m in multipliers if y * pow(m, -1, n) % n in rows)
            for y in range(n)
        ]
        for h in range(n):
            original = Counter()
            images = Counter()
            for y, mass in enumerate(majorant):
                original[-h * y % n] += mass
            for m, x in product(multipliers, rows):
                images[-h * m * x % n] += m
            assert original == images
            checked += 1
        for cut in (5, 12, 19):
            f = [cut * int(v >= cut) for v in majorant]
            if not any(f):
                continue
            signed = [v if y % 2 else -v for y, v in enumerate(f)]
            square = convolution(f, f)
            signed_square = convolution(signed, signed)
            triple = convolution(square, [f[-y] for y in range(n)])
            energy = dot(square, square)
            comparison = dot(majorant, triple)
            assert (
                dot(signed_square, signed_square)
                <= energy
                == dot(f, triple)
                <= comparison
            )
            # Sum the quartic polynomials at all frequencies.
            correlation = convolution(square, [square[-y] for y in range(n)])
            total = [0] * n
            for h, y in product(range(n), repeat=2):
                total[h * y % n] += correlation[y]
            assert all(total[0] - v == n * energy for v in total[1:])
            cases += 1
            strict += energy < comparison
    print("energy", checked, cases, strict)


def margins():
    """Exponents multiplied by 24, even beta to keep eta integral."""
    d = 24
    classes = levels = negative = second = 0
    for beta in range(2, d, 2):
        for t in range(d - beta // 2):
            eta = min(d - beta, d - beta // 2 - t)
            zeta = max(0, beta - 2 * t)
            A = d - beta + 2 * t
            assert eta > 0 and 2 * eta == 2 * d - beta - zeta - 2 * t
            classes += 1
            for w in range(eta):
                assert A - t > w
                for a, b in product(range(eta + 1), range(-t, eta + 1)):
                    low = A + 3 * a + b - w
                    high = min(A + 4 * a - w, A + 2 * b)
                    if low > high:
                        continue
                    for h, c in product((low, high), (0, max(0, t + b))):
                        assert b <= a and 2 * a <= w and h - t - b + c > 0 and t + b < d
                        assert A + t - d - h + 3 * b - 2 * c < 0
                        assert A - h + 2 * b - 2 * c <= w - 2 * c
                        levels += 1
                        negative += b < 0
            if beta < 2 * t < d + beta:
                for k in range(d + beta + 1, 3 * d + beta):
                    k2 = k - 2 * t
                    beta2 = d + beta - 2 * t
                    assert 0 < beta2 < d and beta2 < k2 < 3 * d + beta2
                    assert 2 * beta - t - 3 * d < beta - 2 * d
                    assert d - beta2 == 2 * t - beta
                    second += 1
    print("margins", classes, levels, negative, second)


if __name__ == "__main__":
    assignments()
    paths()
    frequencies()
    margins()
