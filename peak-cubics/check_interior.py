"""Exact finite samples for the signed sums and addition argument."""

from collections import Counter, defaultdict
from itertools import product
from math import gcd


def defect_tests():
    comparisons = carries = all_units = small_positive = 0
    for p in (2, 3, 5, 17):
        for d in range(1, 13):
            # Test lifts f(a) = a mod p, including p | d.
            if p <= 3:
                fs = (
                    [i + p * h[i] for i in range(p)]
                    for h in product(range(d), repeat=p)
                )
            else:
                fs = (
                    (
                        [d * i * pow(d, -1, p) + p * (i == b) for i in range(p)]
                        for b in range(p)
                    )
                    if d % p
                    else []
                )
            for f in fs:
                h = p * d

                def cost(z, h=h):
                    return h // gcd(z, h)

                err = [
                    f[a] + f[b] - f[(a + b) % p] for a, b in product(range(p), repeat=2)
                ]
                threshold = max(map(cost, err))
                for r in range(2, d + 1):
                    if d % r:
                        continue
                    q = r * gcd(p, r)
                    # q/r = gcd(q,p), enough even for composite r.
                    assert q <= h and h % q == 0 and q // gcd(p, q) == r
                    bad = sum(z % q != 0 for z in err)
                    small_positive += 0 < 6 * bad < p * p
                    for m in range(p):
                        loss = sum((f[(a + m) % p] - f[a]) % r != 0 for a in range(p))
                        assert p * loss <= 6 * bad
                        all_units += 1

                # Compare (I3) to the exact worst denominator in (I1)-(I2).
                for m in range(h):
                    threshold_m = max(cost(m + f[a] - f[(a + m) % p]) for a in range(p))
                    assert d // gcd(d, m) <= max(threshold, threshold_m) ** 7
                    comparisons += 1
                    carries += d % p == 0
    assert small_positive > 0 and carries > 0
    print(
        "shift comparisons, shared prime, local tests, small losses",
        comparisons,
        carries,
        all_units,
        small_positive,
    )


def shift_tests():
    tests = coefficients = negative = 0
    for xs in ((1, 2, 3, 7), (2, 4, 6), (3, 8, 10)):
        delta = {i - j for i, j in product(xs, repeat=2)}
        for length in (1, 2, 3, 4):
            masks = tuple(product(delta, repeat=length - 1))
            rows = [
                (shifts, [i for i in xs if all(i + h in xs for h in shifts)])
                for shifts in masks
            ]
            rows = [row for row in rows if row[1]]

            # Compare the two trigonometric polynomials coefficient by coefficient.
            for m in product((-3, -1, 2, 4), repeat=length):
                d = sum(m)
                left = Counter(
                    sum(i * j for i, j in zip(m, ys))
                    for ys in product(xs, repeat=length)
                )
                right = Counter()
                for h, entries in rows:
                    off = sum(i * j for i, j in zip(m[1:], h))
                    for y in entries:
                        right[off + d * y] += 1
                assert left == right
                tests += 1
                negative += min(m) < 0
                coefficients += len(left)
    print(
        "mask polynomials, coefficients, with negatives", tests, coefficients, negative
    )


def projections():
    n = hits = 0
    for p in (2, 3, 7, 11):
        for v, w in product(range(1, 12), repeat=2):
            if (v * w) % p == 0:
                continue
            preimages = defaultdict(list)
            for l, m, b in product(range(4), range(4), range(p)):
                if w * l == v * m:
                    continue
                i = p * l - b * v
                j = p * m - b * w
                assert w * i - v * j == p * (w * l - v * m)
                assert -i * pow(v, -1, p) % p == b
                preimages[(i, j)].append((l, m, b))
                hits += 1
            assert all(len(entries) == 1 for entries in preimages.values())
            n += 1
    print("projection pairs, branches", n, hits)


if __name__ == "__main__":
    defect_tests()
    shift_tests()
    projections()
