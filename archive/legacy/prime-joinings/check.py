"""Finite arithmetic checks for the lattice and pair transformations."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd


def vectors(r, p):
    return product(range(p), repeat=r)


def projective(v, p):
    """First nonzero coordinate normalized to one."""
    j = next(x for x in v if x % p)
    return tuple(x * pow(j, -1, p) % p for x in v)


def dot(v, w):
    return sum(a * b for a, b in zip(v, w, strict=True))


def incidences():
    tests = 0
    shifts = 0
    for r, p in product((2, 3, 4), (2, 3, 5, 7)):
        lines = {projective(v, p) for v in vectors(r, p) if any(v)}
        assert len(lines) == (p**r - 1) // (p - 1)
        assert all(projective(v, p) == v for v in lines)
        proj = Counter(projective(v[1:], p) for v in lines if any(v[1:]))
        assert len(proj) == (p ** (r - 1) - 1) // (p - 1)
        assert set(proj.values()) == {p}
        for v in vectors(r, p):
            if not any(v):
                continue
            hit = projective(v, p)
            assert hit in lines
            assert sum(dot(v, w) % p == 0 for w in lines) == len(proj)
            tests += 1

        # With a projected generator y fixed, t on the first coordinate
        # runs through all p lifts. Powers of each nonconstant character
        # on this subgroup see all p values with the same multiplicity.
        for y in proj:
            lifts = [
                v[0] * pow(next(x for x in v[1:] if x), -1, p) % p
                for v in lines
                if any(v[1:]) and projective(v[1:], p) == y
            ]
            for a in range(1, p):
                assert sorted(a * t % p for t in lifts) == list(range(p))
                shifts += 1
    return tests, shifts


def primitive_data(h, u):
    """(3),(4) on diagonal integral examples with K-valued first entry."""
    g = gcd(h, u[0])
    w = (u[0] // g, *(h // g * x for x in u[1:]))
    assert gcd(*w) == 1
    j = gcd(h * w[0], *w[1:])
    assert j == h // g
    assert (h * w[0] // j, *(x // j for x in w[1:])) == u
    return w


def transports():
    rows, mismatches, inherited = 0, 0, 0
    for r in (2, 3):
        for u in product(range(1, 7), *([range(-4, 5)] * (r - 1))):
            if gcd(*u) != 1:
                continue
            for p, q in product((2, 3, 5, 7, 11), repeat=2):
                if p == q:
                    continue
                raw = (q * u[0], *(p * x for x in u[1:]))
                scale = gcd(*raw)
                v = tuple(x // scale for x in raw)
                for k in (1, 2, 3, 5, 7, 12):
                    assert primitive_data(k * p, u) == primitive_data(k * q, v)
                    rows += 1
                if u[0] % p and any(x % q for x in u[1:]):
                    assert scale == 1
                    assert v[0] % p and not v[0] % q
                    assert not any(x % p for x in v[1:])
                    reverse = (p * v[0], *(q * x for x in v[1:]))
                    assert reverse == tuple(p * q * x for x in u)
                    mismatches += 1

                for m in (2, 3, 4, 5):
                    if p % m == q % m == 1:
                        # On H_p the source row (p*u1,u_*) maps to
                        # (q*u1,u_*). The marking extends uniquely.
                        assert p * u[0] % m == q * u[0] % m
                        assert pow(q, -1, m) * q * u[0] % m == u[0] % m
                        inherited += 1
    return rows, mismatches, inherited


def marked_lifts():
    rows = 0
    for m in (2, 3, 4, 5, 6):
        for q in (3, 5, 7, 11, 13, 31):
            if q % m != 1:
                continue
            for t in range(-11, 12):
                shift = Fraction(t, 13)
                for a in range(m):
                    old = (shift - a) % m
                    extensions = {(old + j * m) / q for j in range(q)}
                    assert len({value % 1 for value in extensions}) == q
                    assert all(q * value % m == old for value in extensions)
                    for j in range(q):
                        real = (shift + j) / q
                        mark = pow(q, -1, m) * (a + j) % m
                        assert (real - mark) % m in extensions
                        rows += 1
    return rows


if __name__ == "__main__":
    print("incidences", *incidences())
    print("transports", *transports())
    print("marked-lifts", marked_lifts())
