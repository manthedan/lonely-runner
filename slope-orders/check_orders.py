"""Finite tests for weighted projections and the denominator rescaling."""

from itertools import combinations, product
from math import gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Enable assertions to run the checks.")


def orders():
    levels = ((2, 4), (3, 3), (5, 2))
    gamma = prod(p**k for p, k in levels)
    tests = [(p, a, k) for p, k in levels for a in range(1, k + 1)]
    labels = [d for d in range(1, gamma + 1) if not gamma % d]
    mass = {}
    # Retain each prime-power test with probability 1-1/p.
    for choose in product((0, 1), repeat=len(tests)):
        active = [i for i, bit in enumerate(choose) if bit]
        s = lcm(*(tests[i][0] ** (tests[i][2] - tests[i][1] + 1) for i in active))
        weight = prod(tests[i][0] - 1 for i in active)
        mass[s] = mass.get(s, 0) + weight
    assert sum(mass.values()) == gamma
    selected = rounded = excluded = 0
    for d, e in product(labels, repeat=2):
        v, w = gamma // d, gamma // e
        hits = sum(count for s, count in mass.items() if w % s == 0 and v % s)
        diff = d // gcd(d, e)
        assert hits * e * diff == gamma * (diff - 1)
        selected += 1
        for u, z in ((1, 5), (1, 3), (2, 5)):
            omitted = 1
            for p, a, k in tests:
                if d % (p**a):
                    continue
                t = a - u * a // z
                shift = p ** (k - t + 1)
                defect = shift // gcd(shift, v)
                assert defect % (p ** (1 + u * a // z)) == 0
                assert (w % shift == 0) == (e % (p**t) != 0)
                if e % (p**a) and w % shift:
                    omitted *= p
            assert diff % omitted == 0 and omitted ** (z - u) <= e**u
            excluded += omitted > 1
            rounded += 1
    assert excluded
    print(
        "weighted selections, rounding tests, nonempty losses",
        selected,
        rounded,
        excluded,
    )


def height(d, e):
    return max(d, e) // gcd(d, e)


def rescale():
    triples = lifts = 0
    for d, e, f in product(range(1, 61), repeat=3):
        assert height(d, f) <= height(d, e) * height(e, f)
        triples += 1
    for gamma in range(2, 46):
        for v, w in product(range(1, 76), repeat=2):
            a = v // gcd(v, gamma)
            d = gamma // gcd(v, gamma)
            G = gcd(w, gamma)
            e = gamma // G
            A, B = v // gcd(v, G), G // gcd(v, G)
            assert A == a * (e // gcd(d, e)) and B == d // gcd(d, e)
            assert max(A // a, B) == height(d, e)
            lifts += 1
    print("height triangles, rescalings", triples, lifts)


def election():
    def winners(labels):
        period = lcm(*labels)
        at = {}
        for v in sorted(labels):
            for j in range(0, period, period // v):
                at.setdefault(j, v)
        return period, at

    trials = points = increases = 0
    for size in range(2, 12):
        for labels in combinations(range(1, 12), size):
            M, original = winners(labels)
            for s in range(2, max(labels) + 1):
                kept = [v for v in labels if not v % s]
                if not kept:
                    continue
                period, reduced = winners(kept)
                assert M % period == period % s == 0
                for j, v in original.items():
                    if not v % s:
                        assert j * period % M == 0
                        assert reduced[j * period // M] == v
                for j, v in reduced.items():
                    assert reduced[(j + period // s) % period] == v
                    increases += original[j * M // period] != v
                    points += 1
                trials += 1
    assert increases
    print(
        "new elections, shifted centers, additional winners", trials, points, increases
    )


if __name__ == "__main__":
    orders()
    rescale()
    election()
