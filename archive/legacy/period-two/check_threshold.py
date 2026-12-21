"""Exact arithmetic for the threshold estimate."""

from fractions import Fraction as Q
from math import comb

b = Q(24, 25)
d = 1 - b
edges = [Q(2, 3), Q(".8"), Q(".835"), Q(".87"), Q(".915"), Q(".96"), Q(1)]
rows = (
    "13.12872 -13.12922 4.59505 -.65644 12.49467 -3.12367",
    "8.87298 -8.87764 2.99073 -.40503 9.00199 -2.15725",
    "7.44593 -7.48942 2.32591 -.27533 7.86058 -1.73758",
    "5.49275 -5.64481 1.64034 -.17364 6.27137 -1.28214",
    "3.32734 -3.70342 .88657 -.06973 4.55303 -.74210",
    "1.71490 -2.33253 .41897 -.02237 3.28606 -.37375",
    "15.84364 -15.84414 5.72139 -.88024 14.61967 -3.73107",
)


def cost():
    t = Q(4, 5)
    for i in range(3):
        B = Q(i, 2)
        q = 2 - 4 * B * t / 3
        assert b * (B * t * q + B**2 * t**2) - (B - d) * q == (
            Q(1616, 1875) * B**2 - Q(38, 75) * B + Q(2, 25)
        )
    assert Q(38, 75) ** 2 < 4 * Q(1616, 1875) * Q(2, 25)

    # The degree-five Bernstein coefficients at t=4/5.
    coeff = [
        Q(0),
        Q(1552, 55125),
        Q(1293728, 28940625),
        Q(103302352, 2170546875),
        Q(5794603328, 162791015625),
        Q(215953657264, 23930279296875),
    ]
    assert min(coeff) >= 0
    for i in range(6):
        u = Q(i, 5)
        B = Q(16, 21) * u
        h = (1 - t) * (1 + B * t**2 / 2)
        q = 2 - 4 * B * t / 3
        assert (Q(10, 7) - B) * (1 + q * h) - q * (1 - B * t * h) ** 2 == sum(
            a * comb(5, j) * u**j * (1 - u) ** (5 - j) for j, a in enumerate(coeff)
        )
    return len(coeff)


def variance(r):
    return max(
        Q(10, 7) * (1 - b * r - Q(7, 10) * d) ** 2 / (4 * d * b),
        Q(2, 3) * (1 - r),
        Q(7, 8) * (1 - r) - 5 * d / (24 * b),
    )


def certify(row, r0, r1, segments):
    a, B, C, D, H, J = map(Q, row.split())

    def R(n):
        return a + B * n + C * n * (n - 1) + D * n * (n - 1) * (n - 2)

    def L(n):
        return -a + H * n + J * n * (n - 1)

    assert a > 0 and D < 0 and J < 0
    for n in range(1, 17):
        assert 4 * n * R(n) + max(0, L(n)) ** 2 <= 0, n
    assert R(17) < R(16) < 0 and R(18) + R(16) < 2 * R(17)
    assert L(17) < L(16) < 0
    sample = []
    for r in (r0, r1):
        V = variance(r)
        for u, v, dy in segments:
            for c, weight in ((u, v - u), (v, u - v)):
                y = min(b, 2 - c)
                s = y * r
                l = -a + H * c + J * c**2
                m = s**2 + y * V
                value = a + B * c + C * c**2 + D * c**3 + l * s - c * m
                derivative = B + 2 * C * c + 3 * D * c**2 + (H + 2 * J * c) * s - m
                derivative += dy * (l * r - c * (2 * s * r + V))
                sample.extend([value, value + weight * derivative / 3])
    assert min(sample) > 0
    return len(sample), min(sample)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert variance(Q(61, 66)) < Q(1, 10)
    print("cost coefficients", cost())
    for left, right, row in zip(edges, edges[1:], rows):
        parts = [(Q(0), 2 - b, 0), (2 - b, Q("1.3"), -1)]
        print(left, right, *certify(row, left, right, parts))
    print("final row", *certify(rows[-1], Q(2, 3), Q(1), [(Q("1.3"), Q("1.75"), -1)]))
