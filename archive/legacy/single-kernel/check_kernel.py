"""Finite arithmetic checks for frames and sums of translation steps."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import prod
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def dot(r, c):
    return sum(x * y for x, y in zip(r, c, strict=True))


def multiply(a, b):
    return [[dot(r, c) for c in zip(*b, strict=True)] for r in a]


def determinant(a):
    if len(a) == 1:
        return a[0][0]
    return sum(
        (-1) ** j * t * determinant([r[:j] + r[j + 1 :] for r in a[1:]])
        for j, t in enumerate(a[0])
        if t
    )


def generators(n, m, rng):
    # Generate the forward and inverse matrices by paired elementary shears.
    g = [[int(i == j) for j in range(n)] for i in range(n)]
    h = [r[:] for r in g]
    for _ in range(3 * n):
        i, j = rng.sample(range(n), 2)
        u = rng.choice((-m, m))
        for k in range(n):
            g[i][k] += u * g[j][k]
            h[k][j] -= u * h[k][i]
    return g, h


def frames():
    rng = Random(18492)
    count = 0
    for d in range(2, 6):
        for s, m in product(range(1, d), (1, 2, 3, 6)):
            for _ in range(12):
                g, h = generators(d + 1, m, rng)
                b, binv = generators(d, 1, rng)
                # Z has a prescribed unimodular completion.
                z = [r[:s] for r in b]
                n = rng.randrange(2, 100)
                phase = [rng.randrange(-n, n) for _ in range(d)]
                theta = multiply([phase], binv)[0]
                a = [m * rng.randrange(-4, 5) for _ in range(s)]
                w = multiply(h, z + [[-x for x in a]])
                assert multiply(g[:-1], w) == z
                for i, r in enumerate(w):
                    for j, x in enumerate(r):
                        assert (x - (z[i][j] if i < d else 0)) % m == 0
                y = multiply([theta + [n]], g)
                assert multiply(y, w) == [[phase[j] - n * t for j, t in enumerate(a)]]
                # The rows for tangential motion have complementary minors
                # equal up to sign to those of the cofactor and relation rows.
                tangent = multiply(binv[s:], g[:-1])
                cofactor = [
                    (-1) ** (d + j) * determinant([r[:j] + r[j + 1 :] for r in g[:-1]])
                    for j in range(d + 1)
                ]
                assert dot(y[0], cofactor) == n
                normals = [cofactor, *map(list, zip(*w, strict=True))]
                for sub in combinations(range(d + 1), d - s):
                    t = [[r[j] for j in sub] for r in tangent]
                    u = [[x for j, x in enumerate(r) if j not in sub] for r in normals]
                    assert abs(determinant(t)) == abs(determinant(u))
                count += 1
    print(f"Constrained frames and complementary minors {count}")


def finite_pairs():
    # Enumerate both matrices together, without putting W in echelon form.
    total = 0
    for d, s, p in ((2, 1, 2), (2, 1, 3), (3, 1, 2), (3, 2, 2)):
        n = d + 1
        z = [tuple(int(i == j) for j in range(s)) for i in range(d)]
        rows = list(product(range(p), repeat=n))
        full, weight = 0, 0
        for columns in product(rows, repeat=s):
            fibers = defaultdict(list)
            for r in rows:
                fibers[tuple(dot(r, c) % p for c in columns)].append(r)
            choices = [fibers[t] for t in z]
            if not all(choices):
                continue
            full += 1
            local = 0
            for j in product(*choices):
                total += 1
                if any(
                    determinant([r[:i] + r[i + 1 :] for r in j]) % p for i in range(n)
                ):
                    local += 1
            weight += local
            assert Fraction(local, p ** (d * (n - s))) == prod(
                1 - Fraction(1, p**i) for i in range(2, n - s + 1)
            )
        assert Fraction(full, p ** (n * s)) == prod(
            1 - Fraction(1, p**i) for i in range(n - s + 1, n + 1)
        )
        assert Fraction(weight, p ** (n * s + d * (n - s))) == prod(
            1 - Fraction(1, p**i) for i in range(2, n + 1)
        )
    print(f"Pairs of residue matrices satisfying JW = Z {total}")


def convolve(a, b, p):
    out = Counter()
    for x, v in a.items():
        for y, w in b.items():
            out[(x + y) % p] += v * w
    return out


def increment_sums():
    count = 0
    p = 23
    rng = Random(746)
    for i in range(100):
        q = [rng.randrange(-5, 6) for _ in range(4)]
        radii = [rng.randrange(1, 4) for _ in q]
        boxes = [range(-r, r + 1) for r in radii]
        direct = Counter(dot(q, x) % p for x in product(*boxes))
        steps = [Counter(t * x % p for x in b) for t, b in zip(q, boxes, strict=True)]
        a, b, c, d = steps
        assert convolve(convolve(a, b, p), convolve(c, d, p), p) == direct
        flipped = Counter({(-x) % p: v for x, v in direct.items()})
        differences = convolve(direct, flipped, p)
        # Sum squared Fourier moduli exactly in the integral group ring.
        # At a primitive p-th root the constant coefficients left after
        # eliminating 1 + X + ... + X^(p-1) give Parseval's identity.
        poly = [0] * p
        for r in range(p):
            for x, v in differences.items():
                poly[(r * x) % p] += v
        assert len(set(poly[1:])) == 1
        assert poly[0] - poly[1] == p * sum(v * v for v in direct.values())
        assert poly[0] - poly[1] <= p * max(direct.values()) * direct.total()
        # Positivity of the last pair of differencing variables at fixed base.
        f = [rng.randrange(-5, 6) for _ in range(p)]
        for z in range(p):
            s = sum(
                v * w * f[(z + x) % p] * f[(z + y) % p]
                for x, v in direct.items()
                for y, w in direct.items()
            )
            assert s == sum(v * f[(z + x) % p] for x, v in direct.items()) ** 2
            count += 1
    print(f"Multiset step sums, Parseval and translated squares {count}")


if __name__ == "__main__":
    frames()
    finite_pairs()
    increment_sums()
