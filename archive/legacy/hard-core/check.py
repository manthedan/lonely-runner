"""A quadratic form on successor indices. Arithmetic is rational throughout."""

from fractions import Fraction as F
from itertools import product
from math import factorial


def certificate():
    u = [1, 2, 3, 4, 5, 5]
    u += u[::-1]
    w = [sum(x * y for x, y in zip(u, u[i:])) for i in range(len(u))]
    s = sum(w[1:])
    b = sum((2 * i - 1) * w[i] for i in range(1, len(w)))
    assert (w[0], max(w[1:]), s, b) == (160, 155, 720, 4196)
    g = [0, *w[1:], 0]
    assert sum(j * (g[j] + g[j + 1]) for j in range(len(u))) == b
    assert sum(g[j] + g[j + 1] for j in range(len(u))) == 2 * s
    t = F(22, 5)
    error = t**21 / factorial(21)
    cosine = sum((-1) ** (i // 2) * t**i / factorial(i) for i in range(0, 21, 2))
    sine = sum((-1) ** (i // 2) * t**i / factorial(i) for i in range(1, 21, 2))
    assert cosine + error < 0
    assert (sine + error) / t < -F(27, 125)
    eps = F(1, 500)
    bound = (
        w[0] - 2 * s * F(27, 125) + 2 * eps * max(w[1:]) + 4 * t * eps * (b + eps * s)
    )
    assert bound < 0
    print(f"Upper bound {bound}")
    print(f"Index correlations {w}")


def crossings():
    # Periodic gaps in length units 1/4, with mean exactly 4 such units.
    count = 0
    for gaps in product(range(2, 7), repeat=5):
        if sum(gaps) != 20:
            continue
        x = [0]
        for h in gaps * 5:
            x.append(x[-1] + h)
        distances = [[x[k + i] - x[k] for k in range(5)] for i in range(1, 21)]
        for i, row in enumerate(distances, 1):
            assert sum(row) == 20 * i
        for j in range(10):
            t = 4 * j + 2
            assert min(distances[-1]) > t
            left = sum(
                max((s - t) if i <= j else (t - s), 0)
                for i, row in enumerate(distances, 1)
                for s in row
            )
            right = sum(max(t - s, 0) for row in distances for s in row) - 10 * j * j
            assert left == right
            count += 1
    print(f"Half-integer crossing identities {count}")


if __name__ == "__main__":
    assert __debug__
    certificate()
    crossings()
