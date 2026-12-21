"""Finite checks of affine lifts, primitive incidence and progression windows."""

from fractions import Fraction
from math import gcd, prod


def short_rows():
    count = 0
    for k in range(1, 30):
        units = [a for a in range(k) if gcd(k, a) == 1]
        for height in (1, 2, 3, 6, 9):
            seen = []
            for m in range(height):
                for a in range(k):
                    if gcd(k, a) == 1:
                        seen.append((height * a + k * m) % (height * k))
            assert len(seen) == height * len(units)
            # Unfold the shear average separately for each interval of length k.
            full = [
                (height * a + k * m + b) % (height * k)
                for m in range(height)
                for b in range(k)
                for a in units
            ]
            counts = [0] * (height * k)
            for v in full:
                counts[v] += 1
            assert set(counts) == {len(units)}
            count += len(full)
    print(f"{count:,} affine shear samples")


def primitives():
    cols = [
        (a, b, k)
        for a in range(-3, 4)
        for b in range(-3, 4)
        for k in range(1, 8)
        if gcd(a, b, k) == 1
    ]
    count = 0
    for a, b, k in cols:
        for c, d, ell in cols:
            x = a * ell - c * k
            y = b * ell - d * k
            assert ((x, y) == (0, 0)) == ((a, b, k) == (c, d, ell))
            count += 1
    print(f"{count:,} competing primitive columns")

    density = 0
    for k in range(1, 66):
        factors = [
            p for p in range(2, k + 1) if k % p == 0 and all(p % d for d in range(2, p))
        ]
        expected = prod(1 - Fraction(1, p**2) for p in factors)
        num = sum(gcd(a, b, k) == 1 for a in range(k) for b in range(k))
        assert Fraction(num, k**2) == expected
        density += k**2
    print(f"{density:,} affine incidence residues")


def translated():
    count = 0
    for g in range(1, 29):
        for offset in range(-76, 71):
            d = gcd(offset, g)
            r, s = offset // d, g // d
            assert gcd(r, s) == 1
            for length in (2, 7, 14, 31):
                labels = [offset + g * j for j in range(length)]
                grid = [d * k for k in range(r, r + s * length) if k and k % s == r % s]
                assert grid == [x for x in labels if x]
                count += 1
    print(f"{count:,} translated progression windows")


if __name__ == "__main__":
    short_rows()
    primitives()
    translated()
