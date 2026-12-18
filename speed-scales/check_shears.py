"""Finite rational calculations for the real shear argument."""

from fractions import Fraction as F
from math import comb

if not __debug__:
    raise SystemExit("Run with Python assertions enabled.")


def exponents(n, d):
    if n == 1:
        yield (d,)
        return
    for j in range(d + 1):
        for tail in exponents(n - 1, d - j):
            yield (j,) + tail


def rank(rows):
    pivots = {}
    for row in rows:
        row = {k: F(a) for k, a in row.items() if a}
        while row:
            k = min(row)
            if k not in pivots:
                pivots[k] = {i: v / row[k] for i, v in row.items()}
                break
            mult = row[k]
            for i, v in pivots[k].items():
                row[i] = row.get(i, F(0)) - mult * v
                if not row[i]:
                    del row[i]
    return len(pivots)


def check_layers():
    # The row (1,sqrt(2),1+sqrt(2)) has two rational components.
    # In degree d, their products generate the restriction kernel
    # for the line (-1,-1,1) in the three-dimensional layer space.
    cases = total = 0
    for dimension in (2, 3, 4):
        for d in range(1, 6):
            rows = []
            for ex in exponents(dimension + 3, d - 1):
                for coordinate in (-3, -2):
                    row = {}
                    for i in (coordinate, -1):
                        new = list(ex)
                        new[i] += 1
                        row[tuple(new)] = 1
                    assert (
                        sum(c * (-1) ** (mon[-3] + mon[-2]) for mon, c in row.items())
                        == 0
                    )
                    rows.append(row)
                    total += 1
            expected = comb(dimension + 2 + d, d) - comb(dimension + d, d)
            assert rank(rows) == expected
            cases += 1
    return cases, total


def matrix_product(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2))
        for i in range(2)
    )


def check_linear():
    cases = 0
    for t in range(1, 101):
        for lam in (F(1, 11), F(2, 3), F(3, 2), F(9)):
            left = ((1, t), (0, 1))
            middle = ((1, 0), ((lam - 1) / t, 1))
            right = ((1, -t / lam), (0, 1))
            value = matrix_product(matrix_product(left, middle), right)
            assert value == ((lam, 0), ((lam - 1) / t, 1 / lam))
            cases += 1
    return cases


def check_returns():
    cases = 0
    for slope in range(-9, 10):
        if not slope:
            continue
        for z0 in range(-50, 51):
            times = [t for t in range(120) if abs(z0 + t * slope) <= 15]
            assert len(times) <= 1 + 30 // abs(slope)
            cases += 1
    return cases


def main():
    layers, rows = check_layers()
    print(f"Checked {layers} kernel dimensions from {rows} polynomial products.")
    print(
        f"Checked {check_linear()} diagonal limits at finite parameters and {check_returns()} return bounds."
    )


if __name__ == "__main__":
    main()
