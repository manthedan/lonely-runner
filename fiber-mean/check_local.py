"""Exact Bernstein checks for the region with at most one large probability."""

import sys
from operator import mul
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_prices import prices, rows

D = 40 * 2**14
UNIT = 54 * D**3


def powers(box, k):
    """Bernstein entries for x, x^2, x^3 times 3D, 3D^2, D^3 respectively."""
    a, b = box
    linear = (3 - k) * a + k * b
    square = (3 * a * a, a * a + 2 * a * b, 2 * a * b + b * b, 3 * b * b)[k]
    cube = a ** (3 - k) * b**k
    return linear, square, cube


def controls(weights, P, R, M, small):
    """Return the 64 control rows, at each of the two endpoints for A."""
    high = P[0] >= 3 * D // 4
    for j in range(64):
        p, p2, _ = powers(P, j % 4)
        r, r2, r3 = powers(R, (j // 4) % 4)
        m, m2, m3 = powers(M, j // 16)
        d, d2, _ = powers((M[0] - D, M[1] - D), j // 16)
        # All expressions below for control entries have scale UNIT,
        # except for hp, which is scaled by 3D^2.
        hp = 4 * p2 - 3 * D * p if high else 0
        H = 18 * D * hp
        L = 18 * (p + r + d) * D * D - H
        hz = 6 * hp * (r + d)
        zz = 18 * (r2 + d2) * D + 12 * r * d * D
        pz = 6 * p * (r + d) * D
        endpoints = []
        for j1 in (0, 1):
            # Here r is the residual intensity excluding the largest line.
            # The small branch uses p <= r and sets B = p A.
            if not j1:
                A = pA = mA = 0
                fact3 = 54 * r3
            elif small:
                A, pA, mA = 6 * p * r * D, 6 * p2 * r, 2 * p * r * m
                fact3 = 54 * r3 - 18 * r2 * p + 12 * r * p2
            else:
                A, pA, mA = 18 * r2 * D, 6 * p * r2, 6 * m * r2
                fact3 = 0
            q = zz + 2 * pz - A
            assert q % 2 == 0
            upper = max(
                a * UNIT + b * H + c * L + e * (q - 2 * hz) + f * hz + g * (q // 2)
                for a, b, c, _, e, f, g in weights
            )
            vector = (
                UNIT,
                18 * m * D * D,
                18 * m2 * D,
                18 * r * D * D,
                6 * m * r * D,
                6 * m2 * r,
                18 * r2 * D - A,
                6 * m * r2 - mA,
                fact3,
                18 * p * D * D,
                6 * p * m * D,
                6 * p * m2,
                6 * p * r * D,
                2 * p * r * m,
                6 * p * r2 - pA,
            )
            endpoints.append(
                tuple(x * 100000 for x in vector) + (-54 * m3 * 100000 - upper,)
            )
        yield tuple(endpoints)


def covered(weights, P, R, M, small):
    grid = list(controls(weights, P, R, M, small))
    # Keep the two best endpoint bounds of opposite signs.
    left = right = None
    for row in rows:
        a = sum(map(mul, grid[0][0], row))
        b = sum(map(mul, grid[0][1], row))
        for j in range(1, 64):
            if a < 0 and b < 0:
                break
            a = min(a, sum(map(mul, grid[j][0], row)))
            b = min(b, sum(map(mul, grid[j][1], row)))
        if min(a, b) >= 0:
            return True
        if a > 0 and (left is None or a * left[1] > -b * left[0]):
            left = a, -b
        if b > 0 and (right is None or b * right[1] > -a * right[0]):
            right = b, -a
        if left and right and left[0] * right[0] >= left[1] * right[1]:
            return True
    return False


def count(weights, P, R, M):
    if P[0] + R[0] > 3 * D // 2:
        return 0
    if (P[0] >= R[1] or covered(weights, P, R, M, True)) and (
        P[1] <= R[0] or covered(weights, P, R, M, False)
    ):
        return 1
    boxes = [P, R, M]
    k = max(range(3), key=lambda i: boxes[i][1] - boxes[i][0])
    a, b = boxes[k]
    assert b - a > 40, (P, R, M)
    middle = (a + b) // 2
    boxes[k] = (a, middle)
    total = count(weights, *boxes)
    boxes[k] = (middle, b)
    return total + count(weights, *boxes)


def main():
    per_band = []
    for i in range(10):
        weights = [v[3:] for v in prices if v[0] == i]
        M = (D + i * (D // 40), D + (i + 1) * (D // 40))
        per_band.append(
            sum(
                count(weights, P, (0, 3 * D // 2), M)
                for P in ((0, 3 * D // 4), (3 * D // 4, D))
            )
        )
    print("accepted boxes", *per_band)
    print("total", sum(per_band))


if __name__ == "__main__":
    main()
