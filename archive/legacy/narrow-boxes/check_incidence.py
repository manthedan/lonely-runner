"""Exact checks for the two-frequency lift."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


def incidence(y, lengths):
    # Sample all angular mesh endpoints with all nonzero signed multipliers.
    den = [y * length for length in lengths]
    pairs = defaultdict(dict)
    t_range = [t for t in range(-y, y + 1) if t]
    for x in product(*(range(n) for n in den)):
        bins = {t: tuple((t * a % n) // y for a, n in zip(x, den)) for t in t_range}
        for a, b in product(t_range, repeat=2):
            c = pairs[bins[a], bins[b]]
            c.setdefault((a, b), x)
    total = Counter()
    for bins, rows in pairs.items():
        s = len(rows)
        if s == 1:
            total[1] += 1
            continue
        minors = [(det(v, w), v, w) for v, w in combinations(rows, 2)]
        A, v, w = max(minors, key=lambda z: abs(z[0]))
        if not A:
            total[1] += 1
            continue
        D = gcd(*(a for a, _, _ in minors))
        assert D * s <= 24 * abs(A)
        k = gcd(*(r[0] for r in rows)) * gcd(*(r[1] for r in rows))
        assert D % k == 0
        rank = 2
        for j, n in enumerate(den):
            length = lengths[j]
            xi = [F(2 * z[j] + 1, 2 * length) for z in bins]
            lifts = {}
            for t, x in rows.items():
                a, b = t
                l = a * (b * x[j] // n) - b * (a * x[j] // n)
                lifts[t] = l
                assert abs(b * xi[0] - a * xi[1] - l) * length <= y
            beta = [F(v[i] * lifts[w] - w[i] * lifts[v], A) for i in range(2)]
            if any(b * beta[0] - a * beta[1] != l for (a, b), l in lifts.items()):
                rank = 3
                assert s * k * length <= 192 * y**3
                continue
            assert all(D % val.denominator == 0 for val in beta)
            assert (
                max(abs(p - q) for p, q in zip(xi, beta)) * abs(A) * length <= 2 * y * y
            )
            for (a, b), x in rows.items():
                q = D * gcd(a, b)
                approx = (a * x[j] // n + beta[0]) / a
                assert approx == (b * x[j] // n + beta[1]) / b
                assert q % approx.denominator == 0
                err = abs(F(x[j], n) - approx) * length
                assert max(abs(a), abs(b)) * err <= F(1, 2) + F(2 * y * y, abs(A))
                total["reconstructions"] += 1
        total[rank] += 1
    return total


if __name__ == "__main__":
    rows = Counter()
    for y, sizes in ((3, (11,)), (6, (23,)), (8, (29,)), (10, (51,)), (4, (13, 15))):
        rows.update(incidence(y, sizes))
    print(rows[1], "parallel,", rows[2], "rank two,", rows[3], "rank three groups")
    print(rows["reconstructions"], "exact coordinate reconstructions")
