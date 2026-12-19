"""Finite tests of congruence normalization and modular representations."""

from collections import Counter, defaultdict
from itertools import product
from math import gcd


def normalize():
    count = nonunit = switched = 0
    vals = tuple(range(-7, 0)) + tuple(range(1, 8))
    for x, y, z in product(range(9, 25), repeat=3):
        if len({x, y, z}) < 3:
            continue
        for k, ell in product(vals, repeat=2):
            diff = k * y - ell * z
            if diff == 0 or diff % x:
                continue
            m = gcd(k, ell)
            b, c = k // m, ell // m
            d = gcd(x, m)
            q = x // d
            count += 1
            nonunit += d > 1
            assert gcd(m // d, q) == 1
            assert gcd(b, c) == 1
            assert (b * y - c * z) % q == 0
            assert (diff // x) == (m // d) * ((b * y - c * z) // q)
            assert gcd(b, q) == gcd(b, q, z)
            assert gcd(c, q) == gcd(c, q, y)
            assert gcd(b * c, q) <= gcd(y, q) * gcd(z, q)
            switched += gcd(b * c, q) > 1
    assert count and nonunit and switched
    return count, nonunit, switched


def key_pairs():
    total = nonunit = restore = 0
    for q in (19, 24, 33, 49):
        by_key = defaultdict(list)
        for y, u, v in product(range(1, 2 * q + 1), range(1, 6), range(1, 6)):
            g = gcd(q, v)
            r = (u * y * pow(v // g, -1, q // g)) % (q // g)
            by_key[g, r].append((y, u, v))
        for (g, r), lifts in by_key.items():
            for (y, u, v), (z, w, t) in product(lifts, repeat=2):
                total += 1
                nonunit += g > 1
                p1, p2 = u * t, w * v
                assert (p1 * y - p2 * z) % q == 0
                m = gcd(p1, p2)
                f = gcd(q, m)
                a, b = f * p1 // m, f * p2 // m
                restore += f > 1
                assert gcd(a, b) == f and (a * y - b * z) % q == 0
                assert gcd(a * b, q) <= f * f * gcd(p1 * p2, q)
    assert total and nonunit and restore
    return total, nonunit, restore


def residues():
    """Check the two square inequalities and the off-diagonal reordering."""
    counts = checks = off = 0
    anchors = tuple(range(26, 110, 2))
    labels = tuple(range(3, 100, 7))
    mods = Counter()
    for x in anchors:
        for d in range(1, x + 1):
            if x % d:
                continue
            q = x // d
            mods[q] += 1
            hist = Counter(y % q for y in labels)
            sq = sum(v * v for v in hist.values())
            off += sq - len(labels)
            counts += 1
            for b, c in product(range(1, 8), repeat=2):
                pairs = sum(
                    v * w
                    for y, v in hist.items()
                    for z, w in hist.items()
                    if (b * y - c * z) % q == 0
                )
                assert 2 * pairs <= sq * (gcd(b, q) + gcd(c, q))
                checks += 1
    assert off == sum(
        m
        for q, m in mods.items()
        for y, z in product(labels, repeat=2)
        if y != z and (y - z) % q == 0
    )
    energy = sum(
        m * m for m in Counter(x + y for x, y in product(anchors, repeat=2)).values()
    )
    for q, m in mods.items():
        assert m**4 <= 2 * (max(anchors) // q) * energy
    assert off
    return counts, checks, off


if __name__ == "__main__":
    print("Fourier normalizations, d>1, coefficient gcds", *normalize())
    print("key pairs, nonunit denominators, gcd repairs", *key_pairs())
    print("residue systems, square checks, off-diagonal", *residues())
