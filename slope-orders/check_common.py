"""Finite instances of the projection, clipping and height identities."""

from itertools import combinations, product
from math import gcd, lcm, prod

if not __debug__:
    raise RuntimeError("run with assertions enabled")


def powers(n):
    for p in range(2, n + 1):
        if any(p % k == 0 for k in range(2, p)):
            continue
        r = p
        while r <= n:
            yield p, r
            r *= p


def geometry():
    lines = samples = 0
    for m, n in product(range(2, 9), repeat=2):

        def norm2(x, y, m=m, n=n):
            return (n * x) ** 2 + (m * y) ** 2

        ball = [
            (x, y)
            for x in range(-m, m + 1)
            for y in range(-n, n + 1)
            if norm2(x, y) <= (m * n) ** 2
        ]
        for a, b in ((2, 3), (-5, 6), (8, -9), (0, 1)):
            assert gcd(a, b) == 1
            for p, r in powers(32):
                fixed = int(a % p != 0)
                level = {}
                for j in ball:
                    level.setdefault(j[fixed], []).append(j[1 - fixed])
                hits = 0
                for f, values in level.items():
                    lo, hi = min(values), max(values)
                    assert len(values) == hi - lo + 1
                    x, y = (hi, f) if fixed else (f, hi)
                    assert norm2(x, y) > (m * n - max(m, n)) ** 2
                    assert norm2(x + fixed, y + 1 - fixed) > (m * n) ** 2
                    c, d = (a, b) if fixed else (b, a)
                    residue = (-d * f * pow(c, -1, r)) % r
                    count = (hi - residue) // r - (lo - 1 - residue) // r
                    assert r * count <= len(values) + r
                    hits += count
                    lines += 1
                assert hits == sum((a * x + b * y) % r == 0 for x, y in ball)
                assert r * hits <= len(ball) + r * len(level)
                samples += 1
    return samples, lines


def elections(labels, period, scale, radius):
    # All boundaries are grid vertices. Store the least speed for each
    # occupied center on every grid cell, including the cells through zero.
    raw = [{} for _ in range(period)]
    for v in sorted(labels, reverse=True):
        assert period % (v * scale) == 0
        half = radius * (period // (v * scale))
        for center in range(0, period, period // v):
            for index in range(center - half, center + half):
                raw[index % period][center] = v
    return raw


def moments():
    speeds = (4, 5, 8, 9, 12, 15, 18, 20, 24, 40, 45, 72)
    n = len(speeds)
    gamma = 2
    rows = tuple(gamma * i for i in range(1, 7))
    numerator = {v: v // gcd(v, gamma) for v in speeds}
    groups = []
    for p, r in powers(max(numerator.values())):
        s = r
        g = gamma
        while g % p == 0:
            s *= p
            g //= p
        subset = {v for v in speeds if numerator[v] % r == 0}
        assert subset == {v for v in speeds if v % s == 0}
        if subset:
            groups.append((p, s, subset))
    assert prod(p ** len(u) for p, _, u in groups) == prod(numerator.values())
    for v, w in combinations(speeds, 2):
        assert prod(p for p, _, u in groups if v in u and w in u) == gcd(
            numerator[v], numerator[w]
        )

    orbits = cells = new = triples = paired = clips = 0
    for q in (1, 2, 3):
        scale = n * q
        period = scale * lcm(*speeds, *rows)
        sparse = elections(speeds, period, scale, 1)
        structural = elections(rows, period, scale, 2)
        for t, (original, test) in enumerate(zip(sparse, structural)):
            witness = any(
                min(z, 2 * period - z) * scale < 4 * period
                for v in rows
                for z in [((2 * t + 1) * v) % (2 * period)]
            )
            assert witness == bool(test)
            if not witness:
                continue
            center = min(test, key=test.get)
            j = test[center]
            active = [v for x, v in original.items() if x != center]
            for v, w in combinations(active, 2):
                for label in (v, w):
                    factor = gcd(numerator[label], j // gamma)
                    assert label // gcd(label, j) == numerator[label] // factor
                    assert max(v, w, j) // gcd(v, w, j) >= numerator[label] // factor
                triples += 1
        for _, s, subset in groups:
            fresh = elections(subset, period, scale, 1)
            pairs = [len(h) * (len(h) - 1) for h in fresh]
            assert sum(pairs) * scale**2 <= 4 * period * len(subset) ** 2
            for k in (1, 2, 3):
                g = [min(k * k, h) for h in pairs]
                assert (
                    sum(x * x for x in g) * scale**2
                    <= 4 * k * k * period * len(subset) ** 2
                )
                for t in range(period // s):
                    indices = range(t, period, period // s)
                    energy = projection = 0
                    for i in indices:
                        old = {z: v for z, v in sparse[i].items() if v in subset}
                        assert old.items() <= fresh[i].items()
                        assert g[i] == g[t]
                        lhs = bool(structural[i]) and len(sparse[i]) <= k
                        score = int(lhs) * len(old) * (len(old) - 1)
                        assert score <= len(structural[i]) * g[i]
                        energy += len(structural[i]) * g[i]
                        projection += len(structural[i])
                        new += len(fresh[i]) > len(old)
                        paired += score > 0
                        clips += pairs[i] > k * k
                        cells += 1
                    assert energy == g[t] * projection
                    orbits += 1
    assert new and paired and clips and triples
    return cells, orbits, new, paired, clips, triples


if __name__ == "__main__":
    print("windows, slices", *geometry())
    print("cells, orbits, increases, scored cells, clips, triples", *moments())
