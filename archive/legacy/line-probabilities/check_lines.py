"""Exact finite examples for conditional probabilities and occupied lines."""

from fractions import Fraction as F
from itertools import combinations, pairwise, product
from math import gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def multiples():
    # Five positive multiples of one primitive horizontal and layer index.
    # At multiple c with vertical integer n, multiple d needs c | dn.
    # Give the selection pattern an arbitrary correlated law.
    labels = range(1, 6)
    bits = list(product((0, 1), repeat=5))
    wt = {
        s: 1 + (sum(d * b for d, b in zip(labels, s, strict=True)) ** 2 % 13)
        for s in bits
    }
    mass = sum(wt.values())
    intersections = {}
    for r in labels:
        for subset in combinations(labels, r):
            intersections[subset] = F(
                sum(w for s, w in wt.items() if all(s[d - 1] for d in subset)), mass
            )
    tests = 0
    for c, a, n in product(labels, range(-8, 9), range(-15, 16)):
        z = F(a, 8)
        active = [d for d in labels if d * n % c == 0 and abs(d * z) <= c]
        direct = F(sum(w for s, w in wt.items() if any(s[d - 1] for d in active)), mass)
        expanded = 0
        for subset, chance in intersections.items():
            if abs(z) * max(subset) > c:
                continue
            b = lcm(*(c // gcd(c, d) for d in subset))
            if n % b == 0:
                expanded += (-1) ** (len(subset) + 1) * chance
        assert direct == expanded
        tests += 1
    print(f"{tests} line probabilities with correlated selections")


def hits(N, V, x, b):
    winners = set()
    raw = []
    for v in sorted(V):
        n = int(v * x + F(1, 2))
        if abs(v * x - n) * N <= 1:
            winners.add(F(n, v))
            if n % b == 0:
                raw.append(v)
    return len(winners), raw


def dilation():
    n = 0
    for N, b in product(range(5, 11), range(1, 7)):
        W = [2, 3, 4, 6, 8]
        S = [1, 2, 5, 7, 10]
        cuts = {F(0), F(1)}
        for v in W + S:
            for k in range(b * v):
                for sign in (-1, 1):
                    cuts.add(F(N * k + sign, b * v * N) % 1)
        for l, r in pairwise(sorted(cuts)):
            x = (l + r) / 2
            assert hits(N, W, b * x, 1)[0] == hits(N, [b * w for w in W], x, 1)[0]
            assert hits(N, S, b * x, b)[1] == hits(N * b, S, x, 1)[1]
            n += 1
    print(f"{n} time intervals under denominator dilations")


def active(p):
    for bits in product((0, 1), repeat=len(p)):
        yield bits, prod((v if b else 1 - v) for v, b in zip(p, bits, strict=True))


def average(a, fn):
    return sum(w * fn(u) for u, w in a)


def laws():
    # Each of three probabilities occurs independently zero or twice
    # with equal chances. The count X has mean 1 even given all bits.
    # Its factorial second moment can vary given one bit.
    probs = [F(1, 5), F(2, 5), F(3, 5)]
    all_states = []
    conditionals = 0
    varied = False
    for counts in product((0, 2), repeat=3):
        p = tuple(v for v, k in zip(probs, counts, strict=True) for _ in range(k))
        states = []
        for bits, wb in active(p):
            shift = (counts[1] - 1) * (bits[0] - p[0]) if counts[0] else F(0)
            y = 1 + shift / 2
            for x, w in ((0, y / 3), (1, 1 - y / 2), (3, y / 6)):
                assert w >= 0
                states.append(((bits, x), wb * w))
                all_states.append(((p, bits, x), wb * w / 8))
        assert average(states, lambda u: 1) == 1
        assert average(states, lambda u: u[1] * (u[1] - 1)) == 1
        for size in range(4):
            for I in combinations(range(len(p)), size):
                rhs = prod(p[i] for i in I)
                subset = [(u, w) for u, w in states if all(u[0][i] for i in I)]
                assert average(subset, lambda u: 1) == rhs
                assert average(subset, lambda u: u[1]) == rhs
                if len(I) == 1 and average(subset, lambda u: u[1] * (u[1] - 1)) != rhs:
                    varied = True
                conditionals += 1
    assert varied

    def totals(fn):
        return average(all_states, lambda u: fn(*u))

    for a in probs:

        def count(p, bits, a=a):
            return sum(b for v, b in zip(p, bits, strict=True) if v == a)

        assert totals(lambda p, b, x: count(p, b)) == a
        assert totals(lambda p, b, x: x * (x - 1) * count(p, b)) == a
        for c in probs:

            def pair(p, bits, x, c=c, a=a):
                return sum(
                    bits[i] * bits[j]
                    for i, v in enumerate(p)
                    for j, w in enumerate(p)
                    if i != j and v == a and w == c
                )

            assert totals(pair) == a * c
    t = sum(probs)
    assert (
        totals(
            lambda p, b, x: (sum(p) - t) * sum(v**2 for v in p) - sum(v**3 for v in p)
        )
        == 0
    )
    print(
        f"{conditionals} conditional products, 9 weighted pair tests and 3 weighted sparse tests"
    )


if __name__ == "__main__":
    multiples()
    dilation()
    laws()
