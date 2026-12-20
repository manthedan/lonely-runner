"""Finite checks for prime-coordinate projections and output agreements."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod


def nested():
    size = 16
    points = range(size)
    totals = Counter()
    for variant in range(6):
        supports = [
            (3, 5, 7, 9, 11, 13, 15, 15)[(x * (2 * variant + 1) + x // 3 + variant) % 8]
            for x in points
        ]
        colors = [(x * x + variant * x + x // 4) % 3 for x in points]
        terms = Counter()
        for strengths in product((0, 1, 2), repeat=4):
            prob = Fraction(prod(2 if u == 0 else 1 for u in strengths), 4**4)
            active = [
                sum(1 << i for i, u in enumerate(strengths) if u >= j) for j in (1, 2)
            ]

            def fiber(x, S):
                return [y for y in points if (x ^ y) & ~S == 0]

            def avg(f, S):
                return [
                    sum(f[y] for y in fiber(x, S)) * size // 2 ** S.bit_count()
                    for x in points
                ]

            def selector(m, x, supports=supports, active=active):
                p = supports[x] & active[m]
                if (supports[x].bit_count() == 4) == bool(m) and p.bit_count() == 1:
                    return p
                return 0

            f = [[int(bool(selector(m, x))) for x in points] for m in (0, 1)]
            mean = [avg(f[m], active[m]) for m in (0, 1)]
            direct = [0] * size
            density = [0] * size
            rest = []
            all_pairs = diag = color_match = 0
            for m in (0, 1):
                for i in range(4):
                    p = 1 << i
                    if not active[m] & p:
                        continue
                    fp = [int(selector(m, x) == p) for x in points]
                    first = avg(fp, active[m])
                    single = avg(fp, active[m] ^ p)
                    density = [a + b for a, b in zip(density, single)]
                    rest.append((p, m, [a - b for a, b in zip(single, first)]))
                for x in points:
                    p = selector(m, x)
                    if not p:
                        continue
                    for y in fiber(x, active[m]):
                        weight = size // 2 ** active[m].bit_count()
                        out = (y & ~p) | (x & p)
                        direct[out] += weight
                        for n in range(m, 2):
                            if not f[n][y]:
                                continue
                            all_pairs += weight
                            diag += weight * (m == n)
                            color_match += weight * (colors[x] == colors[y])
                            totals["pairs"] += 1
            assert density == direct
            totals["densities"] += size
            assert (2 * all_pairs - diag) * size == sum(
                (a + b) ** 2 for a, b in zip(*mean)
            )
            assert 2 * 3 * color_match >= sum(map(sum, f)) ** 2
            for (p, m, A), (r, n, B) in combinations(rest, 2):
                if p != r:
                    assert sum(a * b for a, b in zip(A, B)) == 0
                    totals["orthogonal"] += 1
            for p, m, A in rest:
                if m == 0:
                    energy = sum(a * a for a in A)
                    terms["energy"] += prob * energy
                    if active[1] & p:
                        terms["shared"] += prob * energy
            terms["mass"] += prob * sum(map(sum, f)) / size
            terms["second"] += prob * sum(d * d for d in density) / size**3
            totals["masks"] += 1
        assert terms["energy"] > 0 and terms["shared"] * 2 == terms["energy"]
        assert terms["mass"] >= Fraction(3, 8)
        assert terms["second"] <= 16 * terms["mass"]
    print(
        "mask systems, pairs, densities, orthogonal checks",
        *(totals[k] for k in ("masks", "pairs", "densities", "orthogonal")),
    )


def val(x, p):
    n = 0
    while x % p == 0:
        x //= p
        n += 1
    return n


def mixing():
    checked = collisions = proper = rank = 0
    for p, e in ((2, 1), (2, 2), (3, 1), (5, 1)):
        scale = p**e
        for x0, y0 in ((1, 2), (p, 1), (1, p**2)):
            labels = [scale * x0, scale * y0]
            for n0, n1, a, b in product(range(-3, 4), repeat=4):
                old = [n0, n1]
                new = [n0 + (b - a) * x0, n1 + (b - a) * y0]
                if any(n % p == 0 for n in new):
                    continue
                for v, m, n in zip(labels, old, new):
                    assert gcd(v, m) % gcd(v, n) == 0
                    rank += 1
                for z in range(scale, 4 * scale + 1, scale):
                    for nz in range(1, p + 1):
                        if nz % p == 0:
                            continue
                        new_z = nz + (b - a) * (z // scale)
                        checked += 1
                        if new_z % p:
                            assert val(z // gcd(new_z, z), p) >= e
                            proper += 1
                        else:
                            assert val(z, p) == e
                            collisions += 1
    print(
        "prime shifts, rank tests, proper denominators, possible collisions",
        checked,
        rank,
        proper,
        collisions,
    )


def agreement():
    same = lifted = repeated = 0
    for q in (2, 3, 5, 7):
        for w, x, y in product(range(1, 12), repeat=3):
            e = val(w, q)
            if min(val(x, q), val(y, q)) < e:
                continue
            unit = pow(w // q**e, -1, q)
            for r in range(q):
                a = (x // q**e) * r * unit % q
                b = (y // q**e) * r * unit % q
                assert ((x * b - y * a) // gcd(x, y)) % q == 0
                lifted += 1
                repeated += int(val(x, q) > e and val(y, q) > e)
                if val(x, q) != e or val(y, q) != e:
                    continue
                for hue in range(q):
                    c = (a + hue * (x // q**e)) % q
                    d = (b + hue * (y // q**e)) % q
                    assert ((x * d - y * c) // gcd(x, y)) % q == 0
                    same += 1
    print("inherited, both higher, matching colors", lifted, repeated, same)


if __name__ == "__main__":
    nested()
    mixing()
    agreement()
