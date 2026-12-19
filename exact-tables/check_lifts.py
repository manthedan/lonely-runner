"""Finite examples for the arithmetic reduction and the integral sections."""

from itertools import product
from math import gcd, lcm


def dot(row, v):
    return sum(a * b for a, b in zip(row, v))


def arithmetic():
    rows = ((1, 0), (0, 1), (1, 1), (1, -2))
    small = (1, 2, 3, 4, 6, 12)
    specs = points = 0
    for parts in product(small, repeat=len(rows)):
        modulus = lcm(*parts)

        def in_lattice(v, parts=parts):
            return all(dot(p, v) % a == 0 for p, a in zip(rows, parts))

        # A basis (h,0), (k,d) of the congruence lattice in two coordinates.
        h = next(t for t in range(1, modulus + 1) if in_lattice((t, 0)))
        d, k = next(
            (t, s)
            for t in range(1, modulus + 1)
            for s in range(h)
            if in_lattice((s, t))
        )
        assert modulus**2 % (h * d) == 0
        basis = ((h, 0), (k, d))
        transformed = [
            tuple(dot(row, vector) // a for vector in basis)
            for row, a in zip(rows, parts)
        ]
        for v in product(range(modulus), repeat=2):
            in_basis = v[1] % d == 0 and (v[0] - k * (v[1] // d)) % h == 0
            assert in_lattice(v) == in_basis
            points += 1
        if any(
            all(gcd(dot(u, v), 6) == 1 for u in transformed)
            for v in product(range(6), repeat=2)
        ):
            assert all(gcd(*u) == 1 for u in transformed)
            specs += 1
    assert specs > 0
    print("Lattice points and feasible specifications", points, specs)


def mul(x, y):
    # Exponential coordinates for the Heisenberg group with bracket [e1,e2]=e3.
    a, b, c = x
    u, v, w = y
    z = a * v - u * b
    assert z % 2 == 0
    return a + u, b + v, c + w + z // 2


def dilation(r, x):
    a, b, c = x
    return r * a, r * r * b, r**3 * c


def integral_sections():
    rows = ((1, 0), (0, 1), (-3, 2), (5, 3))
    coarse = 2
    fine = 6
    equalities = 0
    # Representatives of the discrete sheets in the cover with the finer lattice.
    sheets = list(product(range(0, fine, coarse), repeat=3))
    for h in sheets:
        for g in sheets:
            same = all(t % fine == 0 for t in mul(tuple(-a for a in h), g))
            assert same == (h == g)
    for j, u in enumerate(rows):
        v = next(v for v in product(range(-3, 4), repeat=2) if dot(u, v) == 1)
        coeff = [dot(w, v) for w in rows]

        # The two generators have weights one and two.
        def lift(h, coeff=coeff):
            return tuple(dilation(r, h) for r in coeff)

        for h in sheets:
            a = lift(h)
            assert a[j] == h and all(k % coarse == 0 for x in a for k in x)
            for g in sheets:
                fg = lift(tuple(k * fine for k in g))
                assert all(k % fine == 0 for x in fg for k in x)
                assert tuple(map(mul, a, lift(g))) == lift(mul(h, g))
                equalities += 1
    print("Integral section products", equalities)


def decoding():
    tests = 0
    for base in (6, 15, 32, 77):
        q = base * 2**3 * 3**3
        for r in range(q):
            if r % 8 == 0 or r % 27 == 0:
                continue
            a = gcd(r, 8 * 27)
            assert gcd(r // a, 6) == 1
            for k in (-7, -1, 1, 2, 9):
                m = r + k * q
                assert gcd(m, 8 * 27) == a
                assert (m // a) % base == (r // a) % base
                tests += 1
    print("Decodings", tests)


if __name__ == "__main__":
    arithmetic()
    integral_sections()
    decoding()
