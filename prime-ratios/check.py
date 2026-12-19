"""Finite identities for prime-ratios. Run with Python 3.10+ and assertions."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def subsets(seq):
    for n in range(len(seq) + 1):
        for items in combinations(seq, n):
            yield frozenset(items)


def divisors():
    """Sum the tilted divisor weights and check the discrepancy loss."""
    primes = (2, 3, 5, 7, 11)
    choices = tuple(subsets(primes))
    total = 0
    hits = 0
    for x in (1, 3, 8):
        z = prod(1 + Q(x, p) for p in primes)
        weights = {s: Q(x ** len(s), prod(s)) / z for s in choices}
        assert sum(weights.values()) == 1
        first_mean = Q()
        for e in choices:
            haar = prod(Q(1 if p in e else p - 1, p) for p in primes)
            density = (1 + x) ** len(e) / z
            first_mean += haar * density
            assert sum(weights[s] * len(e & s) for s in choices) == sum(
                Q(x, p + x) for p in e
            )
            for f in choices:
                allowed = tuple(subsets(e & f))
                loss = len(e - f)
                # Exact loss before the gap restriction and 1/d factor.
                assert sum(weights[s] * prod(s) for s in allowed) == (
                    density / (1 + x) ** loss
                )
                for u in (1, 4, 13, 73, 437, 2310):
                    mass = sum(
                        weights[s] for s in allowed if prod(s) <= u <= 4 * prod(s)
                    )
                    assert mass <= Q(4, u) * density / (1 + x) ** loss
                    total += 1
                    hits += int(bool(mass) and loss > 0)
        assert first_mean == 1
    print("Divisor bounds", total, hits)


def eigenlines():
    """Hyperplane preservation for invertible two-by-two matrices."""
    checked = 0
    rootless = 0
    for p in (2, 3, 5, 7, 11):
        lines = [(0, 1), *((1, a) for a in range(p))]
        for a, b, c, d in product(range(p), repeat=4):
            det = (a * d - b * c) % p
            if not det:
                continue
            roots = {t for t in range(p) if not (t * t - (a + d) * t + det) % p}
            seen = set()
            for h, k in lines:
                # Row (h,k) tests the vector (-k,h) in its kernel.
                v, w = (a * h + c * k) % p, (b * h + d * k) % p
                if (w * h - v * k) % p == 0:
                    t = v if h else w
                    assert (v, w) == (t * h % p, t * k % p)
                    seen.add(t)
                checked += 1
            assert seen == roots
            rootless += not roots
    print("Eigenlines", checked, rootless)


def templates():
    """Exact interpolation, cross-ratios and uniform coset changes."""
    triple = 0
    four = 0
    uniform = 0
    for b in range(2, 14):
        for d0 in (Q(2, 5), Q(1), Q(13, 7), Q(19, 3)):
            pts = []
            for m in range(b + 1):
                t = Q(m, b)
                d = 1 / ((1 - t) / d0 + t)
                a = d * t
                assert d == (1 - a) * d0 + a
                assert d * (1 - t) / d0 == 1 - a
                for w, v in product(range(-2, 3), repeat=2):
                    assert d * (w + m * v) == (1 - a) * d0 * w + a * (w + b * v)
                    triple += 1
                pts.append(a)
            for i, j, k, l in combinations(range(b + 1), 4):
                u, v, w, z = (pts[n] for n in (i, j, k, l))
                assert (w - u) * (z - v) / ((w - v) * (z - u)) == Q(
                    (k - i) * (l - j), (k - j) * (l - i)
                )
                four += 1

        # Coprime finite groups model the onto multiplication in the quotient.
        for p in (17, 19):
            for i, j in combinations(range(b + 1), 2):
                pairs = {
                    ((t + i * v) % p, (t + j * v) % p)
                    for t, v in product(range(p), repeat=2)
                }
                assert len(pairs) == p * p
                uniform += len(pairs)
    print("Templates", triple, four, uniform)


def scales():
    """Recover a positive rational scale in local diagonal coordinates."""
    tested = 0
    for rank, places in ((2, (2, 3)), (3, (5,)), (4, (7,))):
        exponents = product((-1, 0, 1), repeat=rank)
        # At each prime use diagonal exponents g on the map and h on K_2.
        data = list(product(list(exponents), repeat=2))
        if rank == 4:
            data = data[::5]
        for spec in product(data, repeat=len(places)):
            scale = Q(7, 2)
            det = Q(1)
            vol1 = Q(9)
            vol2 = Q(10)
            norm = Q(1)
            index = 1
            for (g, h), p in zip(spec, places):
                e = max(y - x for x, y in zip(g, h))
                diff = tuple(x + e - y for x, y in zip(g, h))
                assert min(diff) == 0
                norm *= Q(p) ** e
                index *= p ** sum(diff)
                det *= Q(p) ** sum(g)
                vol2 *= Q(p) ** (-sum(h))
                for t in (-5, 3):
                    e2 = max(y - x - t for x, y in zip(g, h))
                    assert e2 + t == e
            # Hidden real determinant is total determinant / physical scale.
            ratio = Q(9, 10) * (det / scale) / scale ** (rank - 1)
            assert (scale * norm) ** rank == vol1 * index / (vol2 * ratio)
            tested += 1
    print("Scales", tested)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    divisors()
    eigenlines()
    templates()
    scales()
