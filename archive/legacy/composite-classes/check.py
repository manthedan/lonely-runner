"""Composite classes, overlap multiplicities, and inverse residues."""

from collections import Counter, defaultdict
from itertools import permutations
from math import gcd, lcm, prod


def divisors(n):
    return [v for v in range(1, n + 1) if n % v == 0]


def branches():
    tests = nonunit = proper = shared = hits = 0
    mod = 137
    for j0 in range(0, mod, 7):
        for b in range(3, 19):
            for j in range(b):
                cnt = Counter()
                for v in range(38, 130):
                    den = mod * b
                    n = (2 * v * (j0 + j * mod) + den) // (2 * den)
                    if 37 * abs(v * (j0 + j * mod) - n * den) > den:
                        continue
                    g = gcd(v, b)
                    f = b // g
                    np = b * n - j * v
                    mult = gcd(np, v)
                    w, h = v // mult, np // mult
                    assert mult % g == 0 and gcd(w, f) == 1 and (h + w * j) % f == 0
                    hits += 1
                    cnt[g, w, h] += 1
                    for e in divisors(f):
                        ge = g * e
                        z = j % e
                        c = b // ge
                        assert (h + z * w) % e == 0 and (np + j * v) % ge == 0
                        np1 = (np + j * v) // ge
                        assert ge * np1 == b * n
                        assert gcd(v // g, f) == 1
                        assert (
                            37 * abs(v * (j0 + j * mod) - mod * ge * np1)
                            <= c * ge * mod
                        )
                        tests += 1
                        nonunit += g > 1
                        proper += e > 1 and c > 1
                        shared += gcd(e, g) > 1
                for (g, w, h), mass in cnt.items():
                    assert mass * g * w <= 129
                    assert abs(j0 * w - h * mod) * mass * g * 37 <= mod * b
    print(
        "hits, tests, nonunits, intermediate, repeated prime",
        hits,
        tests,
        nonunit,
        proper,
        shared,
    )


def lattice():
    tests = shared = forced = large = 0
    for e in (1, 2, 3, 4, 6, 8, 10):
        for w in range(1, 14):
            if gcd(w, e) > 1:
                continue
            for h in range(1, 12):
                if gcd(w, h) > 1:
                    continue
                a = -h * pow(w, -1, e) % e
                h1 = (h + w * a) // e
                ds = [i for i in range(5, 13) if gcd(w, i) == 1]
                for factors in permutations(ds, 3):
                    base = 1
                    value = 0
                    overlap = 1
                    for d in factors:
                        f = d * e
                        z = -h * pow(w, -1, f) % f
                        s = gcd(base, d)
                        assert z % e == a
                        assert ((z - a) // e - value) % s == 0
                        overlap *= s
                        shared += gcd(s, e) > 1
                        forced += s > 1
                        base = lcm(base, d)
                        value = -h1 * pow(w, -1, base) % base
                    assert base * overlap == prod(factors)
                    x, b = (w + base, h1 - value * base)
                    assert all((b + x * value) % d == 0 for d in factors)
                    assert (w * b - h1 * x) % base == 0
                    tests += 1
                    large += overlap > max(factors)
    print(
        "triples, shared with e, forced residue, large overlap",
        tests,
        shared,
        forced,
        large,
    )


def groups():
    total = extensions = weighted = avoided = 0
    values = [(f, z) for f in range(9, 17) for z in range(f)]
    for a in range(1, 24):
        subset = [(f, z) for f, z in values if (a * z + 7 * f) % 19 < 4]
        for R in (3, 6, 9, 12):
            groups = defaultdict(list)
            for f, z in subset:
                for e in divisors(f):
                    if e < R:
                        groups[e, z % e].append((f, z))
            (e, z0), chosen = max(
                groups.items(), key=lambda entry: entry[0][0] * len(entry[1])
            )
            m = len(chosen)
            total += 1
            for f, z in chosen:
                assert z % e == z0
                for s in divisors(f // e):
                    if e * s < R:
                        assert s * len(groups[e * s, z % (e * s)]) <= m
                        extensions += 1
            size = 0
            for w in range(1, 10):
                for h in range(2, 15):
                    if gcd(w, h) > 1:
                        continue
                    matching = [f // e for f, z in chosen if (h + w * z) % f == 0]
                    for f1, f2, f3 in permutations(matching, 3):
                        s1, s2 = gcd(f1, f2), gcd(f3, lcm(f1, f2))
                        if e * max(s1, s2) >= R:
                            avoided += 1
                            continue
                        size += s1 * s2
                        assert s1 * s2 * lcm(f1, f2, f3) == f1 * f2 * f3
            weighted += size
    print(
        "groups, extensions, overlap sum, large-factor exclusions",
        total,
        extensions,
        weighted,
        avoided,
    )


def exponents():
    cases = active = boundary = 0
    for den in range(12, 25):
        for alpha in range(3, (den + 1) // 2):
            for d in range(2, alpha):
                for a in range((d + 1) // 2, d):
                    if alpha + 2 * d - a >= den or 3 * alpha - d - 2 * a > den:
                        continue
                    for Q in range(d - a + 1):
                        for g in range(Q + 1):
                            for mu in range(den + 1, 2 * den - alpha + a):
                                for sigma in range(den - alpha + a):
                                    k = max(1, (mu - den - sigma - g) // a + 1)
                                    assert k * a > mu - den - sigma - g
                                    assert k * (d - a - Q) < den - alpha + d - Q - sigma
                                    cases += 1
                                    active += k > 1
                                    boundary += Q == d - a
    print("exponents, k>1, borderline Q", cases, active, boundary)


if __name__ == "__main__":
    branches()
    lattice()
    groups()
    exponents()
