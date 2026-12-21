"""Finite diagnostics for rational triples. Run with assertions enabled."""

from collections import Counter
from itertools import combinations, product
from math import ceil, gcd


def test_counts():
    """Compare scaled energies and the count with short matching gaps."""
    checks = steps = 0
    for n in range(2, 8):
        for labels in product(range(2), repeat=n):
            # Coordinates (integer time, integer finite-coordinate lift).
            pts = [(i, labels[i] + 2 * i) for i in range(n)]
            for a, b in ((-1, 1), (1, 1), (2, 1), (2, 3), (-1, 2)):
                # Store b times the displacement for q=a/b.
                pairs = [
                    (i, j, (b * j - a * i, b * v - a * u))
                    for i, u in pts
                    for j, v in pts
                    if labels[i] != labels[j]
                ]
                energy = sum(c * c for c in Counter(w for _, _, w in pairs).values())
                for m in (1, 2, 3):
                    near = 0
                    for i, j, w in pairs:
                        for k, l, x in pairs:
                            assert (x == w) == (
                                b * (l - j) == a * (k - i)
                                and b * (pts[l][1] - pts[j][1])
                                == a * (pts[k][1] - pts[i][1])
                            )
                            near += int(w == x and abs(k - i) <= m)
                            steps += 1
                    assert energy <= ceil(n / m) * near
                    checks += 1
    print(f"Energy: {checks:,} comparisons, {steps:,} offset identities")


def test_times():
    """Signed-time cocycle increments on irregular periodic sets."""
    checks = matches = 0
    for n in range(3, 8):
        for subset in range(1, 2**n):
            positions = [i for i in range(n) if (subset >> i) & 1]

            def first(t, positions=positions, n=n):
                return min(x + n * ((t - x + n - 1) // n) for x in positions)

            for a, b in ((-1, 2), (-2, 1), (1, 3), (2, 1)):
                for t in range(-n, n + 1):
                    for k in (a, b):
                        walk = first(k * t) - first(0)
                        value = sum(
                            first((i + 1) * t) - first(i * t)
                            for i in range(min(0, k), max(0, k))
                        )
                        assert walk == (value if k > 0 else -value)
                        checks += 1

            # Units of 1/8, epsilon=1/8. Preceding gaps exceed 4 epsilon.
            def first_eighth(t, first=first):
                return 8 * first((t + 7) // 8)

            for x, y in combinations(positions, 2):
                for j in (-1, 0, 1):
                    for u in (8 * (y - x), 8 * (x - y)):
                        start = 8 * (x if u > 0 else y) - 1
                        assert first_eighth(start + u + j) - first_eighth(start) == u
                        matches += 1
    print(f"Times: {checks:,} signed walks, {matches:,} matches")


def test_residues():
    """Exact change of an affine relation under a common residue restriction."""
    count = success = 0
    for denominator in range(2, 10):
        for numerator in range(1, denominator):
            if gcd(numerator, denominator) > 1:
                continue

            def collinear(i, j, k, denominator=denominator, numerator=numerator):
                return denominator * (k - i) == numerator * (j - i)

            for p in (2, 3, 5, 7):
                if denominator % p == 0:
                    continue
                for r in range(p):
                    for i, j in combinations(range(-5, 6), 2):
                        x, y = p * i + r, p * j + r
                        for z in range(x + 1, y):
                            original = collinear(x, y, z)
                            projected = (z - r) % p == 0 and collinear(
                                i, j, (z - r) // p
                            )
                            assert original == projected
                            count += 1
                            success += int(original)
    print(f"Residues: {count:,} comparisons, {success:,} triples")


def test_lattice():
    """Integral kernel bases and primitive mark mixtures in finite quotients."""
    lifts = counts = 0
    for p in (2, 3, 5, 7):
        m = p**2
        primitive = [
            (a, b) for a, b in product(range(m), repeat=2) if gcd(a, b, p) == 1
        ]
        for a, b in primitive:
            if a % p:
                c = -b * pow(a, -1, p) % p
                # B has rows (p,0), (c,1).
                x, y = p * a, c * a + b
            else:
                # B has rows (1,0), (0,p).
                x, y = a, p * b
            assert x % p == 0 and y % p == 0 and gcd(x // p, y // p, p) == 1
            lifts += 1
        for n in (1, 2):
            # Every nonzero pair modulo p^n has a unique p-adic order.
            q = p**n
            counts1 = Counter({0: 1})
            for d in (p**j for j in range(n)):
                for a, b in product(range(q // d), repeat=2):
                    if gcd(a, b, p) == 1:
                        counts1[d * a] += 1
            assert all(counts1[k] == q for k in range(q))
            counts += q
    print(f"Lattices: {lifts:,} primitive lifts, {counts:,} residue masses")


def test_twists():
    """Compatibility of affine residue changes and projections at prime 5."""
    count = exceptions = 0
    for mod in (25, 125):
        e = pow(2, -1, mod)
        f = 2 * pow(3, -1, mod) % mod
        for x, y in product(range(mod), repeat=2):
            a, b, c = e * x % mod, f * y % mod, (2 * y - x) % mod
            assert (c - a - 3 * (b - a)) % mod == 0
            assert ((c - 2 * b + a) % mod != 0) == (a != b)
            exceptions += int(a != b)
            if a % 5 == b % 5:
                r = a % 5
                assert c % 5 == r
                i, j, k = (v // 5 for v in (a - r, b - r, c - r))
                assert (k - i - 3 * (j - i)) % (mod // 5) == 0
                count += 1
    print(f"Twists: {count:,} projections, {exceptions:,} changed equations")


if __name__ == "__main__":
    test_counts()
    test_times()
    test_residues()
    test_lattice()
    test_twists()
