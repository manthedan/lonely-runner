"""Exact checks for the larger single grid step. Run with assertions enabled."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from random import Random


def check_congruences():
    rng = Random(71115)
    trials = dense = 0
    for _ in range(60000):
        r = rng.randrange(3, 127)
        a, c = rng.randrange(1, r), rng.randrange(1, r)
        D = rng.randrange(1, r // 3 + 1)
        if gcd(a * c, r) > 1:
            continue
        rows = []
        for q in range((r + 1) // 2, r + 1):
            b = (q * a + r // 2) // r
            d = (q * c + r // 2) // r
            if (
                max(abs(q * a - b * r), abs(q * c - d * r)) > D
                or gcd(q, b) > 1
                or gcd(q, d) > 1
            ):
                continue
            rows.append((q, b, d))
        g = len(rows)
        if g < 2:
            continue
        trials += 1
        q, b, d = rows[0]
        minimal = None
        for Q, B, C in rows[1:]:
            i = q * C - Q * d
            j = Q * b - q * B
            assert i and j
            h = b * C - B * d
            assert abs(i * a + j * c - h * r) * r <= 2 * D * D
            minimal = min(minimal or 3 * r * r, max(abs(i), abs(j)))
        if g * r <= 32 * D * D:
            continue
        dense += 1
        # Check coplanarity when incidence is high in these samples.
        assert all(i * B + j * C == Q * h for Q, B, C in rows)
        h0 = gcd(i, j, h)
        i, j = i // h0, j // h0
        assert (i * a + j * c) % r == 0
        assert max(abs(i), abs(j)) * g <= 16 * D
        assert minimal
    assert dense > 100
    print("common denominator pairs", trials, "congruence witnesses", dense)


def check_projection():
    count = 0
    for C in range(1, 7):
        for Q in range(2, 12):
            M = 3 * Q + 1
            intervals = defaultdict(Counter)
            projected = defaultdict(Counter)
            for r in range(Q, 2 * Q):
                A = r * C
                for w in range(A):
                    if gcd(w, A) > 1:
                        continue
                    for v in (F(-1, 2), F(0), F(1, 2)):
                        t = (F(w, A) + v / (M * C)) % 1
                        intervals[t][r] += 1
                        projected[(t * C) % 1][r] += 1
                        assert (t * C) % 1 == (F(w % r, r) + v / M) % 1
            for t, counts in intervals.items():
                fibers = projected[t * C % 1]
                assert max(counts.values()) == 1
                assert set(counts) <= set(fibers)
                assert len(counts) <= len(fibers)
                count += len(counts)
    print("projected frequency fibers", count)


def check_cutoff():
    count = 0
    for b, d in product(range(1, 30), repeat=2):
        dp = d // gcd(d, b)
        for q0 in range(1, 19):
            for a0 in range(1, q0 + 1):
                if gcd(a0, q0) > 1:
                    continue
                Q = dp * q0
                q = Q // gcd(a0, Q)
                assert Q * gcd(q, dp) == q * dp
                count += 1
    print("rank one cutoff changes", count)


def intersection(rows):
    n = len(rows)
    table = [list(map(F, row)) for row in rows]
    for j in range(n):
        pivot = next((i for i in range(j, n) if table[i][j]), None)
        if pivot is None:
            return None
        table[j], table[pivot] = table[pivot], table[j]
        scale = table[j][j]
        table[j] = [v / scale for v in table[j]]
        for i in range(n):
            if i != j:
                factor = table[i][j]
                if factor:
                    table[i] = [x - factor * y for x, y in zip(table[i], table[j])]
    return tuple(row[n] for row in table)


def vertices(rows):
    out = set()
    for active in combinations(rows, 5):
        v = intersection(active)
        if v is None:
            continue
        if all(sum(x * y for x, y in zip(v, row)) <= row[-1] for row in rows):
            out.add(v)
    return out


def check_exponents():
    # Variables nu,p,beta,k,xi and upper bound.
    common = [
        (-2, 0, 0, 0, 0, -5),
        (0, 0, -1, 0, 0, 0),
        (0, 0, 0, 1, 0, 2),
        (0, 0, 0, 0, -1, 0),
        (1, -2, 2, 0, 1, 0),
        (1, 2, 0, -3, 0, 0),
    ]
    for j in (2, 3):
        small = (1, -1, 1, 0, 0, 1)
        for large in (False, True):
            branch = (
                [(-1, 1, -1, 0, 0, -1), (0, 0, 0, 1, 1, 2)]
                if not large
                else [small, (1, -1, 1, 1, 1, 3)]
            )
            vals = vertices(
                common
                + branch
                + [
                    (1, 1, 1, -2, 1 - j, 0),
                    ((0, 1, 1, 0, 0, 2) if j == 2 else (0, -1, -1, 0, 0, -2)),
                ]
            )
            print("lift vertices", j, large, len(vals))
            for nu, p, b, k, x in vals:
                if j == 3 or large:
                    assert nu == F(5, 2)
                    continue
                assert p + b <= F(3, 2)
                assert 3 * x <= F(1, 2) - 4 * b
                length = 1 - b
                gamma = min(2 - k, (F(1, 2) - 4 * b) / 3)
                assert 14 * gamma < 2 * length + 3 * (2 - k)
                assert gamma < length / 2 - 3 * (p - b) / 16
                assert 2 * gamma < length - 3 * (length + p) / 16
    vals = vertices(common + [(1, 0, 0, 0, -1, 2)])
    for nu, p, b, k, x in vals:
        assert 2 * x >= 2 * k - 2 * p
        assert 2 * x > (2 * k - 2 * p) + 3 * (p - b) - 2 * nu
    print("scalar vertices", len(vals))

    extremal = vertices(common + [(1, 0, 0, 0, -1, 2), (1, 0, 1, -1, 1, 1)])
    assert extremal and all(nu == F(5, 2) for nu, *_ in extremal)
    print("scalar boundary", len(extremal))
    assert F(3, 8) + F(11, 8) * F(7, 6) < 2


if __name__ == "__main__":
    check_congruences()
    check_projection()
    check_cutoff()
    check_exponents()
