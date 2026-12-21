"""Finite arithmetic in the comparison of two sparse hits and a progression hit."""

from itertools import product
from math import gcd
from random import Random


def order(n, p):
    assert n
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def wins(v, n, labels):
    return not any(u < v and n * u % v == 0 for u in labels)


def test_lift():
    checked = losses = 0
    for p in (2, 3, 5, 7):
        m = p - 1
        for a, e, sign in product(range(3), range(3), (-1, 1)):
            x, w = (2 * p + 1) * p**a, sign * (p + 1) * p**e
            g = gcd(x, w)
            b = order(g, p)
            assert b == min(a, e)
            labels = {x, 1, 2, p, p + 1, x // p if a else 2 * p}
            for n, ell in product(range(-p, p + 1), range(-p, p + 1)):
                d = (x * ell - w * n) // g
                lifts = 0
                for u, j in product(range(p**b), range(p)):
                    offset = m * (u + j * p**b)
                    n1, l1 = n + (x // p**b) * offset, ell + (w // p**b) * offset
                    if n1 % p or l1 % p:
                        continue
                    lifts += 1
                    assert (x * (l1 // p) - w * (n1 // p)) == g * (d // p)
                    assert (ell % m == 0) == ((l1 // p) % m == 0)
                    if wins(x, n, labels) and not wins(x, n1 // p, labels):
                        assert b and n1 % (p * p) == 0
                        losses += 1
                assert lifts == (d % p == 0) * p**b
                checked += 1
    assert losses > 0
    print("determinants, lost exterior winners", checked, losses)


def test_shifts():
    low = high = lost = 0
    for p in (3, 5, 7, 11):
        m = p - 1
        for a, c in product(range(1, 4), range(4)):
            x, y = (p + 1) * p**a, (2 * p + 1) * p**c
            exterior = {x, p + 1, p**a, x // p}
            inside = {y, 1, p, p**c, 2 * p + 1, y // p if c else p + 1}
            for n in range(3 * p):
                if not wins(y, n, inside):
                    continue
                if c < a:
                    ys = [p * n + s * m * (y // p**c) for s in range(1, p)]
                    assert {v % p for v in ys} == set(range(1, p))
                    assert all(wins(y, v, inside) for v in ys)
                    for nx in range(3 * p):
                        if wins(x, nx, exterior):
                            xs = [nx + s * m * (x // p ** (c + 1)) for s in range(1, p)]
                            assert sum(wins(x, v, exterior) for v in xs) >= p - 2
                            low += 1
                else:
                    for u in range(p**a):
                        shifted = n + m * u * (y // p**a)
                        high += 1
                        if not wins(y, shifted, inside):
                            assert shifted % p == 0
                            lost += 1
    assert low and high and lost
    print("low tests, transported hits, interior losses", low, high, lost)


def test_cuts():
    rng = Random(12940)
    checked = cuts = 0
    for _ in range(2000):
        n = rng.randrange(15, 75)
        e = rng.randrange(2, 12)
        b = [rng.randrange(e + 1) for _ in range(n)]
        c = [rng.randrange(e + 4) for _ in range(n)]
        # A partition into rows with possibly overlapping interior sets.
        r = rng.randrange(1, 6)
        indices = [rng.randrange(r) for _ in range(n)]
        sets = [{j for j in range(n) if rng.randrange(3)} for _ in range(r)]
        bad = [(i, j) for i in range(n) for j in sets[indices[i]] if b[i] > c[j]]
        if not bad:
            continue
        # Choose a row quantile with at least 1/s of the row above or at it.
        s = rng.randrange(2, 7)
        cost = 0
        for row in range(r):
            vals = sorted((b[i] for i in range(n) if indices[i] == row), reverse=True)
            if not vals:
                continue
            h = vals[(len(vals) - 1) // s]
            assert s * sum(v > h for v in vals) <= len(vals)
            assert s * sum(v >= h for v in vals) >= len(vals)
            cost += len(vals) * sum(c[j] < h for j in sets[row])
        assert cost <= s * len(bad)
        checked += 1
        size = max(1, len(bad) // (8 * n))
        items = sorted(
            [(v, 0, i) for i, v in enumerate(b)] + [(v, 1, j) for j, v in enumerate(c)]
        )
        pos = {(t, i): k for k, (_, t, i) in enumerate(items)}
        counts = [0] * (2 * n + 1)
        for i, j in bad:
            start, end = pos[1, j], pos[0, i]
            assert start < end
            counts[start + 1] += 1
            counts[end + 1] -= 1
        carried = best = 0
        for k, count in enumerate(counts):
            carried += count
            if k % size == 0 and carried > best:
                best = carried
                h = min(v for v, t, _ in items[k:] if t == 0)
                assert all(v < h for v, t, _ in items[:k] if t == 1)
                cuts += 1
        assert best * 64 * n**2 >= len(bad) ** 2
    print("row quantiles, ordered cut tests", checked, cuts)


if __name__ == "__main__":
    test_lift()
    test_shifts()
    test_cuts()
