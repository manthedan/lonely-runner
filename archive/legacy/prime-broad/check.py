"""Exact finite checks for the common-center and projection arguments."""

from itertools import product
from math import gcd, prod
from random import Random


def wins(labels, speed, n):
    return all(n * w % speed for w in labels if w < speed)


def shared():
    tests = comparisons = hits = 0
    first = (2, 3, 5, 6, 7, 8, 9, 10)
    for bits in range(1, 256):
        second = [j + 1 for j in range(8) if bits >> j & 1]
        for v in first:
            for bound, cutoff, point in [(2, 1, -1), (3, 2, 1), (5, 4, 2)]:
                scores = []
                for n in range(v):
                    available = [w for w in second if n * w % v == 0]
                    nearby = [w for w in available if v <= w * bound and w <= v * bound]
                    early = any(w * bound < v for w in available)
                    k = len(nearby)
                    selected = {
                        w for w in second if w % 3 and -v <= point * w <= (w % 4) * v
                    }
                    b = int(bool(nearby) and nearby[0] in selected)
                    r = wins(first, v, n) and not early and k <= cutoff
                    mask = int(r) * (cutoff + 1 - k)
                    other = mask + b * int(r)
                    expected = int(
                        wins(first, v, n)
                        and k <= cutoff
                        and bool(available)
                        and available[0] in nearby
                        and available[0] in selected
                    )
                    assert 0 <= mask <= other <= cutoff + 2
                    assert (
                        sum((other >= m) - (mask >= m) for m in range(1, cutoff + 3))
                        == expected
                    )
                    scores.append((mask, other))
                    tests += 1
                    hits += expected
                for n in range(v):
                    for b in range(1, v + 1):
                        x, y = scores[n]
                        u, z = scores[b * n % v]
                        assert x >= u and y >= z
                        comparisons += 1
    return tests, hits, comparisons


def projections():
    rng = Random(61220)
    low = high = top = active = 0
    for p in (2, 3, 5):
        for e in range(3):
            d = p**e
            units = [u for u in range(1, 9) if u % p]
            for _ in range(10):
                labels = sorted(
                    {u * p**h for u in units for h in range(e + 4) if rng.randrange(4)}
                )
                reduced = [w // p for w in labels if not w % (d * p)]
                for w in labels:
                    for n in range(-4, 8):
                        if w % (p * d):
                            raised = 0
                            for s in range(p * d):
                                m, rem = divmod(d * n + s * w, p * d)
                                if not rem:
                                    raised += wins(labels, w, m)
                            unchanged = 0
                            for s in range(d):
                                m, rem = divmod(n * d + s * w, d)
                                if not rem:
                                    unchanged += wins(labels, w, m)
                            assert raised == unchanged
                            low += 1
                            continue

                        count = 0
                        for s in range(p * d):
                            m = n + s * (w // (p * d))
                            if m % p:
                                count += wins(labels, w, m)
                        if w % (p * p * d):
                            expected = (p - 1) * d
                            high += 1
                        else:
                            expected = (p * d) * int(n % p != 0)
                            top += 1
                        assert count == expected * wins(reduced, w // p, n)
                        active += int(count > 0)
    return low, high, top, active


def shells():
    # Integer matrices for the lowering and its adjoint, multiplied by D.
    rng = Random(20626)
    primes = (2, 3, 5, 7)
    d = prod(primes)
    states = tuple(product(range(3), repeat=len(primes)))
    weights = {
        x: prod([1, p - 1, p * p - p][j] for p, j in zip(primes, x)) for x in states
    }

    def step(f, x, k, up):
        j = int(up)
        if x[k] != j:
            return 0
        p = primes[k]
        y = x[:k] + (1 - j,) + x[k + 1 :]
        return (d // p) * (1 if up else p - 1) * f[y]

    def apply(f, up):
        return {x: sum(step(f, x, k, up) for k in range(4)) for x in states}

    def dot(f, g):
        return sum(weights[x] * f[x] * g[x] for x in states)

    forms = diagonal = ordered = 0
    for _ in range(20):
        f = {x: rng.randrange(-3, 4) for x in states}
        g = {x: rng.randrange(-3, 4) for x in states}
        down, up = apply(f, False), apply(f, True)
        assert dot(down, g) == dot(f, apply(g, True))
        lhs, rhs = apply(up, False), apply(down, True)
        parts = [{x: step(f, x, k, False) for x in states} for k in range(4)]
        for x in states:
            diag = 0
            for k, (p, j) in enumerate(zip(primes, x)):
                scale = d // p
                diag += [1, -1, 0][j] * scale**2 * (p - 1)
                projected = step(f, x, k, True) + step(f, x, k, False)
                projected += [scale, d - scale, d][j] * f[x]
                a, b = [x[:k] + (u,) + x[k + 1 :] for u in (0, 1)]
                direct = scale * (f[a] + (p - 1) * f[b]) if j < 2 else d * f[x]
                assert projected == direct
                forms += 1
            assert lhs[x] - rhs[x] == diag * f[x]
            diagonal += 1

        for k, p in enumerate(primes):
            restricted = sum(weights[x] * abs(f[x]) for x in states if x[k] == 1)
            for j in range(k + 1):
                assert p * abs(dot(parts[k], parts[j])) <= 3 * d**2 * restricted
                ordered += 1
    return forms, diagonal, ordered


def proportional():
    crt = bounds = 0
    for p, q in [(2, 3), (5, 7), (11, 13), (29, 31)]:
        for i in range(1, 42):
            for j in range(1, 42):
                simultaneous = sum(
                    1 for n in range(0, p * q, p // gcd(p, i)) if not j * n % q
                )
                assert simultaneous == gcd(p, i) * gcd(q, j)
                crt += 1
        for m in [1, 2, 4, 8, 16, 32, 64]:
            for r in (p, q):
                assert sum(gcd(i, r) for i in range(1, 2 * m + 1)) <= 4 * m
                bounds += 1
    return crt, bounds


if __name__ == "__main__":
    print("Shared, retained, monotonicity", shared())
    print("Low, first, higher, active", projections())
    print("Forms, commutator, ordered", shells())
    print("CRT and sums", proportional())
