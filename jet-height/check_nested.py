"""Exact finite tests for nested slope recovery."""

from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, factorial
from random import Random


def sigma(k):
    b = sum(
        (-1) ** i * comb(k, i) * (F(k, 2) - i) ** (k - 1) for i in range(k // 2 + 1)
    ) / factorial(k - 1)
    return (k - F(2, k)) / (F(k, 2) - 1 / (2 * b) - F(1, k))


def parameters():
    s6, s7, s8 = map(sigma, (6, 7, 8))
    assert (s6, s7, s8) == (F(374, 127), F(79054, 28007), F(9362, 3421))
    beta = (8 + s6 + s7) / 5
    assert beta == F(48969588, 17784445)
    assert s8 < F(11, 4) < beta < s7 < s6 < 3
    count = 0
    for i in range(201):
        mu = beta + (3 - beta) * F(i, 200)
        for j in range(201):
            t = (3 - mu) * F(j, 400)
            alpha = 1 - t
            L = 2 * alpha + 1 - mu
            x = max(0, s7 * alpha - mu)
            y = max(0, s6 * alpha - mu)
            cost = 8 * t + 3 * L + x + y
            if i == j == 0:
                assert cost == 1
                continue
            zeta = min((1 - cost) / 24, (F(1, 4) - L) / 6)
            u1, u2, U = x + zeta, y + 2 * zeta, L + 3 * zeta
            assert zeta > 0 and 0 < u1 < u2 < U < F(1, 4)
            assert mu > s8 * alpha and mu + u1 > s7 * alpha and mu + u2 > s6 * alpha
            S = 5 * u1 + 4 * (u2 - u1) + 3 * (U - u2)
            assert 8 * t + S < 1 and S == 3 * U + u1 + u2
            assert 2 * alpha - 1 + L - U > F(1, 2) > 2 * (3 - mu)
            assert 2 * alpha + 2 * L < mu
            count += 1
    print("Strict parameter cases", count, "beta", beta)


def patterns(k=8, rows=(0, 1, 2, 3, 4, 5, 6, 7)):
    if k == 5:
        yield ()
        return
    next_sets = (
        [rows]
        if len(rows) < k
        else [s for m in range(2, k) for s in combinations(rows, m)]
    )
    for subset in next_sets:
        for tail in patterns(k - 1, subset):
            yield (subset,) + tail


def recovery():
    # Equations sum_{j in I except r} R_j^2 = c R_r^2 with c allowed to
    # depend on the previous projective class. The correct c is at most 54.
    rng = Random(10967)
    primes = (101, 103, 107)
    roots = {
        p: {a: [v for v in range(1, p) if v * v % p == a] for a in range(p)}
        for p in primes
    }
    count = pivots = branches = 0
    for sets in patterns():
        count += 1
        for i, r in permutations(sets[-1], 2):
            pivots += 1
            normalized = [rng.choice((-3, -2, -1, 1, 2, 3)) for _ in range(8)]
            normalized[r] = 1
            scalar = F(rng.randint(1, 79), rng.randint(1, 79))
            R = [scalar * v for v in normalized]
            record = [
                {j: normalized[j] % p for j in I if j not in (i, r)}
                for I, p in zip(sets, primes)
            ]
            modulus = 1
            states = [(0, None)]
            for a, (I, p) in enumerate(zip(sets, primes)):
                prev = sets[a - 1] if a else tuple(range(8))
                assert set(I) <= set(prev) and 2 <= len(I) <= 7 - a
                assert len(record[a]) <= 5 - a
                c = sum(normalized[j] ** 2 for j in I if j != r)
                assert sum(R[j] ** 2 for j in I if j != r) == c * R[r] ** 2
                assert 0 < c < p
                earlier = [tuple(normalized[j] % q for j in prev) for q in primes[:a]]
                new = []
                for value, old_c in states:
                    known = []
                    for b, q in enumerate(primes[:a]):
                        v = {**record[b], r: 1, i: value % q}
                        known.append(tuple(v[j] for j in prev))
                    if len(prev) < 8 - a:
                        assert I == prev
                        use_c = old_c
                    else:
                        use_c = c if known == earlier else 55
                    target = (use_c - sum(s * s for s in record[a].values())) % p
                    for root in roots[p][target]:
                        step = (root - value) * pow(modulus, -1, p) % p
                        new.append((value + step * modulus, use_c))
                    branches += 1
                states = new
                modulus *= p
                assert len(states) <= 2 ** (a + 1)
                assert (normalized[i] % modulus, c) in states
    assert (count, pivots) == (5810, 48888)
    print("Support patterns, ordered pivots, root lists", count, pivots, branches)


def singular():
    # F = (x+y)^2 + z^2 + w^2 - v^2. At x=-y its partials in
    # x,y vanish, so use the shorter equation z^2+w^2-v^2=0.
    checks = 0
    for m in range(2, 42):
        for n in range(1, m):
            z, w, v = m * m - n * n, 2 * m * n, m * m + n * n
            assert z * w * v
            for y in (-7, -1, 3, 11):
                x = -y
                G = z * z + w * w - v * v
                assert (x + y) ** 2 + G == 0 and 2 * (x + y) == 0
                # Sylvester determinant of x^2+b x+c and 2x+b.
                b, c = 2 * y, y * y + G
                det = b * b - 2 * b * b + 4 * c
                assert det == 4 * G == 0
                checks += 1
    print("Singular specializations", checks)


if __name__ == "__main__":
    parameters()
    recovery()
    singular()
