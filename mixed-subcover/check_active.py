"""An auxiliary price when the added indicator is one. Python 3.10+."""

from functools import lru_cache
from math import comb
from pathlib import Path
from sys import argv

ROOT = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parent.parent
BASE = Path(__file__).resolve().parent
D = 10**8
NUM = (5, 8, 11, 14, 17, 20, 24, 30, 40, 50, 60, 80, 100)
Q = 200
J = 2 * Q * Q
X = 16
Y = 48


def bin2(x):
    return x * (x - 1)


def score(x, y):
    a, b = bin2(x), bin2(y)
    return (
        (x not in (1, 2)) * abs(y - 1) + (x * max(0, x - 3) // 2) * y,
        *(x == i and y == j for i in range(3) for j in range(3) if i + j),
        (x == 0) * y,
        (y == 0) * x,
        (y == 0) * a,
        (x == 1) * y,
        (x == 2) * y,
        (y == 1) * x,
        (y == 2) * x,
        (y == 1) * a,
        (y == 2) * a,
        (x == 0) * b,
        (x == 1) * b,
        (x == 2) * b,
    )


def angle(r, y):
    if y >= Y:
        return -sum(b * n * y * (n * y - Q) for b, n in zip(r[61:74], NUM, strict=True))

    vals = []
    for s in range(2, max(2, y) + 1):
        z = -r[60] * (y - 1) * max(y - s, 0) * max(y, 3 * (s - 1)) * J
        for b, n in zip(r[61:74], NUM, strict=True):
            q = n * s // Q
            z -= b * Q * q * (2 * n * s - Q * (q + 1))
        vals.append(z)
    return min(vals)


@lru_cache(None)
def templates():
    out = []
    for x in range(X + 1):
        for y in range(1, Y + 1):
            for u in range(4 if x == X else 1):
                for v in range(4 - u if y == Y else 1):
                    a = [0] * 23
                    row = [0] * 7
                    coeff = []
                    for i in range(u + 1):
                        for j in range(v + 1):
                            sign = (-1) ** (u + v - i - j) * comb(u, i) * comb(v, j)
                            w = x + i
                            t = y + j - 1
                            q = bin2(w)
                            f = bin2(t)
                            c = (
                                q * (w - 2),
                                -q * (t + 1),
                                *(-z for z in score(w, t + 1)),
                            )
                            m = (1, w, q, t, f, w * t, w * f)
                            a = [r + sign * h for r, h in zip(a, c, strict=True)]
                            row = [r + sign * h for r, h in zip(row, m, strict=True)]
                            coeff.append((y + j, sign))
                    out.append((row, a, coeff))
    return out


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def constraints(r):
    assert len(r) == 77 and max(r[60:]) <= 0
    assert -6 * Y * (Y - 1) * r[60] * Q * Q >= -(4 * Y + 3) * sum(
        n * n * h for n, h in zip(NUM, r[61:74], strict=True)
    )
    j = [None] + [angle(r, y) for y in range(1, Y + 4)]
    w = [D, r[0], *r[39:60]]
    for row, a, coeff in templates():
        yield row, J * dot(a, w) + sum(j[y] * z for y, z in coeff)


def prices(root):
    data = (root / "return-pairs/certificate.txt").read_text().splitlines()
    return [list(map(int, s.split())) for s in data if len(s.split()) == 77]


def main():
    master = prices(ROOT)
    local = (BASE / "active.txt").read_text().splitlines()
    count = tests = 0
    for r, line in zip(master, local, strict=True):
        k, *all_v = map(int, line.split())
        assert k >= 0 and len(all_v) == 7 * k
        count += k
        rows = list(constraints(r))
        for i in range(k):
            v = all_v[7 * i : 7 * i + 7]
            for row, bound in rows:
                assert J * dot(v, row) <= bound
                tests += 1
    print(len(master), "boxes", count, "added prices", tests, "integer inequalities")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
