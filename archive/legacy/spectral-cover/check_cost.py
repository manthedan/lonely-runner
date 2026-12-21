"""Exact cost bounds from the diagonal of the shifted-count certificate."""

from fractions import Fraction as F
from itertools import product


def main():
    diag = [
        [124044, 0, 124044],
        [128405, 203588, 80247],
        [22661, 226157, 22661],
        [80247, 203588, 128405],
    ]
    w = [100, 31, 169, 31]
    t = [sum(a * (b + 20) for a, b in zip(w, col)) for col in zip(*diag)]
    assert t == [22708941, 50849609, 22708941]
    assert t[0] + t[2] <= t[1]
    d = sum(a * b for a, b in zip(w[1:], t))
    assert d == 10001538263
    c = -11039581612
    margin = F(2039, 10000)
    upper = c + d + 100 * t[1] * margin
    assert upper < -(10**6)
    assert margin - 2 * F(9, 91) > 0
    density = 1 - F(d, -(10**6) - c)
    assert density > F(939, 10000)
    print("diagonal", *t)
    print("upper, width", upper, density)

    total = 0
    for m, b, a in product(range(21), range(21), range(30)):
        if b > m:
            continue
        e = F(a, 100)
        actual = (b * t[0] + (m - b) * t[1] + b * t[2]) * e / (1 - e)
        budget = t[1] * m * e / (1 - e)
        assert actual <= budget
        total += 1
    print("price tests", total)


if __name__ == "__main__":
    main()
