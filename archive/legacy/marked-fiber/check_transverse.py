"""Small prime-power and monomial checks for the transverse-mode estimate."""

from fractions import Fraction
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def affine_rows():
    rows = tests = 0
    for p, j in [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (5, 1)]:
        m = p**j
        for a in (1, 2, 3):
            if a % p == 0:
                continue
            # Column (1, -2, a, 0) in two linear and two layer slots.
            # The third entry of w is determined by the other entries.
            v = (1, -2, a, 0)
            ws = []
            for x, y, t in product(range(m), repeat=3):
                if gcd(x, y, p) != 1:
                    continue
                z = (-(x - 2 * y) * pow(a, -1, m)) % m
                w = (x, y, z, t)
                assert dot(v, w) % m == 0
                w0 = (x - dot(v, w), y, z, t)
                assert dot(v, w0) == 0
                assert all((u - r) % m == 0 for u, r in zip(w0, w, strict=True))
                ws.append(w)
                rows += 1
            assert len(ws) == m**3 - (m // p) ** 2 * m
            for coeff in product(range(-2, 3), repeat=4):
                b, c, d, e = coeff
                effective = (a * b - d, a * c + 2 * d, a * e)
                if not any(effective):
                    continue
                hits = 0
                for w in ws:
                    assert (
                        a * dot(w, coeff) - dot((w[0], w[1], w[3]), effective)
                    ) % m == 0
                    hits += dot(w, coeff) % m == 0
                assert Fraction(hits, len(ws)) <= Fraction(gcd(m, *effective), m) / (
                    1 - Fraction(1, p**2)
                )
                tests += 1
    print(f"{rows:,} affine rows, {tests:,} transverse congruence bounds")


def scalar_rows():
    tests = 0
    for p, j in [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (5, 1), (7, 1)]:
        m = p**j
        # The nonzero linear entry of the row in the scalar quotient is one.
        rows = list(product(range(m), repeat=2))
        for coeff in product(range(-3, 4), repeat=3):
            if not any(coeff):
                continue
            count = sum(dot((1, *row), coeff) % m == 0 for row in rows)
            a, b, c = coeff
            upper = gcd(b, c, m) if (b or c) else gcd(a, m)
            assert count * m <= len(rows) * upper
            tests += 1
    print(f"{tests:,} scalar-quotient congruence bounds")


def monomials(d, n):
    if n == 1:
        yield (d,)
        return
    for i in range(d + 1):
        for rest in monomials(d - i, n - 1):
            yield (i, *rest)


def monomial_checks():
    entries = tests = 0
    for n in range(2, 6):
        for degree in range(1, 6):
            # The primitive line is the first coordinate axis.
            transverse = {m for m in monomials(degree, n) if m[0] < degree}
            contractions = set()
            for r in monomials(degree - 1, n):
                for i in range(1, n):
                    m = tuple(r[j] + (i == j) for j in range(n))
                    contractions.add(m)
                    entries += 1
            assert transverse == contractions
            tests += len(transverse)
    print(f"{entries:,} monomial contractions covering {tests:,} transverse monomials")


if __name__ == "__main__":
    affine_rows()
    scalar_rows()
    monomial_checks()
