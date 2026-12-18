"""Exact checks for the three-direction inequality. Python 3.10 or later."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, prod

TRIPLES = ((0, 1, 2), (1, 2, 0), (2, 0, 1))


def difference(m):
    """Nonzero terms of the forward difference of multi-order m at zero."""
    for a in product(*(range(b + 1) for b in m)):
        weight = prod(comb(b, c) for b, c in zip(m, a, strict=True))
        yield a, weight * (-1) ** (sum(m) - sum(a))


def ratio():
    """Bidegree (5,5) on [1/5,2/3] times [0,3/4]."""

    def f(a, b, c, d):
        if a + b == 0 or c + d == 0:
            return 0
        x = Fraction(3 * a + 10 * b, 15 * (a + b))
        y = Fraction(3 * d, 4 * (c + d))
        p = 1 - x * y
        r = p * p * (1 - y) + x * y * (1 - y + y * y)
        return ((a + b) * (c + d)) ** 5 * (
            16 * (1 - x) ** 2 * x * (1 - y) * r - (1 - (1 - x) * y) ** 2 * p**3
        )

    coefficients = []
    for i, j in product(range(6), repeat=2):
        m = i, 5 - i, j, 5 - j
        coefficients.append(sum(k * f(*a) for a, k in difference(m)))
    print("ratio coefficients", len(coefficients), "minimum", min(coefficients))
    assert min(coefficients) > 0


def det(rows):
    if not rows:
        return 1
    return sum(
        (-1) ** i * x * det([r[:i] + r[i + 1 :] for r in rows[1:]])
        for i, x in enumerate(rows[0])
        if x
    )


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def cones():
    """Coordinates u_1,u_2,u_3,h_1,h_2,h_3. Return primitive ray generators."""
    forms = [[int(i == j) for i in range(6)] for j in range(6)]
    forms += [
        [1, 1, 1, -2, -2, -2],
        [1, -1, 0, 1, -1, 0],
        [0, 1, -1, 0, 1, -1],
        [0, 1, 3, -3, -2, 0],
    ]
    rays = set()
    for rows in combinations(forms, 5):
        v = [(-1) ** i * det([r[:i] + r[i + 1 :] for r in rows]) for i in range(6)]
        g = gcd(*v)
        if not g:
            continue
        if sum(v) < 0:
            g = -g
        w = tuple(x // g for x in v)
        if all(dot(w, r) >= 0 for r in forms):
            rays.add(w)

    def order(v):
        return -sum(dot(v, r) == 0 for r in forms), sum(v), v

    rays = sorted(rays, key=order)
    faces = [frozenset(i for i, v in enumerate(rays) if dot(v, r) == 0) for r in forms]

    def pull(face):
        first = min(face)
        if len(face) == 1:
            yield (first,)
            return
        subs = {face & f for f in faces if first not in f and face & f}
        assert subs
        for sub in sorted(subs, key=sorted):
            if not any(sub < other for other in subs):
                for cell in pull(sub):
                    yield (first,) + cell

    cells = [tuple(rays[i] for i in cell) for cell in pull(frozenset(range(len(rays))))]
    assert all(len(c) == 6 and det(c) for c in cells)
    print("rays", len(rays), "cones", len(cells))
    return cells


def parts(x, corner):
    """Degree seven. Return the constant, three emptying costs, three
    single charges and three overlap deductions in cyclic pair order.
    """
    u, h = x[:3], x[3:]
    L, H = sum(u), sum(h)
    s, t, beta = 2 * L, 2 * L * L, L - H
    z = [u[i] ** 2 if corner[i] else 0 for i in range(3)]
    mu = [z[i] if corner[i] == 2 else s * u[i] for i in range(3)]
    b = [t - mu[i] + z[i] for i in range(3)]
    q = [t - mu[i] - s * h[i] for i in range(3)]
    base = H * (prod(b) - prod(z)) - prod(h) * s * s * t
    base += sum(h[i] * b[k] * t * (s * h[j] - b[j]) for i, j, k in TRIPLES)
    base = 1000 * base - H * prod(u) * s**3
    empty = [1000 * h[i] * q[j] * q[k] * t for i, j, k in TRIPLES]
    single = [1000 * h[i] * beta * (t - mu[j] - mu[k]) * s * t for i, j, k in TRIPLES]
    pair = [1000 * beta * h[i] * h[j] * s * s * t for i, j, _ in TRIPLES]
    return [base] + empty + single + pair


def compositions(n, slots):
    if slots == 1:
        yield (n,)
        return
    for j in range(n + 1):
        for tail in compositions(n - j, slots - 1):
            yield (j,) + tail


def alternatives(subset):
    """For each filling choice, indices of terms with signs +1 and -1."""
    for flags in product((False, True), repeat=len(subset)):
        full = {i for i, flag in zip(subset, flags, strict=True) if flag}
        plus = [0] + [i + (4 if i in full else 1) for i in subset]
        minus = [i + 7 for i, j, _ in TRIPLES if i in full and j in full]
        yield plus, minus


def pressure():
    nodes = [a for k in range(8) for a in compositions(k, 6)]
    indices = {a: i for i, a in enumerate(nodes)}
    rows = [[(indices[a], k) for a, k in difference(m)] for m in compositions(7, 6)]
    bets = {(0, 1, 2): 0, (0, 1): 0, (0, 2): 0}
    cases = {S: list(alternatives(S)) for S in bets}
    print("nodes", len(nodes), "coefficients per form", len(rows))
    for cell in cones():
        points = [tuple(dot(a, v) for v in zip(*cell, strict=True)) for a in nodes]
        possible = list(bets)
        for corner in product(range(3), repeat=3):
            values = list(zip(*(parts(x, corner) for x in points), strict=True))
            for row in rows:
                terms = [sum(k * column[i] for i, k in row) for column in values]
                for S in possible.copy():
                    if any(
                        sum(terms[i] for i in pos) < sum(terms[i] for i in neg)
                        for pos, neg in cases[S]
                    ):
                        possible.remove(S)
                assert possible, (cell, corner)
        bets[possible[0]] += 1
    for S, count in bets.items():
        print("subset", tuple(i + 1 for i in S), "cones", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    ratio()
    pressure()
