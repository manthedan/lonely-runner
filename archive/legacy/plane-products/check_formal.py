"""Compute the formal logarithm, addition and prime series by rational arithmetic."""

from fractions import Fraction
from math import comb


def add(poly, monomial, value):
    if value:
        poly[monomial] = poly.get(monomial, 0) + value
        if not poly[monomial]:
            del poly[monomial]


def multiply(left, right, degree):
    # Monomials are x^i y^j u^k. The precision only truncates i+j.
    out = {}
    for (i, j, k), a in left.items():
        for (r, s, t), b in right.items():
            if i + j + r + s <= degree:
                add(out, (i + r, j + s, k + t), a * b)
    return out


def check(p, h):
    D = p**h
    # Logarithm f(x), with the h-th coefficient marking the specialization.
    log = {(1, 0, 0): Fraction(1)}
    for n in range(1, h + 1):
        for (i, _, k), a in list(log.items()):
            if i * p == p**n:
                add(log, (i * p, 0, p * k + 1), a / p)
    add(log, (D, 0, 0), Fraction(1, p))

    # Lagrange inversion by expanding (f(x)/x)^(-m).
    tail = {(i - 1, 0, k): a for (i, _, k), a in log.items() if i > 1}
    power = {(0, 0, 0): Fraction(1)}
    inverse = {}
    j = 0
    while power:
        for (n, _, k), a in power.items():
            add(inverse, (n + 1, k), a * ((-1) ** j) * comb(n + j, j) / (n + 1))
        power = multiply(power, tail, D - 1)
        j += 1

    def invert(z):
        result = {}
        power = {(0, 0, 0): Fraction(1)}
        for m in range(1, D + 1):
            power = multiply(power, z, D)
            for (n, l), a in inverse.items():
                if n == m:
                    for (i, j, k), b in power.items():
                        add(result, (i, j, k + l), a * b)
        return result

    one = {(1, 0, 0): Fraction(1)}
    assert invert(log) == one
    xy = {**log, **{(0, i, k): v for (i, _, k), v in log.items()}}
    F = invert(xy)
    prime = invert({key: p * v for key, v in log.items()})
    assert all(v.denominator % p for v in (*F.values(), *prime.values()))
    assert F == {(j, i, k): a for (i, j, k), a in F.items()}
    assert {key: v for key, v in F.items() if key[1] == 0} == one
    mod = {
        (i, k): (a.numerator * pow(a.denominator, -1, p)) % p
        for (i, _, k), a in prime.items()
        if a.numerator % p
    }
    assert all(i % p == 0 for i, k in mod)
    assert min(i for i, k in mod) == p
    assert {k: v for (i, k), v in mod.items() if i == p} == {1: 1}
    assert {i: v for (i, k), v in mod.items() if not k} == {D: 1}
    return len(F), len(prime)


if __name__ == "__main__":
    for p, h in ((2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (5, 2)):
        print(
            "Prime, special height, terms in addition and prime series",
            p,
            h,
            *check(p, h),
        )
