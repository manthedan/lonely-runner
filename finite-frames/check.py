"""Finite arithmetic checks for the split action on lattice frames."""

from fractions import Fraction as F
from itertools import product
from math import prod


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def times(a, b):
    return [[dot(row, col) for col in zip(*b, strict=True)] for row in a]


def diagonal(vals):
    return [[v * int(i == j) for j in range(len(vals))] for i, v in enumerate(vals)]


def determinant(a):
    if len(a) == 1:
        return a[0][0]
    return sum(
        (-1) ** i * x * determinant([r[:i] + r[i + 1 :] for r in a[1:]])
        for i, x in enumerate(a[0])
    )


def examples(d):
    for s in range(1, 9):
        g, gi = diagonal([1] * d), diagonal([1] * d)
        for k in range(1, 2 * d + 2):
            i = k % d
            j = (k + 1) % d
            z = (k * s + 2 * s) % 11 - 5
            g[i] = [x + z * y for x, y in zip(g[i], g[j], strict=True)]
            for row in gi:
                row[j] -= z * row[i]
        assert times(g, gi) == diagonal([1] * d)
        assert determinant(g) == 1
        yield g, gi


def frames():
    changes = members = inside = 0
    for d in [2, 3, 4]:
        for g, gi in examples(d):
            for t in [F(2), F(3), F(5, 4), F(9, 11)]:
                q = t**d
                # Basis for Lambda(q^-1 K) in the old integer coordinates.
                c = times(diagonal([1 / q] + [1] * (d - 1)), gi)
                assert determinant(c) == 1 / q
                left = [[t * x for x in row] for row in c]
                assert determinant(left) == 1
                local = diagonal([t ** (d - 1)] + [1 / t] * (d - 1))
                transformed = times(times(c, g), diagonal([q] + [1] * (d - 1)))
                assert times(times(left, g), local) == transformed == diagonal([1] * d)
                changes += 1
                inv = times(g, diagonal([q] + [1] * (d - 1)))
                assert times(c, inv) == diagonal([1] * d)
                for nums in product(range(-1, 2), repeat=d):
                    coeff = [F(a, 2 if i == 0 else 1) for i, a in enumerate(nums)]
                    v = times([coeff], c)
                    z = times(v, g)[0]
                    good = (q * z[0]).denominator == 1 and all(
                        a.denominator == 1 for a in z[1:]
                    )
                    assert good == all(a.denominator == 1 for a in coeff)
                    members += 1
                    inside += good
    print("frame changes, vectors, included", changes, members, inside)


def split():
    steps = wraps = commutations = 0
    for (p, q), (r, s) in [((5, 2), (7, 3)), ((13, 3), (11, 5)), ((17, 13), (5, 2))]:

        def move(state, p, q, i):
            nonlocal steps, wraps
            coords = list(state)
            x = coords[i] * p
            k = 0
            while x >= q:
                x /= q
                k += 1
            assert 1 <= x < q and k >= 1
            coords[i] = x
            assert prod(coords) == prod(state) * F(p, q**k)
            # Inverse rotation in multiplicative coordinates.
            while x < p:
                x *= q
            assert x / p == state[i]
            steps += 1
            wraps += k
            return tuple(coords)

        for a, b in product(range(1, 19), repeat=2):
            z = (1 + F(a * (q - 1), 19), 1 + F(b * (s - 1), 19))
            assert move(move(z, p, q, 0), r, s, 1) == move(move(z, r, s, 1), p, q, 0)
            commutations += 1
    print("branches, powers, commutations", steps, wraps, commutations)


def compact():
    """A finite congruence chart for expanding upper shears in SL(2)."""
    elements = pairs = same = 0
    for p, m in product([2, 3, 5], [1, 2, 3]):
        radius = p**m
        modulus = p * radius
        boxes = []
        for b, c0, d0 in product(range(p * p), range(p), range(p)):
            c, d = radius * c0, 1 + radius * d0
            a = (1 + b * c) * pow(d, -1, modulus) % modulus
            assert (a * d - b * c) % modulus == 1 and a % radius == 1
            boxes.append((a, b, c, d))
            elements += 1
        assert len({b % p for _, b, _, _ in boxes}) == p
        for (a, b, c, d), (e, f, g, h) in product(boxes, repeat=2):
            # Is the conjugate of X^-1 Y still in J_m?
            check = (
                (d * e - b * g - 1) % radius == 0
                and (d * f - b * h) % p == 0
                and p * (a * g - c * e) % radius == 0
                and (a * h - c * f - 1) % radius == 0
            )
            assert check == (b % p == f % p)
            pairs += 1
            same += check
    print("compact charts, pairs, same coset", elements, pairs, same)


def rank_loss():
    """The quadratic field element sqrt(p) on j copies has rank loss j."""
    matrices = reductions = simples = 0
    for p, j in product([2, 3, 5, 7], [1, 2, 3]):
        d = 2 * j
        a = diagonal([0] * d)
        for i in range(j):
            a[2 * i][2 * i + 1] = p
            a[2 * i + 1][2 * i] = 1
        for g, gi in examples(d):
            b = times(times(g, a), gi)
            assert times(b, b) == diagonal([p] * d)
            matrices += 1
            rank = rank_mod(b, p)
            assert rank == d - j
            reductions += 1
            simples += rank == d - 1
    print(
        "quadratic examples, reductions, rank loss one", matrices, reductions, simples
    )


def rank_mod(mat, p):
    basis = {}
    for v in mat:
        row = [x % p for x in v]
        for i in range(len(v)):
            if row[i] == 0:
                continue
            if i not in basis:
                basis[i] = [x * pow(row[i], -1, p) % p for x in row]
                break
            row = [(x - row[i] * y) % p for x, y in zip(row, basis[i], strict=True)]
    return len(basis)


def splittings():
    total = hits = primal = dual = mixed = 0
    for d, p in [*product([2, 3], [2, 3, 5, 7]), (4, 2), (4, 3), (5, 2)]:
        rows = list(product(range(p), repeat=d))
        counts = [0] * 6
        for c, r in product(rows, repeat=2):
            if dot(c, r) % p != 1:
                continue
            counts[0] += 1
            counts[1] += c[0] == 0
            counts[2] += c[0] == c[1] == 0
            counts[3] += r[0] == r[1] == 0
            counts[4] += c[0] == r[0] == 0
            counts[5] += c[0] == r[1] == 0
        n = p ** (d - 1)
        assert counts == [
            (p * n - 1) * n,
            (n - 1) * n,
            (n // p - 1) * n,
            (n // p - 1) * n,
            (n - 1) * (n // p),
            (n - p) * (n // p),
        ]
        total += counts[0]
        hits += counts[1]
        primal += counts[2]
        dual += counts[3]
        mixed += sum(counts[4:])
    print("splittings, hits, primal, dual, mixed", total, hits, primal, dual, mixed)


if __name__ == "__main__":
    frames()
    split()
    compact()
    rank_loss()
    splittings()
