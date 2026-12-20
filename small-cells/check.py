"""Finite identities for strip sums. All calculations are integral."""

from collections import Counter
from itertools import product
from math import gcd


def centered(x, modulus):
    return (x + modulus // 2) % modulus - modulus // 2


def cyclic():
    # Torsion points and generators of the cyclic groups used in (2).
    n = choices = pairs = 0
    for q in range(1, 16):
        torsion = list(product(range(q), repeat=2))
        generators = [y for y in torsion if gcd(q, *y) == 1]
        for x in torsion:
            d = q // gcd(q, *x)
            possible = set()
            lifts = 0
            for y in generators:
                group = frozenset((a * y[0] % q, a * y[1] % q) for a in range(q))
                if x in group:
                    lifts += 1
                    possible.add(group)
            phi = sum(gcd(a, q) == 1 for a in range(q))
            assert len(possible) * phi == lifts <= d * (q // d) ** 2
            n += 1
            choices += lifts
            for group in possible:
                for y in group:
                    if gcd(q, *x, *y) != 1:
                        continue
                    # The two vectors span a cyclic group of order q.
                    assert all((a * x[0] % q, a * x[1] % q) in group for a in range(q))
                    assert (x[0] * y[1] - x[1] * y[0]) % q == 0
                    pairs += 1
    print("Torsion tests, generators, pairs", n, choices, pairs)


def residues():
    # Here u,z have denominator T. Check both coordinates by direct lifting.
    n = one = miss = 0
    T = 19
    for r in range(1, 14):
        L = (29, 37)
        for l in range(1, 18):
            if gcd(l, r) > 1:
                continue
            for i, j in product(range(T), repeat=2):
                u = (i, j)
                z = ((i + 5 * j + r) % T, (j * j + 3 * i + l) % T)
                counts = []
                for a, b, side in zip(u, z, L):
                    counts.append(
                        sum(
                            side * abs(centered(l * (a + T * w) - r * b, T * r))
                            <= T * r
                            for w in range(r)
                        )
                    )
                good = all(
                    side * abs(centered(l * a - r * b, T)) <= r * T
                    for a, b, side in zip(u, z, L)
                )
                assert counts[0] * counts[1] == int(good)
                n += 1
                one += good
                miss += not good
    print("Lift tests, contact, no contact", n, one, miss)


def branches():
    # Simultaneous observation on a finite grid. The pair of integer
    # branches is fixed once the two target cells and ratio are fixed.
    n = ok = 0
    T = 119
    for r in range(1, 13):
        for s in range(1, 13):
            if gcd(r, s) != 1:
                continue
            cases = {}
            for t in range(T):
                for da, db in product(range(-2, 3), repeat=2):
                    z = (r * t - da) % T
                    zp = (s * t - db) % T
                    k = (r * t - z - da) // T
                    h = (s * t - zp - db) // T
                    assert r * t - z - da == k * T
                    assert abs(centered(s * z - r * zp, T)) <= 2 * (s + r)
                    pair = (k % r, h % s)
                    assert cases.setdefault((z, zp), pair) == pair
                    n += 1
            ok += len(cases)
    print("Branch lifts, distinct cell pairs", n, ok)


def core(n, B):
    out = 1
    for p in range(2, n + 1):
        if n % p:
            continue
        while n % p == 0:
            n //= p
        if p > B:
            out *= p
        if n == 1:
            break
    return out


def parents():
    parent_count = 0
    divisor_count = 0
    for Y in (2, 3, 5, 7, 11):
        N = 216
        factors = {m: core(m, Y) for m in range(1, N + 1)}
        parents = Counter()
        for d in range(1, N + 1):
            if factors[d] != d:
                continue
            for l in range(1, N // d + 1):
                assert (factors[d * l] == d) == (d % factors[l] == 0)
                if d % factors[l] == 0:
                    parents[l * d] += 1
                parent_count += 1
            for m in range(1, N + 1):
                g = gcd(m, d)
                r = d // g
                l = m // g
                assert l * d == r * m and gcd(l, r) == 1
                # Verify the reduction of a uniform residual lift.
                assert d % r == 0 and g * r == d
                divisor_count += 1
        assert parents == Counter(range(1, N + 1))
    print("Parent tests, divisor splits", parent_count, divisor_count)


if __name__ == "__main__":
    cyclic()
    residues()
    branches()
    parents()
