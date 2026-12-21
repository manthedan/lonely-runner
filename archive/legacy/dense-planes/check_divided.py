"""Rational normalization and the cross-ratio height and kernel identities."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm


def minors(a, b):
    return tuple(a[i] * b[j] - a[j] * b[i] for i, j in [(1, 2), (2, 0), (0, 1)])


def normalize(r):
    mul = lcm(*(gcd(s.denominator, t.denominator) for s, t in combinations(r, 2)))
    r1 = [s * mul for s in r]
    div = lcm(*(gcd(s.numerator, t.numerator) for s, t in combinations(r1, 2)))
    return [s / div for s in r1], mul, div


def primitive(r):
    d = lcm(*(s.denominator for s in r))
    a = [int(s * d) for s in r]
    g = gcd(*a)
    return tuple(t // g for t in a)


def check_normalization():
    count = both = merged = 0
    A = sorted({Fraction(i, j) for i, j in product(range(1, 11), range(1, 9))})
    for r in combinations(A, 3):
        s, m, d = normalize(r)
        assert all(
            gcd(u.numerator, v.numerator) == 1
            and gcd(u.denominator, v.denominator) == 1
            for u, v in combinations(s, 2)
        )
        X = tuple(u.numerator for u in s)
        L = tuple(u.denominator for u in s)
        assert primitive(r) == tuple(
            X[i] * L[(i + 1) % 3] * L[(i + 2) % 3] for i in range(3)
        )
        count += 1
        both += m > 1 and d > 1
        t = [Fraction(2, 3), Fraction(-1, 8), Fraction(1, 5)]
        C = primitive(minors(s, t))
        assert all(c % u == 0 for c, u in zip(C, L))
        M = tuple(lcm(j, k.denominator) for j, k in zip(L, t))
        assert all(c % u == 0 for c, u in zip(C, M))
        P = tuple(int(a * u) for a, u in zip(s, M))
        Q = tuple(int(b * u) for b, u in zip(t, M))
        assert all(x % gcd(p, q) == 0 for x, p, q in zip(X, P, Q))
        assert primitive(minors(P, Q)) == tuple(c // m_i for c, m_i in zip(C, M))
        merged += all(j < k for j, k in zip(L, M))
    print(
        "rational triples, both normalizations, all three denominators enlarged",
        count,
        both,
        merged,
    )


def check_affine():
    pairs = [(1, 0), (0, 1), (1, 1), (-1, 2), (3, -5)]
    mat = ordered = 0
    for A, B, C, D in product(range(-4, 5), repeat=4):
        if gcd(C, D) != 1 or A * D == B * C:
            continue
        E = tuple(C * u + D * v for u, v in pairs)
        F = tuple(A * u + B * v for u, v in pairs)
        if 0 in E or 0 in F:
            continue
        mat += 1
        g = 6
        scalars = [1, 2, 3, 2, 1]
        X = [Fraction(a * f, g * e) for a, e, f in zip(scalars, E, F)]
        assert all(
            (x.denominator * a * (A * D - B * C)) % e == 0
            for a, x, e in zip(scalars, X, E)
        )
        for i, j in combinations(range(len(pairs)), 2):
            u, v = pairs[i]
            w, t = pairs[j]
            assert (u * t - v * w) % gcd(E[i], E[j]) == 0
        for ids in combinations(range(len(pairs)), 3):
            u, v = zip(*(pairs[i] for i in ids))
            h = minors(u, v)
            L = [Fraction(E[i] * n, scalars[i]) for i, n in zip(ids, h)]
            assert sum(c * scalars[i] for i, c in zip(ids, L)) == 0
            assert sum(c * X[i] for i, c in zip(ids, L)) == 0
            ordered += 1
    print("linear fractional maps, triples", mat, ordered)


def check_model():
    n = energy = triples = 0
    for I, J in ((3, 4), (5, 5), (8, 4), (4, 9)):
        M = (I * J) ** 10
        Q = lcm(*range(1, J + 1))
        labels = {
            (i, j): Q * (M + i) // j
            for i, j in product(range(1, I + 1), range(1, J + 1))
        }
        values = set(labels.values())
        assert len(values) == I * J
        for t in combinations(labels, 3):
            i, j = zip(*t)
            if len(set(i)) < 3:
                continue
            x, y, z = (labels[p] for p in t)
            assert x // gcd(x, y, z) > (I * J) ** 2
            A = tuple(j[k] * (i[(k + 1) % 3] - i[(k + 2) % 3]) for k in range(3))
            assert max(map(abs, A)) <= I * J
            assert sum(a * labels[p] for a, p in zip(A, t)) == 0
            triples += 1
        sums = {}
        for p, q in product(labels, repeat=2):
            total = labels[p] + labels[q]
            recsum = Fraction(1, p[1]) + Fraction(1, q[1])
            a, b = recsum.numerator, recsum.denominator
            assert (a * p[1] - b) * (a * q[1] - b) == b * b
            if total in sums:
                value, mult = sums[total]
                assert value == recsum
                sums[total] = (value, mult + 1)
            else:
                sums[total] = (recsum, 1)
            n += 1
        energy += sum(mult * mult for _, mult in sums.values())
    print("divided pairs, additive equalities, independent triples", n, energy, triples)


if __name__ == "__main__":
    check_normalization()
    check_affine()
    check_model()
