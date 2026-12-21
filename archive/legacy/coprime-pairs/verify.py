"""Finite checks for the two-point fiber theorem. Standard library only."""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, pairwise, product
from math import ceil, floor, isqrt


def row(*entries):
    return frozenset(i % 7 for i in entries)


@lru_cache(None)
def neg(a):
    return row(*(-i for i in a))


@lru_cache(None)
def free(a, b):
    """Allowable residues in the sum row."""
    return row(*range(7)) - row(*(i + j for i in a for j in b if i or j))


def triple(a, b, c):
    return neg(c) <= free(a, b)


def compatible(a, b):
    return len(free(a, b)) >= 2 and len(free(a, neg(b))) >= 2


PAIRS = [row(*v) for v in combinations(range(7), 2)]
TRIPLES = [row(*v) for v in combinations(range(7), 3)]
MARKERS = [row(0, 1, 2), row(1, 2, 3), row(2, 3, 4)]


def shape_check():
    for k, l in [(5, 2), (4, 3)]:
        for x, y in product(combinations(range(7), k), combinations(range(7), l)):
            assert not compatible(row(*x), row(*y))
    centered = row(0, 1, 6)
    other = row(0, 2, 3)

    def dilate(a, u):
        return row(*(u * j for j in a))

    noncentral = {dilate(a, u) for a in MARKERS for u in range(1, 7)}
    assert len(noncentral) == 18
    families = [
        {dilate(a, u) for a in (centered, other, neg(other))} for u in range(1, 4)
    ]
    assert len(set.union(*families)) == 9
    remaining = set(TRIPLES) - noncentral
    for a, b in product(remaining, repeat=2):
        if compatible(a, b):
            assert any(
                x == dilate(centered, u)
                and y in (x, dilate(other, u), dilate(neg(other), u))
                for u in range(1, 7)
                for x, y in [(a, b), (b, a)]
            )
    middle = row(3, 4)
    assert free(centered, centered) == middle
    assert free(centered, middle) == centered
    assert free(centered, other) == row(0, 5)


