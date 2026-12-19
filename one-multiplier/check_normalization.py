"""Finite exact tests of the cancellations in normalization.md."""

from itertools import product
from math import gcd


def run():
    triples = nonzero = divided = both = exceptional = 0
    label = range(1, 23)
    coeff = range(-6, 7)
    for X, Y, Z in product(label, repeat=3):
        g = gcd(X, Y, Z)
        x, y, z = X // g, Y // g, Z // g
        E, F = gcd(x, z), gcd(y, z)
        assert gcd(E, F) == 1
        u, v, w = x // E, y // F, z // (E * F)
        assert gcd(u, w) == gcd(v, w) == 1
        assert gcd(x, y) % gcd(u, v) == 0
        for A, B in product(coeff, repeat=2):
            C, r = divmod(-A * x - B * y, z)
            if r or not 1 <= abs(C) <= 6 or gcd(A, B, C) > 1:
                continue
            triples += 1
            assert X * A + Y * B + Z * C == 0
            assert Y % gcd(A, C) == X % gcd(B, C) == 0
            assert C % gcd(x, y) == A % F == B % E == 0
            if not A or not B:
                exceptional += 1
                d = Y if not A else X
                assert abs(C) == d // gcd(d, Z)
                continue
            a, b, c = A // F, B // E, C
            assert u * a + v * b + w * c == 0
            assert gcd(a, b, c) == 1
            assert gcd(C, X * Y) % gcd(a, c) == 0
            assert gcd(C, X * Y) % gcd(b, c) == 0
            assert gcd(C, X * Y) % gcd(u, v) == 0
            L = max(abs(x * A), abs(y * B), abs(z * C))
            J = max(abs(u * a), abs(v * b), abs(w * c))
            assert L == E * F * J
            assert J * A * B * C == L * a * b * c
            assert J * max(abs(A), abs(B), abs(C)) ** 2 >= max(x, y, z) * abs(a * b * c)
            nonzero += 1
            divided += g * E * F > 1
            both += E > 1 and F > 1
    assert nonzero + exceptional == triples
    assert 0 < both < divided < nonzero < triples
    print("primitive relations, zero-coordinate cases", triples, exceptional)
    print("nonzero, nontrivial divisions, both pair factors", nonzero, divided, both)


if __name__ == "__main__":
    run()
