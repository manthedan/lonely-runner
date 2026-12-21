"""Exact checks of per-label assignments, differences and exponent comparisons."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations
from math import gcd, prod


def grid():
    labels = (5, 7, 11, 13, 17, 19)
    paths = (2, 3, 5, 7, 11, 13, 17)
    supplied = incidences = matched = groups = multiple = checks = 0
    for d in (23, 29, 31):
        cells = defaultdict(lambda: defaultdict(list))
        for i in range(1, d):
            for p in labels:
                x = F(i, d)
                offset = F((i % 6) * (p % 4 + 1), d)
                u = x + offset
                I, j = divmod(p * i, d)
                b = F(j, d)
                f = p * u - I
                assert gcd(p, f.denominator) == 1
                assert (f.numerator + I * f.denominator) % p == 0
                assert (f + I) / p == u
                for r in paths:
                    if r == p:
                        continue
                    K, k = divmod(r * i, d)
                    y = F(k, d)
                    L, z = divmod(r * j, d)
                    J, w = divmod(k * p, d)
                    assert L + r * I == J + p * K and z == w
                    assert p * x - b == I and r * x - y == K
                    g = r * f - L
                    v = (g + J) / p
                    assert v == r * u - K
                    cells[p, y][g].append((r, x, v))
                    checks += 1
        for (p, y), by_g in cells.items():
            sizes = {g: len(lst) for g, lst in by_g.items()}
            selected = max(sizes, key=sizes.get)
            assert all(len({v for _, _, v in lst}) == 1 for lst in by_g.values())
            count = sum(n * n for n in sizes.values())
            assert count <= sizes[selected] * sum(sizes.values())
            assert len({(r, x) for lst in by_g.values() for r, x, _ in lst}) == sum(
                sizes.values()
            )
            for lst in by_g.values():
                for (r, x, v), (s, w, v1) in permutations(lst, 2):
                    assert r != s and v == v1
                    supplied += 1
            groups += len(by_g)
            multiple += len(by_g) > 1
            incidences += sizes[selected]
            matched += sizes[selected] > 1
    assert supplied and multiple and matched
    print("grid", checks, groups, multiple, supplied, incidences, matched)


def pairs():
    totals = Counter()
    for d in (11, 17, 19):
        prs = (3, 5, 7, 13)
        aux = (23, 29, 31, 37, 41)
        links = defaultdict(list)
        right = defaultdict(set)
        M = Counter()
        us, vs = {}, {}
        for x in range(1, d):
            for r in aux:
                K, y = divmod(r * x, d)
                if d == 11 and r != aux[y % len(aux)]:
                    continue
                M[y] += 1
                for p in prs:
                    if (x + y + p) % 4 == 0:
                        continue
                    h = (p % 3) if d == 11 else 0
                    u = F(x + h, d)
                    v = F(y + r * h, d)
                    assert r * u - v == K
                    assert us.setdefault((x, p), u) == u
                    assert vs.setdefault((y, p), v) == v
                    links[x, y, r].append((p, u, v))
                    right[y].add(p)
        for y in M:
            assert len(right[y]) <= M[y] * len(prs)
        for (x, y, r), tags in links.items():
            for (_, u, v), (_, uu, vv) in permutations(tags, 2):
                assert r * (u - uu) == v - vv
                totals["equal" if u == uu else "different"] += 1
            totals["links"] += 1
            totals["labels"] += len(tags)
            totals["squares"] += len(tags) ** 2
    assert totals["equal"] and totals["different"]
    assert totals["squares"] * totals["links"] >= totals["labels"] ** 2
    print(
        "pairs",
        *(totals[k] for k in ("links", "labels", "squares", "equal", "different")),
    )


def paths():
    changes = coprime = walks = 0
    for seq in permutations((2, 3, 5, 7, 11, 13)):
        for start in (F(1, 2), F(15, 14), F(-13, 55), F(0)):
            value = start
            for i, r in enumerate(seq):
                new = r * value if i % 2 == 0 else value / r
                assert new == r * value if i % 2 == 0 else r * new == value
                changes += new != value
                value = new
            odd, even = prod(seq[::2]), prod(seq[1::2])
            assert gcd(odd, even) == 1
            assert odd * start == even * value
            assert (start.denominator * value.numerator) % odd == 0
            assert (value.denominator * start.numerator) % even == 0
            coprime += gcd(start.denominator, odd) == 1
            walks += 1
    print("paths", walks, changes, coprime)


def margins():
    scale = 60
    settings = first = both = improved = 0
    for t in range(scale // 4, scale // 3 + 1):
        for c in range(t, scale + 1):
            for gap in range(min(scale - c, scale // 3 - t) + 1):
                cp = c + gap
                assert 2 * c - cp >= scale // 6
                for D in range(scale * 2 - t - c + 1):
                    rho = t + c + D
                    for e in range(D + 1):
                        settings += 1
                        if c + 3 * t + 2 * D - e <= 4 * scale // 3:
                            continue
                        first += 1
                        assert 2 * rho > 4 * scale // 3 + c - t + e >= scale + t
                        if rho <= t + scale // 2:
                            continue
                        both += 1
                        improved += 6 * (t + rho + 2 * c) <= 13 * scale
    assert 0 < improved < both < first < settings
    print("margins", settings, first, both, improved)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    grid()
    pairs()
    paths()
    margins()
