"""Exact shared-center charge across speed and valuation gaps."""

from fractions import Fraction


def lengths(rows):
    out = {}
    for v in sorted(rows):
        for j in range(v):
            out.setdefault(Fraction(j, v), Fraction(1, v))
    return out


def charge(x, y):
    # Lengths omit the common positive factor 2/N.
    return sum(min(x[z], y[z]) for z in x.keys() & y.keys())


def gain(x, others):
    return sum(
        max(0, val - max(other.get(z, 0) for other in others)) for z, val in x.items()
    )


def bounds(p, k):
    H = tuple(p * i + 1 for i in range(3, 7))
    L = tuple(p * i + 2 for i in range(5, 10))
    W = tuple(j * max(H) for j in range(3, 7))
    S = (1, p)
    U = tuple(p**k * j for j in range(1, 5))
    U = tuple(x for x in U if x not in set(H + L + W + S))
    h, l, w, s, u = map(lengths, (H, L, W, S, U))
    c1, c2, c3 = charge(h, s), charge(h, w), charge(h, u)
    assert c1 <= Fraction(max(S), min(H)) * sum(s.values())
    assert c2 <= Fraction(max(H), min(W)) * sum(h.values())
    assert c3 <= Fraction(len(U), p**k)
    delta = gain(h, (l,)) - gain(h, (l, s, w, u))
    assert 0 <= delta <= c1 + c2 + c3
    return c1 > 0, c2 > 0, c3 > 0, delta > 0, delta < c1 + c2 + c3


tests = [bounds(p, k) for p in (2, 3, 5) for k in range(1, 5)]
print("lists, positive slow, positive fast, positive upper, positive loss, strict")
print(len(tests), *map(sum, zip(*tests)))
