"""Exact finite illustrations of the span estimate. Python 3.10+, no packages."""

from fractions import Fraction as F
from itertools import combinations, pairwise, product
from math import gcd, lcm


def table():
    rows = (
        (".53", ".17", ".555", "1.607"),
        (".55", ".119", ".615", "1.496"),
        (".56", ".10", ".69", "1.462"),
        (".57", ".083", ".73", "1.416"),
        (".5759", ".076", ".687", "1.383"),
        (".6", ".0495", ".745", "1.3"),
        (".625", ".0307", ".77", "1.227"),
        ("2/3", ".0117", ".855", "1.134"),
        (".7", ".0038", ".915", "1.074"),
        (".74", ".000135", ".985", "1.014"),
    )
    minimum = F(1)
    for row in rows:
        c, d, b, t = map(F, row)
        z = (t - 1) / (t + 1)
        # log(t) = 2 arctanh(z). Bound the remaining tail geometrically.
        upper = 2 * sum(z**i / i for i in range(1, 22, 2)) + 2 * z**23 / (
            23 * (1 - z * z)
        )
        k = b // (2 * d)
        packed = k * (2 * d) ** 2 + (b - k * 2 * d) ** 2
        assert 0 < b < 1 and 1 < t <= 2 and 0 <= packed <= b * b
        margin = (
            (1 - t**-2) / 2
            - (2 * c - b) * (1 - 1 / t)
            - (packed + upper * (b * b - packed)) / 2
        )
        minimum = min(minimum, margin)
        if c == F(".5759"):
            assert c - d == F(".4999")
    assert minimum > 0
    print(
        "Table rows and minimum certified margin in billionths",
        len(rows),
        int(minimum * 10**9),
    )


def cost(n, v, w, cutoff, t, check=False):
    """Compute from the original s integral, then from harmonic sums."""
    p = lcm(v, w)
    a, h = sorted((F(2, n * v), F(2, n * w)), reverse=True)
    d, e = (a - h) / 2, (a + h) / 2
    clipped = min(a, cutoff) * min(h, cutoff)
    z = (a + h - min(a, cutoff) - min(h, cutoff)) / 2
    assert (e - z) ** 2 - max(0, d - z) ** 2 == clipped
    cuts = {d, e}
    direct = F(0)
    for k in range(1, int(t * e * p) + 1):
        y = F(k, p)
        left = max(1, y / e)
        right = min(t, y / d if d else t, y / z if z else t)
        # int_left^right (y-s*z)/s**3 ds
        if left < right:
            direct += gcd(v, w) * (
                y * (1 / F(left) ** 2 - 1 / right**2) / 2
                - z * (1 / F(left) - 1 / right)
            )
        for u in (y, y / t):
            if d < u < e:
                cuts.add(u)
    if check:
        cuts = sorted(cuts)
        alternate = F(0)
        for i, j in pairwise(cuts):
            x = (i + j) * p / 2
            harmonic = sum((F(1, k) for k in range(int(x) + 1, int(t * x) + 1)), F(0))
            assert x.denominator != 1
            assert harmonic <= 1
            alternate += (
                v * w * harmonic * (max(0, j - z) ** 2 - max(0, i - z) ** 2) / 2
            )
        assert direct == alternate
    assert direct <= v * w * clipped / 2
    return direct


def holes(n, speeds):
    pieces = []
    for v in speeds:
        for i in range(v + 1):
            pieces.append((max(0, F(i * n - 1, v * n)), min(1, F(i * n + 1, v * n))))
    last = missing = F(0)
    for left, right in sorted(pieces):
        missing += max(0, left - last)
        last = max(last, right)
    return missing + 1 - last


def check():
    table()
    calls = 0
    families = 0
    for n, t in product((9, 13), (F("1.383"), F(3, 2), F(2))):
        for cutoff in (F(0), F(1, 5 * n), F(3, 5 * n), F(2, n)):
            speeds = range(1, 13)
            pairs = {
                (v, w): cost(n, v, w, cutoff, t, True)
                for v, w in product(speeds, repeat=2)
            }
            calls += len(pairs)
            for r in (1, 3, 5):
                for subset in combinations(range(1, 9), r):
                    error = holes(n, subset)
                    charge = sum(F(2, n) - min(F(2, n), v * cutoff) for v in subset)
                    upper = charge * (1 - 1 / t) + sum(
                        pairs[pair] for pair in product(subset, repeat=2)
                    )
                    assert isinstance(upper, F)
                    assert (1 - t**-2) / 2 - error <= upper
                    families += 1
    print("Integrated pair identities", calls)
    print("Exact union comparisons", families)


if __name__ == "__main__":
    check()
