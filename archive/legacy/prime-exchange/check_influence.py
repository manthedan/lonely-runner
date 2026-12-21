"""Finite tests of posterior sampling and the rectangular expansion."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod


def transitions():
    tests = 0
    for gates in (range(1, 23), range(2, 45, 2), (1, 3, 4, 6, 9, 12, 18, 24, 36)):
        u = sum(F(1, n) for n in gates)
        words = [1]
        for primes in ((2, 3), (5, 7), (11, 13, 17), (19, 23)):
            # Marks are positive rationals with mass 1/x at x.
            f = Counter(F(n, k) for k in words for n in gates)
            nxt = Counter(F(n, k * p) for k in words for p in primes for n in gates)
            m = F(sum(words), len(words)) * u
            assert m == sum(F(count, len(words)) / x for x, count in f.items())
            # Send a mark x to x/p, choosing p with weights proportional to p.
            flow = Counter()
            ratio = F(0)
            for x, count in f.items():
                for p in primes:
                    y = x / p
                    w = F(count * p, len(words) * sum(primes)) / x / m
                    flow[y, p] += w
                    ratio += w * F(nxt[y], len(primes) * count)
            rhs = F(0)
            for y, count in nxt.items():
                mass = F(count, len(words) * sum(primes)) / y / m
                assert sum(flow[y, p] for p in primes) == mass
                for p in primes:
                    assert flow[y, p] == mass * F(f[y * p], count)
                    tests += 1
                rhs += mass * F(sum(y * p in f for p in primes), len(primes))
            assert ratio == rhs <= 1
            words = [p * w for p in primes for w in words]
    return tests


def samples():
    checks = lost = 0
    population = list(product(range(3), repeat=2))
    for rows in product(population, repeat=4):
        for cut in population:
            survives = [a >= cut[0] and b >= cut[1] for a, b in rows]
            missed = 0
            for i in range(len(rows)):
                if not survives[i]:
                    continue
                others = [x for j, x in enumerate(rows) if i != j and survives[j]]
                if not others or any(
                    rows[i][d] < min(x[d] for x in others) for d in range(2)
                ):
                    missed += 1
            assert missed <= 2
            lost += missed
            checks += 1
    return checks, lost


def rectangles():
    checks = 0
    for n in range(1, 6):
        all_rows = (1 << n) - 1
        for a, b, c in product(range(1 << n), repeat=3):
            # Each integer is the set of surviving rows for one slot.
            hits = a & b & c
            for s in range(1 << n):
                if s & ~hits:
                    assert s != hits
                    continue
                total = 0
                tail = all_rows ^ s
                while True:
                    union = s | tail
                    total += (-1) ** tail.bit_count() * prod(
                        (word & union) == union for word in (a, b, c)
                    )
                    if not tail:
                        break
                    tail = (tail - 1) & (all_rows ^ s)
                assert total == int(s == hits)
                checks += 1
    return checks


if __name__ == "__main__":
    assert __debug__
    print(f"Posterior coordinates {transitions()}")
    a, b = samples()
    print(f"Leave-one-out tests {a}, exclusions {b}")
    print(f"Rectangular expansions {rectangles()}")
