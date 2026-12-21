"""Finite tests of subset matchings, prime changes of basis, and the row estimate."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, prod


def check_subset_matrix():
    n, size = 12, 6
    sets = [sum(1 << i for i in c) for c in combinations(range(n), size)]
    rows = signs = clipped = 0
    for width in (2, 4, 6):
        count = n // width
        low = (1 << width) - 1
        edges = [low << (i * width) for i in range(count)]
        half = width // 2
        choices = {s: [e for e in edges if (s & e).bit_count() == half] for s in sets}
        matrix = []
        weights = [(-1) ** i * (i + 1) for i in range(count)]
        retained = [0] * count
        for s, chosen in choices.items():
            rows += 1
            for e in chosen:
                assert choices[s ^ e] == chosen
                if len(chosen) > 2:
                    clipped += 1
                    continue
                j = edges.index(e)
                retained[j] += 1
                matrix.append((s, s ^ e, weights[j]))
        assert min(retained) > 0 and len(set(retained)) == 1
        assert len(sets) == comb(n, size)
        for e in edges:
            assert sum(e in u for u in choices.values()) == (
                comb(width, half) * comb(n - width, size - half)
            )
        for neg in range(1 << n):
            value = {s: 1 - 2 * ((neg & s).bit_count() % 2) for s in sets + edges}
            form = sum(w * value[s] * value[t] for s, t, w in matrix)
            poly = sum(w * value[e] for w, e in zip(weights, edges))
            assert form == retained[0] * poly
            signs += 1
    print(f"Subset rows {rows}, clipped entries {clipped}, sign tests {signs}")


def matmul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def shear(n, i, j, x):
    a = eye(n)
    a[i][j] = x
    return a


def image(a, v):
    return tuple(sum(x * y for x, y in zip(row, v)) for row in a)


def determinant(a):
    if len(a) == 1:
        return a[0][0]
    return sum(
        (-1) ** j * x * determinant([row[:j] + row[j + 1 :] for row in a[1:]])
        for j, x in enumerate(a[0])
    )


def check_frames():
    basis = column_tests = match_tests = row_tests = 0
    m = 7
    for dim, offsets, p in product((2, 3), (0, 1), (2, 3, 5)):
        n = dim + offsets
        z = dim - 1
        delta = matmul(shear(n, z, 0, -1), shear(n, 0, n - 1, 2))
        gamma = matmul(shear(n, z, 0, 2), shear(n, 0, n - 1, -1))
        inv = matmul(shear(n, 0, n - 1, 1), shear(n, z, 0, -2))
        assert matmul(gamma, inv) == eye(n)
        frames = []
        for e in (0, 2, 10):
            for const_only in range(offsets + 1):
                v = [j + 1 for j in range(z)] + [0] + [1] * offsets
                if const_only:
                    for j in range(z):
                        v[j] *= p
                b = p**e
                labels = [b * x for x in v]
                cols = [
                    q + (1,) * offsets
                    for q in product((-1, 0, 1), repeat=dim)
                    if offsets or any(q)
                ]
                seen = {q: set() for q in cols}
                for u in range(p):
                    a = m * ((u * pow(m, -1, p)) % p)
                    h = eye(n)
                    h[z] = [-a * x for x in v]
                    h[z][z] = p
                    c = matmul(inv, matmul(h, delta))
                    # The top d rows do not change. The vertical row of the
                    # target multiplied by C is p times the old one.
                    t = Fraction(13, 23)
                    new = p * t + Fraction(a, b)
                    src = eye(n)
                    trg = eye(n)
                    src[z] = [x + y * t for x, y in zip(src[z], labels)]
                    trg[z] = [x + y * new for x, y in zip(trg[z], labels)]
                    src = matmul(src, delta)
                    trg = matmul(matmul(trg, gamma), c)
                    for i in range(n):
                        assert trg[i] == [x * (p if i == z else 1) for x in src[i]]
                    assert determinant(c) == p
                    level = matmul(gamma, c)
                    for i in range(n):
                        for j in range(n):
                            f = pow(p, -1, m) if i == z else 1
                            assert (f * level[i][j] - delta[i][j]) % m == 0
                    basis += 1
                    for q in cols:
                        w = image(c, q)
                        original = image(gamma, w)
                        den = sum(x * y for x, y in zip(original, v))
                        assert (original[z] + a * den) % p == 0
                        column_tests += 1
                        if den % p:
                            assert w not in seen[q]
                            seen[q].add(w)
                            match_tests += 1
                    if e == 0:
                        frames.append(c)
        for c in frames:
            rows = cnt = 0
            for r in product(range(p), repeat=n):
                if not any(r[:dim]):
                    continue
                rows += 1
                cnt += all(x % p == 0 for x in image(list(zip(*c)), r))
            assert rows == (p**dim - 1) * p**offsets and cnt == p - 1
            row_tests += rows
    print(
        f"Prime bases {basis}, columns {column_tests}, matches {match_tests}, rows {row_tests}"
    )


def check_cauchy():
    cases = cubes = collisions = 0
    for p in (3, 5, 7):
        vec = list(product(range(p), repeat=2))
        for seed in (3, 5, 11):
            weight = {
                (x, y): 1 - 2 * ((x * y * seed + y + seed * x) % p % 2) for x, y in vec
            }
            cubes_by_sign = []
            for g in product((-1, 1), repeat=p):
                # The other factors may adapt to the distinguished one.
                left = sum(
                    weight[x, y] * g[x] * g[(y + seed) % p] * g[(x + y + seed) % p]
                    for x, y in vec
                )
                rhs = 0
                for (x, y), (h, k) in product(vec, repeat=2):
                    points = [(x, y), (x + h, y), (x + k, y - k), (x + h + k, y - k)]
                    rhs += prod(weight[a % p, b % p] * g[a % p] for a, b in points)
                    cubes += 1
                # (11) after clearing the uniform denominators.
                assert left**4 <= rhs * p**4
                cubes_by_sign.append(rhs)
                cases += 1
            diagonal = sum(len({0, h, k, (h + k) % p}) < 4 for h, k in vec)
            collisions += diagonal
            assert 0 <= sum(cubes_by_sign) <= 2**p * p**2 * diagonal
            assert diagonal <= 6 * p
    print(
        f"Adaptive sign tests {cases}, cubes {cubes}, exceptional shifts {collisions}"
    )


if __name__ == "__main__":
    check_subset_matrix()
    check_frames()
    check_cauchy()
