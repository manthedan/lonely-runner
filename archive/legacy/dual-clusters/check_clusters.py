"""Exact tests for Dual clusters. Run with Python 3.10 or later."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, prod


def nearby(x, p):
    return (x + p // 2) % p - p // 2


def ratios():
    labels = endpoints = paths = rank_one = rank_two = 0
    for p in (11, 17, 29, 67, 127, 251, 503, 1009):
        k = 1
        while (k + 1) ** 3 <= p:
            k += 1
        assert 2 * k * k < p
        units = range(1, p)
        rmax = max(k * k, isqrt(p) + 1)
        heights = {
            l: min(max(b, abs(nearby(b * l, p))) for b in range(1, rmax + 1))
            for l in units
        }
        labels += len(heights)
        for r in range(1, k + 1):
            reps = {}
            for l in units:
                if r < 2 * heights[l] <= 2 * r:
                    reps[l] = next(
                        (nearby(b * l, p), b)
                        for b in range(1, r + 1)
                        if abs(nearby(b * l, p)) <= r
                    )
            products = Counter()
            for u, v in product(reps, repeat=2):
                a, b = reps[u]
                c, d = reps[v]
                products[(u * v % p, a * c, b * d)] += 1
                paths += 1
            for (l, x, y), mult in products.items():
                assert (x - l * y) % p == 0
                assert mult <= 2 * prod(
                    sum(1 for a in range(1, r + 1) if t % a == 0) for t in (x, y)
                )
            for l, h in heights.items():
                endpoints += 1
                vec = [
                    (nearby(b * l, p), b)
                    for b in range(1, r * r + 1)
                    if abs(nearby(b * l, p)) <= r * r
                ]
                if not vec:
                    assert h > r * r
                    continue
                a, b = vec[0]
                if all(a * d == b * c for c, d in vec):
                    rank_one += 1
                    assert len(vec) * h <= r * r
                else:
                    rank_two += 1
                    assert len(vec) * p <= 8 * r**4
    print(
        "residues, endpoints, paths, rank one, rank two",
        labels,
        endpoints,
        paths,
        rank_one,
        rank_two,
    )


def shell(a):
    return [
        (x, y)
        for x in range(1, a + 1)
        for y in range(-a, a + 1)
        if 2 * max(x, abs(y)) >= a and gcd(x, y) == 1
    ]


def pairs():
    rows = trials = found = scaled = 0
    for a, (p, q) in (
        (2, (23, 29)),
        (3, (41, 43)),
        (5, (59, 61)),
        (5, (71, 79)),
        (7, (97, 101)),
    ):
        for x, y in shell(a):
            # Lambda=(1/a) Z^2. Representatives are in units a/(p*q).
            rows += 1
            t = p * q
            width = max(x, abs(y))
            pairs0 = set()
            for i, j in product(range(1, p), range(1, q)):
                trials += 1
                k = i * q - j * p
                b, c = nearby(-k * y, t), nearby(k * x, t)
                if 100 * a * max(abs(b), abs(c)) >= t:
                    continue
                assert x * b + y * c == 0
                pairs0.add((i, j))
            i0 = pow(q, -1, p)
            j0 = -pow(p, -1, q)
            size = (t - 1) // (100 * a * width)
            assert pairs0 == {
                (i0 * k % p, j0 * k % q) for k in range(-size, size + 1) if k
            }
            found += len(pairs0)
            for r, s in ((2, -1), (-3, -2), (1, 4), (-1, 1)):
                for i, j in pairs0:
                    z0 = (pow(r, -1, p) * i % p) * q
                    w0 = (pow(-s, -1, q) * j % q) * p
                    u = z0 + w0
                    v = r * z0 + s * w0
                    assert v % t == (i * q - j * p) % t
                    for coord in (-y, x):
                        assert (
                            100
                            * a
                            * abs(nearby((r - s) * z0 * coord + s * u * coord, t))
                            < t
                        )
                        assert (
                            100
                            * a
                            * abs(nearby((s - r) * w0 * coord + r * u * coord, t))
                            < t
                        )
                    scaled += 1
    print("rows, pairs, close, scaled", rows, trials, found, scaled)


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum(
        (-1) ** i * x * det([r[:i] + r[i + 1 :] for r in rows[1:]])
        for i, x in enumerate(rows[0])
    )


def normals():
    systems = rank3 = many = both = 0
    # Frequencies represent A*(u,v)/m in the cell dual to Lambda=(1/A)Z^2.
    for a, m in ((4, 11), (5, 17), (6, 23), (8, 37)):
        radius = m // 5
        R = Fraction(radius, m)
        dual = list(product(range(0, m, max(1, m // 5)), repeat=2))
        Y = shell(a)
        windows = {
            (u, v): {
                (x, y): (x * u + y * v + m // 2) // m
                for x, y in Y
                if abs(nearby(x * u + y * v, m)) <= radius
            }
            for u, v in dual
        }
        for left, right in combinations(dual, 2):
            A, B = windows[left], windows[right]
            common = sorted(A.keys() & B.keys())
            if len(common) < 3:
                continue
            systems += 1
            rows = [(x, y, A[x, y], B[x, y]) for x, y in common]
            triples = next(
                (r for r in combinations(rows, 3) if det([w[:3] for w in r])), None
            )
            if not triples:
                continue
            n = [
                (-1) ** i * det([v[:i] + v[i + 1 :] for v in triples]) for i in range(4)
            ]
            assert n[3]
            if any(sum(x * y for x, y in zip(n, r)) for r in rows):
                continue
            rank3 += 1
            many += len(rows) > 3
            both += bool(n[2])
            # Scale the last two coordinates of the lattice. Compare the Gram
            # volume of this triple to the dual normal before making it primitive.
            x, y, b, c = n
            u, v = left
            w, z = right
            N = [
                a * (x + Fraction(b * u + c * w, m)),
                a * (y + Fraction(b * v + c * z, m)),
                b * R,
                c * R,
            ]
            vectors = []
            for i, j, k, l in triples:
                q = [
                    Fraction(i, a),
                    Fraction(j, a),
                    Fraction(m * k - i * u - j * v, radius),
                    Fraction(m * l - i * w - j * z, radius),
                ]
                assert not sum(x * y for x, y in zip(q, N))
                vectors.append(q)
            det4 = 1 / (a * a * R * R)
            gram = [
                [sum(x * y for x, y in zip(U, V)) for U in vectors] for V in vectors
            ]
            assert det(gram) == det4 * det4 * sum(v * v for v in N)
    print(
        "systems, rank three, overdetermined, both coefficients nonzero",
        systems,
        rank3,
        many,
        both,
    )


if __name__ == "__main__":
    ratios()
    pairs()
    normals()
