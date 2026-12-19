"""Finite identities for the simultaneous void tests and source assignments."""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm


def intervals(labels):
    """Unfold by ordinary centers, counting each with its longest duration."""
    values = {}
    for h in sorted(labels, reverse=True):
        for k in range(h):
            values[F(k, h)] = F(2, h)
    return values


def marked_duration(values, a, q):
    # Finite coset a and dilation q. Time widths are divided by q.
    return values.get(q * a % 1, 0) / q if q * a % 1 in values else F(0)


def check_windows():
    count = 0
    for m in range(1, 5):
        for H in combinations(range(1, 10), m):
            T = H[::2]
            S = H[1:] or H
            f, g = intervals(T), intervals(S)
            for q, r in ((2, 3), (3, 6), (4, 2), (1, 5)):
                combined = {q * h for h in T} | {r * h for h in S}
                # The only cosets with a contribution have order dividing
                # at least one label in the dilated lists.
                cosets = {F(k, h) for h in combined for k in range(h)}
                predicted = {}
                for a in cosets:
                    x, y = marked_duration(f, a, q), marked_duration(g, a, r)
                    predicted[a] = max(x, y)
                    count += 1
                assert predicted == intervals(combined)
                assert sum(intervals({q * h for h in T}).values()) == sum(f.values())
    print("Finite-coordinate window comparisons", count)


def overlap(v, w, p, a, b, n):
    """Average overlap times N squared, computed on a common integer mesh."""
    P = p**a
    d = lcm(v, w, P)
    left, right = d // v, d // w
    # Coordinates are measured in units 1/(d*N).
    total = 0
    step = lcm(v, w)
    for j in range(b, P, p):
        for k in range(step):
            x = (k * (d // step) + j * (d // P)) % d
            assert x
            gap = n * min(x, d - x)
            total += min(2 * min(left, right), max(0, left + right - gap))
    return F(n * gcd(v, w) * total, d * (P // p))


def check_shifts():
    count = positive = 0
    for p in (2, 3, 5):
        for a in range(1, 4):
            speeds = [h for h in range(1, 12) if h % (p**a)]
            for n, v, w, b in product((7, 11, 17), speeds, speeds, range(1, p)):
                cost = overlap(v, w, p, a, b, n)
                assert cost <= 4 * p
                positive += cost > 0
                count += 1
    assert positive
    print("Shifted comparisons", count, "positive", positive)


def election(v, d, rho, labels):
    candidates = [w for w in labels if w % d == 0]
    return candidates[(d + 3 * rho + rho**2) % len(candidates)] == v


def check_assignments():
    """Test transformed numerators on a residue-dependent election."""
    count = strict = 0
    for D, Q in product(range(1, 7), (2, 3, 5, 6, 10, 15)):
        if gcd(D, Q) != 1:
            continue
        labels = range(1, 3 * Q + 6)
        ordinary, higher = set(), set()
        for v in labels:
            for n in range(v * D):
                if gcd(n, gcd(v, Q)) != 1:
                    continue
                g = gcd(n, v)
                d = v // g
                r = n // g % D
                z = F(n, v)
                if election(v, d, Q * r % D, labels):
                    assert z not in ordinary
                    ordinary.add(z)
                count += 1
                if v % Q:
                    continue
                assert gcd(Q * n, v) == Q * g
                assert d % Q == 0
                image = Q * z % D
                assert image.denominator == d // Q
                assert image.numerator % D == r
                if election(v, d // Q, r, labels):
                    assert z not in higher
                    higher.add(z)
                strict += 1
    print("Source decisions", count, "strict decisions", strict)


if __name__ == "__main__":
    check_windows()
    check_shifts()
    check_assignments()
