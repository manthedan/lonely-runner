"""Finite checks for affine.md, affine-gap.md, pointed.md and cubic.md.

Run with Python 3.10 or newer. No external dependencies.
These check identities and examples, without assuming the existence of a
zero-sum-free tuple of critical length.
"""

from functools import lru_cache
from itertools import combinations, pairwise
from math import comb, gcd, isqrt
from random import Random


def determinant(matrix, prime):
    """Return the determinant modulo a prime, without changing the input."""
    rows = [list(row) for row in matrix]
    result = 1
    for col, row in enumerate(rows):
        pivot = next((k for k in range(col, len(rows)) if rows[k][col] % prime), None)
        if pivot is None:
            return 0
        if col != pivot:
            rows[col], rows[pivot] = rows[pivot], row
            result = -result
        row = rows[col]
        result = result * row[col] % prime
        inv = pow(row[col], -1, prime)
        for lower in rows[col + 1 :]:
            factor = lower[col] * inv % prime
            if factor:
                for j in range(col + 1, len(row)):
                    lower[j] = (lower[j] - row[j] * factor) % prime
    return result


def rank(vectors, prime):
    pivots = {}
    for vector in vectors:
        row = list(vector)
        for i in range(len(row)):
            value = row[i]
            if not value:
                continue
            if i not in pivots:
                inv = pow(value, -1, prime)
                pivots[i] = [(v * inv) % prime for v in row]
                break
            row = [(a - value * b) % prime for a, b in zip(row, pivots[i])]
    return len(pivots)


def grid(degree):
    return [(i, j) for i in range(degree + 1) for j in range(degree + 1 - i)]


def actual_minors(t, prime, labels, chosen_sets):
    """Expand each determinant in products of distinct indexed sign variables."""
    low = [(degree - j, j) for degree in (t - 1, t) for j in range(degree + 1)]
    rows = [
        [pow(a, i, prime) * pow(b, j, prime) % prime for a, b in labels] for i, j in low
    ]

    @lru_cache(None)
    def minor(indices):
        return determinant(
            [[row[pos] for pos in indices] for row in rows[: len(indices)]], prime
        )

    expansions = []
    for indices in chosen_sets:
        terms = []
        for subset in combinations(range(len(indices)), t):
            product_indices = tuple(indices[j] for j in subset)
            remaining = tuple(z for j, z in enumerate(indices) if j not in subset)
            sign = (-1) ** (sum(range(2 * t + 1, 3 * t + 1)) + sum(subset))
            coeff = sign * minor(remaining) * minor(product_indices) % prime
            if coeff:
                terms.append((coeff, product_indices))
        assert sum(coeff for coeff, _ in terms) % prime == 0
        expansions.append(terms)
    return expansions


def sign_products(t, prime, labels, u, v):
    """Use the exact Mobius formulas along N=z, U=uz, V=vz.

    Operate modulo z^(3t+1) to test all lower degrees and the leading
    determinant component independently of the formula for its cubic rows.
    """
    n = 3 * t + 1
    one = [1] + [0] * (n - 1)

    def multiply(a, b):
        return [sum(a[j] * b[i - j] for j in range(i + 1)) % prime for i in range(n)]

    def group_element(w):
        # (1-wz)/(1+wz)
        return [1] + [2 * pow(-w, j, prime) % prime for j in range(1, n)]

    def sign_variable(g):
        # Solve (1+g) T = (1-g) by coefficient comparison.
        inv2 = pow(2, -1, prime)
        result = [0] * n
        for i in range(1, n):
            rhs = -g[i] - sum(g[j] * result[i - j] for j in range(1, i))
            result[i] = rhs * inv2 % prime
        return result

    def powers(element):
        values = [one]
        for _ in range(t + 2):
            values.append(multiply(values[-1], element))
        return values

    gu, gv = powers(group_element(u)), powers(group_element(v))
    g0 = group_element(1)
    data = [sign_variable(multiply(g0, multiply(gu[i], gv[j]))) for i, j in labels]
    products = {(): one}
    for length in range(1, t + 1):
        for subset in combinations(range(len(labels)), length):
            products[subset] = multiply(products[subset[:-1]], data[subset[-1]])
    return products


