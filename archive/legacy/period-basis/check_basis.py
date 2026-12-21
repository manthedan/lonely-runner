"""Exact checks for sampling, signed integer sums and relation generation."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def sample_avoidance():
    trials = 0
    for n in range(2, 27):
        for bad, size in product(range(1, n + 1), repeat=2):
            score = sum(
                comb(bad, k) * comb(n - bad, size - k) * 2 ** (size - k)
                for k in range(size + 1)
            )
            assert score * n**size <= comb(n, size) * (2 * n - bad) ** size
            trials += 1
    print("Hypergeometric comparisons", trials)


def dist(t):
    z = t % 1
    return min(z, 1 - z)


def metric(sample, B, grid, K, X):
    # The second largest return error is affine between consecutive cuts.
    points = {F(0), F(1)}
    denominators = {2 * grid} | {2 * v for v in sample}
    for v, w in combinations(sample, 2):
        denominators.update((v + w, abs(v - w)))
    for d in denominators:
        points.update(F(j, d) for j in range(d + 1))
    for v in sample:
        for i, sign in product(range(v + 1), (-1, 1)):
            t = F(i * X + sign, v * X)
            if 0 <= t <= 1:
                points.add(t)
    for t in points:
        errors = sorted(dist(v * t) for v in sample)
        if errors[-2] <= F(1, X):
            assert B * dist(grid * t) / grid <= K * errors[-2]
    return len(points)


def check_samples():
    count = 0
    for q in [1, 2, 3]:
        sample = [q * v for v in [2, 4, 6, 8, 10, 12]]
        K, G, B = 4, 2 * q, 12 * q
        assert K * G % gcd(*sample) == 0
        count += metric(sample, B, K * G, K, 73)
        sample += [q * 7, q * 11]
        assert gcd(*sample) == q
        count += metric(sample, B, K * G, K, 73)
    print("Return-pattern boundaries", count)


def counts_and_witnesses(sample, H):
    current = {0: (1, ())}
    for v in sample:
        following = {}
        for n, (count, row) in current.items():
            for a in range(-H, H + 1):
                k = n + a * v
                old = following.get(k, (0, None))[0]
                following[k] = old + count, (*row, a)
        current = following
    assert sum(c for c, _ in current.values()) == (2 * H + 1) ** len(sample)
    return current


def tilted(sample, H, counts, z):
    # z = exp(tau*d), so these calculations use rational numbers throughout.
    d = gcd(*sample)
    rows = [[(a * v, z ** (a * v // d)) for a in range(-H, H + 1)] for v in sample]
    totals = [sum(w for _, w in row) for row in rows]
    means = [sum(n * w for n, w in row) / tot for row, tot in zip(rows, totals)]
    variances = [
        sum((n - m) ** 2 * w for n, w in row) / tot
        for row, tot, m in zip(rows, totals, means)
    ]
    weights = {n: c * z ** (n // d) for n, (c, _) in counts.items()}
    total = prod(totals)
    mean = sum(means)
    assert sum(weights.values()) == total
    assert sum(n * w for n, w in weights.items()) == total * mean
    assert sum((n - mean) ** 2 * w for n, w in weights.items()) == total * sum(
        variances
    )
    assert sum(variances) > 0


def inversion(sample, H, counts):
    # A finite Fourier inversion in a prime field to check the count.
    p = 65537
    size = 1 << (2 * H * sum(sample)).bit_length()
    assert (p - 1) % size == 0
    root = pow(3, (p - 1) // size, p)
    assert pow(root, size // 2, p) == p - 1
    transform = [
        prod(
            sum(pow(root, (a * v * i) % size, p) for a in range(-H, H + 1))
            for v in sample
        )
        % p
        for i in range(size)
    ]
    powers = [pow(root, i, p) for i in range(size)]
    for n in range(-size // 2, size // 2):
        inverse = sum(f * powers[(-i * n) % size] for i, f in enumerate(transform))
        assert inverse % p == (size * counts.get(n, (0, None))[0]) % p
    return size


def dot(v, w):
    return sum(a * b for a, b in zip(v, w))


def subtract(v, w):
    return tuple(a - b for a, b in zip(v, w))


def scaled(v, k):
    return tuple(k * a for a in v)


def check_relations(S, H, counts):
    d = gcd(*S)
    full = [*S, d, 19 * d]
    r = len(S)
    m = 3 * H * sum(S) // (4 * d)
    assert max(full) <= m * d
    lifts = [counts[j * d][1] + (0, 0) for j in range(m + 1)]
    lifts[0] = (0,) * len(full)
    rows = [subtract(subtract(lifts[j + 1], lifts[j]), lifts[1]) for j in range(m)]
    for i, v in enumerate(full):
        unit = tuple(int(j == i) for j in range(len(full)))
        row = subtract(unit, lifts[v // d])
        combined = tuple(a + sum(z) for a, z in zip(row, zip(*rows[: v // d])))
        assert combined == subtract(unit, scaled(lifts[1], v // d))
        rows.append(row)
    for z in rows:
        assert dot(z, full) == 0
        assert max(map(abs, z)) <= 3 * H
        assert sum(a != 0 for a in z) <= r + 1
    # A nontrivial relation-preserving map and its modular perturbations.
    b = tuple(3 * v // d for v in full)
    for z in rows:
        assert dot(z, b) == 0
    for i in range(len(full)):
        changed = list(b)
        changed[i] += 101
        assert all(dot(z, changed) % 101 == 0 for z in rows)
        assert any(dot(z, changed) != 0 for z in rows)
    return m, len(rows)


def sum_checks():
    totals = [0, 0, 0]
    for S, H in [
        ([4, 8, 12, 16, 20, 24, 14, 22], 3),
        ([3, 7, 9, 13, 20, 24], 4),
        ([5, 10, 20, 25, 35, 55], 3),
        ([7, 14, 21, 35, 56], 5),
    ]:
        counts = counts_and_witnesses(S, H)
        for z in [F(1), F(4, 5), F(5, 4)]:
            tilted(S, H, counts, z)
        totals[0] += inversion(S, H, counts)
        m, n = check_relations(S, H, counts)
        totals[1] += m
        totals[2] += n
    print("Fourier entries, positive targets, generating rows", *totals)


def valuation_checks():
    count = 0
    for k, G, f in product(range(1, 9), range(1, 50), range(1, 13)):
        d = k * G
        L = k * f
        for q in range(1, d + 1):
            if d % q == 0:
                assert (G // gcd(G, f)) % (q // gcd(q, L)) == 0
                count += 1
        assert lcm(*(q for q in range(1, d + 1) if d % q == 0)) == d
    print("Divisibility comparisons", count)


if __name__ == "__main__":
    sample_avoidance()
    check_samples()
    sum_checks()
    valuation_checks()
