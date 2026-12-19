"""Exact proof check for the integer inequalities and polynomial prices."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import comb, prod
from pathlib import Path

K = 11
scale = 10_000_000


def tuples(n):
    return [a for j in range(n + 1) for a in combinations_with_replacement(range(4), j)]


A = [a for a in tuples(3) if len(a) < 3 or a[0] < 2]
E = [a for a in tuples(2) if len(a) < 2 or a[0] < 2 <= a[1]]
D = tuples(1)
pure = {a for a in A if len(a) == 3 and a[-1] < 2}
assert (len(A), len(E), len(D), len(pure)) == (31, 9, 5, 4)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def factorial(z, a):
    return prod(z[i] - a[:j].count(i) for j, i in enumerate(a))


def convolve(*terms):
    val = [1]
    for u in terms:
        out = [0] * (len(val) + len(u) - 1)
        for i, x in enumerate(val):
            for j, y in enumerate(u):
                out[i + j] += x * y
        val = out
    return val


def small(z, b):
    flags = [max(b, int(z[1] + z[3] == 0)), b, b * z[3]]
    return [factorial(z, a) for a in A] + flags + [factorial(z, a) for a in E + D]


@lru_cache(None)
def weight(j, r, h):
    # Coefficient of T^h in 4(K)_3 (K+T)_j (K+T)^r / (K)_j.
    val = convolve(*([(K - i, 1) for i in range(j)] + [(K, 1)] * r))
    return 4 * prod(K - i for i in range(j, 3)) * (val[h] if h < len(val) else 0)


def large(z, h, take):
    v = [
        0 if h == 3 and a in pure else factorial(z, a) * weight(len(a), 0, h) for a in A
    ]
    x = take * z[0]
    flag = (x * (x - 1) * weight(2, 0, h) + x * weight(1, 0, h)) // 4
    cross = (x * (x - 1) * weight(3, 0, h) + x * weight(2, 0, h)) * z[3] // 4
    v.extend([flag, flag, cross])
    v.extend(factorial(z, a) * weight(len(a), 1, h) for a in E)
    v.extend(factorial(z, a) * weight(len(a), 2, h) for a in D)
    return v


def vectors():
    out = []
    for z in product(range(K + 1), repeat=4):
        if sum(z) < K:
            x, g, u, w = z
            if g + w == 0 and x + u < 2:
                continue
            h = x * x // 4
            for b in sorted({0, h, min(1, h)}):
                out.append(small(z, b))
    ns = len(out)
    for z in product(range(K + 1), repeat=4):
        if sum(z) == K:
            for h in range(4):
                for take in range(2):
                    out.append(large(z, h, take))
    print("Small and extrapolated forms", ns, len(out) - ns)
    return out


def check_values(a, vec):
    assert len(a) == 48 and max(map(abs, a)) <= 7 * scale
    assert a[31] >= 0 and min(a[43:]) >= 0
    # Nonnegative coefficients in the union and common tests.
    l, b, c, d = [a[j] for j in [15, 16, 19, 25]]
    assert min(l, b - 3 * l, c - 2 * b + 3 * l, d - c + b - l) >= 0
    for row in vec:
        x, y, z = (
            dot(a[:34], row[:34]),
            dot(a[34:43], row[34:43]),
            dot(a[43:], row[43:]),
        )
        assert x >= 0 and z >= 0 and 4 * x * z >= y * y


def check_prices(a, box, alpha):
    # Form the expectation polynomial in the four means.
    terms = {}

    def add(t, c):
        t = tuple(sorted(t))
        terms[t] = terms.get(t, 0) + F(c)

    for t, c in zip(A, a[:31], strict=True):
        add(t, c)
    add((), F(a[31], 18))
    add((0, 0), F((alpha - 1) * a[31], 12) + F(alpha * a[32], 8))
    add((0, 0, 3), F(alpha * a[33], 8))
    d = (0, 0, F(1, 6), 1)
    for t, c in zip(E, a[34:43], strict=True):
        add(t, c * sum(d[i] for i in t))
    for t, c in zip(D, a[43:], strict=True):
        for i in [2, 3]:
            add(t + (i,), c * d[i] ** 2 * F(9, 8))
        if t:
            add(t, c * d[t[0]] ** 2)
    # q=(q0+q1*Y)/(96*(1+Y)), g=(g0+g1*X)/(96*(1+X)).
    g0, g1, q0, q1 = box
    coeff = ((q0, q1), (g0, g1), (64 - q0, 64 - q1), (160 - g0, 160 - g1))
    mat = [F(0)] * 16
    for t, c in terms.items():
        c /= 96 ** len(t)

        def axis(parity, t=t):
            factors = [coeff[i] for i in t if i % 2 == parity]
            return convolve(*(factors + [(1, 1)] * (3 - len(factors))))

        for j, (b, e) in enumerate(product(axis(1), axis(0))):
            mat[j] += c * b * e
    return max(
        v / (comb(3, j // 4) * comb(3, j % 4) * scale) for j, v in enumerate(mat)
    )


def main():
    vec = vectors()
    boxes = Path(__file__).with_name("patterns.txt").read_text().splitlines()
    cells = set()
    costs = []
    for row in boxes:
        g0, g1, q0, q1, *a = map(int, row.split())
        assert 0 <= g0 < g1 <= 160 and 0 <= q0 < q1 <= 64
        cells.update(product(range(g0, g1), range(q0, q1)))
        check_values(a, vec)
        for alpha in (0, 1):
            costs.append(check_prices(a, (g0, g1, q0, q1), alpha))
    print(
        "Boxes, covered cells, PSD tests", len(boxes), len(cells), len(boxes) * len(vec)
    )
    assert len(cells) == 160 * 64
    print("Maximum price coefficient", max(costs))
    assert max(costs) < -F(1, 10000)


if __name__ == "__main__":
    main()
