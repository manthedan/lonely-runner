"""Triple gcd, agreement lifts and reconstruction with extra representatives."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from random import Random

COUNTS = Counter()
RNG = Random(9051)
PRIMES = (2, 3, 5, 7, 11)


def level(v, p):
    k = 0
    while not v % p:
        k += 1
        v //= p
    return k


def minor(u, v):
    return u[0] * v[1] - v[0] * u[1]


def D(u, v):
    return minor(u, v) // gcd(u[0], v[0])


def select(Y, i, j, p):
    e = min(max(level(v, p) for v, n in Y[a]) for a in (i, j))
    base = next(a for a in (i, j) if max(level(v, p) for v, n in Y[a]) == e)
    v, n = next((v, n) for v, n in Y[base] if level(v, p) == e)
    r = (-n * pow(v // (p**e), -1, p)) % p
    active = {
        a: tuple(
            (v, n)
            for v, n in row
            if level(v, p) >= e and (n + r * (v // (p**e))) % p == 0
        )
        for a, row in Y.items()
    }
    if not active[i] or not active[j]:
        assert all(D(x, y) % p for x, y in product(Y[i], Y[j]))
        return {}
    out = {a: row for a, row in active.items() if row}
    assert all(
        D(x, y) % p == 0
        for a, b in combinations(out, 2)
        for x, y in product(out[a], out[b])
    )
    return out


def UG(Y, i, j, A, h):
    selections = [select(Y, i, j, q) for q in A]
    U = sum(len(Y) - len(Z) for Z in selections if Z)
    hi = sum(bool(Z) for Z in selections)
    lo = min(sum(D(x, y) % q == 0 for q in A) for x, y in product(Y[i], Y[j]))
    assert lo <= hi
    COUNTS["representative change"] += hi > lo
    G = abs(hi - h) + hi - lo
    return U, G


def row(z):
    factors = RNG.sample(range(1, 9), RNG.randrange(1, 4))
    return tuple((z.denominator * k, z.numerator * k) for k in factors)


def check(Y):
    designated = [RNG.choice(Y[i]) for i in range(3)]
    pairs = list(combinations(range(3), 2))
    d = gcd(*(D(x, y) for x, y in combinations(designated, 2)))
    assert d > 0
    assert d * gcd(*(v for v, n in designated)) == gcd(
        *(minor(x, y) for x, y in combinations(designated, 2))
    )
    COUNTS["determinants"] += 1
    for p in PRIMES:
        if d % p:
            continue
        COUNTS["common"] += 1
        if (
            sum(
                any(v % p == 0 and n % p == 0 for v, n in roots) for roots in Y.values()
            )
            >= 2
        ):
            COUNTS["excluded"] += 1
            continue
        lifted = [select(Y, i, j, p) for i, j in pairs]
        assert lifted[0] and all(Z == lifted[0] for Z in lifted)
        Z = lifted[0]
        assert all(r in Z[i] for i, r in enumerate(designated))
        COUNTS["surviving"] += 1
        A = tuple(q for q in PRIMES if q != p)
        h = sum(F(1, q) for q in A)
        k = sum(d % q == 0 for q in A)
        values = [UG(Z, i, j, A, h) for i, j in pairs]
        for U, G in values:
            assert h - k <= U + G + sum(g for u, g in values)
            COUNTS["loss inequalities"] += 1
        for q in A:
            if k and d % q == 0:
                assert all(D(designated[i], designated[j]) % q == 0 for i, j in pairs)


def main():
    for iteration in range(18000):
        points = set()
        size = 3 + iteration % 3
        while len(points) < size:
            points.add(F(RNG.randint(-20, 20), RNG.randint(1, 27)))
        check({i: row(z) for i, z in enumerate(sorted(points))})
    assert min(COUNTS.values()) > 0
    for name, count in sorted(COUNTS.items()):
        print(name, count)


if __name__ == "__main__":
    main()
