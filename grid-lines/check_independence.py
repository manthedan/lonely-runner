"""Finite residue and lift counts for three lines in different grids."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product

PRIMES = (3, 5, 7, 11)
LEVEL = 2


def orientations():
    # Hold the full original frame fixed at level 2. Observe one column
    # at 3 and another at 5 in the same integral frame modulo 30.
    p, q = PRIMES[:2]
    h = LEVEL * p * q
    counts = Counter()
    for a, b, c, d in product(range(h), repeat=4):
        if (a * d - b * c - 1) % h:
            continue
        frame = (a % LEVEL, b % LEVEL, c % LEVEL, d % LEVEL)
        first = (a % p, c % p)
        second = (b % q, d % q)
        assert first != (0, 0) and second != (0, 0)
        counts[frame, first, second] += 1
    assert len(counts) == 6 * (p * p - 1) * (q * q - 1)
    assert set(counts.values()) == {p * q}
    print("Frames modulo", h, sum(counts.values()), "joint cells", len(counts))


def vectors(p):
    return [u for u in product(range(p), repeat=2) if u != (0, 0)]


def joint_lifts():
    tests = lifts = joint = 0
    third = {q: sum(j == 0 for j, _ in vectors(q)) for q in PRIMES}
    for p in PRIMES:
        for g, h in product((0, 1, -1), repeat=2):
            if g == h == 0:
                continue
            accepted = 0
            for (j, n), (k, r) in product(vectors(p), repeat=2):
                v, w = g * j, h * k
                if v % p == w % p == 0:
                    continue
                tests += 1
                delta = v * r - w * n
                assert delta == v * (r - LEVEL * w) - w * (n - LEVEL * v)
                count = sum(
                    (n - s * LEVEL * v) % p == (r - s * LEVEL * w) % p == 0
                    for s in range(p)
                )
                assert count == int(delta % p == 0)
                accepted += count
            lifts += accepted
            assert 0 < accepted <= p**3
            for q in PRIMES:
                if p == q:
                    continue
                # A single admitted source lift contributes the factor 1/p.
                mass = Fraction(accepted * third[q], p * (p * p - 1) ** 2 * (q * q - 1))
                bound = Fraction(1, p * p * q)
                bound /= (1 - Fraction(1, p * p)) ** 2 * (1 - Fraction(1, q * q))
                assert 0 < mass <= bound
                joint += 1
    print(
        "Unit anchor pairs", tests, "admitted lifts", lifts, "two-prime bounds", joint
    )


def shift_lines():
    tests = 0
    for p in PRIMES:
        for g in (1, -1, 2):
            # The two pulled-back columns in §2 have nonzero determinant
            # for any vertical residues when the two shifts are distinct.
            for j, k in product(range(1, p), repeat=2):
                for s, t in permutations(range(p), 2):
                    det_over_p = j * (t * LEVEL * g * k) - k * (s * LEVEL * g * j)
                    assert det_over_p % p
                    tests += 1
    print("Distinct-shift determinants", tests)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    orientations()
    joint_lifts()
    shift_lines()
