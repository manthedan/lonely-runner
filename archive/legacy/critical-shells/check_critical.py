"""Exact diagnostics for the one-sided estimate and height cutoff."""

from fractions import Fraction as F
from itertools import pairwise, product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def overlap():
    checks = 0
    for k in range(3, 10):
        for u in product(range(4), repeat=5):
            pairs = tuple(pairwise(u))
            g = sum(x**k for x in u)
            a = sum(x ** (k - 2) * y**2 for x, y in pairs)
            b = sum(x * y ** (k - 1) for x, y in pairs)
            # beta_i = u_i^k / g. Clear denominators in the Hölder step.
            assert a ** (k - 1) <= b**2 * g ** (k - 3)
            if k == 3:
                assert a == b
            checks += 1
    return checks


def translated(h, lam, c):
    # Evaluate both expressions for A_p. The tail at negative j is geometric.
    n = len(h)
    b = [x + c * y for x, y in zip(h, h[1:] + [0])]
    out = []
    for j in range(-2, n):
        actual = sum(lam ** (i - j) * b[i] for i in range(max(j, 0), n))
        if j < 0:
            actual += lam ** (-1 - j) * c * h[0]
        target = (h[j] if j >= 0 else 0) + (1 + c / lam) * sum(
            lam ** (i - j) * h[i] for i in range(max(j + 1, 0), n)
        )
        assert actual == target
        out.append(actual)
    assert out[0] == lam * out[1]
    return out[1], out[2:]


def operators():
    checks = 0
    for k in range(3, 8):
        for u in product(range(3), repeat=4):
            g = sum(x**k for x in u)
            h = [x ** (k - 1) for x in u]
            for lam in (F(1, 2), F(1, 8), F(1, 100)):
                first, rest = translated(h, lam, lam)
                norm = sum(y**k for y in rest) + first**k / (1 - lam**k)
                # Sample inequality, with C=1 in front of the local shift.
                assert norm <= (1 + (4 * lam) ** k) * g ** (k - 1)
                checks += 1
    return checks


def assembly():
    # Three inputs at two formal places. Expand valuations and local
    # translation choices independently, then compare the product formula.
    weights = (F(1, 2), F(1, 3))
    n = 2
    labels = list(product(range(n + 3), repeat=2))
    checks = 0
    for j in product(range(-2, 3), repeat=2):
        values = []
        combined = F(1)
        for i in range(3):

            def value(x, y, i=i):
                return (1 + x + 2 * y + i) if 0 <= x <= n and 0 <= y <= n else 0

            weighted = {}
            for x, y in labels:
                raw = 0
                for a, b in product(range(2), repeat=2):
                    raw += (
                        value(j[0] + x + a, j[1] + y + b)
                        * weights[0] ** a
                        * weights[1] ** b
                    )
                weighted[x, y] = raw * weights[0] ** x * weights[1] ** y
            values.append(weighted)
            combined *= sum(
                value(j[0] + x, j[1] + y)
                * weights[0] ** x
                * weights[1] ** y
                * (1 + (x > 0))
                * (1 + (y > 0))
                for x, y in labels
            )
        total = F(0)
        for idx in product(labels, repeat=3):
            total += prod(v[idx[i]] for i, v in enumerate(values))
            checks += 1
        assert total == combined
    return checks


def determinants():
    def det(v, w):
        return v[0] * w[1] - w[0] * v[1]

    checks = 0
    for x, y, z in product(product(range(-2, 3), repeat=2), repeat=3):
        a, b, c = det(y, z), det(z, x), det(x, y)
        if not a * b * c:
            continue
        g = gcd(a, b, c)
        assert all(a * u + b * v + c * w == 0 for u, v, w in zip(x, y, z))
        assert max(abs(a), abs(b), abs(c)) // g <= max(
            u * u + v * v for u, v in (x, y, z)
        )
        checks += 1
    return checks


if __name__ == "__main__":
    print("one-sided overlaps", overlap())
    print("operator checks", operators())
    print("terms in valuation sums", assembly())
    print("independent-pair triples in a plane", determinants())
