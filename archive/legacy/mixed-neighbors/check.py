"""Finite tests of the change of prime, two lists and interval comparison."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd, prod


def branch():
    """Residues at p, q and at the exceptional prime 7."""
    trials = distinct = totals = 0
    for p, q in permutations((2, 3, 5), 2):
        width = p * q * 49
        for j, k in product(range(p), range(q)):
            image = set()
            source = Counter()
            target = Counter()
            for u, v, w in product(range(p), range(q), range(49)):
                x = j + p * u
                a = q * ((x - j) // p)
                # The translation at p is supported there alone.
                b = q * (v * pow(p, -1, q) % q) + k
                c = q * w * pow(p, -1, 49) % 49
                image.add((a % p, b % (q * q), c))
                assert b % q == k and gcd(w, 49) == gcd(c, 49)
                source[gcd(w, 49)] += 1
                target[gcd(c, 49)] += 1
                trials += 1
            assert source == target and len(image) == width
            distinct += len(image)
        # k extra points in the chosen child. Account for one real
        # Jacobian per point and for each possible exceptional valuation.
        for k in range(4):
            for g in source:
                prob = Fraction(source[g], width)
                lhs = prob ** (k + 1) * Fraction(p, q) ** (k + 1) / p**k
                rhs = prob ** (k + 1) * Fraction(p, q) / q**k
                assert lhs == rhs
                totals += 1
    return trials, distinct, totals


def nested():
    families = tiers = old = 0
    for size in range(1, 6):
        D = set(range(size))
        edges = list(combinations(D, 2))
        for mask in range(1 << len(edges)):
            classes = [{j} for j in range(size)]
            for e, (i, j) in enumerate(edges):
                if (mask >> e) & 1:
                    c = classes[i] | classes[j]
                    for x in c:
                        classes[x] = c
            families += 1
            for choice in range(1 << size):
                A = {j for j in D if (choice >> j) & 1}
                rep = [min(c & A or c) for c in classes]
                J = set(rep)
                I = J & A
                assert I == {rep[j] for j in A}
                assert all(rep[j] in classes[j] for j in D)
                assert len(J) == sum(j == min(classes[j]) for j in D)
                tiers += 1
                # Inverse probabilities, with one factor per representative.
                factors = [2 ** (j + 1) + 1 for j in D]
                left = prod(factors[j] for j in I)
                right = prod(factors[j] for j in J)
                for i in I:
                    u = prod(factors[j] for j in I - {i})
                    v = prod(factors[j] for j in J - {i})
                    assert left * v == right * u
                    old += 1
    return families, tiers, old


S = 512
A = S // 2
B0 = 2 * S
B = 8 * S
TOL = 12
assert 16 * TOL < A


def examine(family):
    # Endpoints and lengths in units 1/S. All tests use integer arithmetic.
    x = -5 * B
    covered = total = 0
    for l, r in sorted(family):
        lo = max(-5 * B, l)
        hi = min(5 * B, r)
        total += max(0, hi - lo)
        covered += max(0, hi - max(lo, x))
        x = max(x, hi)
    U = 10 * B - covered
    V = total - covered
    assert U >= 0 and V >= 0
    cuts = all(
        (r < -S or l > S or r - l <= B0)
        and (r < -B0 - 2 * S or l > B0 + 2 * S or A <= r - l <= B)
        for l, r in family
    )
    short = [(l, r) for l, r in family if A <= r - l <= B]
    close = near = 0
    for i, (l, r) in enumerate(short):
        if abs(l + r) > 2 * B:
            continue
        others = short[:i] + short[i + 1 :]
        close += any(abs(l + r - a - b) <= A for a, b in others)
        near += any(abs(a - r) <= TOL for a, b in others)
    assert close * A <= 4 * V
    forced = cuts and 4 * (U + V) < TOL
    if forced:
        assert near
    return (1, int(forced), int(close > 0), int(not cuts))


def patterns():
    samples = []
    menu = [
        (-5 * B, -B),
        (-B, -S),
        (-S, 0),
        (0, S),
        (S, B),
        (B, 5 * B),
        (-S, S),
        (-3 * S, -S),
        (1, S + 1),
        (0, A),
        (-A, A),
        (2, 6),
        (-21 * B, 0),
        (5 * B - 1, 9 * B),
    ]
    for flags in product((False, True), repeat=len(menu)):
        samples.append(examine([v for v, y in zip(menu, flags) if y]))

    # Near tilings. Vary both ends of the root and add long outer tails.
    for step, l, r, dl, dr in product(
        (A, S, 2 * S), (-S, -A, -3, 0, 1, 4), (A, S, 2 * S), range(-4, 5), range(-4, 5)
    ):
        cells = [(l, l + r)]
        left = l - dl
        right = l + r + dr
        while left >= -B // 2:
            cells.append((left - step, left))
            left -= step
        while right <= B // 2:
            cells.append((right, right + step))
            right += step
        cells.extend([(-10 * B, left), (right, 10 * B)])
        samples.append(examine(cells))
    return tuple(map(sum, zip(*samples)))


def main():
    results = (branch(), nested(), patterns())
    assert results == (
        (35378, 35378, 72),
        (1099, 33866, 38820),
        (20758, 702, 10752, 15360),
    )
    for row in results:
        print(*row)


if __name__ == "__main__":
    main()
