"""Exact finite checks of both bounds, using only the Python standard library."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod


def types(n, previous=1):
    """Increasing invariant factors, each dividing the next."""
    if n == 1:
        yield ()
    for k in range(2, n+1):
        if k % previous == 0 and n % k == 0:
            for more in types(n//k, k):
                yield (k,) + more


def weights(dims, pts):
    n = prod(dims)
    primes = [p for p in range(2, n+1)
              if n % p == 0 and all(p % v for v in range(2, isqrt(p)+1))]
    r = {p: sum(m % p == 0 for m in dims) for p in primes}
    one = [p for p in primes if p % 3 == 1]
    two = [p for p in primes if p % 3 == 2]

    def in_multiple(x, p):
        return all(u % gcd(p, m) == 0 for u, m in zip(x, dims))

    # Pair dual coordinates by x_i y_i / m_i. A character is trivial
    # on G[p] precisely when the corresponding point is in pG.
    def mass(x):
        if any(in_multiple(x, p) for p in one):
            return 0
        return prod(1 + p**(r[p]-1) for p in two if in_multiple(x, p))

    y = [mass(x) for x in pts]
    if one:
        value, p = min((F((p-1)*p**(r[p]-1), 3*(p**r[p]-1)), p) for p in one)
        w = [int(all((p*u) % m == 0 for u, m in zip(x, dims))) for x in pts]
    else:
        kappa = prod(F(p+p**r[p], p+1) for p in two) / F(n)
        assert F(y[0], sum(y)) == kappa
        value, w = 1/(3*(1-kappa)), y.copy()
    y[0] = w[0] = 0
    return value, y, w


def verify(dims):
    pts = list(product(*(range(m) for m in dims)))
    n, exp = len(pts), dims[-1]
    ids = {x: i for i, x in enumerate(pts)}
    value, law, w = weights(dims, pts)

    def add(i, j):
        return ids[tuple((x+y) % m for x, y, m in zip(pts[i], pts[j], dims))]

    def captures(i, j):
        z = sum((exp//m)*x*y for x, y, m in zip(pts[i], pts[j], dims)) % exp
        return exp <= 3*z < 2*exp

    lower = min(sum(law[j] for j in range(1, n) if captures(i, j))
                for i in range(1, n))
    assert F(lower, sum(law)) == value

    # Search the positive support of w. A forbidden edge has one, two
    # or three distinct entries, since the summands are allowed to agree.
    order = sorted((i for i in range(n) if w[i]), key=lambda i: -w[i])
    blocked = [[0]*n for _ in range(n)]
    for i in order:
        for j in order:
            k = add(i, j)
            if not w[k]:
                continue
            edge = {i, j, k}
            assert len(edge) >= 2
            for v in edge:
                rest = edge - {v}
                blocked[min(rest)][max(rest)] |= 1 << v

    # Include or skip one point at a time. At each addition remove
    # precisely the points that would complete a forbidden edge.
    goal = value * sum(w)
    assert goal.denominator == 1
    goal = int(goal)
    attained = False
    nodes = 0

    def extend(chosen, available, total):
        nonlocal nodes, attained
        nodes += 1
        assert total <= goal, (dims, chosen, goal, total)
        if total == goal:
            attained = True
        if total + sum(w[i] for i in available) <= goal - (not attained):
            return
        if not available:
            return
        x, *rest = available
        bad = blocked[x][x]
        for y in chosen:
            bad |= blocked[min(x, y)][max(x, y)]
        extend(chosen+[x], [j for j in rest if not (bad >> j & 1)], total+w[x])
        extend(chosen, rest, total)

    extend([], order, 0)
    assert attained
    return value, nodes


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    groups = [d for n in range(2, 31) for d in types(n)]
    groups.extend([(2, 2, 2, 2, 2), (2, 20), (7, 7), (5, 10), (55,)])
    total = 0
    for d in groups:
        value, nodes = verify(d)
        print(d, value, nodes, flush=True)
        total += nodes
    print("Verified", len(groups), "groups,", total, "search nodes")


if __name__ == "__main__":
    main()
