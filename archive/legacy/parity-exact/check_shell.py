"""Exact finite check for shell.md. All bounds and incidence tests use integers."""

from collections import Counter
from itertools import combinations, product
from math import gcd


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def prim(v):
    d = gcd(*v)
    if not d:
        return v
    if next(t for t in v if t) < 0:
        d = -d
    return tuple(t // d for t in v)


def neg(v):
    return tuple(-t for t in v)


def add(u, v):
    return tuple(x + y for x, y in zip(u, v))


def sub(u, v):
    return tuple(x - y for x, y in zip(u, v))


cube = tuple(product((0, 1), repeat=3))


def directions(S):
    return tuple(sorted({prim(sub(a, b)) for a, b in combinations(S, 2)}))


def norm_data(S, D):
    N = {prim(cross(a, b)) for a, b in combinations(D, 2)}
    N.discard((0, 0, 0))
    N = sorted(N | {neg(v) for v in N})
    # support inequalities of the centered box at each point.
    result = []
    for z in S:
        H = []
        for h in N:
            if any(dot(h, t) > dot(h, z) for t in S):
                continue
            if all(
                dot(h, d) == 0
                or (dot(h, d) > 0 and sub(z, d) in S)
                or (dot(h, d) < 0 and add(z, d) in S)
                for d in D
            ):
                H.append(h)
        if not H:
            return None
        result.append(tuple(H))
    return result


def canonical(D):
    for a, b in combinations(D, 2):
        n = cross(a, b)
        left = [v for v in D if dot(v, n)]
        if len(left) <= 1:
            return False
    return True


def all_options(S):
    ds = directions(S)
    for k in range(6, len(ds) + 1):
        for D in combinations(ds, k):
            if canonical(D):
                H = norm_data(S, D)
                if H:
                    yield D, H


def possible_translations(S, V, H):
    """Return all shifts meeting coordinate and support bounds, with their equality rows."""
    tests = []
    for z, hz in zip(S, H):
        for f in hz:
            a = tuple(max(0, dot(f, v)) for v in V)
            vals = sorted(a)
            low, high = sum(vals[:3]), sum(vals[-3:])
            if low != high:
                low += 1
                high -= 1
            if low > high:
                return
            tests.append((f, low, high, a, z))
    for t in product(range(-3, 3), repeat=3):
        if all(low <= dot(f, add(t, z)) <= high for f, low, high, a, z in tests):
            yield t, [(a, dot(f, add(t, z))) for f, low, high, a, z in tests]


def enough(i, k, rows):
    # A row a·lambda = u with a >= 2 e_i + e_k. After subtracting
    # these entries, use lambda_j < 1 on the nonempty remainder.
    return any(
        a[i] >= 2 and a[k] >= 1 and sum(a) > 3 and u - sum(a) + 3 >= 1 for a, u in rows
    )


def forced_midpoint(V, rows):
    for i, j in combinations(range(len(V)), 2):
        for k, v in enumerate(V):
            if k in (i, j) or add(V[i], V[j]) != add(v, v):
                continue
            if enough(i, k, rows) and enough(j, k, rows):
                return True
    return False


def spanning(S):
    diffs = [sub(v, S[0]) for v in S[1:]]
    return any(dot(a, cross(b, c)) for a, b, c in combinations(diffs, 3))


def main():
    bodies = Counter()
    survivors = Counter()
    cells = Counter()
    for m in range(4, 9):
        for S in combinations(cube, m):
            if not spanning(S):
                continue
            cells[m] += 1
            for D, H in all_options(S):
                bodies[m] += 1
                for h in ((4, 2, 1), (6, 5, 4)):
                    V = tuple(d if dot(h, d) > 0 else neg(d) for d in D)
                    assert all(dot(h, v) > 0 for v in V)
                    for t, rows in possible_translations(S, V, H):
                        survivors[m] += 1
                        assert len(D) == 6
                        assert forced_midpoint(V, rows), (S, V, t)
    for m in range(4, 9):
        print(
            "Nearest sites",
            m,
            "spanning sets",
            cells[m],
            "direction sets",
            bodies[m],
            "forced midpoints",
            survivors[m],
        )


if __name__ == "__main__":
    main()
