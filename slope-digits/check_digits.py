"""Finite parameter and quadratic-form checks for short structural steps."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, gcd

if not __debug__:
    raise RuntimeError("enable assertions")


def ranges():
    # Endpoints include ties only as limits of strict comparisons.
    for beta in (Q(5, 7), Q(6, 7), Q(1)):
        assert min(2 + beta / 2, 3 - 2 * beta / 3) <= Q(17, 7)
        for d in (2, 3):
            if (d == 2 and beta > Q(6, 7)) or (d == 3 and beta < Q(6, 7)):
                continue
            assert 2 * beta + d * (1 - beta + Q(1, 16)) < Q(17, 7)

    k, n = 8, 24
    t, mu = Q(7, 1000), Q(27, 10)
    eta = Q(694, 100000)
    assert Q(10477, 1510477) < eta < t
    assert 1 / t - 135 > 7
    A, B = comb(n + k, k), comb(n + k + 1, k)
    s = sum(i * comb(i + k - 1, k - 1) for i in range(n + 1))
    r = s + (n + 1) * comb(n + k, k - 1)
    assert (s + r) * (k + 1) == A * k * (2 * n + k + 1)
    assert A + B + t * (s + r) < mu * A
    assert 5 + 4 * t < 2 * mu
    L = Q(185, 1000)
    assert 2 + 7 * eta < mu
    assert 3 + 10 * eta - mu < 2 * L
    label = 5 * L - 8 * t + 4 * eta
    pair = 1 + 4 * L - 6 * t + 4 * eta
    final = 4 + 4 * eta - 6 * k * t - mu
    assert label < Q(897, 1000) < 1 - eta and pair < 2 and final < 1
    print("block widths, total monomial degree", A, B, s + r)
    print("label, pair, final exponents", label, pair, final)


def cubic():
    systems = zeros = triples = 0
    for p, e in ((2, 2), (2, 3), (2, 4), (3, 2), (5, 1), (7, 1)):
        m = p**e
        n = p ** ((e + 2) // 3)
        for a, b, c, d in product(range(m), repeat=4):
            if gcd(a, b, c, d, p) != 1:
                continue
            roots = {
                x % n for x in range(m) if (((a * x + b) * x + c) * x + d) % m == 0
            }
            assert len(roots) <= 3
            systems += 1
            zeros += len(roots)
            triples += len(roots) == 3
    assert triples > 0
    print("cubics, occupied classes, three-class cases", systems, zeros, triples)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def combine(a, x, b, y):
    return tuple(a * u + b * v for u, v in zip(x, y))


def rank():
    forms = residuals = labels = steps = 0
    w, v = 12, 5
    for k in (3, 5, 8):
        unit = [tuple(int(i == j) for j in range(k + 1)) for i in range(k + 1)]
        for seed in range(1, 10):
            D = seed + 1
            q = (1,) + tuple((i + seed) % 7 - 3 for i in range(k))
            a = tuple((i + 2 * seed) % 5 for i in range(k + 1))
            b = tuple((i * i + seed) % 4 for i in range(k + 1))
            z = combine(v, a, w, b)
            for l in (
                (1,) + (0,) * k,
                tuple((3 * i + seed) % 5 - 1 for i in range(k + 1)),
            ):

                def A(x, y, D=D, q=q, a=a, l=l):
                    return D * (
                        dot(q, x) * dot(a, y) + dot(q, y) * dot(a, x)
                    ) + 2 * w * dot(l, x) * dot(l, y)

                def B(x, y, D=D, q=q, b=b, l=l):
                    return D * (
                        dot(q, x) * dot(b, y) + dot(q, y) * dot(b, x)
                    ) - 2 * v * dot(l, x) * dot(l, y)

                def wedge(x, y, q=q, l=l):
                    return dot(q, x) * dot(l, y) - dot(q, y) * dot(l, x)

                pairs = list(combinations(unit, 2))
                vectors = [combine(dot(q, x), y, -dot(q, y), x) for x, y in pairs]
                for i, x in enumerate(vectors):
                    for j, y in enumerate(vectors):
                        assert A(x, y) == 2 * w * wedge(*pairs[i]) * wedge(*pairs[j])
                        assert v * A(x, y) + w * B(x, y) == 0
                        residuals += 1

                for shift in range(5):
                    X = (1,) + tuple((i + shift) % 4 for i in range(k))
                    for i, j in combinations(unit[1:], 2):
                        x0, x1, x2 = wedge(i, j), -wedge(X, j), wedge(X, i)
                        u = combine(x0, X, 1, combine(x1, i, x2, j))
                        assert dot(q, u) == dot(l, u) == 0
                        U, V = A(u, unit[0]), B(u, unit[0])
                        assert v * U + w * V == D * (
                            x0 * dot(z, X) + x1 * dot(z, i) + x2 * dot(z, j)
                        )
                        assert A(u, X) == U * dot(q, X)
                        assert B(u, X) == V * dot(q, X)
                        if x0:
                            labels += 1
                        elif U or V:
                            steps += 1
                forms += 1
    assert steps and labels
    print(
        "forms, kernel entries, labels, step equations", forms, residuals, labels, steps
    )


def distributions():
    systems = tested = 0
    for n in range(1, 19):
        for a, b, c in product(range(1, 7), repeat=3):
            if gcd(n, a, b, c) != 1:
                continue
            orders = [n // gcd(n, i) for i in (a, b, c)]
            if max(orders) > 8:
                continue
            frequencies = [0] * n
            for x, y, z in product(range(8), repeat=3):
                frequencies[(a * x + b * y + c * z) % n] += 1
            assert max(frequencies) * n <= 8**3 * 2**3
            systems += 1
            tested += n
    print("primitive residue systems, classes", systems, tested)


if __name__ == "__main__":
    ranges()
    cubic()
    rank()
    distributions()
