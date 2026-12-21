"""Independent finite checks for the shift lemma. Use python3 -IB."""

from collections import Counter
from fractions import Fraction
from itertools import product


def orientations(p):
    """Check both chart distributions and the affine character average."""
    vec = list(product(range(p), repeat=2))
    rows = Counter()
    vectors = Counter()
    for (a, b), (c, d) in product(vec, repeat=2):
        if (a * d - b * c) % p != 1:
            continue
        v = b, d
        for y in vec:
            ell = d, (-b) % p, (1 - d * y[0] + b * y[1]) % p
            assert sum(i * j for i, j in zip(ell, v)) % p == 0
            rows[ell] += 1
            vectors[v] += 1
    assert (0, 0) not in vectors and len(vectors) == p * p - 1
    assert all((x, y) != (0, 0) for x, y, _ in rows) and len(rows) == p * (p * p - 1)
    assert len(set(vectors.values())) == len(set(rows.values())) == 1
    tests = 0
    for a, b in vec[1:]:
        for s in range(1, p):
            phases = Counter((s * (a * x + b * y)) % p for x, y in vectors)
            assert phases[0] == p - 1
            assert all(phases[z] == p for z in range(1, p))
            tests += 1
    return sum(vectors.values()), tests


def evaluate(q, x):
    a, b, c = x
    return sum(u * v for u, v in zip(q, (a * a, a * b, a * c, b * b, b * c, c * c)))


def changes(q, x, v, ell, s, m, p):
    t = Fraction(s * m * sum(a * b for a, b in zip(x, v)), p)
    y = tuple(a - t * b for a, b in zip(x, ell))
    return evaluate(q, y) - evaluate(q, x)


def central_test(p, m):
    """Verify degree-two horizontal and omitted character obstructions."""
    count = 0
    for ell in [(1, 0, 1), (1, -1, 3), (0, 0, 2)]:
        v = (-ell[1], ell[0], 0) if ell[0] else (1, 1, 0)
        for q in [(2, 3, 4, 1, -2, 5), (0, 0, -1, 0, 1, 2), (0, 0, -1, 0, 1, 0)]:
            for s in range(1, p):
                for a, b in product(range(3), repeat=2):
                    x = (a, b, 1)
                    change = changes(q, x, v, ell, s, m, p)
                    assert (change * p * p).denominator == 1
                    dot = a * v[0] + b * v[1]
                    assert (
                        int(change * p * p) % p
                        == (s * m * dot) ** 2 * evaluate(q, ell) % p
                    )
                    if not ell[0]:
                        t = Fraction(-s * m * dot * ell[2], p)
                        c0 = changes(q, (a, b, 0), v, ell, s, m, p)
                        if q[-1]:
                            assert change - c0 == 2 * q[-1] * t
                        else:
                            assert c0 == (a * q[2] + b * q[4]) * t
                    count += 1
    return count


def heisenberg(p, m):
    """Use the scaled logarithms (X,Y,Z)/2 with integral group law."""

    def mul(a, b):
        return (a[0] + b[0], a[1] + b[1], a[2] + b[2] + a[0] * b[1] - a[1] * b[0])

    def inv(a):
        return tuple(-x for x in a)

    def period(x):
        a, b, c = x
        return m * (2 * a - b + c), m * (b + c), m * (a * b + 3 * b * c)

    def shift(x, s):
        a, b, c = x
        return a - Fraction(s * m * c, p), b - Fraction(s * m * c, p), c

    count = 0
    for s in range(1, p):
        for x in product(range(-2, 3), repeat=3):
            lam = period(x)
            changed = period(shift(x, s))
            z = mul(changed, inv(lam))
            assert mul(z, lam) == changed
            comm = mul(mul(z, lam), inv(mul(lam, z)))
            assert comm[:2] == (0, 0)
            if not x[2]:
                assert z == comm == (0, 0, 0)
            assert all((v * p * p / m).denominator == 1 for v in changed)
            count += 1
    return count


if __name__ == "__main__":
    totals = [0] * 4
    for p in (3, 5, 7):
        a, b = orientations(p)
        for idx, z in enumerate((a, b, central_test(p, 2), heisenberg(p, 2))):
            totals[idx] += z
    for label, total in zip(
        (
            "orientations",
            "character sums",
            "polynomial substitutions",
            "Heisenberg products",
        ),
        totals,
    ):
        print(label, total)
