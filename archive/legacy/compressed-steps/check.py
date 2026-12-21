"""Finite checks for the index, the per-step selection and the two rank bounds."""

from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import gcd


def divisors(n):
    assert n > 0
    values = [1]
    p = 2
    while p * p <= n:
        old = values.copy()
        power = 1
        while n % p == 0:
            power *= p
            values.extend(a * power for a in old)
            n //= p
        p += 1
    if n > 1:
        values += [a * n for a in values]
    return values


def compression():
    # After a unimodular change, y=(1,0) and D(x)=x[1].
    q = 43
    r = 7
    g = 257
    cutoff = g - 1
    for M in (q, q * g):
        # L is x[0] = r D(x) mod q; at index q*g require also g | D(x).
        basis = ((q, 0), (r * (M // q), M // q))
        assert basis[0][0] * basis[1][1] == M
        for u, v in product(range(-20, 21), repeat=2):
            x = u * basis[0][0] + v * basis[1][0]
            y = v * basis[1][1]
            assert (x - r * y) % q == 0 and y % (M // q) == 0
            assert ((x - r * y) // q, y // (M // q)) == (u, v)
    data = [g * i for i in range(1, 8001)] + [i for i in range(1, 5001) if i % g]
    lists = [divisors(n) for n in data]
    T = max(map(len, lists))
    counts = Counter(e for ds in lists for e in ds if e > cutoff)
    e, n = counts.most_common(1)[0]
    assert e == g and n * 2 * T >= len(data)
    data = [v // g for v in data if v % g == 0]
    counts = Counter(e for x in data for e in divisors(x) if e > cutoff)
    assert max(counts.values()) * 2 * T < len(data)
    checks = removed = 0
    for h in range(1, 801):
        ds = [e for e in divisors(h) if e > cutoff]
        assert len(ds) <= T
        bad = sum(gcd(x, h) > cutoff for x in data)
        assert bad <= sum(counts[e] for e in ds) <= len(data) // 2
        checks += len(data)
        removed += bad
    assert removed > 0
    print("compression", e, T, n, checks, removed)


def progressions():
    primes = (11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
    records = multiple = common = 0
    for first, step in product(range(1, 251), range(1, 61)):
        g = 3
        seq = [g * (first + i * step) for i in range(11)]
        matches = [(i, p) for i, n in enumerate(seq) for p in primes if n % p == 0]
        for i, p in matches:
            for j, q in matches:
                if j <= i or p == q:
                    continue
                for k, r in matches:
                    if k <= j or r in (p, q):
                        continue
                    a, b = j - i, k - j
                    d = gcd(a, b)
                    m, n, l = seq[i] // p, seq[j] // q, seq[k] // r
                    assert b * p * m + a * r * l == (a + b) * q * n
                    assert d == gcd(b * p, (a + b) * q, a * r)
                    assert (g * d * gcd(first, step)) % gcd(m, n, l) == 0
                    records += 1
                    multiple += d > 1
                    common += gcd(m, n, l) > g * gcd(first, step)
    assert records > multiple > common > 0
    print("progressions", records, multiple, common)


def ranks():
    R = 8
    low = full = points = det_checks = 0
    for p, q, r in permutations((11, 13, 17, 19, 23), 3):
        for a, b in product(range(1, 6), repeat=2):
            d = gcd(a, b)
            row = sorted((b * p // d, -(a + b) * q // d, a * r // d), key=abs)
            u, v, w = row
            M = abs(w)
            assert gcd(u, v, M) == 1
            hits = []
            for x, y in product(range(-R, R + 1), repeat=2):
                if x * y == 0:
                    continue
                n = -u * x - v * y
                if n == 0 or n % M:
                    continue
                z = n // w
                if abs(z) > R or gcd(x, y, z) > 2 * d:
                    continue
                hits.append((x, y))
            points += len(hits)
            if not hits:
                continue
            x, y = hits[0]
            minors = [x * t - y * s for s, t in hits]
            assert all(h % M == 0 for h in minors)
            det_checks += len(minors)
            if any(minors):
                # The box has area 4R² and its triangles have area ≥M/2.
                assert len(hits) <= 2 + 8 * R**2 // M
                full += 1
            else:
                assert len(hits) <= 4 * d
                low += 1
    assert min(low, full) > 0
    print("ranks", low, full, points, det_checks)


def margins():
    a = F(25, 67)
    assert a + 1 == F(92, 67) and 2 * a < F(3, 4)
    assert 2 + F(11, 4) * a < F(3027, 1000)
    checked = 0
    for i in range(31):
        beta0 = (i * F(8, 25) + (30 - i) * F(3, 10)) / 30
        omega = 5 * beta0 - 1
        assert 3 - 5 * omega >= 0 and ((3 - 5 * omega == 0) == (i == 30))
        for j in range(13):
            beta = (j * beta0 + (12 - j) * F(1, 4)) / 12
            k = 2 + (3 - beta) / (3 - beta0)
            assert k + 3 * beta < 4
            assert 2 * beta - F(1, 2) <= F(14, 100)
            assert 1 - beta >= F(68, 100)
            assert k - 4 + 7 * beta <= F(124, 100)
            psi = (1 + 2 * beta) / 3
            assert psi < F(55, 100)
            g = 5 - 3 * beta - k - psi
            assert g > max(0, 3 + beta - k)
            assert 5 - k + beta - 2 * g < F(134, 100)
            assert 2 - beta - psi > 1 > 2 * F(34, 100)
            for J, tau in product((1, F(7, 6)), (omega, F(3, 4) * omega)):
                lam = J - tau
                assert lam > omega / 2
                assert J + lam + 1 - 4 * omega >= 3 - 5 * omega
                assert J + 2 * lam - 3 * omega >= 3 - 5 * omega
                checked += 1
    print("margins", checked)


if __name__ == "__main__":
    compression()
    progressions()
    ranks()
    margins()
