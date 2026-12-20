"""Check the determinant comparison on lower-dimensional spans and support propagation."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum(
        (-1) ** i * x * det([r[:i] + r[i + 1 :] for r in rows[1:]])
        for i, x in enumerate(rows[0])
    )


def val(x, p):
    if x == 0:
        return Q(0)
    if p == 0:
        return abs(x)
    a, b = x.as_integer_ratio()
    result = Q(1)
    while a % p == 0:
        result /= p
        a //= p
    while b % p == 0:
        result *= p
        b //= p
    return result


def determinants():
    total = proper = failed = 0
    for r in range(2, 5):
        for s in range(1, r + 1):
            for shift, mirror in product(range(3), [1, -1]):
                B = [
                    tuple(Q((t + shift + 1) ** j, t + 1) for j in range(r))
                    for t in range(r)
                ]
                B0 = det(B)
                assert B0
                T = B[: r - s]
                for J in combinations(range(r + 1), s):
                    V = [
                        tuple(Q((mirror * (2 * j - 1)) ** i, j + 2) for i in range(r))
                        for j in J
                    ]
                    D = det(T + V)
                    if D == 0:
                        failed += 1
                        continue
                    targets = [
                        [det(B[:j] + [u] + B[j + 1 :]) for u in V]
                        for j in range(r - s, r)
                    ]
                    for p in [0, 2, 3, 5, 7]:
                        assert val(D, p) * val(B0, p) ** (s - 1) <= prod(
                            max(val(x, p) for x in col) for col in targets
                        ) * (factorial(s) if p == 0 else 1)
                        total += 1
                        proper += s < r
    assert failed and proper
    print("comparisons", total, "proper spans", proper, "singular completions", failed)


def lattice():
    total = thin = square_counts = 0
    for m in range(1, 32):
        for a, b in [(1, 5), (3, 1), (5, 2)]:
            block = {
                (x, y)
                for x, y in product(range(-5, 6), repeat=2)
                if (a * x + b * y) % m == 0
            }
            double = {(x + u, y + v) for x, y in block for u, v in block}
            assert len(double) <= 25 * len(block)
            squares = {x + 4 * y for x, y in block if x + 4 * y in {1, 4, 9, 16, 25}}
            cnt = {}
            for a1, a2 in product(squares, repeat=2):
                cnt[a1 + a2] = cnt.get(a1 + a2, 0) + 1
            assert len(squares) ** 2 <= max(cnt.values(), default=0) * len(double)
            thin += not any(x * v != u * y for (x, y), (u, v) in combinations(block, 2))
            square_counts += len(squares) ** 2
            total += 1
    assert thin
    print("lattice sections", total, "thin", thin, "square pairs", square_counts)


def supports():
    total = consecutive = seeds = 0
    for d in range(4, 8):
        k = d + 2
        for s in range(2, d + 1):
            for J in combinations(range(k), s):
                slots = [{U[j] for j in J} for U in combinations(range(k + 2), k)]
                used = set.union(*slots)
                if J[-1] - J[0] == s - 1:
                    assert len(used) == s + 2
                    assert {frozenset(S) for S in slots} == {
                        frozenset(S) for S in combinations(used, s)
                    }
                    consecutive += 1
                else:
                    assert len(used) >= s + 3
                for missing in used:
                    reached = set(slots[0])
                    for _ in range(k + 2):
                        for S in slots:
                            if len(S - reached) <= 1:
                                reached.update(S)
                    assert reached == used
                    # A support choice avoiding the missing seed suffices.
                    assert len(slots[0] - {missing}) >= s - 1
                    seeds += 1
                total += 1
    print("supports", total, "consecutive", consecutive, "seeds", seeds)


determinants()
lattice()
supports()