def moments():
    # Separate the first ten primes from 13 on, bounding all other
    # possible primes and rounding upwards after each multiplication.
    R = 10000
    scale = 10**12
    t = scale
    small = (13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
    for p in range(53, R + 1, 2):
        if any(p % i == 0 for i in range(2, isqrt(p) + 1)):
            continue
        a, b = p**100, (p - 1) ** 100
        t = (t * ((p - 1) * b + a) + p * b - 1) // (p * b)
    M = Q(t, scale) * Q(R - 100, R - 200)

    def bound(c):
        s = 0
        for bits in product((0, 1), repeat=len(small)):
            z = w = Q(1)
            for bit, p in zip(bits, small):
                if bit:
                    w /= p
                    z *= Q(p, p - 1)
                else:
                    w *= Q(p - 1, p)
            s += w * min(1, M * (c * z) ** 100)
        return s

    assert bound(Q(90, 100)) < Q(47, 1000)
    assert bound(Q(89, 100)) < Q(32, 1000)
    assert bound(Q(77, 100)) < Q(2, 100000)
    assert bound(Q(72, 100)) < Q(1, 100000)
    third = Q(1, 3) - Q(7, 20000)
    assert third / 2 > Q(16, 100)
    assert third - Q(47, 1000) > Q(28, 100)
    assert third - Q(1, 100000) > Q(33297, 100000)
    assert Q(33295, 100000) - Q(1, 13) > Q(256, 1000)
    assert Q(33295, 100000) - Q(19, 65) > Q(4, 100)
    assert Q(33295, 100000) - Q(47, 1000) > Q(285, 1000)
    for p, loss in [(Q(256, 1000), Q(1, 10)), (Q(285, 1000), Q(11, 100))]:
        assert Q(33297, 100000) + 4 * p - Q(2, 13) - 2 * loss > 1


# Use doubled units for centers and defects. A pair has a unique shorter arc.
def principal(n):
    return (n + 7) % 14 - 7


CENTER = {}
HULL = {}
for start in range(7):
    for width in (1, 2, 3):
        a = row(start, start + width)
        assert a not in CENTER
        CENTER[a] = principal(2 * start + width - 7)
        HULL[a] = row(*range(start, start + width + 1))

UNIT = [a for a in PAIRS if len(HULL[a]) <= 3]


def defect(x, a, b):
    """Doubled defect at x, a, -b."""
    return principal(CENTER[x] + CENTER[a] - CENTER[b])


def filled(a, b, c):
    return triple(HULL[a], HULL[b], HULL[c])


# Ranges for a unit triple, with exact real lifts.
FILLED = {
    x: [
        (a, b, defect(x, a, b))
        for a, b in product(UNIT, repeat=2)
        if filled(x, a, neg(b))
    ]
    for x in UNIT
}
for moves in FILLED.values():
    values = [d for a, b, d in moves]
    assert max(values) - min(values) <= 6 and max(map(abs, values)) <= 4


class Tests:
    def __init__(self, y):
        self.y = y
        self.pairs = [a for a in PAIRS if compatible(y, a)]
        assert set(UNIT) <= set(self.pairs)

    @lru_cache(None)  # noqa: B019 - only three fixed marker instances.
    def moves(self, y, a):
        return [b for b in self.pairs if b <= free(y, a)]

    @lru_cache(None)  # noqa: B019 - only three fixed marker instances.
    def regular(self, x, a, b):
        if not triple(x, a, neg(b)):
            return False
        for y in (self.y, neg(self.y)):
            if not any(
                triple(x, c, neg(d)) for c in self.moves(y, a) for d in self.moves(y, b)
            ):
                return False
        return True

    def unit_triples(self):
        for a, b, c in product(self.pairs, repeat=3):
            if (
                self.regular(a, b, neg(c))
                and self.regular(b, c, neg(a))
                and self.regular(c, a, neg(b))
            ):
                assert filled(a, b, c)
                if a == b:
                    assert a in UNIT

    def transitions(self, x):
        T = [
            (a, b, defect(x, a, b))
            for a, b in product(UNIT, repeat=2)
            if self.regular(x, a, b)
        ]
        assert T and all(abs(d) < 7 for a, b, d in T)
        # Exact commutation across two unit translates.
        for (a, b, d), (c, h, f) in product(T, repeat=2):
            if abs(d - f) <= 6:
                continue  # The other difference has absolute value <= 6.
            for u in UNIT:
                if filled(u, a, neg(c)) and filled(u, b, neg(h)):
                    assert d + defect(u, b, h) == f + defect(u, a, c)
        return T


def unit_bounds():
    # B[x] is an upper bound on b(v) at v with chosen pair x, in
    # ordinary units. On each pass evaluate all lengths 1 through 11.
    B = {x: Q(2) for x in UNIT}
    for _ in range(4):
        next_B = B.copy()
        for x in UNIT:
            values = {x: Q(0)}
            for length in range(1, 12):
                new = {}
                for a, c, e in FILLED[x]:
                    if a in values:
                        new[c] = max(new.get(c, -100), values[a] + Q(e, 2))
                values = new
                assert values
                bound = max(s + B[c] for c, s in values.items()) / (length + 1)
                next_B[x] = min(next_B[x], bound)
        B = next_B
    assert max(B.values()) < Q(1251, 1000)
    return B


B = unit_bounds()
LOWER = [Q(t, 1000) for t in [1545, 1795, 1795, 1795, 1772, 1795, 1795]]
TINY = Q(112, 1000)
THREE = row(0, 3)


def costs(x, j, T):
    return [(a, c, Q((2 * j - CENTER[x]) % 14 + e, 2)) for a, c, e in T]


def lower_bound(x, j, T):
    # Minimize the sum of the eleven costs minus the two endpoint bounds.
    steps = costs(x, j, T)
    values = {a: -B[a] for a in UNIT}
    for _ in range(11):
        new = {}
        for a, c, cost in steps:
            if a in values:
                new[c] = min(new.get(c, 1000), values[a] + cost)
        values = new
    assert values
    assert all(value - B[neg(c)] >= 11 * LOWER[j] for c, value in values.items())


def special(T):
    steps = costs(THREE, 0, T)

    def traverse(nodes, sums, low, high, length):
        k = len(nodes)
        if k == length + 1:
            if length == 11:
                assert low >= LOWER[0] or (-TINY <= low and high <= TINY)
            else:
                assert nodes[1] in (row(0, 1), row(0, 6))
            return
        for a, c, cost in steps:
            if a != nodes[-1]:
                continue
            s = sums[-1] + cost
            l, h = low, high
            for i, (node, t) in enumerate(zip(nodes, sums)):
                l = max(l, (s - t - B[node] - B[neg(c)]) / (k - i))
                h = min(h, (s - t + B[neg(node)] + B[c]) / (k - i))
            if l <= h:
                traverse(nodes + [c], sums + [s], l, h, length)

    for start in UNIT:
        traverse([start], [Q(0)], Q(-20), Q(20), 11)
        traverse([start], [Q(0)], -TINY, TINY, 2)
    for a in (row(0, 1), row(0, 6)):
        assert (Q((-CENTER[a]) % 14, 2) - B[neg(a)]) > Q(7, 5)
        assert (Q((-CENTER[a]) % 14, 2) + B[a]) < 7 - Q(7, 5)


def verify_translates(y):
    tests = Tests(y)
    tests.unit_triples()
    count = 0
    for x in PAIRS:
        T = tests.transitions(x)
        count += len(T)
        for j in x:
            if (x, j) == (THREE, 0):
                special(T)
            else:
                lower_bound(x, j, T)
    print("Marker", sorted(y), "pair transitions", count)


def orbit_counts():
    mean_min = Q(7, 3) - Q(7, 20000)
    a = [u / 7 for u in LOWER]
    assert 7 - 2 * sum(a) == Q(436, 125)
    for k in range(13, 500, 2):
        if any(k % p == 0 for p in (3, 5, 7, 11)):
            continue
        left = [(a[j] - Q(j, 7)) * k for j in range(7)]
        right = [(1 - a[-j] - Q(j, 7)) * k for j in range(7)]
        knots = sorted({Q(0), Q(1), *(x % 1 for x in left + right)})
        offsets = knots + [(u + v) / 2 for u, v in pairwise(knots)]
        for d in offsets:
            sizes = [floor(y - d) - ceil(x - d) + 1 for x, y in zip(left, right)]
            for s in (ceil(a[0] * k), k // 4):  # endpoints by convexity
                if not a[0] * k <= s < Q(k, 4):
                    continue
                value = Q(sizes[0] + sum(max(s, l - s) for l in sizes[1:]), k)
                if (k, s) in ((13, 3), (31, 7)):
                    assert min(sizes[1:]) >= 2 * s
                    assert value >= (Q(2) if k == 13 else Q(65, 31))
                    if d not in (0, 1):
                        continue
                assert value < Q(2183, 1000), (k, s, d, value)

    for tau in (a[0], Q(1, 4)):
        upper = (
            1 - 2 * a[0] + sum(max(tau, 1 - a[j] - a[-j] - tau) for j in range(1, 7))
        )
        assert upper + Q(7, 500) < Q(2183, 1000)

    assert Q(49, 60) * Q(2183, 1000) + Q(11, 60) * 3 + Q(1, 100000) < mean_min
    for k, s, m in [(13, 3, Q(2)), (31, 7, Q(65, 31))]:
        mean = Q(436, 125) + Q(7, 13 * k) - Q(6 * s, k)
        assert mean + Q(11, 60) * (3 - m) + Q(1, 100000) < mean_min


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    shape_check()
    moments()
    for y in MARKERS:
        verify_translates(y)
    orbit_counts()
    print("Verified extended moments and orbit bounds from 13 on.")
    print("All checks passed.")
