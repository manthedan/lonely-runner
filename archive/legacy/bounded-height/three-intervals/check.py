"""Exact checks for the three intervals argument. Run with python3 -IB."""

from fractions import Fraction as Q
from itertools import product


class Row(tuple):
    def __add__(self, other):
        return Row(a + b for a, b in zip(self, other))

    def __neg__(self):
        return Row(-a for a in self)

    def __sub__(self, other):
        return self + (-other)

    def __rmul__(self, x):
        return Row(x * a for a in self)

    def __truediv__(self, x):
        return Q(1, x) * self


k, t, B, R, D, c, I = [Row(Q(i == j) for j in range(7)) for i in range(7)]
alpha, beta = Q(24, 35), Q(6, 35)


def infeasible(rows):
    """Return positive m if a nonnegative combination gives 0 >= m.

    Each row is affine, a.x+b >= 0 on nonnegative x. Simplex searches
    for lambda>=0 with sum <= 1, sum lambda*a <= 0, sum lambda*b < 0.
    The check at the end is independent of the search.
    """
    n = len(rows)
    Z = Q(0)
    T = []
    for i in range(7):
        T.append(
            Row(
                [r[i] if i < 6 else Q(1) for r in rows]
                + [Q(j == i) for j in range(7)]
                + [Q(i == 6)]
            )
        )
    T.append(Row([r[-1] for r in rows] + [Z] * 8))
    basic = list(range(n, n + 7))
    for _ in range(1000):
        if T[-1][-1] > 0:
            break
        j = next(j for j, f in enumerate(T[-1][:-1]) if f < 0)
        _, _, i = min(
            (r[-1] / r[j], basic[i], i) for i, r in enumerate(T[:-1]) if r[j] > 0
        )
        T[i] = T[i] / T[i][j]
        basic[i] = j
        for h in range(8):
            if h != i:
                T[h] = T[h] - T[h][j] * T[i]
    coeff = [Z] * n
    for i, j in enumerate(basic):
        if j < n:
            coeff[j] = T[i][-1]
    assert min(coeff) >= 0 and sum(coeff) <= 1
    combined = sum((l * r for l, r in zip(coeff, rows)), Z * I)
    assert max(combined[:-1]) <= 0 and combined[-1] < 0
    return -combined[-1]


def check(b, r, small, great, mode, large, small5):
    # b and r mean that B or R equals one. small means R <= 1/2.
    # great means B >= R. large means c >= 1+B.
    delta = D - alpha * I
    rows = [
        D - alpha * (I + Q(".64") * k) - beta * t,
        c - I - Q(".769") * k,
        I - B,
        I - R,
        I - t,
        I - D,
    ]
    rows.extend(
        [
            I - D - alpha * B / 3,
            I - D - alpha * B / 3 - Q(3, 56) * (B - (I - 2 * R if small else 0 * I)),
        ]
    )
    if r:
        rows.extend([R - I, I - D - alpha * B / 3 - (Q(11, 100)) * I])
    else:
        rows.extend(
            [
                I / 2 - R if small else R - I / 2,
                (Q(3, 2) - alpha) * R
                - alpha * I / 2
                + delta / 10
                + Q(".415") * k
                - Q(".55") * beta * t,
            ]
        )
    if b:
        rows.append(B - I)
    else:
        rows.append(c - I - B if large else I + B - c)
        m = I + B if large else c
        for x in [t - B, 0 * I]:
            rows.append(
                3 * B / 2 - alpha * m + delta / 10 + Q(".415") * k - Q("1.1") * beta * x
            )
        if not r:
            rows.append(B - R if great else R - B)
            for x in [t - B, 0 * I]:
                rows.append(
                    3 * (B if great else R) / 2
                    - alpha * (m + I / 2 + R)
                    + 4 * delta / 9
                    + Q(".84") * k
                    - 11 * beta * (x + t / 2) / 9
                )
    if mode == 1:
        rows.append(t - 10 * I / 11)
    else:
        rows.extend([10 * I / 11 - t, t - B if mode == 0 else B - t])
        w = B if mode == 0 else t
        p = D + Q(2, 3) * (D - t + 2 * w / 7) + Q(4, 21) * B
        rows.extend(
            [c - p, D - alpha * (I - Q(".053") * k) - beta * t - Q(6, 35) * (p - I)]
        )
    if small5:
        rows.extend(
            [8 * I / 11 - t, c - Q(5, 3) * (D + k) + Q(11, 12) * t - Q(4, 21) * B]
        )
    else:
        rows.append(t - 8 * I / 11)
    return infeasible(rows)


def constants():
    """Recompute compact residue counts, savings, slopes and rounding."""
    from math import gcd

    assert alpha == 3 * Q(sum(gcd(i, 210) == 1 for i in range(210)), 210)
    assert beta == 3 * Q(sum(gcd(i, 42) == 1 and i % 5 == 0 for i in range(210)), 210)
    assert 3 * Q(1, 6) * Q(2, 3) * Q(6, 7) * Q(2, 3) == Q(4, 21)
    # A unit q may be scaled to 1 in each of these coordinates.
    W = []
    for v in range(1, 7):
        n = sum(gcd(1 - u, 35) == gcd(1 - 2**v * u, 35) == 1 for u in range(35))
        W.append(Q(n, 35))
        m = sum(
            gcd((1 - u) // 2, 6) == gcd(1 - 2**v * u, 6) == 1 for u in range(1, 12, 2)
        )
        assert m == (1 if v % 2 else 2)
        assert sum(gcd((1 - u) // 2, 6) == 1 for u in range(1, 12, 2)) == 2
    assert W == [Q(i, 35) for i in (15, 15, 18, 20, 15, 18)]
    assert W[0] / 8 == Q(3, 56)
    gains = [(alpha - max(0, W[i - 1] - W[i - 2])) / 2 ** (i + 1) for i in (2, 4, 6)]
    assert gains == [Q(3, 35), Q(11, 560), Q(3, 640)]
    assert sum(gains) == Q(493, 4480) > Q(11, 100)
    assert alpha / 3 + sum(gains) < Q(7, 20)
    assert max(a * b for a, b in zip((2, 14, 62), gains)) < Q(3, 10)
    assert Q(10, 13) > Q(".769")
    assert Q(20, 13) * Q(3, 88) < Q(".053")
    assert Q(10, 13) * (Q(7, 8) - Q(3, 88)) > Q(".64")
    assert alpha * 11 * Q(".053") <= Q(".40")
    assert (Q(15, 4) + Q(".4")) / 10 <= Q(".415")
    assert 2 * (Q(27, 8) + Q(".4")) / 9 <= Q(".84")
    assert 10 * Q(10, 13) * Q(5, 8) > Q(20, 13) * Q(3, 8)
    print("Verified residue counts, savings and rounding")


def main():
    constants()
    margins = []
    for b, r, small, great, mode, large, small5 in product(
        [0, 1], [0, 1], [0, 1], [0, 1], [1, 0, -1], [0, 1], [0, 1]
    ):
        if (b and large) or (r and small) or ((b or r) and great):
            continue
        margins.append(check(b, r, small, great, mode, large, small5))
    assert len(margins) == 78 and min(margins) == Q(9, 549200)
    print(len(margins), "infeasible branches. Minimum certificate margin", min(margins))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
