"""Exact finite examples for short.md and moments.md, requiring Python 3.10+.

The lattice tests use vertical slices. The remaining checks use integers
or rational numbers throughout. They supplement the asymptotic proofs.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import gcd, isqrt


def interior_sites(vectors, weights, q):
    """Check open vertical slices of the zonotope with weights divided by q.

    Start at the least height. Vary nonvertical coefficients in order of
    slope to find the two ends of a slice. Twice the slope is integral in
    these examples. The first two columns are (1,0) and (0,m).
    """
    low = sum(min(0, a) * w for (a, _), w in zip(vectors, weights))
    high = sum(max(0, a) * w for (a, _), w in zip(vectors, weights))
    base = 2 * sum(b * w for (a, b), w in zip(vectors, weights) if a < 0)
    steps = sorted((2 * b // a, abs(a) * w) for (a, b), w in zip(vectors, weights) if a)
    vertical = 2 * weights[1] * vectors[1][1]

    def extreme(width, order):
        value = base
        for slope, length in order:
            amount = min(width, length)
            value += slope * amount
            width -= amount
        assert not width
        return value

    for h in range(low // q + 1, (high - 1) // q + 1):
        bottom = extreme(q * h - low, steps)
        top = extreme(q * h - low, reversed(steps)) + vertical
        for y in range(bottom // (2 * q) + 1, (top - 1) // (2 * q) + 1):
            yield h, y


def nonpointed():
    q = 5
    pool = set(product((-2, -1, 1, 2), range(-3, 4))) - {(1, 0)}
    capacities = [w for w in product(range(1, q), repeat=4) if sum(w) == 2 * q]
    total = proper = only_full = 0
    for m, (v, w) in product((2, 3, 4), combinations(sorted(pool), 2)):
        vectors = [(1, 0), (0, m), v, w]
        index = gcd(m, v[1], w[1])
        lines = {
            tuple(i for i, (c, d) in enumerate(vectors) if a * d == b * c)
            for a, b in vectors
        }
        for weights in capacities:
            if any(sum(weights[i] for i in line) >= q for line in lines):
                continue
            sites = list(interior_sites(vectors, weights, q))
            assert sites, (vectors, weights)
            total += 1
            proper += index > 1
            only_full += all(y % index for _, y in sites)
    sample = [(1, 0), (0, 2), (-1, 0), (1, 2)]
    assert list(interior_sites(sample, (1, 4, 1, 4), q)) == [(0, 1)]
    assert proper and only_full
    print(
        "open lattice slices",
        total,
        "proper subgroups",
        proper,
        "hits only outside subgroup",
        only_full,
    )


def swap():
    """Quantitative swap on three disjoint atoms modulo q."""
    count = 0
    for q in (*range(2, 9), 11):
        dist = [min(j, q - j) for j in range(q)]
        for atoms in combinations_with_replacement(product(range(q), repeat=2), 3):
            sums = {(0, 0)}
            for u, v in atoms:
                sums |= {((x + u) % q, (y + v) % q) for x, y in sums}
            eps = max(min(dist[x], dist[y]) for x, y in sums)
            assert (
                min(max(dist[x] for x, _ in sums), max(dist[y] for _, y in sums))
                <= 4 * eps
            )
            count += 1
    print("uniform row swaps", count)


def height_character():
    """Two distinct levels with a common second sum. Test the boundary nu=2(1-N) too."""
    count = 0
    for q in range(2, 13):
        for n in range(1, q + 1):
            for b in range(max(1, 2 * (q - n)), q):
                for a in range(1, q - b + 1):
                    mu, nu, N = (Fraction(v, q) for v in (a, b, n))
                    delta = mu / (mu * N + nu)
                    for k in range(q - n + 1, q):
                        z = Fraction(k, q)
                        cut = (1 - z) / N
                        lo = max(0, cut - delta)
                        hi = min(cut, 1 - delta)
                        assert lo < hi
                        s = (lo + hi) / 2
                        t = s + delta
                        r, u = z + N * s, z - 1 + N * t
                        assert all(0 < x < 1 for x in (s, t, r, u))
                        assert mu * r + nu * s == mu * u + nu * t
                        count += 1
    print("overlapping second sums", count)


def endpoints():
    """Closed extremes of the second sum and the D=2 concatenation rule."""
    extremes = joins = 0
    for q in range(2, 17):
        for U in range(q, 2 * q + 1):
            for L in range(2 * q - U + 1):
                for pos, neg in product(range(U + 1), range(L + 1)):
                    # pos, neg are absolute heights on the zero-cost terms.
                    if pos + neg < q:
                        continue
                    if pos + neg == q and not (U == L == q and pos and neg):
                        continue
                    for shift in (0, U - L - pos + neg):
                        levels = range(-neg + shift, pos + shift + 1)
                        assert len({h % q for h in levels if -L < h < U}) == q
                        extremes += 1
        for L in range(1, q):
            U = 2 * q - L
            # Units 1/(2q). Representatives lie in the closed half interval.
            for x, y in product(range(-L, U + 1), repeat=2):
                z = x + y
                if z == -2 * L:
                    x += 2 * q
                if z == 2 * U:
                    x -= 2 * q
                assert -L <= x <= U and -2 * L < x + y < 2 * U
                assert (x + y - z) % (2 * q) == 0
                joins += 1
    print("zero-cost endpoints", extremes, "closed half-interval joins", joins)


def medians():
    valid = offsets = 0
    for q in range(2, 7):
        for row in combinations_with_replacement(range(-3, 4), 2 * q):
            lo, hi = sum(row[:q]), sum(row[q:])
            if (lo // q + 1) * q < hi:
                continue
            for median in range(row[q - 1], row[q] + 1):
                assert row[0] == median or row[-1] == median
                assert sum(abs(x - median) for x in row) <= q
                valid += 1
        for width in range(q):
            for left in range(-width, 1):
                for a, b, c in product(range(left, left + width + 1), repeat=3):
                    if (a + b - c) % (2 * q) == 0:
                        assert a + b == c
                        offsets += 1
    print("one-sided integer medians", valid, "additive offset triples", offsets)


def paired_medians():
    # After reflecting signs, the deviations in each coordinate are
    # nonnegative integers with total at most q. A spare bin holds slack.
    count = 0
    for q in range(2, 6):
        rows = [
            tuple(slots.count(j) for j in range(2 * q))
            for slots in combinations_with_replacement(range(2 * q + 1), q)
        ]
        for x, y in product({tuple(sorted(r)) for r in rows}, rows):
            cells = Counter(zip(x, y))
            if max(cells.values()) >= q:
                continue
            assert cells[(0, 0)]
            # A deviation of size one in just one coordinate forces d=1.
            assert cells[(1, 0)] or cells[(0, 1)]
            count += 1
    print("coupled median configurations", count)


def tails():
    """Use a fixed tail with capacities 1/6 per type and test every field target."""
    p = 10007
    assert all(p % j for j in range(2, isqrt(p) + 1))
    count = 0
    for M, g, a, b, u, v in (
        (2, 3, 19, 22, 7, -6),
        (4, 2, 37, 38, -1, 1),
        (6, 5, 55, 56, -1, 1),
    ):
        assert a * u + b * v == 1 and a + b > 3 * 6 * M
        cap = p // (6 * M)
        for sa, sb in product((-1, 1), repeat=2):
            A, B = sa * a, sb * b
            low = (min(A, 0) + min(B, 0)) * cap
            width = (a + b) * cap
            for target in range(p):
                t = target * pow(g * M, -1, p) % p
                h = t + p * ((2 * (low - t) + width + p) // (2 * p))
                assert p < 2 * (h - low) < 2 * width - p
                k = (2 * cap * (h - low) + width) // (2 * width)
                x, y = k if sa > 0 else cap - k, k if sb > 0 else cap - k
                error = h - A * x - B * y
                x += sa * u * error
                y += sb * v * error
                assert 0 <= x <= cap and 0 <= y <= cap
                assert A * x + B * y == h
                assert g * M * h % p == target
                count += 1
    print("exact height corrections by divisible counts", count)


if __name__ == "__main__":
    nonpointed()
    swap()
    height_character()
    endpoints()
    medians()
    paired_medians()
    tails()
