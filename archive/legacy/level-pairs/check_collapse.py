"""Finite arithmetic checks for the rank-two representation."""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm


def sums():
    pairs = classes = same_residue = 0
    for m, a_max, b_max in [(29, 4, 8), (53, 5, 14), (84, 3, 13), (101, 7, 19)]:
        seen = {}
        vals = [
            F(a, b)
            for a in range(-a_max, a_max + 1)
            for b in range(1, b_max + 1)
            if gcd(a, b) == 1 and gcd(a * b, m) == 1
        ]
        for f, g in product(vals, repeat=2):
            q, r = f.denominator, g.denominator
            v = f + g
            d = q * r // v.denominator
            assert gcd(q, r) ** 2 % d == 0
            residue = v.numerator * pow(v.denominator, -1, m) % m
            seen.setdefault(residue, set()).add(v)
            pairs += 1
        for reps in seen.values():
            classes += 1
            for f, g in combinations(sorted(reps), 2):
                det = (g - f) * g.denominator * f.denominator
                assert det.denominator == 1 and det.numerator % m == 0
                assert m <= det <= 4 * a_max * b_max**3
                same_residue += 1
    print(
        f"rational sums {pairs}, residue classes {classes}, "
        f"distinct lift pairs {same_residue}"
    )


def reductions():
    count = common = cancelled = 0
    for x, y, u in product(range(1, 35), repeat=3):
        total = gcd(x, y, u)
        r = gcd(x, y) // total
        s = gcd(x, u) // total
        assert gcd(r, s) == 1
        mod = x // (total * r * s)
        yr = y // (total * r)
        us = u // (total * s)
        assert gcd(yr * us, mod) == 1
        for b, c in product(range(1, 7), range(-6, 7)):
            if c == 0 or not (b * y + c * u) or (b * y + c * u) % x:
                continue
            a = -(b * y + c * u) // x
            if gcd(a, b, c) != 1:
                continue
            assert b % s == c % r == 0
            d = gcd(b // s, c // r)
            assert mod % d == 0
            m = mod // d
            bp, cp = b // (s * d), c // (r * d)
            assert a * m + bp * yr + cp * us == 0
            assert gcd(bp * cp, m) == 1
            if m > 1:
                assert (-bp * pow(cp, -1, m) - us * pow(yr, -1, m)) % m == 0
                count += 1
                common += total > 1
                cancelled += d > 1
    print(
        f"modular reductions {count}, common factors {common}, "
        f"further cancellations {cancelled}"
    )


def index(rows):
    scale = lcm(*(x.denominator for row in rows for x in row))
    nums = [(scale * a, scale * b) for a, b in rows]
    nums.extend([(scale, 0), (0, scale)])
    vol = gcd(*(int(abs(a * d - b * c)) for (a, b), (c, d) in combinations(nums, 2)))
    return scale**2 // vol


def frames():
    checks = alignments = 0
    for d, m, g, ty, ky in product(
        range(1, 7), (11, 15, 29), (1, 2, 7), range(-4, 5), range(-3, 4)
    ):
        if ty == 0:
            continue
        x, y = d * m, ty * g + ky * m

        def row(t, k, g=g, m=m, ty=ty, x=x, y=y):
            v = t * g + k * m
            z = F(t, ty)
            r = (F(v, x) - z * F(y, x), z)
            assert x * r[0] + y * r[1] == v
            return r

        first = [row(1, 0), row(0, 1)]
        assert index(first) == d * abs(ty)
        for s in (1, 2, 3):
            second = [row(F(1, s), 0), row(0, F(1, s))]
            fourth = [row(F(1, 4), 0), row(0, F(1, 4))]
            idx = index(second)
            assert idx == s**2 * d * abs(ty)
            checks += 1
            group = index(second + fourth)
            assert group == lcm(s, 4) ** 2 * d * abs(ty)
            assert group % idx == group % index(fourth) == 0
            assert (idx * index(fourth)) % (group * index(first)) == 0
            alignments += 1
    print(f"lattice indices {checks}, common sublattices {alignments}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    sums()
    reductions()
    frames()
