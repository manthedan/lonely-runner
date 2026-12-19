"""Exact margin and determinant checks for the sparse short-path argument."""

from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Assertions are required")


def margins():
    f6, f7, f8 = map(Q, ("2.973012", "2.820075", "2.71739"))
    mu = Q("2.702")
    F = f6 + f7
    C = F + f8
    E = 5 + C - 5 * mu
    assert E == Q(".000477")
    tmax = Q(".000316")
    wmax = Q(".00034")
    assert E / (C - 7) < tmax
    assert E / (2 * (mu - 2)) < wmax
    assert 3 - f6 > Q(".026")
    assert (E + wmax) / (C - Q("2.6")) < Q(".00014")
    assert (C - Q("2.6")) / 2 - 1 > Q("1.95")
    for tau, h in product((0, tmax), (0, Q(".002"))):
        stages = [f * (1 - tau) - mu - (f - Q("2.2")) * h for f in (f8, f7, f6)]
        assert 0 < stages[0] < stages[1] < stages[2] < 3 - mu - 2 * tau - 2 * h

    six, force = [], []
    for tau, w in ((0, 0), (E / (C - 7), 0), (0, E / Q("1.95"))):
        T = tau + w + Q(".000001")
        assert 0 <= tau < T < Q(".000317")
        assert 1 - tau - Q(".00014") > Q(".9995")
        six.append(4 * mu - 5 - F - Q("56.36") * T + (F + Q("8.26")) * tau)
        force.append(
            5 * mu - 5 - Q("2.708") - F - Q("35.52") * T + (F + Q("8.26")) * tau
        )
    assert min(six + force) > 0
    print("Six-row margin", min(six))
    print("Forcing margin", min(force))

    T = Q(".000317")
    m = mu - 2 * Q(".00014")
    assert m > Q("2.7017")
    assert 1 - 3 * T - (3 - m) > Q(".69")
    assert 1 - Q(".69") + Q(".0000001") < Q(".311")
    assert T + Q(".311") + 2 * Q(".01") < Q(".35")
    assert T + 3 * Q(".01") < Q(".031")
    assert 1 - 3 * Q(".01") - Q(".311") > Q(".65")
    assert 1 + Q(".031") - Q(".65") < Q(".5")
    assert 2 + Q(".5") < m
    V = 4 * (1 - T) - 1 - mu
    assert V > Q(".29")
    assert 2 * (V - Q(".03")) > Q(".35")
    assert f6 + Q(".15") * Q(".011") - mu < V
    assert f7 * (1 - T) - mu > Q(".11")
    assert 6 * Q("1.1") * Q("1.01") * T < Q(".003")
    assert Q("2.708") - mu < Q(".03")
    assert f6 < 2 + Q(".989")


def det(rows):
    """Fraction-free elimination with exact division."""
    n = len(rows)
    sign, prev = 1, 1
    for k in range(n - 1):
        if not rows[k][k]:
            i = next(i for i in range(k + 1, n) if rows[i][k])
            rows[k], rows[i] = rows[i], rows[k]
            sign = -sign
        t = rows[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                v = rows[i][j] * t - rows[k][j] * rows[i][k]
                assert v % prev == 0
                rows[i][j] = v // prev
        prev = t
    return rows[-1][-1] * sign


def minors():
    """Integer examples with the exact least power at each rank split."""
    seed = 37242

    def entries(n, r):
        nonlocal seed
        rows = []
        for _ in range(n):
            row = []
            for _ in range(r):
                seed = seed * 48271 % 2147483647
                row.append(1 + seed % 90)
            rows.append(row)
        return rows

    p = 1009
    assert all(p % j for j in range(2, 32))
    for s in (1, 2, 3):
        r = 7 - s
        n = r * s
        assert 2 * (s - 1) <= r
        e = s * (r - 1)
        assert e == s * (r - s) + 2 * sum(range(s))
        assert Q(2 * r, r - 1) <= Q(8, 3)

        u, v, y, z = (entries(n, r) for _ in range(4))
        rows = []
        for i in range(n):
            row = []
            for j in range(n):
                a = sum(
                    (u[i][k] + p * y[i][k]) * (v[j][k] + p * z[j][k]) for k in range(s)
                )
                a += p * sum(u[i][k] * v[j][k] for k in range(s, r))
                b = sum(u[i][k] * v[j][k] for k in range(s))
                assert (a - b) % p == 0
                row.append(a * b)
            rows.append(row)
        d = det(rows)
        assert d % p**e == 0 and d % p ** (e + 1)
        print("Ranks", r, s, "valuation", e)


if __name__ == "__main__":
    margins()
    minors()
