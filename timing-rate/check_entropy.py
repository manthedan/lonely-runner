"""Exact finite entropy identities, using integer products instead of logarithms."""

import random
from collections import Counter
from fractions import Fraction
from itertools import product


def log_count(v):
    # For an equally weighted sample of length N, this value is exp(N H(v)).
    N = len(v)
    out = Fraction(N**N, 1)
    for n in Counter(v).values():
        out /= n**n
    return out


def pair(a, b):
    return list(zip(a, b))


def cond(a, given):
    return log_count(pair(a, given)) / log_count(given)


def mutual(a, b, given):
    return cond(a, given) * cond(b, given) / cond(pair(a, b), given)


bound = chain = medians = 0
rng = random.Random(271828)
for p in (2, 3, 5):
    for r in (2, 3, 5):
        if r == p:
            continue
        for trial in range(60):
            observations = list(range(r * 6))
            earlier = [(i % 3,) for i in observations]
            V = [
                [tuple(rng.randrange(3) for _ in range(p)) for i in observations]
                for _ in range(r)
            ]
            A = V[0]
            B = list(zip(*V[1:]))
            all_joint = list(zip(*V))
            deficit = Fraction(1, 1) / cond(all_joint, earlier)
            for cell in V:
                deficit *= cond(cell, earlier)
            Y = [tuple(a % 2 for a in v) for v in A]
            outside = [sum(sum(v) for v in b) % r for b in B]
            assert 1 <= mutual(Y, outside, earlier) <= mutual(A, B, earlier) <= deficit
            bound += 1
            fields = pair(earlier, outside)
            cells = list(zip(*Y))
            total = Fraction(1, 1)
            for cell in cells:
                total *= cond(cell, fields)
            assert cond(Y, fields) <= total
            assert cond(Y, earlier) == cond(Y, fields) * mutual(Y, outside, earlier)
            chain += 1

for ns in product(range(4), repeat=5):
    mass = sum(ns)
    if not mass:
        continue
    h = next(i for i in range(1, 6) if 2 * sum(ns[:i]) >= mass)
    for L in range(1, 6):
        assert mass * int(h <= L) <= 2 * sum(ns[:L])
        medians += 1
print("conditional information bounds", bound, "chain identities", chain)
print("lower median cuts", medians)
