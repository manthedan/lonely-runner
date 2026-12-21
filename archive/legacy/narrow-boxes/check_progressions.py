"""Finite arithmetic tests for progressions and rational arcs."""

from collections import Counter, defaultdict
from itertools import permutations, product
from math import gcd, isqrt, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def primes(D):
    return [
        p
        for p in range(D, 2 * D + 1)
        if p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))
    ]


def distance(x, modulus):
    t = x % modulus
    return min(t, modulus - t)


def groups():
    # Test the two determinant cases in the fourth moment by direct grouping.
    counts = Counter()
    for I, J, L in ((1, 4, 7), (2, 3, 8), (3, 3, 5), (4, 2, 6)):
        labels = [(x, m) for x in range(-I, I + 1) if x for m in range(-J, J + 1)]
        grouped = defaultdict(Counter)
        for j in range(1, L + 1):
            for k in range(1, L + 1):
                d = j - k
                if not d:
                    continue
                for (x, m), (y, v) in product(labels, repeat=2):
                    p, q, n, l = x - y, m - v, j * x - k * y, j * m - k * v
                    assert p * l - q * n == d * (x * v - y * m)
                    assert (n - k * p, l - k * q) == (d * x, d * m)
                    grouped[p, q, n, l][d] += 1
        for (p, q, n, l), ds in grouped.items():
            for d, c in ds.items():
                assert c * abs(d) <= abs(d) + L * gcd(d, p, q)
                if p * l - q * n:
                    assert (p * l - q * n) % d == 0
                elif not p and not q:
                    assert n != 0 and n % d == 0
            counts[0 if p * l - q * n else (1 if p or q else 2)] += 1
        assert sum(sum(ds.values()) for ds in grouped.values()) == len(
            labels
        ) ** 2 * L * (L - 1)
    print(
        sum(counts.values()),
        "frequency groups,",
        counts[1] + counts[2],
        "with determinant zero,",
        counts[2],
        "with both differences zero",
    )


def ap_decomposition():
    tests = branches = 0
    for D, Y, L in ((3, 12, 3), (5, 30, 4), (7, 98, 7), (11, 330, 9)):
        ps = primes(D)
        assert prod(ps) > Y
        for order in permutations(ps):
            for l, r in ((1, Y), (-Y, -1), (Y // 3, 2 * Y // 3), (-Y, -Y)):
                seen = Counter()
                m = 1
                for b in order:
                    if m <= Y:
                        for s in range(l + b, r + b * L + 1):
                            if s % b == 0:
                                continue
                            js = [j for j in range(1, L + 1) if l <= s - j * b <= r]
                            if js:
                                assert max(js) - min(js) + 1 == len(js)
                                residue = s * pow(b, -1, m) % m
                                for j in js:
                                    h = s - j * b
                                    assert (h % m == 0) == (j % m == residue)
                                    if h % m == 0:
                                        seen[h] += 1
                    m *= b
                    branches += 1
                assert seen == Counter({h: L for h in range(l, r + 1)})
                tests += 1
    print(tests, "signed interval decompositions over", branches, "prime choices")


def short_frequencies():
    total = 0
    for I, L, D in ((1, 6, 3), (2, 5, 5), (4, 4, 7), (6, 3, 11)):
        Y = L * D
        indices = {
            (x - y, j * x - k * y)
            for x in range(-I, I + 1)
            if x
            for y in range(-I, I + 1)
            if y
            for j in range(1, L + 1)
            for k in range(1, L + 1)
            if k != j
        }
        ps = primes(D)
        assert (0, 0) not in indices
        aggregate = Counter()
        for b in ps:
            freq = Counter(
                s * p - b * n for s in range(-Y, 2 * Y + 1) if s % b for p, n in indices
            )
            for a, c in freq.items():
                if not a or a % b:
                    assert c <= 4 * I * (3 * Y // b + 1)
                else:
                    assert c <= (4 * I + 1) * (3 * Y + 1)
                total += 1
            aggregate.update(freq)
        for a, c in aggregate.items():
            exceptional = sum(1 for b in ps if a and a % b == 0)
            assert c <= (
                len(ps) * 4 * I * (3 * Y // D + 1)
                + exceptional * (4 * I + 1) * (3 * Y + 1)
            )
    print(total, "short-angle frequency counts")


def torus():
    rectangles = samples = 0
    for D, L in ((3, 2), (3, 3), (3, 4), (5, 2), (5, 3)):
        Y = L * D
        J = Y * D**2
        R = Y * D
        mod = Y * J
        assert mod == R * R
        ell = [
            min(max(q, distance(q * t, mod)) for q in range(1, R + 1))
            for t in range(mod)
        ]
        bins = defaultdict(list)
        for b in primes(D):
            for s in range(-Y, 2 * Y + 1):
                if s % b == 0:
                    continue
                for t in range(mod):
                    bins[(t * s % mod) // Y, (-t * b % mod) // D].append((s, b, t))
                    samples += 1
        for bucket in bins.values():
            s, b, t = max(bucket, key=lambda row: ell[row[-1]])
            seen = set()
            mult = Counter()
            for r, c, u in bucket:
                if (r, c) in seen:
                    continue
                seen.add((r, c))
                det = b * r - c * s
                assert abs(det) <= 8 * R
                assert distance(det * t, mod) <= 4 * R
                mult[det] += 1
            assert max(mult.values()) <= 2
            assert len(mult) * ell[t] <= 256 * R
            rectangles += 1
    print(samples, "rational torus samples in", rectangles, "occupied rectangles")


def visits():
    total = 0
    for Y, Q in ((9, 7), (16, 10), (21, 15), (40, 28)):
        J = 32 * Q
        base = Y * J
        for q in range(1, Q + 1):
            for g in range(q):
                if gcd(g, q) != 1:
                    continue
                for z in range(-Q, Q + 1):
                    # u = g/q + z/(q*base), with real offset w=z/q.
                    U = max(q, abs(z))
                    num, den = g * base + z, q * base
                    ell = min(
                        max(q * d, distance(num * d, den)) for d in range(1, Q + 1)
                    )
                    assert ell == q * U
                    cells = defaultdict(list)
                    for h in range(-6 * Y, 6 * Y + 1):
                        cells[(h * num % den) // (q * Y)].append(h)
                    for hs in cells.values():
                        if len(hs) > 1:
                            assert len({h % q for h in hs}) == 1
                            assert (len(hs) - 1) * U <= 12 * Y
                    total += 1
    print(total, "rational offsets and repeated-cell counts")


if __name__ == "__main__":
    groups()
    ap_decomposition()
    short_frequencies()
    torus()
    visits()