def determinant_spans():
    rng = Random(184071)
    for t, prime in [(1, 5), (2, 7), (3, 11)]:
        labels = grid(t + 2)
        probes = grid(3 * t)
        target = [
            [pow(u, i, prime) * pow(v, j, prime) % prime for u, v in probes]
            for i, j in probes
            if i + j >= 2 * t
        ]
        chosen = [
            tuple(sorted(rng.sample(range(len(labels)), 3 * t + 1)))
            for _ in range(4 * len(target))
        ]
        expansions = actual_minors(t, prime, labels, chosen)
        evaluations = [[] for _ in chosen]
        for u, v in probes:
            products = sign_products(t, prime, labels, u, v)
            for output, terms in zip(evaluations, expansions):
                coeffs = [0] * (3 * t + 1)
                for alpha, indices in terms:
                    product = products[indices]
                    for degree in range(t, 3 * t + 1, 2):
                        coeffs[degree] += alpha * product[degree]
                    assert not any(product[(t + 1) % 2 :: 2])
                assert all(c % prime == 0 for c in coeffs[:-1])
                output.append(coeffs[-1] % prime)
        expected = len(target)
        assert rank(target, prime) == expected
        assert rank(evaluations, prime) == expected
        assert rank(target + evaluations, prime) == expected
        print("actual determinant checks", t, prime, len(chosen), "span", expected)


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def lattice_interior(vectors, weights, denominator):
    """Exact 2D test for an interior point of the generated lattice.

    Scale all vectors by their common denominator. Capacities are the integer
    weights divided by denominator. The index is the gcd of the 2x2 minors.
    Adding x preserves that index iff x belongs to the generated lattice.
    Facets of the zonotope are parallel to generator directions.
    """
    index = gcd(*(abs(cross(a, b)) for a, b in combinations(vectors, 2)))
    assert index > 0

    def bounds(values):
        terms = [w * z for w, z in zip(weights, values)]
        return sum(min(0, z) for z in terms), sum(max(0, z) for z in terms)

    def strict_range(k):
        lo, hi = bounds(v[k] for v in vectors)
        return range(lo // denominator + 1, (hi - 1) // denominator + 1)

    sides = []
    for v in vectors:
        lo, hi = bounds(cross(v, u) for u in vectors)
        sides.append((v, lo, hi))

    for i in strict_range(0):
        for j in strict_range(1):
            if all(
                (z := cross(v, (i, j))) % index == 0 and lo < denominator * z < hi
                for v, lo, hi in sides
            ):
                return i, j
    return None


def geometry():
    rng = Random(270931)
    checked = 0
    nontrivial_index = 0
    long_segment = 0
    while checked < 2400:
        # Rational examples after scaling by d. Third mass and fourth mass
        # both equal one. Each list must contain two nonparallel directions.
        d = rng.randrange(1, 7)
        a, b = rng.randrange(2, 5), rng.randrange(2, 5)
        v = [(0, d), (rng.randrange(1, 9), d)]
        v += [(rng.randrange(10), d) for _ in range(a - 2)]
        v += [(rng.randrange(1, 10), -rng.randrange(10)) for _ in range(b)]
        if not any(cross(v[a], w) for w in v[a + 1 :]):
            continue

        def composition(length, den):
            cuts = [0] + sorted(rng.sample(range(1, den), length - 1)) + [den]
            return [y - x for x, y in pairwise(cuts)]

        den = rng.randrange(5, 24)
        weights = composition(a, den) + composition(b, den)
        idx = gcd(*(abs(cross(x, y)) for x, y in combinations(v, 2)))
        nontrivial_index += idx > 1
        # gcd of all det(w,v_j) / idx is the multiplicity of w relative
        # to its primitive direction in the generated lattice.
        mult = [gcd(*(abs(cross(x, y)) for y in v)) // idx for x in v]
        long_segment += any(
            sum(w * m for w, m, y in zip(weights, mult, v) if cross(x, y) == 0) > den
            for x in v
        )
        assert lattice_interior(v, weights, den) is not None, (v, weights, den)
        checked += 1
    print(
        "rank-two geometric examples",
        checked,
        "proper sublattices",
        nontrivial_index,
        "long primitive segments",
        long_segment,
    )


def generalized_binomial(n, p):
    return comb(n, p) if n >= 0 else (-1) ** p * comb(p - 1 - n, p)


def congruences():
    length_cases = lift_cases = floor_cases = 0
    for p in range(3, 100, 2):
        if any(p % j == 0 for j in range(2, isqrt(p) + 1)):
            continue
        for length in range(p + 1, 3 * p - 1):
            residue = length * pow(2, -1, p) % p
            e = (length - 1) % 2
            assert p + (2 * residue + e * p) % (2 * p) == length
            length_cases += 1
        for b in range(1, p):
            for residue in range(p):
                j0 = residue % b
                low = (residue - j0) * pow(b, -1, p) % p
                assert b * low + j0 == residue
                lift_cases += 1
        for x in range(-9 * p, 9 * p + 1):
            value = generalized_binomial(x, p) - generalized_binomial(x % (2 * p), p)
            assert (value - 2 * (x // (2 * p))) % p == 0
            floor_cases += 1
    print(
        "normalized lengths",
        length_cases,
        "count residues",
        lift_cases,
        "signed floor shifts",
        floor_cases,
    )


if __name__ == "__main__":
    congruences()
    geometry()
    determinant_spans()
