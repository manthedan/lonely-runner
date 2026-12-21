"""Exact algebra for the parameter motion, and finite cube identities."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def add(*terms):
    length = max(map(len, terms))
    return tuple(sum(p[i] for p in terms if i < len(p)) for i in range(length))


def scale(c, f):
    return tuple(c * a for a in f)


def multiply(*terms):
    p = (1,)
    for term in terms:
        q = [0] * (len(p) + len(term) - 1)
        for i, a in enumerate(p):
            for j, b in enumerate(term):
                q[i + j] += a * b
        p = tuple(q)
    return p


def derivative(f):
    return tuple(i * a for i, a in enumerate(f) if i)


def evaluate(f, x):
    return sum(a * x**i for i, a in enumerate(f))


def motion():
    # Taylor elimination as polynomial identities in r.
    d = (0, -1, 1)
    e = (0, -1, 0, 1)
    g = (0, -1, 0, 0, 1)
    assert add(scale(2, e), scale(-3, d)) == multiply(d, (-1, 2))
    assert add(scale(2, multiply(e, (-1, 2))), scale(-3, g), scale(6, d)) == multiply(
        d, (1, -1, 1)
    )
    count = 0
    for f in product(range(-3, 4), repeat=4):
        h = derivative(f)
        bracket = add(multiply(f, derivative(h)), scale(-1, multiply(h, h)))
        assert bracket[4] == -3 * f[3] ** 2
        count += 1
    print(f"Taylor identities 2, commutator tests {count}")


def divided(values, s, t):
    return (values[s] - values[t]) / (s - t)


def cross_ratios():
    points = [
        Fraction(i, j)
        for i, j in [(1, 2), (-1, 4), (2, 5), (5, 3), (2, 1), (0, 1), (1, 1), (-3, 1)]
    ]
    count = 0
    for f in product(range(-2, 3), repeat=3):
        v = {t: evaluate(f, t) for t in points}
        for a, b, c, d in combinations(points, 4):
            assert divided(v, a, c) + divided(v, b, d) == divided(v, a, d) + divided(
                v, b, c
            )
            count += 1
    print(f"Cross-ratio derivatives {count}")


def ratio(cases, rows, k):
    return prod(
        Fraction(cases[tuple(row[j] for row, j in zip(rows, indices, strict=True))][k])
        ** ((-1) ** sum(indices))
        for indices in product((0, 1), repeat=3)
    )


def sample():
    count = triples = 0
    labels = [(17, 19, 23, 29, 31), (37, 41, 43, 47, 53), (59, 61, 67, 71, 73)]
    for q in (5, 7, 11, 13):
        for t in range(1, q):
            cases = {}
            for x, y, z in product(*labels):
                a, b, c = (v * pow(t, -1, q) % q for v in (x, y, z))
                u, v, w = y + 2 * z, z - x, -2 * x - y
                assert u * x + v * y + w * z == 0
                s = a * u + b * v + c * w
                assert s % q == 0
                if not s:
                    continue
                # A single evaluation scaled by three pair terms.
                g = s * (x + y * y) * (y + z * z) * (z + x * x)
                cases[x, y, z] = (s // q, g)
                triples += 1
            for rows in product(*(combinations(line, 2) for line in labels)):
                if not all(pt in cases for pt in product(*rows)):
                    continue
                assert ratio(cases, rows, 0) == ratio(cases, rows, 1)
                count += 1
    assert count > 1000
    print(f"Nonzero sampled triples {triples}, alternating cubes {count}")


def denominators():
    count = pairs = 0
    for a, b, c, d in product(range(-3, 4), repeat=4):
        if a * d == b * c:
            continue
        g = gcd(c, d)
        j, k = c // g, d // g
        pts = []
        for u, v in [(0, 1), (1, 0), (1, 1), (2, 3), (-3, 2), (4, 5), (5, -1)]:
            e = j * u + k * v
            if e == 0:
                continue
            z = Fraction(a * u + b * v, c * u + d * v)
            assert (z.denominator * (a * k - b * j)) % e == 0
            for w, s, f in pts:
                assert (u * s - w * v) % gcd(e, f) == 0
                pairs += 1
            pts.append((u, v, e))
            count += 1
    print(f"Denominator divisibilities {count}, parameter pair gcds {pairs}")


if __name__ == "__main__":
    motion()
    cross_ratios()
    sample()
    denominators()
