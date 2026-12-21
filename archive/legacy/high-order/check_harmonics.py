"""Small exact checks for nonzero harmonics and transfer to multiples."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def order(g, v):
    return g // gcd(g, v)


def normalized_classes(g, cap):
    # Include residues with a small rational translation of the whole modulus.
    initial = {
        (x + h * (g // d)) % g
        for x in (-7, -5, -3, -2, -1, 1, 2, 3, 4, 5, 6, 7)
        for d in (1, 2, 3, 5)
        for h in range(d)
        if g % d == 0
    }
    return sorted(x for x in initial if order(g, x) > 2 * cap**2)


def directions(g, cap):
    residues = normalized_classes(g, cap)
    pairs = {}
    nonprimitive = 0
    values = [a for a in range(-cap, cap + 1) if a]
    for r, s in product(residues, repeat=2):
        sols = [
            (a, b) for a, b in product(values, repeat=2) if (a * r - b * s) % g == 0
        ]
        if not sols:
            continue
        first = min((a, b) for a, b in sols if a > 0)
        height = max(map(abs, first))
        assert set(sols) == {
            (sign * t * first[0], sign * t * first[1])
            for t in range(1, cap // height + 1)
            for sign in (-1, 1)
        }
        nonprimitive += gcd(*first) > 1
        pairs[r, s] = (first, sols)
    assert nonprimitive
    return residues, pairs, nonprimitive


def separated_point(x, m):
    # A common rational rescaling gives nontrivial denominator cancellation.
    u = x % m
    if 2 * u > m:
        u -= m
    return F(11 * u, 13).as_integer_ratio()


def lifted(g, cap):
    residues, pairs, nonprimitive = directions(g, cap)
    grouped = defaultdict(set)
    differences = defaultdict(set)
    freq = Counter()
    weighted = Counter()
    count = determinants = nonunits = 0
    for (r, s), (first, sols) in pairs.items():
        d1, d2 = order(g, r), order(g, s)
        for t, u in product(range(3), repeat=2):
            v, w = r + t * g, s + u * g
            x, z = v // (g // d1), w // (g // d2)
            seen = set()
            for a, b in sols:
                k = (a * v - b * w) // g
                weighted[k] += (cap + 1 - abs(a)) * (cap + 1 - abs(b))
                if not k:
                    continue
                assert k not in seen
                seen.add(k)
                freq[k] += 1
                j = a // first[0]
                assert k % j == 0 and k * g == a * v - b * w
                count += 1
                c = gcd(a, b) * (1 if a > 0 else -1)
                assert k * g % c == 0
                aa, bb = a // c, b // c
                assert gcd(aa, bb) == 1 and aa * v - bb * w == k * g // c
                differences[r, s, c, k, aa, bb].add((v, w))
                m = order(g, a * v)
                e, f = gcd(d1, a), gcd(d2, b)
                assert m == order(g, b * w) and (d1, d2) == (e * m, f * m)
                a0, b0 = a // e, b // f
                assert gcd(a0 * b0 * x * z, m) == 1 and a0 * x - b0 * z == m * k
                nonunits += e > 1 or f > 1
                p, q = separated_point(x, m)
                u0, t0 = separated_point(z, m)
                if a0 * p * t0 != b0 * u0 * q:
                    continue
                c0 = gcd(u0 * q, p * t0)
                assert c0 == gcd(p, u0) * gcd(q, t0)
                assert (p * q) % c0 == (u0 * t0) % c0 == 0
                scale = a0 * c0 // (u0 * q)
                assert a0 * c0 == scale * u0 * q and b0 * c0 == scale * p * t0
                det = p * t0 * z - u0 * q * x
                assert det and scale * det == -k * m * c0 and k * m % scale == 0
                grouped[det].add(((p, q * x), (u0, t0 * z)))
                determinants += 1

    checks = 0
    for (_, _, _, _, a, b), edges in differences.items():
        (v, w) = next(iter(edges))
        for x, y in edges:
            if x == v:
                assert y == w
            else:
                assert y != w and (x - v) % b == 0 and (y - w) % a == 0
                checks += 1
    assert checks and nonunits and determinants

    triples = 0
    for edges in grouped.values():
        by_right = defaultdict(set)
        for x, y in edges:
            by_right[y].add(x)
        shared = set()
        for left in by_right.values():
            for p, q in product(left, repeat=2):
                if p < q:
                    assert (p, q) not in shared
                    shared.add((p, q))
                    triples += 1
    assert triples

    # Recompute the conditional product spectrum by grouping single-label
    # polynomial frequencies by residue, before taking products.
    bins = defaultdict(Counter)
    for x, j in product(residues, range(3)):
        for a in range(-cap, cap + 1):
            if a:
                f = (x + j * g) * a
                bins[f % g][f] += cap + 1 - abs(a)
    spectrum = Counter()
    for bucket in bins.values():
        for x, y in product(bucket, repeat=2):
            spectrum[(x - y) // g] += bucket[x] * bucket[y]
    assert spectrum == weighted
    assert sum(n * n for k, n in spectrum.items() if k) <= cap**4 * sum(
        n * n for n in freq.values()
    )
    return (
        len(pairs),
        nonprimitive,
        count,
        nonunits,
        checks,
        determinants,
        triples,
        len(freq),
    )


def normalization():
    checks = growth = 0
    for g, q, r in product(range(1, 40), range(1, 22), range(1, 50)):
        s = order(g, q)
        h = order(r, q)
        assert order(lcm(g, r), q) == lcm(s, h)
        for x in range(1, 8):
            v = h * x
            assert order(g, q * v) == order(s, v)
            assert (q * v % g == 0) == (v % s == 0)
            delta = lcm(s, h) // h
            assert delta % order(g, q * v) == 0
            if v % s:
                assert delta >= order(g, q * v) > 1
                growth += 1
            checks += 1
    return checks, growth


def threshold():
    # Alternating series enclosure for log(3/2).
    approx = sum(F((-1) ** (k + 1), k * 2**k) for k in range(1, 17))
    low, high = F(".4"), F(".406")
    assert low < approx < approx + F(1, 17 * 2**17) < high
    excess = F()
    for j in (11, 8, 7):
        floor = F(1, 2) - high + low * excess + excess**2 / 2
        assert floor > F(1, j)
        excess = F(j - 1, j * j)
    assert (1 + excess) / 2 == F(55, 98)
    return (1 + excess) / 2


if __name__ == "__main__":
    for modulus, cutoff in [(3600, 4), (7560, 5), (20160, 6)]:
        answer = lifted(modulus, cutoff)
        print(
            "Modulus, cutoff, class pairs and nonprimitive shortest vectors",
            modulus,
            cutoff,
            *answer[:2],
        )
        print("Proper solutions, nonunit reductions and differences", *answer[2:5])
        print("Determinants, common neighbors and nonzero harmonics", *answer[5:])
    print("Normalization cases and strict increases", *normalization())
    print("Outside fraction threshold", threshold())
