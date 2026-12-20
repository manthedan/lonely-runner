"""Exact checks of shifted masks, spacing, and residue packing."""

from collections import Counter
from itertools import combinations, product
from math import gcd, lcm


def nonempty(n):
    for k in range(1, n + 1):
        yield from combinations(range(n), k)


def shifted_masks(n=7):
    subsets = products = 0
    for inds in nonempty(n):
        U = {3 * j + 7 for j in inds}
        for sub in nonempty(len(inds)):
            A = {3 * inds[j] + 7 for j in sub}
            shifts = {u - a for u, a in product(U, A)}
            assert shifts <= {v - w for v, w in product(U, U)}
            poly = Counter(a + h for h in shifts for a in A if a + h in U)
            assert poly == Counter({v: len(A) for v in U})
            subsets += 1
            products += sum(poly.values())
    return subsets, products


def complete_orthogonality(n=7):
    # Check formally in the variables e(y) and the primitive d-th root.
    # For each nonprincipal order the complete geometric sum vanishes.
    grouped = surviving = cancelled = 0
    for J in nonempty(n):
        for d in range(1, 10):
            M = max(Counter(j % d for j in J).values())
            for w in ({j: 1 for j in J}, {j: j for j in J}):
                autocorr = Counter()
                for j, k in product(J, repeat=2):
                    autocorr[j - k] += w[j] * w[k]
                direct = Counter()
                for a, c in autocorr.items():
                    order = d // gcd(a, d)
                    frequencies = Counter((r * a) % d for r in range(d))
                    assert frequencies == Counter(
                        {r * (d // order): d // order for r in range(order)}
                    )
                    if order == 1:
                        direct[a] += c * d
                        surviving += 1
                    else:
                        cancelled += 1
                expected = Counter()
                for j, k in product(J, repeat=2):
                    if (j - k) % d == 0:
                        expected[j - k] += w[j] * w[k] * d
                assert direct == expected
                assert sum(direct.values()) <= d * M * sum(c * c for c in w.values())
                grouped += 1
    return grouped, surviving, cancelled


def refine():
    trials = steps = overlaps = 0
    for T, G in product((6, 13, 24, 57, 80), (1, 2, 5)):
        for moduli in combinations(range(2, 11), 3):
            overlap = 1
            for d, e in combinations(moduli, 2):
                overlap *= gcd(d, e)
            assert lcm(*moduli) * overlap >= moduli[0] * moduli[1] * moduli[2]
            overlaps += int(overlap > 1)
            for a, b in product((1, 3, 5), (2, 7)):
                A = [11 + G * j for j in range(T + 1) if (a * j * j + j) % b <= b // 2]
                step = G
                for d in moduli:
                    counts = Counter(x % (G * d) for x in A)
                    r, m = counts.most_common(1)[0]
                    assert m * len(counts) >= len(A)
                    step = lcm(step, G * d)
                    A = [x for x in A if x % (G * d) == r]
                    assert len({x % step for x in A}) == 1
                    assert len(A) <= 1 + G * T // step
                    steps += 1
                assert step == G * lcm(*moduli)
                trials += 1
    return trials, steps, overlaps


if __name__ == "__main__":
    print("arbitrary subsets, shifted coefficients", *shifted_masks())
    print("orthogonality sums, principal and vanishing lags", *complete_orthogonality())
    print("CRT chains, restrictions, shared moduli", *refine())
