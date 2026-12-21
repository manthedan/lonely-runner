"""Finite incidence walks with varying denominators and nonunit factors."""

from collections import Counter, defaultdict
from itertools import product
from math import gcd
from random import Random


def graph(x, rng):
    rows = defaultdict(list)
    ends = defaultdict(list)
    keys = {}
    for y in range(1, 2 * x + 1):
        u, v, f, e = (rng.randrange(1, 5) for _ in range(4))
        m, t = u * f * y, v * e
        row = (y, u, v, f, e, m, t)
        for z in range(1, 2 * x + 1):
            if z == y:
                continue
            for _ in range(20):
                r, s = (rng.randrange(1, 13) * rng.choice((-1, 1)) for _ in range(2))
                if (r * m - s * t * z) % x:
                    continue
                div_s = rng.choice([i for i in range(1, abs(s) + 1) if s % i == 0])
                div_r = rng.choice([i for i in range(1, abs(r) + 1) if r % i == 0])
                w = z, div_s, div_r
                d = gcd(div_r, x)
                keys[w] = (d, (div_s * z * pow(div_r // d, -1, x // d)) % (x // d))
                edge = row, w, r, s
                rows[row].append(edge)
                ends[w].append(edge)
                break
    return rows, ends, keys


def projections(x, rows):
    total = denom = extra = 0
    for (y, u, v, f, e, m, t), edges in rows.items():
        g = gcd(v, x)
        key = (u * y * pow(v // g, -1, x // g)) % (x // g)
        for first, second in product(edges, repeat=2):
            _, (z, _, _), r, s = first
            _, (w, _, _), l, k = second
            common = gcd(t, x)
            b1, b2 = common * s * l, common * k * r
            total += 1
            denom += g > 1
            extra += common > g
            assert (b1 * z - b2 * w) % x == 0
            assert (f * r * key - g * e * s * z) % (x // g) == 0
            assert gcd(b1, b2) <= common * gcd(s, k) * gcd(s, r) * gcd(l, k) * gcd(l, r)
    return total, denom, extra


def walks(x, rows, ends, keys):
    total = loss = restore = repeat = 0
    # Group by precisely the data in (21), retaining the first ratio.
    ratios = {}
    counts = Counter()
    loads = Counter((w[0], r, s) for edges in rows.values() for _, w, r, s in edges)
    mkey = Counter(keys.values())
    degree = Counter()
    for (z, u, v), edges in ends.items():
        key = keys[z, u, v]
        for _, _, l, k in edges:
            idx = key, l // v, k // u
            degree[idx] = max(degree[idx], loads[z, l, k])
    for row, edges in rows.items():
        *_, m, t = row
        for _, w, r, s in edges:
            z, u, v = w
            d, res = keys[w]
            a, b = r // v, s // u
            assert (b * t * res - d * a * m) % (x // d) == 0
            for mid, _, l, k in ends[w]:
                c, h = l // v, k // u
                e = gcd(v * mid[-1], x)
                for _, (last, _, _), p, q in rows[mid]:
                    total += 1
                    loss += e > 1
                    u1 = a * h * p
                    u2 = b * c * q
                    assert (u1 * m - u2 * t * last) % (x // e) == 0
                    restore += (u1 * m - u2 * t * last) % x != 0
                    pairkey = row, last, e
                    j1, j2 = ratios.setdefault(pairkey, (u1, u2))
                    assert (u1 * j2 - u2 * j1) % (x // e // gcd(m, x // e)) == 0
                    fullkey = row, last, d, res, a, b, c, h, p, q
                    counts[fullkey] += 1
                    repeat += counts[fullkey] > 1
    for (_, _, d, res, _, _, c, h, _, _), count in counts.items():
        # Once a key is given the first endpoint has <=mkey choices.
        # Each leaves only the specified (z,l,k) second-edge load.
        assert count <= mkey[d, res] * degree[(d, res), c, h]
    return total, loss, restore, repeat


if __name__ == "__main__":
    gen = Random(9871)
    proj = (0,) * 3
    path = (0,) * 4
    for n in (7, 8, 9, 10, 11):
        graph_rows, graph_ends, graph_keys = graph(n, gen)
        proj = tuple(a + b for a, b in zip(proj, projections(n, graph_rows)))
        path = tuple(
            a + b for a, b in zip(path, walks(n, graph_rows, graph_ends, graph_keys))
        )
    assert min(proj) > 0 and min(path) > 0
    print("projections, nonunit keys, extra gcds", *proj)
    print("walks, modulus losses, strict losses, repeated data", *path)
