"""Exact finite checks for the lattice and matrix identities."""

from fractions import Fraction as F
from itertools import permutations, product
from random import Random


def eye(r):
    return [[int(i == j) for j in range(r)] for i in range(r)]


def row(v, a):
    return [sum(x * y for x, y in zip(v, c)) for c in zip(*a)]


def mm(a, b):
    return [row(v, b) for v in a]


def first(r, s):
    a = eye(r)
    a[0][0] = s
    return a


def scale(a, s):
    return [[s * x for x in v] for v in a]


def action(r, t):
    return scale(first(r, t**r), F(1, t))


def sl(r, rng):
    a, b = eye(r), eye(r)
    for _ in range(4 * r):
        i, j = rng.sample(range(r), 2)
        s = rng.choice((-2, -1, 1, 2))
        for k in range(r):
            a[i][k] += s * a[j][k]
            b[k][j] -= s * b[k][i]
    assert mm(a, b) == mm(b, a) == eye(r)
    return a, b


def rank_mod(a, p):
    b = [v[:] for v in a]
    r = 0
    for j in range(len(b[0])):
        i = next((i for i in range(r, len(b)) if b[i][j] % p), None)
        if i is None:
            continue
        b[i], b[r] = b[r], b[i]
        inv = pow(b[r][j], -1, p)
        for i in range(r + 1, len(b)):
            m = b[i][j] * inv
            b[i] = [(x - m * y) % p for x, y in zip(b[i], b[r])]
        r += 1
    return r


def modules(rng):
    rows = cases = 0
    for r in range(2, 7):
        for t in (F(1, 2), F(2, 3), F(4, 3), F(3, 5), F(6)):
            q = t**r
            g, g_inv = sl(r, rng)
            h, h_inv = sl(r, rng)
            # C^T is the row basis of the preimage of integral rows.
            ct = mm(mm(h, first(r, 1 / q)), g_inv)
            assert mm(mm(ct, g), first(r, q)) == h
            assert mm(scale(ct, t), mm(g, action(r, t))) == h
            ct_inv = mm(mm(g, first(r, q)), h_inv)
            assert mm(ct, ct_inv) == eye(r)
            cases += 1
            for v in product((-1, 0, 1), repeat=r):
                physical = row(v, g)[0]
                coords = row(v, ct_inv)
                assert all(x.denominator == 1 for x in coords) == (
                    (q * physical).denominator == 1
                )
                rows += 1
    print("Module changes and tested rows", cases, rows)


def translated_matrices(rng):
    matrices = fibers = 0
    primes = (2, 3, 5, 7, 11, 13, 17)
    for r in range(2, 7):
        for _ in range(4):
            h0, inv0 = sl(r, rng)
            for p, q in permutations(primes, 2):
                h, _ = sl(r, rng)
                b = mm(mm(h, first(r, F(p, q) ** r)), inv0)
                cleared = scale(b, q**r)
                assert all(x.denominator == 1 for v in cleared for x in v)
                assert rank_mod([[int(x) for x in v] for v in cleared], p) == r - 1
                # Both expressions for the ordinary rows in a fiber.
                lhs = scale(mm(b, mm(h0, action(r, F(q)))), q)
                rhs = scale(mm(h, action(r, F(p))), p)
                assert lhs == rhs == mm(h, first(r, p**r))
                matrices += 1
                fibers += r
    print("Rational matrices and translated rows", matrices, fibers)


def rank_defects():
    # Multiplication in orders of quadratic fields modulo inert primes.
    cases = 0
    for p in (3, 5, 7, 11, 13):
        residues = {x**2 % p for x in range(p)}
        for d in set(range(p)) - residues:
            for a, b in product(range(p), repeat=2):
                for k in range(1, 4):
                    block = [[a, b * d], [b, a]]
                    mat = [
                        [block[i % 2][j % 2] * (i // 2 == j // 2) for j in range(2 * k)]
                        for i in range(2 * k)
                    ]
                    assert rank_mod(mat, p) == 2 * k * bool(a or b)
                    cases += 1
    print("Inert-prime rank defects", cases)


def shears(rng):
    rows = differences = 0
    for r in range(2, 7):
        for k in range(1, 10):
            modulus = 2**k
            g, _ = sl(r, rng)
            base = mm(g, action(r, F(modulus)))
            outputs = []
            for _ in range(12):
                h = eye(r)
                for i in range(1, r):
                    h[i][0] = F(rng.randint(-100, 100), modulus)
                moved = scale(mm(mm(g, h), action(r, F(modulus))), modulus)
                for i in range(r):
                    assert moved[i][1:] == g[i][1:]
                    assert moved[i][0].denominator == 1
                    assert (moved[i][0] - modulus * base[i][0]) % (
                        modulus ** (r - 1)
                    ) == 0
                    rows += 1
                outputs.append(moved)
            for i, j in permutations(range(len(outputs)), 2):
                for v, w in zip(outputs[i], outputs[j]):
                    assert (v[0] - w[0]) % (modulus ** (r - 1)) == 0
                    differences += 1
    print("Rescaled shear rows and differences", rows, differences)


def collisions():
    tests = overlaps = 0
    for n in range(1, 10):
        subsets = [{j for j in range(n) if mask & (1 << j)} for mask in range(1 << n)]
        for s in subsets:
            for d in range(1, n + 1):
                shifts = range(0, n, d)
                rows = [x + t for x in s for t in shifts]
                collisions = sum(
                    x + i == y + j
                    for x in s
                    for y in s
                    if x != y
                    for i in shifts
                    for j in shifts
                    if i < j
                )
                assert collisions >= len(rows) - len(set(rows))
                assert collisions <= len(shifts) ** 2 * sum(
                    x != y and (x - y) % d == 0 for x in s for y in s
                )
                overlaps += collisions
                tests += 1
    print("Translated sets and ordered-shift coincidences", tests, overlaps)


def main():
    rng = Random(20261219)
    modules(rng)
    translated_matrices(rng)
    rank_defects()
    shears(rng)
    collisions()


if __name__ == "__main__":
    main()
