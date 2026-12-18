"""Exact examples for nonzero levels, rank-two planes and signed compression."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, pairwise, product
from math import factorial, gcd, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def box(sides, scale=1):
    return product(*(range(-scale * n, scale * n + 1) for n in sides))


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def cross(u, v):
    a, b, c = u
    x, y, z = v
    return b * z - c * y, c * x - a * z, a * y - b * x


def primitive(v):
    g = gcd(*v)
    if not g:
        return None
    if next(x for x in v if x) < 0:
        g = -g
    return tuple(x // g for x in v)


def density(a, y):
    """Density at y of a dot U for independent uniform [-1,1] entries."""
    w = tuple(abs(c) for c in a if c)
    if len(w) == 1:
        return F(int(abs(y) <= w[0]), 2 * w[0])
    p = len(w) - 1
    result = 0
    for s in product((-1, 1), repeat=len(w)):
        result += prod(s) * max(0, y + dot(s, w)) ** p
    return F(result, factorial(p) * 2 ** len(w) * prod(w))


def slices():
    eps, M = F(1, 100000), 10**10
    assert 2 < 9 * M * eps**2
    assert (2 * (1 + eps) / (1 - eps)) ** 3 < 8 + F(1, 320)
    tests = 0
    for a in product(range(6), repeat=3):
        if any(a):
            f = [density(a, F(j, 4)) for j in range(4 * sum(a) + 5)]
            assert all(u >= v >= 0 for u, v in pairwise(f))
            for q in range(1, 10):
                assert 2 * q * sum(f[q::q]) <= 4
                tests += 1
    print(tests, "noncentral slice comparisons")


def section():
    tests = positive = 0
    choices = [a for a in box((4, 4, 4)) if all(a) and primitive(a) == a]
    for v in combinations(range(1, 18), 3):
        relations = [a for a in choices if not dot(v, a)]
        if not relations:
            continue
        for N, scale in ((4, F(1)), (5, F(2, 3)), (7, F(1, 2))):
            r = scale / N
            cuts = {F(0), F(1)}
            for w in v:
                for n in range(w + 1):
                    if n < w:
                        cuts.add((n + r) / w)
                    if n:
                        cuts.add((n - r) / w)
            ts = sorted(cuts)
            masses = Counter()
            for l, u in pairwise(ts):
                t = (l + u) / 2
                m = tuple(round(t * w) for w in v)
                if max(abs(t * w - n) for w, n in zip(v, m)) > r:
                    continue
                a = primitive(cross(v, m))
                if a and all(a):
                    masses[a] += u - l
            for a in relations:
                loss = 8 * density(a, 0) * scale**2 - N**2 * masses[a]
                assert 0 <= loss <= 4 * scale * N * F(gcd(*v), max(v))
                tests += 1
                positive += bool(masses[a])
    assert positive > 0
    print(tests, "central section bounds,", positive, "positive")


def saturated_basis(c):
    p, q, r = c
    g = gcd(p, q)
    if not g:
        return (1, 0, 0), (0, 1, 0)
    s, t = next((s, t) for s, t in box((abs(q) + 1, abs(p) + 1)) if p * s + q * t == g)
    u, w = (q // g, -p // g, 0), (r * s, r * t, -g)
    assert cross(u, w) == c
    return u, w


def area(sides, u, w):
    """Area in saturated basis from an exact rational polygon."""
    cuts = [(a, b, sign * l) for a, b, l in zip(u, w, sides) for sign in (-1, 1)]
    vertices = set()
    for (a, b, p), (c, d, q) in combinations(cuts, 2):
        D = a * d - b * c
        if D:
            x, y = F(p * d - b * q, D), F(a * q - p * c, D)
            if all(abs(f * x + g * y) <= abs(l) for f, g, l in cuts):
                vertices.add((x, y))

    # Radial order by four quadrants, comparing rational slopes.
    def key(v):
        x, y = v
        if y > 0:
            return 1, -x / y
        if y < 0:
            return 3, -x / y
        return (0, 0) if x > 0 else (2, 0)

    pts = sorted(vertices, key=key)
    return sum(x * b - y * a for (x, y), (a, b) in zip(pts, pts[1:] + pts[:1])) / 2


def planes():
    plane_count = moduli = relations = nontrivial = 0
    for sizes in ((2, 2, 1), (3, 1, 1)):
        small = list(box(sizes))
        medium = list(box(sizes, 2))
        large = list(box(sizes, 3))
        normals = {primitive(cross(b, c)) for b, c in combinations(small, 2)}
        normals.discard(None)
        total = F(0)
        for normal in normals:
            u, w = saturated_basis(normal)
            A = area(sizes, u, w)
            total += A**2
            k = sum(dot(x, normal) == 0 for x in medium)
            pts = [x for x in large if any(x) and not dot(x, normal)]
            mult = Counter(primitive(x) for x in pts)
            independent = len(pts) ** 2 - sum(z * z for z in mult.values())
            assert A <= k and k**2 <= 9 * independent
            plane_count += 1
            for gen in ((210, 330, 455), (330, 990, 2310), (35, 66, 143)):
                G = gcd(dot(u, gen), dot(w, gen))
                assert G == gcd(*cross(gen, normal))
                if not G:
                    continue
                rows = [x for x in small if not dot(x, normal) and dot(x, gen)]
                values = {x: dot(x, gen) // G for x in rows}
                assert all(values[x] * G == dot(x, gen) for x in rows)
                for m in range(1, 25):
                    sub = [
                        x
                        for x in small
                        if not dot(x, normal) and dot(x, gen) % (m * G) == 0
                    ]
                    if any(any(cross(b, c)) for b, c in combinations(sub, 2)):
                        assert len(sub) <= 2 * A / m + 2
                        moduli += 1
                for b, c, d in combinations(rows, 3):
                    cols = list(zip(b, c, d))
                    rel = {primitive(cross(x, y)) for x, y in combinations(cols, 2)}
                    rel.discard(None)
                    assert len(rel) <= 1
                    if not rel:
                        continue
                    a = next(iter(rel))
                    if not all(a):
                        continue
                    assert all(t % a[2] == 0 for t in cross(b, c))
                    assert dot(a, (values[b], values[c], values[d])) == 0
                    for r in ((1, 2, 3), (-3, 6, 1)):
                        delta = values[b] * dot(c, r) - values[c] * dot(b, r)
                        assert delta % a[2] == 0
                    relations += 1
                    nontrivial += abs(a[2]) > 1 and G > 1
        assert total <= 9 * len(large) ** 2
    assert nontrivial
    print(
        plane_count,
        "planes,",
        moduli,
        "index cuts,",
        relations,
        "triangle relations,",
        nontrivial,
        "with both factors nontrivial",
    )


def energy(v):
    return sum(c * c for c in Counter(x + y for x, y in product(v, repeat=2)).values())


def compression():
    tested = 0
    for L in ((3, 1), (2, 2, 1), (2, 1, 1, 1), (1, 1, 1, 1, 1)):
        n = tuple((-100) ** i for i in range(len(L)))
        rows = [b for b in box(L) if dot(n, b) > 0]
        for q in (2, 3):
            coeffs = [1, L[0] * q**99]
            for r in L[1:-1]:
                coeffs.append(10 * r * coeffs[-1])
            original = [dot(n, b) for b in rows]
            signed = [dot(coeffs, b) for b in rows]
            final = list(map(abs, signed))
            assert 0 not in final and len(set(final)) == len(rows)
            assert energy(signed) <= energy(original)
            assert energy(final) <= 16 * energy(original)
            tested += len(rows)
    print(tested, "signed encodings")


if __name__ == "__main__":
    slices()
    section()
    planes()
    compression()
