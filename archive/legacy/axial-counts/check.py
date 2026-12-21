"""Small exact cases of central denominators and the plane projection."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd


def residues():
    tested = nonunit = excess = 0
    for q, v, rbound in product(range(1, 32), range(-24, 25), (1, 3, 7, 16, 47)):
        h = gcd(q, v)
        row = Counter()
        for z in range(q):
            for n in range(-((rbound - v * z) // q), (rbound + v * z) // q + 1):
                row[v * z - n * q] += 1
        assert row == Counter(
            {h * k: h for k in range(-(rbound // h), rbound // h + 1)}
        )
        assert sum(row.values()) - h <= 2 * rbound
        nonunit += h > 1
        tested += 1
        excess += rbound >= q
    print("Residues", tested, nonunit, excess)


def integrated():
    tested = nonzero = short = 0
    for q, v, M, H0 in product(range(1, 14), range(1, 16), range(2, 8), (2, 10, 31)):
        r = q // gcd(v, q)
        D = max(H0, v)
        K = 3 * r * D // (M * H0)
        cost = Fraction()
        for k in range(1, K + 1):
            # |k/r + vu/(H0 M)| <= 1/M ,  |u| <= 2
            lo = max(Fraction(-2), Fraction(H0 * (-r - M * k), v * r))
            hi = min(Fraction(2), Fraction(H0 * (r - M * k), v * r))
            mass = max(hi - lo, Fraction())
            assert D * mass <= 4 * H0
            cost += 2 * mass * (q // r)
            nonzero += mass > 0
        assert M * cost <= 24 * q
        tested += 1
        short += v > H0
    print("Integrals", tested, nonzero, short)


def witnesses():
    tested = first = second = nontrivial = 0
    for q, m, a, b, (X, Y) in product(
        range(1, 12),
        range(1, 8),
        (-4, 1, 2, 3, 9),
        (-5, 2, 7),
        ((1, 5), (3, 7), (8, 19)),
    ):
        d = gcd(q, a)
        e = q // d
        long = short = 0
        for z in range(q):
            if gcd(z, q) > 1:
                continue
            r0 = m * a * z
            s0 = m * b * z
            assert (r0 % q == 0) == (m % e == 0)
            for r, s in product(
                range(-((X - r0) // q), (X + r0) // q + 1),
                range(-((Y - s0) // q), (Y + s0) // q + 1),
            ):
                assert abs(r0 - r * q) <= X and abs(s0 - s * q) <= Y
                if b * r == a * s:
                    continue
                if r0 != q * r:
                    long += 1
                else:
                    assert s0 != q * s and m % e == 0
                    short += 1
                    nontrivial += e > 1
        assert long * q <= 2 * X * (q + 2 * Y)
        assert short <= 2 * Y
        tested += 1
        first += long
        second += short
    print("Witnesses", tested, first, second, nontrivial)


def rebase():
    count = elements = oldpairs = 0
    for a, b, I, J in product(
        (*range(1, 10), -6), (1, 10, 17, 34, 53, 103, 211), (1, 2, 4), (1, 2)
    ):
        for d in range(1, abs(a) + 1):
            if a % d:
                continue
            f = a // d
            R = abs(f)
            rows = {
                (x, y): a * x + b * y
                for x, y in product(range(-I * R, I * R + 1), range(-J * R, J * R + 1))
            }
            if len(set(rows.values())) != len(rows):
                continue
            new = set()
            for x, y in product(range(-R * I, R * I + 1), range(-J, J + 1)):
                w = d * x + b * y
                assert rows[x, f * y] == f * w
                assert w not in new
                new.add(w)
                elements += 1
            for x, y in product(range(-I, I + 1), range(-J, J + 1)):
                assert rows[x, y] == d * (f * x) + b * y and rows[x, y] in new
                oldpairs += 1
            count += 1
    print("Rebase", count, elements, oldpairs)


if __name__ == "__main__":
    residues()
    integrated()
    witnesses()
    rebase()
