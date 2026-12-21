"""Check seven affine certificates in the exponent argument.

Evaluating at zero and at six coordinate vectors checks every coefficient.
The claims use nonnegative combinations of the listed hypotheses.
"""

from fractions import Fraction

if not __debug__:
    raise RuntimeError("Run Python with assertions enabled.")


def test(a, u, c, omega, z, x):
    p = 1 - a
    s = 2 - 3 * a + u
    d = c - s
    # Entries through index 10 are nonnegative by (1)-(2).
    # Index 11 is available only when m=3.
    bounds = (
        a,
        omega,
        z,
        x,
        c - 3 * p,
        2 * a - d,
        d - a - (u - omega) / 2,
        2 * u - 2 * a - d,
        Fraction(1, 2) - a - z / 2 - omega,
        2 * c - 3 - 3 * z - u - x - omega,
        1 + z - u - x,
        8 * a / 5 - d,
    )
    assert bounds[6] == 2 * (c / 2 - 3 * u / 4 + omega / 4 - p)
    assert bounds[7] == 3 * s - c - 4 * p

    def certify(target, scale, positive, terms, *, case3=False):
        assert scale > 0 and positive > 0
        assert all(0 <= i <= 10 + case3 and w > 0 for i, w in terms.items())
        assert scale * target == positive + sum(w * bounds[i] for i, w in terms.items())

    h = a + (x - u) / 2  # Upper bound on the normalized common divisor.

    def middle_gap(m):
        return 2 * p - s / (2 * m) - (2 * s - d) / 4 - 3 * h / 2

    # (4), (7), and the comparisons for (9)-(10).
    certify(p - x, 16, 2, {1: 4, 4: 2, 5: 7, 7: 3, 9: 4, 10: 12})
    certify(
        2 * p - s / 6 - 2 * h, 180, 96, {1: 55, 6: 64, 7: 142, 8: 48, 9: 39, 10: 141}
    )
    certify(d - 3 * a / 2, 60, 1, {2: 13, 4: 14, 6: 52, 7: 6, 8: 26})
    certify(d - s / 8, 16, 1, {2: 7, 4: 12, 5: 24, 6: 28, 8: 14})
    certify(middle_gap(4), 48, 3, {1: 8, 4: 3, 6: 2, 7: 11, 9: 9, 10: 27})
    certify(d - s / 6, 108, 17, {2: 71, 4: 124, 6: 284, 8: 142, 11: 300}, case3=True)
    certify(
        middle_gap(3),
        816,
        19,
        {4: 87, 6: 306, 7: 220, 9: 153, 10: 459, 11: 275},
        case3=True,
    )


if __name__ == "__main__":
    for i in range(7):
        test(*(Fraction(int(i == j)) for j in range(6)))
    print("Affine certificates 7, coefficient tests 49")
