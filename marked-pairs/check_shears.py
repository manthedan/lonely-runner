"""Exact tests of the dual shear and of a central period inside an ideal."""

from itertools import product
from math import gcd


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def test_rows(p):
    """Every linear-block and offset-block orientation modulo p."""
    rows = {}
    vectors = {}
    base = range(p)
    for a, b, c, d in product(base, repeat=4):
        if (a * d - b * c) % p != 1:
            continue
        for h, j in product(base, repeat=2):
            row = (d, -b % p, (1 - d * h + b * j) % p)
            v = (b, d, 0)
            assert dot(row, v) % p == 0
            rows[row] = rows.get(row, 0) + 1
            vectors[v] = vectors.get(v, 0) + 1
    assert len(vectors) == p**2 - 1 and len(rows) == p * (p**2 - 1)
    assert len(set(rows.values())) == len(set(vectors.values())) == 1
    return rows, vectors


def test_shears(p):
    rows, vectors = test_rows(p)
    tested = 0
    for b in (1, 2, 3):

        def polynomial(x, degree=b):
            return x[0] ** degree - x[1] ** degree + x[2] * x[0] ** (degree - 1)

        zeros = [row for row in rows if polynomial(row) % p == 0]
        assert len(zeros) <= b * p**2
        for row, s in product(rows, range(1, p)):
            v = (-row[1], row[0], 0)
            xi = (0, 1, 2) if v[1] % p else (1, 0, 2)
            d = dot(v, xi)
            val = polynomial(
                [p * t - s * d * u for t, u in zip(xi, row)]
            ) - p**b * polynomial(xi)
            assert val % p == ((-s * d) ** b * polynomial(row)) % p
            if row not in zeros:
                assert val % (p**b)
            tested += 1

        # Omitted row variable: the (b-1)st coefficient in z has
        # denominator p, even if lower z-degrees contribute.
        for (a, d, _), s, ell in product(vectors, range(1, p), range(1, p)):
            xi = (0, 1) if d else (1, 0)
            step = s * ell * dot(xi, (a, d))
            # Binomial expansion without relying on a derivative routine.
            coeff = [1]
            for _ in range(b):
                left, right = [*coeff, 0], [0, *coeff]
                coeff = [p * y - step * x for x, y in zip(left, right)]
            assert coeff[b - 1] == -step * b * p ** (b - 1)
            assert coeff[b - 1] % (p**b)
            tested += 1
    return tested


# Integral BCH coordinates after scaling the standard Heisenberg
# logarithms by two. Drop the omitted-coordinate part of the center.
def quotient_mul(a, b):
    x1, x2, y1, y2, z = a
    u1, u2, v1, v2, w = b
    return x1 + u1, x2 + u2, y1 + v1, y2 + v2, z + w + x1 * v1 - y1 * u1


def test_quotient():
    count = 0
    for x, h, y, k, z in product(range(-2, 3), repeat=5):
        lam = (x, h, y, k, z)
        for p, s in product((5, 7, 11), (1, 2)):
            # Scale the input by p to avoid fractions in the shear.
            a = tuple(p * value for value in lam)
            b = (p * x, p * h - s * x, p * y, p * k - s * y, p * z)
            diff = tuple(v - u for u, v in zip(a, b))
            assert quotient_mul(diff, a) == b == quotient_mul(a, diff)
            q = (1, 2, -3, 5, 1)
            assert quotient_mul(diff, q) == quotient_mul(q, diff)
            assert gcd(s, p) == 1
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Requires assertions")
    print("dual shears", sum(test_shears(p) for p in (5, 7, 11)))
    print("central quotient tests", test_quotient())
