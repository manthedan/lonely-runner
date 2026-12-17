"""Exact finite tests for one-anchor projections and assignment constraints."""

from collections import Counter
from itertools import combinations, permutations, product
from math import gcd, prod
from random import Random


def path_crossings():
    checks = Counter()
    for n in (9, 16, 23):
        for g in range(1, n + 1):
            for loss in range(g + 1):
                for own in range(g - loss + 1):
                    px = g - loss - own
                    for extra in range(px + 1):
                        for opposite in range(g + 1):
                            pz = g - opposite - extra
                            total = px + pz
                            if total == 0:
                                assert opposite == g and extra == px
                                checks["zero"] += 1
                                continue
                            assert total > 0
                            small = min(px, pz)
                            for k in range(1, 2 * n + 4):
                                lhs = (
                                    g + (k // 2) * total - (small if k % 2 == 0 else 0)
                                )
                                if lhs > n:
                                    break
                            assert k >= 2 and lhs > n
                            upper = loss + n + k * total - lhs
                            if k == 2:
                                assert upper <= n + 2 * g
                                checks["two"] += 1
                            else:
                                assert 2 * upper <= 5 * n
                                checks["long"] += 1
                            checks["negative"] += small < 0
    return dict(sorted(checks.items()))


def exponent_checks():
    checks = Counter()
    for n in (32, 60, 84):
        for mu in range(5 * n // 2 + 1, 3 * n + 1):
            for h in range((mu - n + 1) // 2, n + 1):
                L = 2 * h + n - mu
                J = h + 2 * n - mu
                gap = h - 2 * L
                assert 0 <= 2 * L < h
                assert J < h - L
                assert 3 * h - 2 * n - L == J + 2 * mu - 5 * n > J
                assert 2 * J < h
                assert 2 * L < 3 * h - 2 * n
                checks["window"] += 1
                for d in range(L + 1, h - L):
                    if 2 * h - n - d > J or h - n + d > J:
                        continue
                    assert max(d, h - d) <= 3 * n - mu < mu - 2 * n
                    assert min(2 * h - n - d, h - n + d) > L
                    checks["split"] += 1
                if h > 3 * L:
                    continue
                assert 10 * h > 9 * n
                assert 8 * h - 6 * n > h and 6 * mu - 6 * n - 8 * h > h
                assert 3 * n < 4 * h < 3 * (mu - n)
                for a, b in product(range(gap, L + 1), repeat=2):
                    c = h - a - b
                    if not gap <= c <= L:
                        continue
                    u = (a, b, c)
                    assert min(u) > n - h
                    checks["triple"] += 1
                    for i, j, k in permutations(range(3)):
                        assert u[i] + u[j] - (n - h) > L
                        assert u[i] - (n - h) - (L - u[j]) - (L - u[k]) > 0
                        if u[i] == min(u) and u[i] < u[j]:
                            if u[j] != u[k]:
                                assert u[i] < u[j]
                                checks["different"] += 1
                            else:
                                assert u[i] != u[k]
                                checks["same"] += 1
    return dict(sorted(checks.items()))


# A prime's role is read off from its disjoint color class.
PRIMES = (
    (11, 13, 17, 19),
    (23, 29, 31, 37),
    (41, 43, 47, 53),
    (59, 61, 67, 71),
    (73, 79, 83, 89),
    (97, 101, 103, 107),
)


def projected_pairs():
    rng = Random(644281)
    checks = Counter()
    for family, (shared_p, shared_q) in enumerate(
        [((1, 2), (0,)), ((1,), (0,)), ((0,), (0,))]
    ):
        for _ in range(2500):
            X = rng.choice([1, 8, 21, 32, 35, 49, 63, 125, 189, 210])
            label = rng.randrange(1, 3 * X + 2)
            sign = rng.choice([-1, 1])
            rows = []
            prev = []
            for row in range(2):
                choices = []
                for i, colors in enumerate(PRIMES):
                    is_shared = i in shared_p if i < 3 else i - 3 in shared_q
                    if not row:
                        q = rng.choice(colors)
                    elif is_shared:
                        q = prev[i]
                    else:
                        q = rng.choice([p for p in colors if p != prev[i]])
                    choices.append(q)
                if not row:
                    prev = choices
                c, b = prod(choices[:3]), sign * prod(choices[3:])
                if family < 2:
                    Y = label
                    Z = (-b * Y * pow(c, -1, X)) % X + X
                else:
                    Z = label
                    Y = (-c * Z * pow(b, -1, X)) % X + X
                a, rem = divmod(-b * Y - c * Z, X)
                assert rem == 0 and a * X + b * Y + c * Z == 0
                d = prod(choices[i] for i in shared_p)
                F = prod(choices[i + 3] for i in shared_q)
                rows.append((a, b // F, c // d, Y, Z))
            (a, r, s, y, z), (a1, r1, s1, y1, z1) = rows
            if family < 2:
                k, rem = divmod(a * r1 - a1 * r, d)
                A, B, U, V = r1 * s, r * s1, z, z1
            else:
                k, rem = divmod(a * s1 - a1 * s, F)
                A, B, U, V = r * s1, r1 * s, y, y1
            assert rem == 0 and k * X + A * U - B * V == 0
            assert gcd(A, B) == 1 and gcd(A * B, X) == 1
            assert prod(p for col in PRIMES for p in col if A % p == 0) == abs(A)
            assert prod(p for col in PRIMES for p in col if B % p == 0) == abs(B)
            checks[("opposite_pair", "single_given", "double_given")[family]] += 1
            checks["negative"] += sign < 0
            checks["modulus_one"] += X == 1
    return dict(sorted(checks.items()))


def entropy_powers():
    # For a uniform sample space of size m, exp(m H(A|B)) is a ratio
    # of products of cell sizes. Use exact cross multiplication.
    from fractions import Fraction

    def table_power(table, columns):
        counts = Counter(tuple(row[c] for c in columns) for row in table)
        return prod(w**w for w in counts.values())

    def conditional(table, data, given):
        return Fraction(table_power(table, given), table_power(table, given + data))

    checks = Counter()
    functions = list(product(range(2), repeat=2))
    for fs in product(functions, repeat=3):
        for n in (2, 3, 4):
            samples = []
            for a, inputs in product(range(len(fs)), product(range(2), repeat=n)):
                values = tuple(fs[a][q] for q in inputs)
                samples.append((a, fs[a], *inputs, *values))
            U = tuple(range(2, n + 2))
            V = tuple(range(n + 2, 2 * n + 2))
            joint = conditional(samples, V, U)
            assert joint <= len(fs) ** len(samples)
            charges = []
            for i in range(n):
                u, v = (U[i],), (V[i],)
                neighbors = tuple(q for q in U if q not in u)
                later = V[i + 1 :]
                assert conditional(samples, later, (1,) + neighbors) == 1
                assert conditional(samples, neighbors, (0,) + u + v) == 2 ** (
                    len(samples) * (n - 1)
                )
                charge = conditional(samples, v, U + later)
                assert conditional(samples, v, (1,) + u) <= charge
                entropy_uv = conditional(samples, u, (1,) + v)
                entropy_base = conditional(samples, v, (0,))
                assert entropy_uv * entropy_base <= 2 ** len(samples) * charge
                charges.append(charge)
                checks["conditional"] += 1
            assert prod(charges) == joint
            assert min(charges) ** n <= joint
            checks["chain"] += 1
    return dict(sorted(checks.items()))


def resampling():
    # Latin assignments over three small cyclic groups. The two sample
    # inputs of an assignment vary independently. The other assignments
    # use the same labels in the other positions.
    checks = Counter()
    for n in (2, 3, 4, 5):
        labels = list(product(range(n), repeat=3))
        for offset in range(n):
            groups = {}
            for q in labels:
                p = tuple((sum(q) - q[i] + offset) % n for i in range(3))
                for i, j, k in permutations(range(3)):
                    assert (p[i] - q[j] - offset) % n == q[k]
                    assert (p[i] - q[k] - offset) % n == q[j]
                    checks["inverse"] += 1
                    groups.setdefault((i, q[i], p[i]), set()).add((q, p))
            for (i, _, _), rows in groups.items():
                assert len(rows) == n
                for (q, p), (r, s) in combinations(rows, 2):
                    for j in range(3):
                        assert (q[j] == r[j]) == (i == j)
                        assert (p[j] == s[j]) == (i == j)
                    checks["opposite_projection"] += 1
    return dict(sorted(checks.items()))


if __name__ == "__main__":
    print("One-anchor crossings", path_crossings())
    print("Divisor and assignment windows", exponent_checks())
    print("Projected pairs", projected_pairs())
    print("Conditional entropy", entropy_powers())
    print("Assignment resampling", resampling())
