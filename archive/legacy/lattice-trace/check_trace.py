"""Finite checks for the product-of-linear-forms argument in trace.md.

Run with Python 3.9 or later. The rank test multiplies in the truncated
polynomial ring directly, without solving the interpolation equations.
"""

from fractions import Fraction
from itertools import combinations, product
from math import comb


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def rank(vectors, p):
    u = next((v for v in vectors if any(x % p for x in v)), None)
    if u is None:
        return 0
    for v in vectors:
        normal = cross(u, v)
        if any(x % p for x in normal):
            return 3 if any(dot(normal, w) % p for w in vectors) else 2
    return 1


def multiply(poly, v, p):
    """Multiply by v modulo (X^p,Y^p,Z^p)^2."""
    out = {}
    for (a, b, c), val in poly.items():
        for key, scale in (
            ((a + 1, b, c), v[0]),
            ((a, b + 1, c), v[1]),
            ((a, b, c + 1), v[2]),
        ):
            i, j, k = key
            if scale and i // p + j // p + k // p < 2:
                out[key] = out.get(key, 0) + scale * val
    return {key: val % p for key, val in out.items() if val % p}


def expand(vectors, exponents, p):
    poly = {(0, 0, 0): 1}
    for v, e in zip(vectors, exponents):
        for _ in range(e):
            poly = multiply(poly, v, p)
    return poly


def traces(poly, m, p):
    """Trace vectors for every monomial multiplier of degree m."""
    for a in range(m + 1):
        for b in range(m - a + 1):
            c = m - a - b
            i, j, k = p - 1 - a, p - 1 - b, p - 1 - c
            yield (
                poly.get((i + p, j, k), 0),
                poly.get((i, j + p, k), 0),
                poly.get((i, j, k + p), 0),
            )


def arrangement(left, right, p):
    # Two pencils through (2,3) and (3,3) sharing y=3.
    lines = [(0, 1, -3)]
    for i in range(left + right):
        slope = (-1) ** i * (1 + i // 2)
        a = 2 if i < left else 3
        lines.append((-slope, 1, a * slope - 3))
    points = {}
    for i, j in combinations(range(len(lines)), 2):
        normal = cross(lines[i], lines[j])
        assert normal[2] % p  # finite intersection and distinct slopes
        incident = tuple(k for k, v in enumerate(lines) if dot(normal, v) == 0)
        assert incident == tuple(
            k for k, v in enumerate(lines) if not dot(normal, v) % p
        )
        points[incident] = normal
    return lines, points


def verify_rank(lines, points, exps, p, stats):
    assert len(lines) == len(exps) and all(1 <= e < p for e in exps)
    m = 4 * p - 3 - sum(exps)
    if m <= len(exps):
        return
    heavy = []
    forced = []
    for js, normal in points.items():
        weight = sum(exps[i] for i in js)
        if weight + len(js) >= 3 * p:
            return
        if weight + len(js) >= 2 * p:
            heavy.append(normal)
        # At this stronger threshold every term has a p-th power of a
        # coordinate in the plane, as seen in coordinates adapted to it.
        if weight >= 2 * p - 1:
            forced.append(normal)

    if not heavy:
        required = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    elif len(heavy) == 1:
        required = [v for v in lines if not dot(heavy[0], v) % p]
    else:
        ray = cross(heavy[0], heavy[1])
        required = [ray] if all(not dot(n, ray) % p for n in heavy) else []
    dim = 3 - rank(heavy, p)
    assert rank(required, p) == dim
    image = list(traces(expand(lines, exps, p), m, p))
    r = rank(image, p)
    assert rank(image + required, p) == r, (p, lines, exps, required)
    assert all(not dot(n, v) % p for n in forced for v in image)
    stats[dim][r] += 1


def weights(size, p):
    for total in (p + 2 * size, 2 * p - 1, 2 * p, 2 * p + size, 3 * p - 1):
        q, r = divmod(total - p, size)
        yield [q - 1 + (j < r) for j in range(size)]


def rank_checks():
    stats = [[0] * 4 for _ in range(4)]
    for p in (5, 7):
        lines, points = arrangement(2, 2, p)
        for exps in product(range(1, p), repeat=len(lines)):
            verify_rank(lines, points, exps, p, stats)
    # Larger pencils. Prescribe the sums of e_i+1 at the two centers.
    for p in (11, 17):
        for left, right in ((2, 2), (4, 3)):
            lines, points = arrangement(left, right, p)

            for a, b in product(weights(left, p), weights(right, p)):
                verify_rank(lines, points, [p - 1] + a + b, p, stats)
    assert all(stats[d][d] for d in (1, 2, 3))
    print("trace ranks 0 to 3 by required dimension 0 to 3", stats)


def fermat_checks():
    count = 0
    for p in (3, 5, 7):
        # Work over noncanonical rational lifts, including negative ones.
        def reduce(x, mod=p):
            return x.numerator * pow(x.denominator, -1, mod) % mod

        def q(x, p=p):
            lift = reduce(x, p * p)
            return ((pow(lift, p, p * p) - lift) // p) % p

        lifts = [Fraction(j - p, 2) for j in range(p)]
        for a, b, u, w in product(lifts, repeat=4):
            if not reduce(u):
                continue
            # Extract t^(p-1) in w f_a(ut) (b+wt)^(p-1).
            coeff = sum(
                (comb(p, j) // p)
                * comb(p - 1, p - 1 - j)
                * reduce(a) ** (p - j)
                * reduce(u) ** j
                * reduce(b) ** j
                * reduce(w) ** (p - j)
                for j in range(1, p)
            )
            c = a * w - b * u
            quotient = (c**p - a**p * w**p + b**p * u**p) / p
            assert coeff % p == reduce(quotient)
            corrected = coeff + q(a) * reduce(w) ** p - q(b) * reduce(u) ** p
            assert corrected % p == (q(c) - reduce(a) * q(w) + reduce(b) * q(u)) % p
            count += 1
    print("Fermat quotient checks", count)


def lattice_checks():
    # Direct Laurent expansion, including negative coordinates. Keep the
    # shift by a copy of every vector in addition to the stated powers.
    vectors = [(1, 0, 0), (0, 1, 0), (0, 0, -1), (-1, 1, 1), (2, -1, -1)]
    count = nonzero = 0
    for p in (3, 5, 7, 11):
        for missing in range(len(vectors)):
            exps = [p - 1] * len(vectors)
            exps[missing] = 1
            assert sum(exps) == 4 * p - 3
            shifted = {tuple(map(sum, zip(*vectors))): 1}
            for v, e in zip(vectors, exps):
                for _ in range(e):
                    out = {}
                    for u, val in shifted.items():
                        key = tuple(x + y for x, y in zip(u, v))
                        out[key] = out.get(key, 0) + val
                        out[u] = out.get(u, 0) - val
                    shifted = out
            hits = [(u, c) for u, c in shifted.items() if all(x % p == 0 for x in u)]
            assert sum(c for u, c in hits) % p == 0
            actual = tuple(sum(c * (u[j] // p) for u, c in hits) % p for j in range(3))
            (expected,) = traces(expand(vectors, exps, p), 0, p)
            assert actual == expected
            count += 1
            nonzero += any(actual)
    assert nonzero
    print("Laurent coefficient checks", count, "nonzero traces", nonzero)


if __name__ == "__main__":
    rank_checks()
    fermat_checks()
    lattice_checks()
