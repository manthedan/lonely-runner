"""Finite diagnostics for the profile and progression calculations. Uses only exact arithmetic."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def check_markers():
    total = vertical = tails = 0
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        q = p
        while q <= 30:
            pts = [
                (x, y, z)
                for x, y, z in product(range(q), repeat=3)
                if gcd(p, x, y, z) == 1
            ]
            if len(pts) != q**3 - (q // p) ** 3:
                raise ArithmeticError(("primitive", p, q))
            total += len(pts)
            rows = Counter((x, y) for x, y, z in pts if z % p != 0)
            if len(rows) != q**2 or set(rows.values()) != {q - q // p}:
                raise ArithmeticError(("conditional horizontal law", p, q))
            vertical += len(rows)
            b = p
            while b <= q:
                good = [(x, y) for x, y, z in pts if z % b == 0]
                if len(good) != (q**2 - (q // p) ** 2) * (q // b):
                    raise ArithmeticError(("vertical cost", p, q, b))
                for x, y in good:
                    for a in (1, -1, p + 1):
                        if gcd(a * x, a * y, b) != 1:
                            raise ArithmeticError(("exact denominator", a, b, x, y))
                        tails += 1
                b *= p
            q *= p
    print(
        f"{total:,} primitive markers, {vertical:,} conditional residues, "
        f"{tails:,} exact denominators"
    )


def check_quotient():
    actions = shears = 0
    for q in (2, 3, 4, 5, 6, 7, 8, 9):
        rows = list(product(range(q), repeat=2))
        mats = [
            (x, y, z, w)
            for x, y, z, w in product(range(q), repeat=4)
            if (x * w - y * z) % q == 1
        ]
        for a, b in rows:
            if gcd(a, b, q) != 1:
                continue
            shifts = Counter((x * a + y * b) % q for x, y in rows)
            if len(shifts) != q or set(shifts.values()) != {q}:
                raise ArithmeticError(("uniform shears", q, a, b))
            shears += sum(shifts.values())
            col = Counter(
                ((x * a + y * b) % q, (z * a + w * b) % q) for x, y, z, w in mats
            )
            if set(col) != {r for r in rows if gcd(*r, q) == 1}:
                raise ArithmeticError(("quotient orbit", q, a, b))
            if set(col.values()) != {q}:
                raise ArithmeticError(("uniform quotient", q, a, b))
            actions += sum(col.values())
    print(f"{actions:,} quotient actions, {shears:,} shears")


def check_products():
    changes = dilates = 0
    for a, b, d in product(range(-75, 76), range(1, 70), range(2, 9)):
        if a == 0 or gcd(a, b) > 1:
            continue
        t = abs(F(a, b))
        finite = F(1)
        for p in range(2, max(abs(a), b) + 1):
            if any(p % i == 0 for i in range(2, p)):
                continue
            m, n = abs(a), b
            while m % p == 0:
                finite /= p**d
                m //= p
            while n % p == 0:
                finite *= p**d
                n //= p
        if t**d * finite != 1:
            raise ArithmeticError(("jacobians", a, b, d))
        changes += 1
    for h, a, k in product(range(1, 10), range(2, 8), range(1, 8)):
        matrix = (F(1, 5 * h * a**k), F(1, 7 * h * a**k))
        base = {
            v
            for v in product(range(-5, 6), range(-7, 8))
            if (v[0] * matrix[0]) ** 2 + (v[1] * matrix[1]) ** 2 < F(1, h * a**k) ** 2
        }
        for i in range(k):
            multiplier = h * a**i
            radius = F(a**i, a**k)
            image = {(multiplier * x, multiplier * y) for x, y in base}
            expected = {
                (x, y)
                for x, y in product(
                    range(-5 * multiplier, 5 * multiplier + 1, multiplier),
                    range(-7 * multiplier, 7 * multiplier + 1, multiplier),
                )
                if (x * matrix[0]) ** 2 + (y * matrix[1]) ** 2 < radius**2
            }
            if image != expected:
                raise ArithmeticError(("common base", h, a, k, i))
            dilates += 1
    print(f"{changes:,} simultaneous Jacobians, {dilates:,} index dilations")


if __name__ == "__main__":
    check_markers()
    check_quotient()
    check_products()
