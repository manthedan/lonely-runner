"""Exact arithmetic for the extension to arbitrary noncore group sizes."""

from fractions import Fraction as Q
from math import comb

b = Q(24, 25)
d = 1 - b
f = Q(1, 18)
hmax = Q(1, 10)
edges = [Q(r) for r in ["0", ".7", ".77", ".8", ".835", ".87", ".915", ".96", "1"]]
rows = (
    "100 -100.01 41.64873 -8.32437 77.95827 -22.17856",
    "20.64326 -20.644 7.99599 -1.41759 18.30608 -4.93444",
    "13.12872 -13.12922 4.59505 -.65644 12.49467 -3.12367",
    "8.87298 -8.87764 2.99073 -.40503 9.00199 -2.15725",
    "7.44593 -7.48942 2.32591 -.27533 7.86058 -1.73758",
    "5.49275 -5.64481 1.64034 -.17364 6.27137 -1.28214",
    "3.32734 -3.70342 .88657 -.06973 4.55303 -.74210",
    "1.71490 -2.33253 .41897 -.02237 3.28606 -.37375",
)


def bernstein(vals):
    """Solve for Bernstein coefficients from equally spaced samples."""
    n = len(vals) - 1
    matrix = [
        [Q(comb(n, j) * i**j * (n - i) ** (n - j), n**n) for j in range(n + 1)] + [v]
        for i, v in enumerate(vals)
    ]
    for j, row in enumerate(matrix):
        pivot = row[j]
        assert pivot
        for k in range(j, n + 2):
            row[k] /= pivot
        for i, other in enumerate(matrix):
            if i != j:
                scale = other[j]
                for k in range(j, n + 2):
                    other[k] -= scale * row[k]
    return [row[-1] for row in matrix]


def tensor(table):
    first = [bernstein(row) for row in table]
    return [v for col in zip(*first) for v in bernstein(col)]


def cost():
    def value(B, t):
        g = (1 - t) * (1 + B * t * t / 2)
        q = 2 - 4 * B * t / 3
        return (Q(5, 3) - B) * (1 + g * q) - q * (1 - B * t * g) ** 2

    vals = [[value(Q(i, 5), Q(j, 10)) for j in range(10)] for i in range(6)]
    coeff = tensor(vals)
    assert min(coeff) >= 0
    return len(coeff), coeff.count(0)


def upper(case, H, theta, r):
    s = (b - Q(".9") * H) * r
    e = H**2 / (4 * (1 - hmax))
    if case == 2:
        a, k = Q(2), Q(4, 3)
        P, D = 1 - Q("1.21") * H, theta - Q(".05") * H
    else:
        a, k = Q(5, 3) if case == 1 else Q(10, 7), Q(1)
        P, D = 1 - H / b, theta - H * d / b
    assert D / a > e
    val = (P - s - k * D / a) ** 2 / (4 * (D / a - e))
    if case == 0:
        w = D - 2 * e / 3
        val = max(val, 2 * (P - s - w) / 3, 7 * (P - s - 2 * w) / 8 + 2 * w / 3)
    return val


def grid(n, low, high):
    return [low + (high - low) * Q(j, n) for j in range(n + 1)]


def certify(row, r0, r1):
    a, B, C, D, H1, J = map(Q, row.split())

    def R(n):
        return a + B * n + C * n * (n - 1) + D * n * (n - 1) * (n - 2)

    def L(n):
        return -a + H1 * n + J * n * (n - 1)

    assert a > 0 and D < 0 and J < 0
    for n in range(1, 17):
        assert 4 * n * R(n) + max(0, L(n)) ** 2 <= 0, n
    assert R(17) < R(16) < 0 and R(18) + R(16) < 2 * R(17)
    assert L(17) < L(16) < 0

    def test(case, r, Qflag, H, theta):
        c = 1 + theta + H
        s = (b - Q(".9") * H) * r
        delta = H * H / 2
        Q2 = Qflag * H**2
        V = sum(
            ph * pt * upper(case, h0, t0, r)
            for h0, ph in ((Q(0), 1 - H / hmax), (hmax, H / hmax))
            for t0, pt in ((d, (f - theta) / (f - d)), (f, (theta - d) / (f - d)))
            if ph and pt
        )
        return (
            a * (1 - s)
            + B * c
            + C * (c**2 - Q2)
            + D * (c**3 - 3 * c * Q2 + 2 * H * Q2 + delta * H**2)
            + H1 * c * s
            + J * (c**2 - Q2 + delta * H) * s
            - c * (s**2 + V)
            - delta * s**2
        )

    coeff = []
    for r in (r0, r1):
        for flag in (0, 1):
            table = [
                [test(0, r, flag, h, t) for t in grid(3, d, f)]
                for h in grid(4, Q(0), hmax)
            ]
            coeff.extend(tensor(table))
            for case in (1, 2):
                coeff.extend(
                    bernstein([test(case, r, flag, hmax, t) for t in grid(3, d, f)])
                )
    assert min(coeff) > 0, min(coeff)
    return len(coeff), min(coeff)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("cost coefficients, zeros", *cost())
    for left, right, row in zip(edges, edges[1:], rows):
        print(left, right, *certify(row, left, right))
