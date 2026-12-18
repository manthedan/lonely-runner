"""Exact rank comparisons for elliptic.md. Run with Python 3.10+."""

from itertools import product
from random import Random


def phi(weights, M):
    """Floor of M^2 Phi for a list of numerators with denominator M."""
    h = sum(weights)
    e = max(weights, default=0)
    if e * 2 >= h:
        return max(M - e, 0) * max(M - h + e, 0)
    return max(2 * M - h, 0) ** 2 // 4


def multiply(f, g, M, p):
    out = {}
    for (i, j), a in f.items():
        for (s, t), b in g.items():
            if i + s < M and j + t < M:
                idx = i + s, j + t
                out[idx] = (out.get(idx, 0) + a * b) % p
    return {idx: a for idx, a in out.items() if a}


def polynomial(factors, h, M, p):
    f = {(0, 0): 1}
    for g, n in zip(factors, h, strict=True):
        for _ in range(n):
            f = multiply(f, g, M, p)
            if not f:
                return {}
    return f


def rank(f, M, p):
    """Span of all monomial translates in F_p[X,Y]/(X^M,Y^M)."""
    if not f:
        return 0
    pivots = {}
    for i, j in product(range(M), repeat=2):
        col = {
            (a + i) * M + b + j: c for (a, b), c in f.items() if a + i < M and b + j < M
        }
        while col:
            r = min(col)
            c = col[r]
            if r not in pivots:
                inverse = pow(c, -1, p)
                pivots[r] = {s: (v * inverse) % p for s, v in col.items()}
                break
            for s, v in pivots[r].items():
                w = (col.get(s, 0) - c * v) % p
                if w:
                    col[s] = w
                else:
                    col.pop(s, None)
    return len(pivots)


def test_local(rng):
    count = 0
    for p, M in ((2, 1), (2, 2), (2, 4), (2, 8), (3, 3), (3, 9), (5, 5), (7, 7)):
        # These two nonlinear local parameters have independent differentials.
        U = {(1, 0): 1, (0, 2): 1, (1, 1): 1}
        V = {(0, 1): 1, (2, 0): 1, (1, 1): 1}
        for e, d in product(range(M + 1), repeat=2):
            f = polynomial((U, V), (e, d), M, p)
            assert rank(f, M, p) == phi((e, d), M) == (M - e) * (M - d)
            count += 1
        for _ in range(160):
            k = rng.randrange(1, 7)
            factors = []
            for _ in range(k):
                a, b = rng.randrange(p), rng.randrange(p)
                if not a and not b:
                    b = 1
                g = {(1, 0): a, (0, 1): b}
                for d in (2, 3):
                    for j in range(d + 1):
                        g[j, d - j] = rng.randrange(p)
                factors.append(g)
            h = [0] * k
            for _ in range(rng.randrange(2 * M + 1)):
                i = rng.randrange(k)
                h[i] = min(M, h[i] + 1)
            f = polynomial(factors, h, M, p)
            assert rank(f, M, p) <= phi(h, M)
            count += 1
    return count


def test_grid(rng):
    count = 0
    repeated = 0
    for p, q, M in (
        (2, 2, 1),
        (2, 4, 2),
        (2, 8, 2),
        (2, 4, 4),
        (3, 3, 1),
        (3, 3, 3),
        (3, 9, 3),
        (5, 5, 5),
        (7, 7, 1),
    ):
        for trial in range(128):
            forms = [(1, 0), (0, 1)]
            if trial % 2:
                forms.append((1, p))
            for _ in range(rng.randrange(4)):
                forms.append((rng.randrange(q), 1))
            if len({(a % p, b % p) for a, b in forms}) != len(forms):
                repeated += 1
            table = [[0] * q for _ in forms]
            if M == 1:
                for row in table:
                    for j in range(q):
                        row[j] = int(rng.randrange(len(forms)) == 0)
            else:
                for _ in range(rng.randrange(1, 2 * q * M + 1)):
                    row = rng.choice(table)
                    j = rng.randrange(q)
                    row[j] = min(M, row[j] + 1)
            right = sum(
                phi(
                    [
                        h[(a * x + b * y) % q]
                        for (a, b), h in zip(forms, table, strict=True)
                    ],
                    M,
                )
                for x, y in product(range(q), repeat=2)
            )
            f = polynomial(
                [{(1, 0): a, (0, 1): b} for a, b in forms],
                [sum(row) for row in table],
                q * M,
                p,
            )
            left = rank(f, q * M, p)
            assert left <= right
            if len(forms) == 2:
                assert left == right
            count += 1
    return count, repeated


if __name__ == "__main__":
    rng = Random(51023)
    print("Local products checked", test_local(rng))
    print("Grid comparisons, including repeated reduced forms", *test_grid(rng))
