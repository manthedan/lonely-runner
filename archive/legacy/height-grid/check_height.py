"""Finite strip, cyclic projection and lattice moment checks."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, pairwise, product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def strips():
    tests = pairs = 0
    for slope in [F(1, 3), F(19, 37), F(17, 67), F(13, 127), F(-11, 71)]:
        a, b = slope.as_integer_ratio()
        for limit in [8, 17, 25, 32, 49, 60, 100, 195]:
            for bound in [0, 1, 2, 4, 8, 13, 17]:
                points = []
                for s in range(1, limit + 1):
                    lo = -((bound - s * a) // b)
                    hi = (s * a + bound) // b
                    for p in range(lo, hi + 1):
                        if gcd(s, p) == 1:
                            points.append((F(p, s), s, p))
                points.sort()
                dets = [s * q - t * p for (_, s, p), (_, t, q) in pairwise(points)]
                assert all(d >= 1 for d in dets)
                assert b * sum(dets) <= 4 * limit * bound
                assert b * (len(points) - 1) <= 4 * limit * bound
                tests += 1
                pairs += len(dets)
    print("Primitive strips", tests, "consecutive determinants", pairs)


def mobius(n):
    out = 1
    p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            out = -out
        p += 1
    return -out if n > 1 else out


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def projected():
    tests = lifts = hits = 0
    for s in range(2, 25):
        ds = divisors(s)
        # Ramanujan sums for the characters of exact order d.
        ram = {
            d: [sum(e * mobius(d // e) for e in divisors(gcd(x, d))) for x in range(s)]
            for d in ds
        }
        for v in range(1, 20):
            a, q = F(v, s).as_integer_ratio()
            for j in range(-1, a + 2):
                h = []
                for y in range(s):
                    n = F(a * y + j, q)
                    h.append(gcd(n.numerator, v) if n.denominator == 1 else 0)
                corr = [sum(h[i] * h[(i + x) % s] for i in range(s)) for x in range(s)]
                energy = {d: sum(x * w for x, w in zip(corr, ram[d])) for d in ds}
                assert all(x >= 0 for x in energy.values())
                for D in ds:
                    U = s // D
                    A, d = F(v, U).as_integer_ratio()
                    assert A == a * D // gcd(D, q) and d == q // gcd(D, q)
                    rows = [0] * D
                    for y in range(s):
                        yp, i = divmod(y, D)
                        zp = F(j + a * i, a * D)
                        np = A * (zp + yp) / d
                        assert np == F(a * y + j, q)
                        lifts += 1
                        if np.denominator == 1:
                            k = zp.denominator
                            assert A % k == 0 and gcd(np.numerator, A) == A // k
                            assert (k * yp + zp.numerator) % d == 0
                            rows[i] += gcd(np.numerator, v)
                            hits += 1
                    assert D * sum(x * x for x in rows) == sum(
                        energy[e] for e in divisors(D)
                    )
                    tests += 1
    print("Projected lifts", lifts, "actual centers", hits)
    print("Projector energies", tests)


def determinant(row, other):
    u, a = row
    v, b = other
    return u * b - v * a


def support_tests():
    families = subsets = coincidences = 0
    for scale, a, b in product([1, 2, 3], [1, 7, 17, 25], [41, 77, 129, 271]):
        rows = [(scale * u, (2 * a * u + b) // (2 * b)) for u in range(1, 261)]
        m = len(rows)
        pairs = list(combinations(rows, 2))
        maximum = max(abs(determinant(x, y)) for x, y in pairs)
        assert maximum <= scale * 260
        seen = set()
        for x, y in pairs:
            delta = abs(determinant(x, y)) // scale
            if not delta:
                continue
            primes = [p for p in (2, 3, 5, 7, 11, 13) if delta % p == 0]
            if len(primes) < 2:
                continue
            tests = []
            for p in primes:
                u, c = x if x[0] // scale % p else y
                k = c * pow(u // scale, -1, p) % p if (u // scale) % p else None
                tests.append((p, k))
            key = tuple(tests)
            if key in seen:
                continue
            seen.add(key)
            masks = Counter()
            for u, c in rows:
                flags = 0
                for i, (p, k) in enumerate(tests):
                    if (
                        u // scale % p == 0
                        if k is None
                        else (c - k * (u // scale)) % p == 0
                    ):
                        flags += 1 << i
                masks[flags] += 1
            n = len(tests)
            counts = []
            for mask in range(1 << n):
                size = sum(z for h, z in masks.items() if (h & mask) == mask)
                index = prod(p for i, p in enumerate(primes) if mask >> i & 1)
                assert size >= 2 and size * index * scale <= 9 * maximum
                counts.append(size)
                subsets += 1
            assert counts[0] == m
            direct = sum(
                z * w * 2 ** ((h & k).bit_count())
                for h, z in masks.items()
                for k, w in masks.items()
            )
            assert direct == sum(t * t for t in counts)
            assert direct * scale**2 <= (9 * maximum) ** 2 * prod(
                1 + F(1, p**2) for p in primes
            )
            coincidences += sum(counts[1 << j] ** 2 for j in range(n))
            families += 1
    print(
        "Lattice families",
        families,
        "intersections",
        subsets,
        "prime coincidences",
        coincidences,
    )


if __name__ == "__main__":
    strips()
    projected()
    support_tests()
