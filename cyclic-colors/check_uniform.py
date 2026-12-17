"""Exact sample checks for the cyclic count, using only standard Python."""

from itertools import combinations, product
from math import gcd
from random import Random


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def det(a, b, c):
    return dot(cross(a, b), c)


def contact_check():
    cases = 0
    for d in range(3, 61):
        dist = [
            sum(min(k * a % d, (-k * a) % d) for k in range(1, d)) for a in range(d)
        ]
        assert 3 * max(dist) <= d * (d - 1)
    axes = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    diag = (1, 1, 1)
    allowed = []
    for i in range(3):
        j, k = (i + 1) % 3, (i + 2) % 3
        slot = []
        for a, b, c in product((-2, 0, 2), (1,), (-1, 1)):
            u = [0] * 3
            u[i], u[j], u[k] = a, b, c
            u = tuple(u)
            if max(abs(det(u, v, diag)) for v in axes) <= 2:
                slot.append(u)
        assert len(slot) == 3
        allowed.append(slot)
    for extras in product(*allowed):
        vertices = axes + [diag] + list(extras)
        triples = list(combinations(range(7), 3))

        def determinant(indices, vertices=vertices):
            return det(*(vertices[i] for i in indices))

        if any(abs(determinant(ijk)) > 2 for ijk in triples):
            continue
        fano = [
            tri
            for tri in triples
            if all(sum(vertices[i][k] for i in tri) % 2 == 0 for k in range(3))
        ]
        dependent = [tri for tri in fano if not determinant(tri)]
        independent = [tri for tri in fano if determinant(tri)]
        assert len(dependent) == 6 and len(independent) == 1
        assert all(
            sum(i in t for t in dependent) == 3 - (i in independent[0])
            for i in range(7)
        )
        cases += 1
    assert cases == 7
    print("contact check: 58 denominator averages, 27 direction triples, 7 allowed")


def height_check():
    # Numerators with denominator 12. The center can differ by up to 1/2.
    count = 0
    for a in range(13, 25):
        for u in range(49):
            for v in range(25):
                for w in range(17):
                    width = u + 2 * v + 3 * w
                    if not (36 < width <= 48 and a + u + v + w > 60):
                        continue
                    for delta in range(6):
                        if 24 + 2 * delta >= width or width > 48 - 2 * delta:
                            continue
                        capacity2 = min(u - 2 * delta, 2 * (u - 24))
                        assert 2 * a + capacity2 > 48
                        count += 1
    # Verify the uniqueness lower bound for potentially exceptional planes.
    overlaps = 0
    for m in range(5, 21):
        for a, b in product(range(13, 25), repeat=2):
            L = 12 * (m + 2) + 1
            for x, y in product(range(a), range(b)):
                assert L - a - x > 36 and L - b - y > 36
                assert L - x - y - 12 > 24
                overlaps += 1
    print(f"height check: {count} central slices, {overlaps} plane-overlap bounds")


def sharpness():
    n = 0
    for m in range(1, 41):
        cols = [(1, 0, 0), (0, 1, 0)] + [(t, t * t, 1) for t in range(1, m + 1)]
        for a, b, c in combinations(cols, 3):
            assert det(a, b, c)
            n += 1
    print(f"sharpness: {n} triples in 40 examples")


def translated_check():
    # Exact open membership by every facet support inequality, in twelfths.
    rng = Random(7122026)
    dirs = [
        x
        for x in product(range(-5, 6), repeat=3)
        if gcd(*x) == 1 and x > tuple(-t for t in x)
    ]
    rng.shuffle(dirs)
    dirs.sort(key=lambda v: dot(v, v))
    cols = []
    for v in dirs:
        if all(det(a, b, v) for a, b in combinations(cols, 2)):
            cols.append(v)
            if len(cols) == 15:
                break
    assert len(cols) == 15
    boxes = sites = checks = 0
    for m in range(1, 13):
        sub = cols[: m + 3]
        weights = [12] * (m + 3)
        for _ in range(11):
            weights[rng.randrange(m + 3)] -= 1
        assert min(weights) > 0 and sum(weights) == 12 * (m + 2) + 1
        for _ in range(3):
            z = tuple(rng.randrange(-12, 12) for _ in range(3))

            def support(normal, sub=sub, weights=weights, z=z):
                steps = [w * dot(v, normal) for v, w in zip(sub, weights)]
                center = dot(z, normal)
                lo = center + sum(min(0, k) for k in steps)
                hi = center + sum(max(0, k) for k in steps)
                return lo // 12 + 1, (hi - 1) // 12

            bounds = [support(e) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
            facets = []
            for a, b in combinations(sub, 2):
                n = cross(a, b)
                facets.append((n, *support(n)))
            hits = [
                p
                for p in product(*(range(lo, hi + 1) for lo, hi in bounds))
                if all(lo <= dot(n, p) <= hi for n, lo, hi in facets)
            ]
            boxes += 1
            sites += len(hits)
            for q in range(2, 16):
                chars = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
                while len(chars) < 5:
                    c = tuple(rng.randrange(q) for _ in range(3))
                    if gcd(q, *c) == 1 and c not in chars:
                        chars.append(c)
                for c in chars:
                    assert len({dot(c, p) % q for p in hits}) >= min(m, q)
                    checks += 1
    print(
        f"translated check: {boxes} exact boxes, {sites} sites, {checks} cyclic tests"
    )


if __name__ == "__main__":
    contact_check()
    height_check()
    sharpness()
    translated_check()
