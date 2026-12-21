"""Checks for tail.md. Midpoint sums are estimates, not certified enclosures."""

from math import log


def estimates(theta, n=500):
    w = theta / (1 + theta)
    f = log(1 / theta)
    for i in range(n):
        v = theta + (1 - theta) * (i + 0.5) / n
        f -= (1 - theta) * log((1 + theta - v) / theta) / (2 * n * v)
    b = 0.0
    for i in range(n):
        v = w + (0.5 - w) * (i + 0.5) / n
        a0 = 1 - w - v
        for j in range(n):
            a = a0 + (w - a0) * (j + 0.5) / n
            hi = min(w, 1 - v - a)
            lo = max(a0, v - a)
            if hi > lo:
                b += (0.5 - w) * (w - a0) * log(hi / lo) / (2 * n * n * v * a)
    return f, b, f - b


def exponent_configurations(den=96):
    tests = 0
    for w in range(den // 3 + 1, den // 2):
        for v in range(w + 1, den // 2):
            for a in range(den - w - v + 1, w):
                for b in range(den - w - v + 1, w):
                    if v < a + b < den - v:
                        residual = den - v - a - b
                        assert residual < den - w - v
                        assert residual + max(a, b) < w
                        for s in (0, a, b, a + b):
                            assert s + residual < w or s > v
                        tests += 1
    return tests


if __name__ == "__main__":
    print("Exponent configurations", exponent_configurations())
    previous = 1
    for numerator in (50, 55, 60, 70, 80, 90, 95):
        theta = numerator / 100
        f, b, corrected = estimates(theta, 700)
        print(f"theta={theta:.2f}  F={f:.6f}  B={b:.6f}  F-B={corrected:.6f}")
        assert 0 < corrected < f < 1
        assert corrected < previous
        previous = corrected
        assert abs(corrected - estimates(theta, 350)[2]) < 0.00002
