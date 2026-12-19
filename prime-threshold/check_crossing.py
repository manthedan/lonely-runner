"""Exact checks for path bounds, specification and block deletion."""

from itertools import product
from math import gcd, prod


def paths(scale):
    total, even_crossings, forbidden = 0, 0, 0
    for rho in range(1, scale + 1):
        for e, r in product(range(scale + 1), range(rho + 1)):
            s = e + r
            if not s:
                continue
            q = min(e, r)
            i = (scale - rho + q) // s + 1
            j = (scale - rho) // s + 1
            if 2 * i < 2 * j + 1:
                assert rho + (i - 1) * s <= scale < rho + i * s - q
                upper = scale - rho + i * s + q
                even_crossings += 1
            else:
                assert rho + j * s - q <= scale < rho + j * s
                upper = scale - rho + (j + 1) * s
            assert upper <= 2 * scale - 2 * rho + s + q <= 2 * scale + e
            for t in {1, max(1, i - 1), i, i + 1, j, j + 1}:
                value = t * e + rho + (t - 1) * r
                assert t * s <= value <= rho + t * s - q
                if value > scale:
                    assert 2 * t * s + scale - (rho + t * s - q) <= value + scale
                    if value < 2 * scale:
                        mu = value + scale + 1
                        assert rho + t * s - q > scale + max(0, 2 * t * s - mu)
                        forbidden += 1
            total += 1
    assert total > even_crossings > 0 and forbidden > 0
    print(
        "Path systems",
        total,
        "even first crossings",
        even_crossings,
        "excluded bounds",
        forbidden,
    )


def recoverable_parts():
    # Each multiplier chooses one prime for each of ten parity tests.
    # The largest common divisor on a fiber of partial inputs records
    # which of these prime choices can already be recovered.
    options = [
        (2, 3),
        (5, 7),
        (11, 13),
        (17, 19),
        (23, 29),
        (31, 37),
        (41, 43),
        (47, 53),
        (59, 61),
        (67, 71),
    ]
    tests = (1, 2, 4, 8, 16, 3, 14, 25, 30, 31)
    inputs = range(32)
    b = [
        prod(pair[(mask & x).bit_count() % 2] for mask, pair in zip(tests, options))
        for x in inputs
    ]
    count = 0
    for x in inputs:
        f = [gcd(*(b[y] for y in inputs if not ((x ^ y) & j))) for j in inputs]
        for j, k in product(inputs, repeat=2):
            assert f[j & k] == gcd(f[j], f[k])
            assert f[j | k] % f[j] == 0
            assert f[j] * f[k] <= f[j & k] * f[j | k]
            if j & k == j:
                for bit in (1, 2, 4, 8, 16):
                    if j & bit:
                        assert f[j] * f[k ^ bit] <= f[k] * f[j ^ bit]
            count += 1
    print("Specified-divisor comparisons", count)


def schedule():
    steps, runs, max_i = 0, 0, 0
    # Integer units of eta for nu=1/q. The first removal uncovers nu.
    for q in (1, 2, 3, 4):
        scale = 4096 * q**3
        nu = scale // q
        gamma = 128 * q
        for alpha in sorted({nu, (nu + scale) // 2, scale}):
            for heavy, tail, change in product((0, 2), (0, 1), (0, 1, 2)):
                if nu + heavy * (gamma + 1) > alpha:
                    continue
                e = nu
                rho = 2
                r = change
                for _ in range(heavy):
                    e += gamma + 1
                    rho += 2
                    r += change
                assert rho * 50 * scale <= nu * e
                i = scale // e
                assert i >= 1
                value = i * e + rho + (i - 1) * r
                assert (value - scale) * 50 <= nu
                while value <= scale:
                    assert rho < alpha
                    rho += 2
                    e += min(alpha - e, tail)
                    r += change
                    nxt = i * e + rho + (i - 1) * r
                    assert value < nxt <= value + i * (gamma + 2) < value + nu
                    value = nxt
                    steps += 1
                assert scale < value < scale + nu
                runs += 1
                max_i = max(max_i, i)
    assert runs > 0 and max_i == 4 and steps > 0
    print(
        "Deletion schedules", runs, "steps tested", steps, "largest half-length", max_i
    )


if __name__ == "__main__":
    paths(48)
    recoverable_parts()
    schedule()
