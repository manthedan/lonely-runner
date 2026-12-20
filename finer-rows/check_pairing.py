"""Exact checks of the candidate pairing identities."""

from collections import defaultdict
from itertools import combinations
from math import gcd


def candidates():
    # The middle point u is U/T. The candidate is n/b.
    # Work with q,p in [P,2P], X=T/P, 0<=qU−IT<T.
    primes = (7, 11, 13)
    P = 7
    X = 113
    T = X * P
    W = 101
    assert W * W < X * P**3
    legs = matches = bad = heavy = 0
    for U in [0, 29, 101, 173, 243, 318, 421, 444, 577, 614, 698, 759, 790]:
        for q in primes:
            I, V = divmod(q * U, T)
            repeated = defaultdict(set)
            for b in range(1, W + 1):
                for n in range((U * b - W) // T, (U * b + W) // T + 1):
                    if abs(n * T - b * U) > W or gcd(n, b) != 1:
                        continue
                    g = gcd(b, q)
                    a, c = (q * n - I * b) // g, b // g
                    assert gcd(a, c) == 1
                    assert c * g <= W and abs(a * T - c * V) * g <= q * W
                    if g == 1:
                        assert (a + c * I) % q == 0
                    for p in primes:
                        if p == q or b % p == 0:
                            continue
                        J = (-a * pow(c, -1, p)) % p
                        assert (J * b + q * n - I * b) % p == 0
                        assert (a, c) not in repeated[p, J]
                        repeated[p, J].add((a, c))
                        matches += 1
                        if g == q:
                            bad += 1
                            assert c * q <= W and abs(a * T - c * V) <= W
            for (p, J), group in repeated.items():
                assert (
                    sum(c * q <= W and abs(a * T - c * V) <= W for a, c in group) <= 1
                )
                legs += 1
                heavy += len(group) > 1
    print(
        "Legs, matches, denominator cancellations, repeated values",
        legs,
        matches,
        bad,
        heavy,
    )


def right_pairs():
    # At v=V/X enumerate all candidate lines. Two distinct primes
    # give a lattice of index pp'. Primitive vectors at c>0 have
    # distinct directions, so summing consecutive angular gaps
    # controls the count.
    primes = (5, 7, 11, 13, 17)
    X = 127
    W = 191
    classes = pairs = third = 0
    for V in range(0, X, 9):
        R = defaultdict(list)
        for c in range(1, W + 1):
            for a in range((c * V - W) // X, (c * V + W) // X + 1):
                if gcd(a, c) > 1 or abs(a * X - c * V) > W:
                    continue
                ys = [(p, -a * pow(c, -1, p) % p) for p in primes if c % p]
                for left, right in combinations(ys, 2):
                    R[left, right].append((a, c))
        for ((p, A), (q, B)), group in R.items():
            classes += 1
            assert (len(group) - 1) * p * q * X <= 4 * W**2
            for (a, c), (b, d) in combinations(group, 2):
                pairs += 1
                delta = a * d - b * c
                assert delta and delta % (p * q) == 0 and abs(delta) * X <= 2 * W**2
                common = {
                    r
                    for r in primes
                    if c % r
                    and d % r
                    and a * pow(c, -1, r) % r == b * pow(d, -1, r) % r
                }
                assert p in common and q in common
                assert all(delta % r == 0 for r in common)
                third += len(common) > 2
    print("Two-prime classes, distinct pairs, third prime", classes, pairs, third)


if __name__ == "__main__":
    candidates()
    right_pairs()
