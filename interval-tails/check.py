"""Exact finite checks for intervals at repeated reduced fractions."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import ceil, floor, gcd


def two(j):
    return F(2) ** j


def envelopes(rows):
    result = defaultdict(Counter)
    for q, a, r in rows:
        result[q][r] += a
    for band in result.values():
        assert all(sum(a for r, a in band.items() if s <= r < 2 * s) <= 1 for s in band)
    return result


def levels():
    tests = 0
    for q in range(1, 16):
        rows = [
            (q, F((i * j + q) % 3 + 1, 8), F(j, 3) * two(i))
            for i in range(-5, 9)
            for j in (3, 4)
        ]
        band = envelopes(rows)[q]
        R = sum(r * a for r, a in band.items())
        partial = []
        total = F(0)
        for r, a in sorted(band.items(), reverse=True):
            total += a
            partial.append((r, total))
        for k in range(1, int(total * 16) + 1):
            s = F(k, 16)
            r = next(r for r, h in partial if h >= s)
            if s >= 1:
                assert two(floor(s) - 1) * r <= R
            tests += 1
        # Below j=-3 the largest radius contributes to every level.
        layer_mass = two(-3) * max(band)
        for j in range(-3, 10):
            layer_mass += two(j) * max(
                (r for r, h in partial if h >= two(j)), default=0
            )
        assert total < two(10) and R <= layer_mass <= 2 * R
    return tests


def overlap(a, b, c, d):
    return max(0, min(b, d) - max(a, c))


def pieces(q, r):
    return [
        (F(b, q), F(b, q) - r, F(b, q) + r)
        for b in range(ceil(-q * r), floor(q * (1 + r)) + 1)
        if gcd(b, q) == 1
    ]


def pairs():
    # Compare the clipped period [0,1] with one representative per joint translate.
    rows = [
        (q, F(i + 1, 4), F(1 + q % 3, q) * two(2 * i - 2))
        for q in range(1, 9)
        for i in range(3)
    ]
    envelopes(rows)
    tests = equal = images = 0
    for (q, a, r), (s, b, v) in product(rows, rows):
        A = q * s // gcd(q, s)
        exact, unfolded = Counter(), Counter()
        for (x, l, h), (y, L, H) in product(pieces(q, r), pieces(s, v)):
            mass = a * b * overlap(max(l, L), min(h, H), 0, 1)
            if x != y and mass > 0:
                k = (y - x) * A
                assert k.denominator == 1 and gcd(k.numerator, A // gcd(q, s)) == 1
                exact[int(k)] += mass
        for n in range(q):
            if gcd(n, q) != 1:
                continue
            x = F(n, q)
            for m in range(ceil(s * (x - r - v)), floor(s * (x + r + v)) + 1):
                if gcd(m, s) != 1:
                    continue
                y = F(m, s)
                if x == y:
                    continue
                h = a * b * overlap(x - r, x + r, y - v, y + v)
                if h > 0:
                    unfolded[int((y - x) * A)] += h
                    images += 1
        assert exact == unfolded
        tests += 1
        equal += q == s
    return tests, equal, images


def cases():
    counts = Counter()
    d = 2**24
    t = F(1, d)
    for K in (64, 119, 128, 256):
        b = K.bit_length() - 7
        for primary in (0, 1, 2, K // 2, K - 2, K - 1, K):
            for weight in (F(1), F(1, 4)):
                # Remainder composed of many single-row centers near 1/d.
                rows = [(d, F(1), F(1, 32 * d) * two(-i)) for i in range(primary)]
                for i in range(1, 1 + ceil((K - primary) / weight)):
                    q = d + i
                    rows.append((q, weight, 2 * (t - F(1, q))))
                local = Counter()
                for q, a, r in rows:
                    assert ceil(q * (t - r)) == floor(q * (t + r)) == 1
                    local[q] += a
                assert sum(local.values()) == K
                upper = 2 * sum(q * a * r for q, a, r in rows)
                assert K >= 64 * max(1, upper)
                H = max(local.values())
                if H >= K - 1:
                    counts["single"] += 1
                elif H >= two(b):
                    counts["mixed"] += 1
                    assert sum(local.values()) - H > 1
                else:
                    counts["levels"] += 1
                    found = False
                    bands = envelopes(rows)
                    for j in range(-2, b + 1):
                        x = sum(a >= two(j) for a in local.values())
                        # All radii of a repeated denominator are nested by construction.
                        cap = 2 * sum(
                            q
                            * max(
                                (
                                    r
                                    for r in band
                                    if sum(a for h, a in band.items() if h >= r)
                                    >= two(j)
                                ),
                                default=0,
                            )
                            for q, band in bands.items()
                        )
                        if x >= 2 + 2 * cap + F(K, 64 * (1 + abs(j)) ** 2) * two(-j):
                            found = True
                    assert found
    return counts["single"], counts["mixed"], counts["levels"]


def branches():
    events = hits = branches_used = triples = 0
    L = 24
    N = 2 * L * L
    D = L**16
    rho = F(1, 4 * L * N)
    for G in (3, 5, 7):
        rows = [
            ((b - L - 1) // (L // 3), a, b, a + D * b)
            for b in range(L + 1, 2 * L + 1)
            for a in range(1, L + 1)
            if gcd(a, b) == 1 and (a + D * b) % G
        ]
        for q in range(2, 6):
            if q % G == 0:
                continue
            for r, s in product(range(1, q), range(q)):
                if gcd(q, r) > 1:
                    continue
                k = round(F(D * r - s, q)) + 2
                x = (k + F(s, q)) / D + rho / (3 * D)
                assert abs(x - F(r, q)) < rho and abs(D * x - k - F(s, q)) < rho
                blocks = Counter()
                centers = set()
                first = Counter()
                for block, a, b, v in rows:
                    if (a * r + b * s) % q:
                        continue
                    m = round(v * x)
                    assert abs(v * x - m) < F(1, N)
                    z = F(m, v)
                    assert z.denominator > 2 * L**2 and z not in centers
                    centers.add(z)
                    blocks[block] += 1
                    hits += 1
                    if block == 0:
                        good = [j for j in range(G) if (m + v * j) % G == 0]
                        assert len(good) == 1
                        j = good[0]
                        n = (m + v * j) // G
                        assert gcd(n, v) == gcd(m, v)
                        assert abs(v * (x + j) / G - n) < F(1, N)
                        assert F(n, v).denominator > 2 * L**2
                        first[j] += 1
                        branches_used += 1
                assert min(blocks[i] for i in range(3)) > 0
                assert sum(first.values()) == blocks[0]
                triples += sum(first.values()) * blocks[1] * blocks[2]
                events += 1
    return events, hits, branches_used, triples


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    print("levels", levels())
    print("pairs", *pairs())
    print("cases", *cases())
    print("branches", *branches())
