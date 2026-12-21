"""Exact endpoint checks for variance.md. Standard Python, no input."""

from fractions import Fraction as Q

CASES = [
    (0, Q(1, 5), Q(22, 25), (37374, -38701, 13656, -1950, -27374, 34658, -9695)),
    (1, Q(4, 5), Q(91, 100), (49860, -51810, 14500, -1450, -49860, 58680, -11500)),
]
BANDS = [
    (Q(2, 3), Q(".82"), Q(".40")),
    (Q(".82"), Q(".89"), Q(".25")),
    (Q(".89"), Q(".94"), Q(".14")),
    (Q(".94"), Q(".98"), Q(".09")),
    (Q(".98"), Q(1), Q(0)),
]


def bernstein(values):
    a, b, c, d = values
    u = 27 * b - 8 * a - d
    w = 27 * c - a - 8 * d
    return a, (2 * u - w) / 18, (2 * w - u) / 18, d


def certify(power, left, cap, scaled):
    a, b, c, d, g, h, k = (Q(z) / 10000 for z in scaled)
    assert a + g == (power == 0) and g < 0 and d < 0 and k < 0

    def step(n):
        return a + b * n + c * n * (n - 1) + d * n * (n - 1) * (n - 2)

    def coef(n):
        return g + h * n + k * n * (n - 1)

    for n in range(1, 7):
        assert 4 * n**power * step(n) + max(0, coef(n)) ** 2 <= 0
    assert coef(7) < coef(6) < 0
    assert step(7) < step(6) <= 0
    assert step(8) - 2 * step(7) + step(6) < 0

    checks = []
    for lo, hi, t in BANDS:
        alpha = 1 - t * t / 3 - t**3 / 2
        slope = Q(1, 2) + 2 * t / 3 + 3 * t * t / 4
        for ratio in (lo, hi):

            def poly(x, ratio=ratio, slope=slope, alpha=alpha):
                y = min(x, cap)
                mu = ratio * y
                v = (y - alpha * mu) / slope
                z = 2 - x
                return (
                    a
                    + b * z
                    + c * z * z
                    + d * z**3
                    + (g + h * z + k * z * z) * mu
                    - z**power * (mu * mu + v)
                )

            for low, high in ((left, cap), (cap, Q(2))):
                vals = [poly(low + j * (high - low) / 3) for j in range(4)]
                checks.extend(bernstein(vals))
    assert min(checks) > 0, min(checks)
    print(cap, len(checks), min(checks))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for case in CASES:
        certify(*case)
