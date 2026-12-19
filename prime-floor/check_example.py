"""Distinct speeds and opposite settings in the CRT progression example."""

from itertools import combinations, product
from math import gcd, prod

primes = ((137, 139, 149, 151), (157, 163, 167, 173), (179, 181, 191, 193))
I, J, K = ([p * q for p, q in combinations(row, 2)] for row in primes)
L = prod(map(prod, primes))


def crt(residues):
    value = 0
    for row, r in zip(primes, residues, strict=True):
        for p in row:
            a = L // p
            value += r * a * pow(a, -1, p)
    return value % L


A = crt((0, 1, 1)) + L**4
B = crt((1, 0, -1)) + L**4
while gcd(A + L, B + L) != 1:
    B += L
assert B < 2 * L**4


def speeds(t, indices, coefficients):
    out = {}
    for i, u in product(indices, coefficients):
        assert (t + i * L) % u == 0
        x = (t + i * L) // u
        assert x not in out
        out[x] = (i, u)
    return out


pairs = total = settings = 0
for S in (1, 3, 7, 11):
    X = speeds(A, range(1, S + 1), I)
    Y = speeds(B, range(1, S + 1), J)
    Z = speeds(A + B, range(2, 2 * S + 1), K)
    data = set()
    edges = 0
    for x, (i, u) in X.items():
        for y, (j, v) in Y.items():
            if gcd(u * x, v * y) > 1:
                continue
            for w in K:
                z = (A + B + (i + j) * L) // w
                assert Z[z] == (i + j, w)
                assert u * x + v * y == w * z
                assert gcd(x, y) == gcd(x, z) == gcd(y, z) == 1
                assert gcd(u, v) == gcd(u, w) == gcd(v, w) == 1
                data.update(((1, x, y, w), (2, x, z, v), (3, y, z, u)))
                edges += 1
    assert len(data) == 3 * edges
    pairs_here, r = divmod(edges, len(I) * len(J) * len(K))
    assert r == 0 and pairs_here > 0
    pairs += pairs_here
    total += edges
    settings += len(data)
print("coprime pairs", pairs, "triples", total, "settings", settings)
