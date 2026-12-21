"""Exact small examples for the section, lift and projective incidence arguments."""

from collections import Counter
from itertools import combinations, product
from math import gcd


def box(radii):
    return product(*(range(-r, r + 1) for r in radii))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y, strict=True))


def add(x, y):
    return tuple(a + b for a, b in zip(x, y, strict=True))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def cross(x, y):
    a, b, c = x
    d, e, f = y
    return b * f - c * e, c * d - a * f, a * e - b * d


def good(x, y, z, p):
    return dot(cross(x, y), z) != 0 and all(
        any(a % p for a in cross(v, w)) for v, w in ((x, y), (x, z), (y, z))
    )


def section_checks():
    pts = [x for x in box((3, 3, 3)) if gcd(*x) == 1 and x > (0, 0, 0)]
    contain = Counter()
    pairs = triples = common = mixed = shifted = 0
    for p in (3, 5, 7, 11):
        for b, c in product(range(p), repeat=2):
            normal = (1, b, c)
            marked = [x for x in pts if dot(normal, x) % p == 0]
            full = [x for x in box((3, 3, 3)) if dot(normal, x) % p == 0]
            count = Counter()
            for x, y, z in combinations(marked, 3):
                det = dot(cross(x, y), z)
                if not det:
                    continue
                assert det % p == 0
                if good(x, y, z, p):
                    triples += 1
                    count.update((x, y, z))
                    contain[x, y, z] += 1
            if not count:
                continue
            # All starting points, even those with few partners.
            for x, y in product(count, repeat=2):
                if x == y:
                    continue
                completions = sum(
                    dot(cross(x, y), z) != 0 and any(a % p for a in cross(x, z))
                    for z in marked
                )
                # Count unordered pairs of partners for each x.
                assert completions * (len(marked) - 2) >= count[x]
                mixed += int(not any(a % p for a in cross(x, y)))
                pairs += 1
            # For C one full lattice section, verify the difference
            # estimate by summing all translate sizes.
            sizes = Counter(sub(v, w) for v in count for w in full)
            close = Counter(sub(v, w) for v, w in product(full, repeat=2))
            hits = sum(sizes[u] ** 2 for u in sizes)
            assert hits == sum(close[sub(v, w)] for v, w in product(count, repeat=2))
            assert hits * len(sizes) >= (len(count) * len(full)) ** 2
            assert len(close) <= 4**3 * len(full)
            common += 1
            shifted += len(sizes)
    for (x, y, z), val in contain.items():
        d = dot(cross(x, y), z)
        assert val <= sum(d % p == 0 for p in (3, 5, 7, 11))
    assert mixed > 0 and max(contain.values()) >= 2
    print(
        "sections, translations, pairs, dependent residue pairs, good triples:",
        common,
        shifted,
        pairs,
        mixed,
        triples,
    )


def quotient_checks():
    # Gamma=Z^5, first and fourth coordinates give the same step.
    # Last step (210,1,0) gives a longer independent relation.
    def project(y):
        a, b, c, d, e = y
        return a + d, b, c, e

    def psi(y):
        u, v, w, j = y
        return u + 210 * j, v + j, w

    def bounded_lift(x):
        u, v, w, j = x
        return u // 2, v, w, u - u // 2, j

    m = 4
    # With s=M and d=5 every kernel vector up to (2d+2)s
    # is a multiple of the displayed short relation.
    h = (2 * 5 + 2) * m
    small = [
        (u, -e, 0, -210 * e - u, e)
        for u, e in product(range(-h, h + 1), repeat=2)
        if abs(210 * e + u) <= h
    ]
    assert len(small) == 2 * h + 1
    assert all(project(v) == (0, 0, 0, 0) for v in small)
    assert psi((210, 1, 0, -1)) == (0, 0, 0)
    lifts = set(map(project, box((m,) * 5)))
    assert lifts == set(box((2 * m, m, m, m)))
    assert len(set(map(psi, lifts))) == len(lifts)
    for x in lifts:
        y = bounded_lift(x)
        assert max(map(abs, y)) <= m and project(y) == x

    # j=u+cw maps identically into the index-211 lattice
    # with congruence x_1+c x_3=0. Check rank and off-line counts.
    points = list(box((2, 1, 1, 1)))
    tested = lines = 0
    for c in range(-2, 3):
        block = [x for x in points if x[3] == x[0] + c * x[2]]
        image = list(map(psi, block))
        assert all((x + c * z) % 211 == 0 for x, _, z in image)
        ngood = sum(good(x, y, z, 211) for x, y, z in combinations(image, 3))
        assert ngood
        for x, y in combinations(image, 2):
            normal = cross(x, y)
            if not any(normal):
                continue
            off = sum(dot(normal, z) != 0 for z in image)
            assert ngood <= off * (len(image) - 1) * (len(image) - 2) // 2
            lines += 1
        tested += 1

    # In the span j=0, test the opposite branch of the index argument.
    base = [v for v in points if v[3] == 0]
    cases = 0
    for normal in product((1, 2), repeat=3):
        section = [x for x in base if dot(normal, psi(x)) % 3 == 0]
        assert any(good(*map(psi, z), 3) for z in combinations(section, 3))
        cosets = {}
        for x in base:
            cosets[dot(normal, psi(x)) % 3] = x
        assert len(cosets) == 3
        copies = {add(x, y) for x in section for y in cosets.values()}
        assert copies <= lifts and len(copies) == 3 * len(section)
        cases += 1
    print(
        "short kernel points, bounded lifts, automatic planes, pairs spanning lines, index tests:",
        len(small),
        len(lifts),
        tested,
        lines,
        cases,
    )


if __name__ == "__main__":
    section_checks()
    quotient_checks()
