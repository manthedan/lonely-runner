"""Finite checks for the counting and arithmetic in small-dilates."""

from collections import Counter
from itertools import product
from math import gcd
from random import Random


def differences(u):
    return {x - y for x, y in product(u, repeat=2)}


def collisions(a, x, m):
    return sum(c * c for c in Counter(a * i % m for i in x).values())


def add(*sets):
    return {sum(t) for t in product(*sets)}


def test_counts():
    rng = Random(37526)
    nsol, nsigned, nmods, nsteps = 0, 0, 0, 0
    for _ in range(1200):
        x, y, z = (set(rng.sample(range(1, 31), 8)) for _ in range(3))
        a, b, c = rng.sample([2, 3, 4, 5, 6, 7, 8, 9, 10], 3)
        c = -c
        sols = [(i, j, k) for i, j, k in product(x, y, z) if a * i + b * j + c * k == 0]
        assert len(sols) ** 2 <= collisions(1, x, -c // gcd(a, c)) * collisions(
            1, y, -c // gcd(b, c)
        )
        for i, j, k in sols:
            g = gcd(j, k)
            assert (-a * i * pow(k // g, -1, j // g) - g * c) % j == 0
            nmods += g > 1
            if gcd(a, b, c) == 1:
                assert i % gcd(b, c) == j % gcd(a, c) == k % gcd(a, b) == 0
        nsol += len(sols)
        d = Counter(b * i + c * j for i, j in product(y, z))
        e = {a * i + j for i, j in product(x, d)}
        assert len(e) * len(sols) <= len(add(x, x)) * len(add(y, y)) * len(add(z, z))
        ds = differences(d)
        assert len(ds) * max(d.values()) <= len(add(differences(y), y)) * len(
            add(differences(z), z)
        )
        nsigned += len(ds)

        # Test the sign change, the two-list energy and the common-step count.
        g = gcd(b, c)
        u, v = b // g, -c // g
        fp = Counter(u * i + v * j for i, j in product(y, z))
        assert len(fp) <= len(ds)
        ry, rz = (Counter(i - j for i, j in product(w, repeat=2)) for w in (y, z))
        steps = {r // v for r in ry if r > 0 and r % v == 0 and r // v * u in rz}
        assert sum(n * n for n in fp.values()) == len(y) * len(z) + 2 * sum(
            ry[v * l] * rz[u * l] for l in steps
        )
        nsteps += len(steps)
    print(
        "solutions, nonunit reductions, signed differences, common steps",
        nsol,
        nmods,
        nsigned,
        nsteps,
    )


def cuts(y0, g):
    for p in range(2, g + 1):
        if g % p or any(p % d == 0 for d in range(2, p)):
            continue
        q = p
        while y0 % q == 0:
            q *= p
        m = (p // 2) * pow(y0 // (q // p), -1, p) % p
        assert q <= 3 * (m * y0 % q) <= 2 * q
        yield m, q


def test_parts():
    nt, nparts, nlarge, nfirst = 0, 0, 0, 0
    rng = Random(509180)
    for _ in range(350):
        a, b, c = rng.sample(range(1, 9), 3)
        x0, y0 = rng.randrange(1, 36) * c, rng.randrange(1, 36) * c
        z0 = (a * x0 + b * y0) // c
        c = -c
        assert a * x0 + b * y0 + c * z0 == 0
        g = rng.randrange(1, 80)
        r = rng.randrange(1, 15)
        x = x0 + r * g
        width = r * max(a, b, -c) * g
        refinements = list(cuts(y0, g))
        groups = {}
        for y, z in product(range(1, 21), repeat=2):
            u = b * y + c * z
            key = (
                u % g,
                u // width,
                tuple(4 * (m * y % q) // q for m, q in refinements),
            )
            groups.setdefault(key, []).append((y, z))
        assert max(map(len, groups.values())) * len(groups) >= 400
        for pairs in groups.values():
            yp, zp = min(pairs, key=lambda yz: yz[int(y0 < z0)])
            pts = set()
            for y, z in pairs:
                yy, zz = y0 + y - yp, z0 + z - zp
                assert gcd(x0, y0) % gcd(g, x, yy) == 0
                assert max(x, abs(yy), abs(zz)) >= max(x0, y0, z0)
                s = a * x + b * yy + c * zz
                assert s % g == 0 and abs(s) <= 2 * width

                # Check that the change of variables preserves distinctness.
                pts.add((yy, zz))
                nfirst += gcd(g, x) > 1
            assert len(pts) == len(pairs)
            nt += len(pts)
            nparts += 1
            nlarge += len(pts) > 1
    print(
        "shifted pairs, parts, nonsingleton parts, nonunit x",
        nt,
        nparts,
        nlarge,
        nfirst,
    )


def cross(x, y):
    a, b, c = x
    d, e, f = y
    return b * f - c * e, c * d - a * f, a * e - b * d


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def test_volume():
    rng = Random(7431)
    ntrip, nlow, nfull, nindex = 0, 0, 0, 0
    for _ in range(700):
        h = rng.randrange(2, 9)
        g = rng.randrange(1, 47)
        w = g * rng.randrange(1, 900)
        v = tuple(rng.randrange(200, 2200) for _ in range(3))
        lattice = g // gcd(g, *v)
        pts = []
        for a, b, c in product(range(-h, h + 1), repeat=3):
            r = a * v[0] + b * v[1] + c * v[2]
            if r % g == 0 and abs(r) <= w:
                pts.append((a, b, c))
        ntrip += len(pts)
        t = pts[0]
        plane = next((cross(t, u) for u in pts if any(cross(t, u))), (0, 0, 0))
        det = max(abs(dot(plane, u)) for u in pts)
        if det:
            assert det % lattice == 0
            assert len(pts) * lattice * max(v) <= 4**3 * (2 * h) ** 2 * (2 * w)
            nfull += 1
            nindex += det > lattice
        else:
            assert len(pts) <= (2 * h + 1) ** 2
            nlow += 1
    print(
        "eligible triples, low ranks, full rank, strict index",
        ntrip,
        nlow,
        nfull,
        nindex,
    )


if __name__ == "__main__":
    test_counts()
    test_parts()
    test_volume()
