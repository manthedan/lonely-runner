"""Finite diagnostics for residue phases. Run with assertions enabled."""

from fractions import Fraction
from itertools import product
from math import gcd
from random import Random


def sibling_test(p, n, seed):
    rng = Random(seed)
    multiplier = rng.randint(1, n - 1)
    while gcd(multiplier, n) != 1:
        multiplier = rng.randint(1, n - 1)
    direction = rng.randrange(p), rng.randrange(p)
    a = rng.randrange(1, p)
    b = rng.randrange(p)
    labels = list(range(p))
    rng.shuffle(labels)
    target = {x for x in range(n) if rng.randrange(3) == 1} | {0}
    length = rng.randint(1, n - 1) * p
    ideal = {
        (x, y, z): labels[(a * y + b * z) % p]
        for x, y, z in product(range(n), range(p), range(p))
        if x in target
    }
    actual = dict(ideal)
    for _ in range(max(1, n * p // 3)):
        key = rng.randrange(n), rng.randrange(p), rng.randrange(p)
        if rng.randrange(3) == 0:
            actual.pop(key, None)
        else:
            actual[key] = rng.randrange(p)
    moves = len(ideal.keys() ^ actual.keys())
    moves += 2 * sum(ideal[k] != actual[k] for k in ideal.keys() & actual.keys())
    hits = [0] * p
    changes = 0
    phase_counts = {}
    # On the finite quotient the sites in a phase are a translated graph.
    for h, j, k in product(range(n), range(p), range(p)):
        correct = set()
        noisy = set()
        for t in range(length):
            key = (
                (h + t * multiplier) % n,
                (j + t * direction[0]) % p,
                (k + t * direction[1]) % p,
            )
            if key in ideal:
                correct.add(ideal[key])
            if key in actual:
                noisy.add(actual[key])
        for label in correct:
            hits[label] += 1
        changes += len(correct ^ noisy)
        phase_counts[h, j, k] = len(correct)
    # Equal predictions and the sum of symmetric differences in (9).
    assert len(set(hits)) == 1
    assert changes <= length * moves
    # Finite shifts permute all labels and moving the endpoints costs at most two.
    for (h, j, k), value in phase_counts.items():
        assert value == phase_counts[h, 0, 0]
        assert abs(value - phase_counts[(h + multiplier) % n, j, k]) <= 2
    assert max(phase_counts.values()) - min(phase_counts.values()) <= 2 * (n // 2)
    return len(phase_counts), changes


def predictions():
    # Two independent sets of three possible values per component.
    checks = 0
    for r, s, a, b in product(range(6), repeat=4):
        xs = [r, s, 5]
        ys = [a, 5, b]
        weights = (1, 0, 2), (3, 2, 1)
        first, second = weights
        joint = min(
            x + y
            for i, x in enumerate(xs)
            for j, y in enumerate(ys)
            if first[i] * second[j]
        )
        assert joint == min(x for x, w in zip(xs, first) if w) + min(ys)
        checks += 1
    return checks


def costs():
    # Units of 1/9. B is the largest of three real blocks. S and T
    # below count only their parts outside R. J counts T in R outside B.
    unit = 9
    seen = tight = 0
    for b, c, d in product(range(unit + 1), repeat=3):
        if c > b or d > b or b + c + d >= unit:
            continue
        real = b + c + d
        for s, t in product(range(unit), repeat=2):
            if s + t >= unit:
                continue
            for j in range(min(unit - s - t, c + d + 1)):
                for z in range(2 * unit + 1 - real - s - t):
                    m = z + real + s + t
                    if s + t + j >= m - unit:
                        continue
                    if max(real + s, b + j + t) > m - unit:
                        continue
                    assert z >= 2 * unit - m + b + j
                    k = sum(v > 0 for v in (b, c, d))
                    assert (k + 1) * z >= Fraction(1001, 1000) * unit + k * (
                        2 * unit - m
                    )
                    seen += 1
                    tight += z == 2 * unit - m + b
    return seen, tight


def main():
    assert __debug__
    tests = [
        sibling_test(p, n, 1000 * p + 10 * n + j)
        for p in (2, 3, 5, 7, 11, 13, 17)
        for n in (4, 7, 9)
        for j in range(4)
    ]
    print(
        "Sibling systems, phases, observed changes",
        len(tests),
        sum(t[0] for t in tests),
        sum(t[1] for t in tests),
    )
    print("Separate minima", predictions())
    print("Union tests, equalities", *costs())


if __name__ == "__main__":
    main()
