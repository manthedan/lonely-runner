"""Integer-mesh integration of unequal-radius selections with translated centers."""

import itertools
from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import lcm


def level(v, p):
    e = 0
    while v % p == 0:
        v //= p
        e += 1
    return e


def integrate(rows, p, j, selected):
    h = p**j if selected else 1
    events = defaultdict(list)
    mesh = lcm(*(v * r.denominator for v, r in rows))
    for v, r in rows:
        reach = int(h * r) + 1
        for n in range(-reach, v + reach + 1):
            lo = max(0, int((n - h * r) * mesh / v))
            hi = min(mesh, int((n + h * r) * mesh / v))
            if hi > lo:
                key = (level(v, p), v, n, Q(n, v))
                events[lo].append((key, True))
                events[hi].append((key, False))
    active = set()
    out = Counter()
    repeated = False
    times = sorted(set(events) | {0, mesh})
    for t, u in itertools.pairwise(times):
        for key, add in events[t]:
            if add:
                active.add(key)
            else:
                active.remove(key)
        if not active:
            continue
        repeated |= any((a, v, n - v, z - 1) in active for a, v, n, z in active)
        for e in range(1 + max(a for a, _, _, _ in active)):
            power = p**e
            for b in range(h):
                maximum = {}
                score = 0
                for a, v, n, z in active:
                    if a < e or (n + b * (v // power)) % h:
                        continue
                    maximum[z] = max(a, maximum.get(z, -1))
                    score += v
                m = len(maximum)
                n = sum(a > e for a in maximum.values())
                pairs = m * (m - 1) - n * (n - 1)
                if pairs:
                    out[e, m, n, score, False] += pairs * (u - t)
                    if e and j == 1 and b:
                        out[e, m, n, score, True] += pairs * (u - t)
    return out, repeated, len(times) - 1


def main():
    strata = intervals = repetitions = middle = 0
    for p in [2, 3]:
        speeds = sorted({1, 2, 5, p, 2 * p, p * p, 2 * p * p, p**3})
        for i in range(4):
            rows = [(v, Q(1 + (i + 3 * k) % 7, 5 + i)) for k, v in enumerate(speeds)]
            for j in [1, 2]:
                src, _, ns = integrate(rows, p, j, False)
                tgt, repeated, nt = integrate(rows, p, j, True)
                assert repeated
                repetitions += 1
                intervals += ns + nt
                ref = Counter()
                for (e, m, n, score, nz), volume in src.items():
                    assert not nz
                    ref[e, m, n, score, False] = (p**j) * volume
                    if e and j == 1:
                        ref[e, m, n, score, True] = (p - 1) * volume
                    if e == 1 and j == 2:
                        middle += 1
                assert ref == tgt
                strata += len(tgt)
    assert middle > 0
    print("constant configurations", intervals)
    print("strata", strata)
    print("middle-period strata", middle)
    print("cases with repeated lifts", repetitions)


if __name__ == "__main__":
    main()
