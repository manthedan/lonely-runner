"""Exact finite diagnostics for the rational-ratio operation."""

from fractions import Fraction as F
from itertools import product
from math import gcd


def substitutions():
    """All nonempty families of patterns on four positions."""
    families = changes = tests = 0
    for code in range(1, 1 << 16):
        support = [s for s in range(16) if code >> s & 1]
        required = [test for test in range(1, 16) if all(test & s for s in support)]
        families += 1
        for a in support:
            for old in support:
                b = old
                while b:
                    if b.bit_count() > a.bit_count():
                        new = (old & ~b) | a
                        assert (
                            new.bit_count()
                            <= old.bit_count() - b.bit_count() + a.bit_count()
                        )
                        if b & a == a:
                            assert new & ~old == 0
                        for test in required:
                            assert new & test
                            tests += 1
                        changes += 1
                    b = (b - 1) & old
    print(f"{families:,} families, {changes:,} edits, {tests:,} guaranteed hits")


def root_columns():
    """Integral and fractional index coordinates on a rational column."""
    ratios = sorted({F(a, b) for a, b in product(range(1, 6), repeat=2)})
    systems = positions = directions = 0
    for coeffs, roots in (
        ((1, 100003), [(j, 1) for j in range(-18, 19)]),
        (
            (1, 100003),
            [(i, j) for i in range(-8, 9) for j in range(1, 9) if gcd(i, j) == 1],
        ),
    ):
        values = {}
        for root in roots:
            v = sum(a * z for a, z in zip(coeffs, root, strict=True))
            assert v > 0
            systems += 1
            for r in ratios:
                assert r * v not in values
                values[r * v] = root, r
                positions += 1
                if (r * v).denominator > 1:
                    continue
                for n in range(-3, 4):
                    n0 = n / r
                    z = F(2, 5)
                    t = (z - n0) / v
                    for s in ratios:
                        w = s * v
                        if w.denominator > 1:
                            continue
                        has_center = (s * n0).denominator == 1
                        expected = w * (-F(n, r * v))
                        assert has_center == (expected.denominator == 1)
                        assert w * t - expected == s * z
                        directions += 1
    print(
        f"{systems:,} root indices, {positions:,} positions, {directions:,} vertical comparisons"
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    substitutions()
    root_columns()
