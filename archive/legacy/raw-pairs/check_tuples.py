"""Finite determinant, normalization and shared-row tests for tuples."""

from collections import Counter, defaultdict
from itertools import combinations, permutations
from math import gcd


def rows():
    primes = [p for p in range(47, 157) if all(p % d for d in range(2, p))]
    V = [p * (1 + i % 4) for i, p in enumerate(primes)]
    output = defaultdict(list)
    for x, y, z in permutations(V, 3):
        for c in range(1, 7):
            for b in range(-20, 21):
                a, r = divmod(-b * y - c * z, x)
                if r or b == 0 or a == 0 or abs(a) > 20 or gcd(a, b, c) > 1:
                    continue
                output[x, y, c].append((z, a, b))
                break
    return output


def test(row, xyz):
    x, y, c = row
    J = gcd(x, y)
    coords = {x: (c, 0), y: (0, c)}
    coords.update({z: (-a, -b) for z, a, b in xyz})
    D = {}
    count = Counter()
    for i, j in permutations(coords, 2):
        A, B = coords[i]
        C, E = coords[j]
        d = A * E - B * C
        assert (J * d) % c == 0 and d != 0
        D[i, j] = J * d // c
        count["needs J"] += int(d % c != 0)
    for i, j in permutations(coords, 2):
        assert D[i, j] == -D[j, i]
    primitive = {}
    for i, j, k in combinations(coords, 3):
        tri = (D[j, k], D[k, i], D[i, j])
        assert sum(v * w for v, w in zip(tri, (i, j, k))) == 0
        d = gcd(*tri)
        primitive[i, j, k] = tuple(a // d for a in tri)
        assert gcd(*primitive[i, j, k]) == 1
        count["triangles"] += 1
        count["reduced"] += int(d > 1)

    # Test the rank, then the common-row coefficient after normalization.
    for i, j, k, l in combinations(coords, 4):
        assert D[i, j] * D[k, l] - D[i, k] * D[j, l] + D[i, l] * D[j, k] == 0
        count["minors"] += 1
    for (z, a, b), (w, u, v), (t, s, r) in combinations(xyz, 3):
        n1 = primitive[x, z, w]
        n2 = primitive[x, z, t]
        g1 = gcd(D[z, w], D[w, x], D[x, z])
        g2 = gcd(D[z, t], D[t, x], D[x, z])
        assert n1[2] * g1 == n2[2] * g2 == -J * b
        assert n1[0] * g1 == D[z, w]
        assert D[z, w] == gcd(D[z, w], D[w, t], D[t, z]) * primitive[z, w, t][2]
        count["changed"] += int(n1[2] != n2[2])
    count["tuples"] += 1
    return count


if __name__ == "__main__":
    totals = Counter()
    for row, values in rows().items():
        if len(values) < 3:
            continue
        totals.update(test(row, values[:6]))
    for name in ("tuples", "triangles", "reduced", "needs J", "changed", "minors"):
        print(name, totals[name])
        assert totals[name] > 0
