"""Check the multiplier and rational cells in the large-count example."""

from fractions import Fraction as Q
from math import gcd, isqrt


def check(l, n):
    d = 64 * l * n
    d * l
    rho = Q(1, 4 * l * n)
    assert d * rho == 16
    rows = [(a, b, a + d * b) for a in range(1, l + 1) for b in range(l + 1, 2 * l + 1)]
    cells = incidences = primitive_total = 0
    for q in range(1, 1 + isqrt(l)):
        for r in range(q):
            if gcd(r, q) > 1:
                continue
            for s in range(q):
                # One interior sample near the middle of the displacement range.
                t = (Q(s, q) + (d * r - s) // q + 12) / d
                delta = t - Q(r, q)
                assert rho / 2 < delta < rho
                assert (t * d - Q(s, q)).denominator == 1
                primitive = set()
                count = 0
                for a, b, label in rows:
                    integer = round(t * label)
                    hit = abs(t * label - integer) <= Q(1, n)
                    assert hit == ((a * r + b * s) % q == 0)
                    if hit:
                        count += 1
                        if gcd(a, b) == 1:
                            x = Q(integer, label)
                            assert x not in primitive
                            primitive.add(x)
                assert count * q <= 2 * l * l
                cells += 1
                incidences += count
                primitive_total += len(primitive)
    return cells, incidences, primitive_total


if __name__ == "__main__":
    checks = [check(l, 2 * l * l) for l in (4, 9, 16, 25, 36)]
    print(
        "Cell samples",
        sum(c[0] for c in checks),
        "row incidences",
        sum(c[1] for c in checks),
        "distinct primitive incidences",
        sum(c[2] for c in checks),
    )
