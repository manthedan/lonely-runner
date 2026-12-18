"""Finite lattice, cyclic collision and common-minor checks for return times."""

from itertools import combinations, product
from math import factorial, gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def centered(x, b):
    return (x + b // 2) % b - b // 2


def rank(rows):
    basis = {}
    for vector in rows:
        row = list(vector)
        for i in range(len(row)):
            if row[i] == 0:
                continue
            if i not in basis:
                basis[i] = row
                break
            p = basis[i]
            row = [p[i] * a - row[i] * b for a, b in zip(row, p)]
    return len(basis)


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum(
        (-1) ** i * row[0] * det([r[1:] for j, r in enumerate(rows) if i != j])
        for i, row in enumerate(rows)
    )


def lattice_checks():
    full = sparse = minors = 0
    for b in range(13, 44):
        for j, k in combinations(range(1, b // 2 + 1), 2):
            A = b // 4
            rows = []
            residuals = []
            for v in range(1, b + 1):
                x, y = centered(v * j, b), centered(v * k, b)
                if max(abs(x), abs(y)) <= A:
                    rows.append((v, (v * j - x) // b, (v * k - y) // b))
                    residuals.append((x, y))
            delta = 0
            for triple in combinations(rows, 3):
                delta = max(delta, abs(det(triple)))
            assert delta * b * b <= 6 * b * A * A
            if delta:
                full += 1
                assert len(rows) <= 27 * delta
            else:
                sparse += 1
                assert rank(rows) < 3
                assert rank(residuals) <= 1  # v=b gives zero residuals
            for pair in combinations(residuals, 2):
                assert det(pair) % b == 0
                minors += 1
    assert full and sparse
    print(
        "Three-column full rank, deficient rank, residual minors", full, sparse, minors
    )


def cyclic_checks():
    pack = collisions = strict = 0
    for b in range(40, 151):
        for S in [(), (1,), (b // 3,), (5, 7), (3, 6, 9), (b // 4, b // 2)]:
            vectors = [tuple(centered(v * j, b) for v in S) for j in range(b)]
            R = [max(map(abs, row), default=0) for row in vectors]
            a = b // 10
            outer = {j for j in range(b) if R[j] <= 2 * a}
            middle = {j for j in outer if R[j] <= a}
            d = rank([vectors[j] for j in outer])
            assert len(outer) <= 5**d * len(middle)
            for Q in range(2, 8):
                inner = {j for j in middle if Q * R[j] <= a}
                assert len(middle) <= (1 + 2 * Q) ** d * len(inner)
                pack += 2
                for w in [1, 2, 3, 5, 11, b // 2, b]:
                    good = {j for j in middle if abs(centered(w * j, b)) <= a}
                    if len(good) * (Q + 1) <= len(outer):
                        continue
                    for j in inner:
                        if not j:
                            continue
                        assert any(
                            abs(centered(h * j * w, b)) <= 2 * a
                            for h in range(1, Q + 1)
                        )
                        assert abs(
                            centered(factorial(Q) * j * w, b)
                        ) <= 2 * a * factorial(Q)
                        collisions += 1
                        if len(good) * (Q + 1) > len(
                            middle
                        ) * 5**d and b > 4 * a * factorial(Q):
                            strict += 1
    assert strict
    print(
        "Cyclic packing comparisons, collisions, strict tests", pack, collisions, strict
    )


def gcd_checks():
    congruences = matching = 0
    for speeds in [
        (6, 9, 12, 3),
        (2, 5, 8, 13),
        (6, 10, 12, 20),
        (12, 18, 21, 39),
        (21, 35, 42, 70),
    ]:
        g = gcd(*speeds)
        v = [x // g for x in speeds]
        pairs = list(combinations(range(len(v)), 2))
        groups = {}
        for rounded in product(range(-2, 3), repeat=len(v)):
            y = tuple(v[i] * rounded[j] - v[j] * rounded[i] for i, j in pairs)
            d = gcd(*y)
            for h in range(2, 25):
                possible = [
                    k
                    for k in range(h)
                    if all((a - k * b) % h == 0 for a, b in zip(rounded, v))
                ]
                assert len(possible) == int(d % h == 0)
                congruences += 1
            if y in groups:
                difference = [a - b for a, b in zip(rounded, groups[y])]
                assert difference[0] % v[0] == 0
                assert difference == [z * (difference[0] // v[0]) for z in v]
                matching += 1
            else:
                groups[y] = rounded
    assert matching
    print("Primitive congruences, identical vectors of minors", congruences, matching)


if __name__ == "__main__":
    lattice_checks()
    cyclic_checks()
    gcd_checks()
