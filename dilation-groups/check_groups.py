"""Exact small cases of the radial model and random group assignment."""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def interval(a, role):
    if role == 0:
        return F(-1), F(1)
    if role == 1:
        return F(a - 4, 5), F(2 * a + 1, 7)
    return F(-a, 7), F(2 - a, 8)


def centers(A, j, b, role):
    """Return every center and both error endpoints in units of 1/N."""
    table = {}
    for a in sorted(A):
        speed = j * b * a
        box = tuple(x / speed for x in interval(a, role))
        for n in range(speed):
            table.setdefault(F(n, speed), (box, a))
    return table


def overlap(I, L):
    return max(0, min(I[1], L[1]) - max(I[0], L[0]))


def radial(A, j, k, left, right):
    total = F(0)
    for a, c in product(A, repeat=2):
        # Expand the two masks against the finite additive measure.
        coeff = {gcd(j * a, k * c): 1}
        for t, h in ((j, a), (k, c)):
            for x in A:
                if x < h:
                    for d, value in list(coeff.items()):
                        e = gcd(d, t * x)
                        coeff[e] = coeff.get(e, 0) - value
        count = sum(d * v for d, v in coeff.items())
        assert count >= 0
        I = tuple(x / (j * a) for x in interval(a, left))
        L = tuple(x / (k * c) for x in interval(c, right))
        total += count * overlap(I, L)
    return total


def check_radial():
    cases = hits = 0
    for mask in range(1, 64):
        A = tuple(a for a in range(1, 7) if mask >> (a - 1) & 1)
        b = 1 + mask % 5
        for left, right in [(0, 0), (1, 0), (2, 1)]:
            first = {j: centers(A, j, b, left) for j in range(1, 6)}
            second = {k: centers(A, k, b, right) for k in range(1, 6)}
            for j, k in product(first, second):
                u, v = first[j], second[k]
                both = u.keys() & v.keys()
                observed = sum(overlap(u[r][0], v[r][0]) for r in both)
                formula = radial(A, j, k, left, right)
                assert formula == observed
                # A common integer dilation leaves the model integral fixed.
                assert radial(A, 2 * j, 2 * k, left, right) == formula
                cases += 1
                hits += len(both)
    print(f"{cases:,} radial identities and common dilations, {hits:,} common centers")


def check_roles():
    pairs = maps = assignments = 0
    for mask in range(1, 256):
        W = tuple(v for v in range(1, 9) if mask >> (v - 1) & 1)
        group = {v: v % 4 for v in W}
        for j, k in [(1, 2), (2, 3), (2, 4), (6, 5)]:
            for v, w in combinations(W, 2):
                if group[v] == group[w]:
                    continue
                pairs += 1
                for a, b in [(j, k), (k, j)]:
                    # Pull back an equal center n/(bw)=m/(av).
                    # The exact requirement on the original faster numerator
                    # is w | (a*n)*v.
                    possible = [n for n in range(b * w) if a * v * n % (b * w) == 0]
                    exceptional = {n for n in range(w) if v * n % w == 0}
                    assert all((a * n) % w in exceptional for n in possible)
                    assert len(possible) <= a * b * len(exceptional)
                    maps += len(possible)
            x = [0] * 4
            y = [0] * 4
            for _, a in centers(W, j, 1, 0).values():
                x[group[a]] += a + 1
            for _, a in centers(W, k, 1, 0).values():
                y[group[a]] += 9 - a
            total = 0
            for roles in product((0, 1), repeat=4):
                first = sum(u for u, role in zip(x, roles) if role == 0)
                second = sum(u for u, role in zip(y, roles) if role == 1)
                total += first * second
                assignments += 1
            distinct = sum(
                x[a] * y[b] for a, b in product(range(4), repeat=2) if a != b
            )
            assert total == 4 * distinct
    print(
        f"{pairs:,} pairs from different groups, {maps:,} pullbacks, {assignments:,} assignments"
    )


if __name__ == "__main__":
    check_radial()
    check_roles()
