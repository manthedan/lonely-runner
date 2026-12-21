"""Exact checks for the reduction of dimension and descending-column test."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd
from random import Random


def dilate(values, v, T):
    return {z + j * v for z in values for j in range(-T, T + 1)}


def greedy():
    tests = grow = stop = 0
    for threshold in (2, 3):
        # X = threshold**4, q = threshold**2
        q = threshold**2
        for length in range(3):
            for labels in combinations((1, 2, 4, 5, 7, 11, 23, 31), length):
                small = large = {0}
                for label in labels:
                    small = dilate(small, label, q)
                    large = dilate(large, label, 2 * q)
                assert {x - y for x, y in product(small, repeat=2)} == large
                for h in range(-14, 15):
                    tests += 1
                    extended = dilate(small, h, q)
                    if len(extended) > threshold * len(small):
                        grow += 1
                        continue
                    stop += 1
                    assert any(e * h in large for e in range(1, threshold + 1))
    return tests, grow, stop


def quotient():
    # b=(u,v,u+v). Project orthogonally off h=(-1,-1,1),
    # with the remaining coordinates in the projected e1,e2 basis.
    h = (-1, -1, 1)
    basis = ((1, 0, 0), (0, 1, 0))

    def dot(a, b):
        return sum(x * y for x, y in zip(a, b, strict=True))

    def project(w):
        return tuple(x - Fraction(dot(h, w) * y, 3) for x, y in zip(w, h, strict=True))

    w, z = map(project, basis)
    assert dot(h, h) * (dot(w, w) * dot(z, z) - dot(w, z) ** 2) == 1
    tests = coordinates = lifts = 0
    for T in range(1, 5):
        cube = list(product(range(-T, T + 1), repeat=3))
        for x in cube:
            y = project(x)
            a, b = x[0] + x[2], x[1] + x[2]
            assert y == tuple(a * w[j] + b * z[j] for j in range(3))
            coordinates += 1
        for u, v in product(range(2, 9), repeat=2):
            b = u, v, u + v
            original = {dot(b, row) for row in cube}
            assert original == {u * (x + z) + v * (y + z) for x, y, z in cube}
            ker1 = sum(dot(b, row) == 0 for row in cube)
            ker2 = sum(
                dot(b, row) == 0 for row in product(range(-2 * T, 2 * T + 1), repeat=3)
            )
            assert len(original) * ker1 <= (4 * T + 1) ** 3
            assert len(original) * ker2 >= len(cube)
            tests += 1
        # A tilted basis on the same quotient, with nontrivial index.
        for i, j in product(range(1, 5), repeat=2):
            new1 = tuple(i * w[t] + z[t] for t in range(3))
            new2 = tuple(-w[t] + j * z[t] for t in range(3))
            index = i * j + 1
            for a, b in product(range(-T, T + 1), repeat=2):
                num1, num2 = j * a + b, i * b - a
                assert all(
                    num1 * new1[t] + num2 * new2[t] == index * (a * w[t] + b * z[t])
                    for t in range(3)
                )
                lifts += 1
    return tests, coordinates, lifts


def det(rows):
    # Fraction-free elimination on a full square matrix.
    if not rows:
        return 1
    n = len(rows)
    a = [list(row) for row in rows]
    sign = last = 1
    for k in range(n - 1):
        pivot = next((t for t in range(k, n) if a[t][k]), None)
        if pivot is None:
            return 0
        if k != pivot:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        for t in range(k + 1, n):
            for j in range(k + 1, n):
                z = a[k][k] * a[t][j] - a[t][k] * a[k][j]
                assert z % last == 0
                a[t][j] = z // last
        last = a[k][k]
    return sign * a[-1][-1]


def determinant_test(rows, K, x, y):
    pivots = []
    chosen = []
    b_positions = []
    delta = 1

    def minor(indices, cols):
        return det([[col[t] for col in cols] for t in indices])

    for k in range(K, -1, -1):
        for j in range(-int(k < K), 3):
            # j = -1 is the b column, first at every level below K.
            candidate = [
                c**k * (b if j == -1 else digits[j]) for c, b, digits, _ in rows
            ]
            for t in range(len(rows)):
                if t not in pivots and (
                    new := minor([*pivots, t], [*chosen, candidate])
                ):
                    pivots.append(t)
                    delta = new
                    if j == -1:
                        b_positions.append((len(chosen), k))
                    chosen.append(candidate)
                    break
            else:
                if j == -1:
                    for c, b, _, _ in rows:
                        assert delta % (abs(c) // gcd(c, b)) == 0
                    return False
    assert len(b_positions) == K
    target = delta
    for pos, k in reversed(b_positions):
        chosen[pos] = [c**k * (y * b + c * z) for c, b, _, z in rows]
        assert all(entry % x == 0 for entry in chosen[pos])
        target *= y
        assert minor(pivots, chosen) == target
    assert delta % (x // gcd(x, y)) ** K == 0
    return True


def matrix_cases():
    rng = Random(22343)
    kept = skipped = 0
    for K in (1, 2, 3):
        for x, y in ((11, 13), (30, 21), (36, 20), (21, 14)):
            g = gcd(x, y)
            for mode in range(4):
                for _ in range(3):
                    rows = []
                    while len(rows) < 20:
                        c = rng.choice([-1, 1]) * (len(rows) + 1)
                        u, v = rng.randrange(-3, 4), rng.randrange(-3, 4)
                        if mode >= 2:
                            u = v
                        # z=(u+3v+30)g/2 with rational generators.
                        if (u + 3 * v) % 2:
                            continue
                        z = (u + 3 * v + 30) * g // 2
                        base = -(z // g) * pow(y // g, -1, x // g)
                        if mode % 2 == 0:
                            b = c * base + (x // g) * rng.randrange(-8, 9)
                        else:
                            b = c * base
                        if not b or not b * y + c * z:
                            continue
                        assert (b * y + c * z) % x == 0
                        rows.append((c, b, (u, v, 1), z))
                    result = determinant_test(rows, K, x, y)
                    if mode % 2:
                        assert not result
                    if result:
                        kept += 1
                    else:
                        skipped += 1
    assert kept and skipped
    return kept, skipped


def margins():
    # K>=200. Bound K+1<=2K, kappa<=10^-10/K^2,
    # beta*i<=kappa and beta*i*r<=400*kappa.
    cost = Fraction(2 * 60 + 200 * 2 * (2 * 401 + 1), 10**10)
    assert cost < Fraction(1, 10**4)
    n = 0
    for K, i, extra in product((201, 502, 10007), (1, 2, 10, 10**6), (1, 2, 10**4)):
        kappa = Fraction(1, 10**10 * K * K)
        beta = kappa / (i * i * extra)
        r = 200 * (i + kappa / (beta * i))
        theta = 1 + 40 * beta * i + 20 * kappa / i
        upper = (K + 1) * theta + (K + 1) * ((r + 1) * (K + 1) + K) * 200 * beta * i
        assert upper < K + 1 + cost
        n += 1
    return n, cost


if __name__ == "__main__":
    print("Growth tests, extensions, stops:", *greedy())
    print("Kernel counts, quotient coordinates, tilted lifts:", *quotient())
    print("Determinants with all b, skipped b:", *matrix_cases())
    print("Endpoint cases, excess bound:", *margins())
