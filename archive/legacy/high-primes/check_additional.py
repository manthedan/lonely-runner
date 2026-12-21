"""Finite checks for cofactors.md and progressions.md. No asymptotic inference."""

from collections import Counter
from itertools import combinations, product
from math import gcd, prod
from random import Random


def crossing():
    count = 0
    for n in (21, 31):
        for beta in range(1, n + 1):
            for left, right in product(range(n + 1), range(beta + 1)):
                width = left + right
                if not width:
                    continue
                q = min(left, right)
                k = 1
                while True:
                    gain = beta + (k // 2) * width - (q if k % 2 == 0 else 0)
                    if gain > n:
                        break
                    k += 1
                bound = n + k * width - gain
                assert bound <= 2 * n - 2 * beta + width + q <= 2 * n + left
                count += 1
    return count


def cofactor_inequalities():
    n = 48
    counts = Counter()
    for mu in range(5 * n // 2 + 1, 3 * n + 1):
        for alpha in range((mu - n + 1) // 2, n + 1):
            cap = 2 * alpha + n - mu
            h0 = n - alpha
            for gamma in range(cap + 1):
                p = alpha - gamma
                k = mu - n - alpha
                assert p - k == cap - gamma
                if 2 * gamma <= cap:
                    assert 2 * p >= mu - n
                if gamma <= h0:
                    continue
                assert cap < p < 2 * alpha - n <= alpha
                counts["positive prediction"] += 1
                for u0 in range(min(gamma, cap // 2) + 1):
                    tau = gamma - u0
                    for f in range(cap - tau + 1):
                        beta = alpha - tau
                        left = alpha - f
                        assert beta + left > n
                        for u in range(u0, cap // 2 + 1):
                            right = beta - u
                            upper = n - beta + max(left, right) + 2 * min(left, right)
                            if mu <= upper:
                                assert f + u0 <= cap - gamma
                                counts["conditioned upper"] += 1
    return counts


def determinant(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    return sum(
        (-1) ** j * x * determinant([row[:j] + row[j + 1 :] for row in matrix[1:]])
        for j, x in enumerate(matrix[0])
    )


def minor(columns, positions):
    return determinant([[column[i] for i in positions] for column in columns])


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def progression_relation():
    rng = Random(581)
    counts = Counter()
    for _ in range(15000):
        d = rng.choice([3, 4, 5])
        g = [rng.randint(1, 80) for _ in range(d)]
        labels = [[rng.randint(0, 8) for _ in range(d)] for _ in range(3)]
        if rng.randrange(4) == 0:
            labels[2] = [i + j for i, j in zip(*labels[:2])]
        X, Y, Z = labels
        x, y, z = [dot(g, column) for column in labels]
        if min(x, y, z) == 0:
            continue
        a = rng.randint(1, 11) * z
        b = rng.randint(1, 11) * z
        c = -(a * x + b * y) // z
        t = gcd(a, b, c)
        a, b, c = a // t, b // t, c // t
        assert a * x + b * y + c * z == 0
        K = [a * i + b * j + c * k for i, j, k in zip(X, Y, Z)]
        assert dot(K, g) == 0
        basis = [K] if any(K) else []
        for rows in combinations(range(d), len(basis) + 2):
            T = minor(basis + [X, Y], rows)
            if T:
                assert T % c == 0
                counts["independent"] += 1
                break
        else:
            for rows in combinations(range(d), len(basis) + 1):
                tx, ty, tz = [minor(basis + [v], rows) for v in labels]
                if tx:
                    assert tx * y == ty * x and tx * z == tz * x
                    assert max(x, y, z) // gcd(x, y, z) <= max(
                        abs(tx), abs(ty), abs(tz)
                    )
                    counts["dependent"] += 1
                    break
            else:
                raise AssertionError("nonzero speed fell into the kernel")
    return counts


def packing():
    rng = Random(46980)
    counts = Counter()
    for _ in range(450):
        d = rng.choice([3, 4])
        g = [rng.randint(-53, 52) for _ in range(d)]
        v = gcd(*g)
        if not v:
            continue
        g = [i // v for i in g]
        L = [rng.randint(1, 4) for _ in range(d)]
        j = max(range(d), key=lambda i: abs(g[i]) * L[i])
        gp, bounds = g[:j] + g[j + 1 :], L[:j] + L[j + 1 :]
        ker = [
            U
            for U in product(*(range(-l, l + 1) for l in bounds))
            if dot(gp, U) % g[j] == 0 and abs(dot(gp, U)) <= L[j] * abs(g[j])
        ]
        basis = []
        for u in ker:
            candidates = combinations(range(d - 1), len(basis) + 1)
            if any(minor(basis + [u], rows) for rows in candidates):
                basis.append(u)
                if len(basis) == d - 1:
                    break
        if len(basis) < d - 1:
            counts["deficient"] += 1
            continue
        q = abs(determinant(basis))
        assert q % abs(g[j]) == 0
        slots = Counter()
        for u in ker:
            slots[
                tuple(
                    determinant(basis[:i] + [u] + basis[i + 1 :]) % q
                    for i in range(d - 1)
                )
            ] += 1
        assert len(slots) <= q // abs(g[j])
        widths = [2 * l + sum(abs(b[i]) for b in basis) for i, l in enumerate(bounds)]
        assert max(slots.values()) * q <= prod(widths)
        assert len(ker) * abs(g[j]) <= prod(widths)
        counts["full"] += 1
    return counts


def cyclic_reduction():
    rng = Random(26127)
    count = 0
    for m in range(1, 13):
        for x, y in product(range(m), repeat=2):
            if gcd(x, y, m) != 1:
                continue
            kernel = {
                (a, b)
                for a, b in product(range(m), repeat=2)
                if (a * x + b * y) % m == 0
            }
            assert kernel == {(t * y % m, -t * x % m) for t in range(m)}
            count += 1
    for _ in range(350):
        n = rng.randint(1, 17)
        dim = rng.randint(2, 5)
        v = [rng.randint(-20, 20) for _ in range(dim)]
        columns = []
        for _ in range(dim):
            t = rng.randint(-10, 10)
            columns.append([x * t + n * rng.randint(-10, 10) for x in v])
        assert determinant(columns) % n ** (dim - 1) == 0
        count += 1
    return count


if __name__ == "__main__":
    print("First crossings", crossing())
    print("Cofactor inequalities", cofactor_inequalities())
    print("Determinant divisibility", progression_relation())
    print("Projected packing", packing())
    print("Cyclic reductions", cyclic_reduction())
