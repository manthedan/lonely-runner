"""Independent finite checks of disconnected sheets in exact-tables/fibers.md."""

from collections import Counter
from itertools import product


def basis(row):
    x, y = row
    a, b = x * y * (x + y), x * y * (x - y)
    assert a % 2 == b % 2 == 0
    return ((x, y), (x * x, y * y, x * y), (x**3, y**3, a // 2, b // 2))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def determinant(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum(
        (-1) ** j * x * determinant([r[:j] + r[j + 1 :] for r in rows[1:]])
        for j, x in enumerate(rows[0])
    )


def evaluate(polynomials, row):
    a, b, c = basis(row)
    return (dot(polynomials[:2], a), dot(polynomials[2:5], b), dot(polynomials[5:], c))


def product_log(a, b):
    # Logarithmic coordinates divided by M=2, cancelling the BCH 1/2.
    x, y, z = a
    u, v, w = b
    return x + u, y + v, z + w + x * v - y * u


def recover(logs):
    a, b = logs[0][0], logs[1][0]
    c, d = logs[0][1], logs[1][1]
    e = logs[2][1] - c - d
    f, g = logs[0][2], logs[1][2]
    h, i = logs[2][2] - f - g, f - g - logs[3][2]
    return a, b, c, d, e, f, g, h, i


def main():
    # Weights 1,2,3 in a two-generator step-two free group.
    # The first two rows read out degree one, the first three degree two,
    # and the first four degree three. Include a nonprimitive control.
    rows = ((1, 0), (0, 1), (1, 1), (1, -1), (2, 1), (3, 5), (2, 0))
    for j in range(3):
        assert abs(determinant([basis(r)[j] for r in rows[: j + 2]])) == 1
    generators = [tuple(int(i == j) for i in range(9)) for j in range(9)]
    for a, b in product(generators, repeat=2):
        logs = [product_log(evaluate(a, r), evaluate(b, r)) for r in rows]
        coeffs = recover(logs)
        assert logs == [evaluate(coeffs, r) for r in rows]
    for p in (2, 3):
        histograms = [Counter() for _ in rows]
        for coeffs in product(range(p), repeat=9):
            for row, histogram in zip(rows, histograms, strict=True):
                histogram[tuple(x % p for x in evaluate(coeffs, row))] += 1
        for histogram in histograms[:-1]:
            assert len(histogram) == p**3 and set(histogram.values()) == {p**6}
        assert len(histograms[-1]) == (1 if p == 2 else p**3)
        print(
            f"mod {p}: {p**9} joint sheets, {p**3} sheets per primitive "
            f"slot, {len(histograms[-1])} for the (2,0) control"
        )


if __name__ == "__main__":
    main()
