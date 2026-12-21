"""Finite checks for interval energy with composite moduli."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import pairwise
from math import gcd, isqrt


def exponent(m, h):
    if h == 0:
        return F(0)
    j = max(1, 1 // (2 * h))

    def peak(i):
        return (m / i - (1 - m) / (i + 1)) / 2

    return max(0, peak(j + 1), min(peak(j), h - (1 - m) / (j + 1)))


def exponent_grid(size):
    """Test reduction and completion on exact rational grids."""
    reductions = completions = 0
    for i in range(size + 1):
        for j in range(size + 1):
            m, h = F(i, size), F(j, size)
            delta = exponent(m, h)
            assert delta <= max(0, (3 * m - 1) / 4)
            for k in range(min(j + 1, size)):
                a = F(k, size)
                r = (h - a) / (1 - a)
                assert r <= h
                for b in range(max(0, i + k - size), min(i, k) + 1):
                    ell = F(b, size)
                    assert (1 - a) * exponent((m - ell) / (1 - a), r) <= delta + a - ell
                    reductions += 1
            if h >= F(1, 2):
                bound = h + exponent(m, 1 - h)
                assert m <= bound
                for k in range(size - j, size + 1):
                    t = F(k, size)
                    assert 1 - t + exponent(m, t) <= bound
                    completions += 1
    return reductions, completions


def energy(n, weights, h, units):
    values = [0] * n
    for a in range(1, h + 1):
        if not units or gcd(a, n) == 1:
            for u, w in weights.items():
                values[(a * u) % n] += w
    return sum(x * x for x in values)


def common_factors():
    """Compare the full energy with the exact sum over gcd classes."""
    tests = bands = nontrivial = 0
    for n in range(2, 66):
        units = [u for u in range(1, n) if gcd(u, n) == 1]
        weights = {u: (3 * u * u + u + 1) % 7 + 1 for u in units}
        inv = {pow(u, -1, n): w for u, w in weights.items()}
        b = sum(x * x for x in weights.values())
        q = sum(
            x * y * gcd(n, u - v)
            for u, x in weights.items()
            for v, y in weights.items()
        )
        classes = {}
        for d in range(1, n):
            if n % d:
                continue
            masses = defaultdict(int)
            for u, x in weights.items():
                masses[u % (n // d)] += x
            bd = sum(x * x for x in masses.values())
            assert b <= bd <= d * b
            nontrivial += bd > b
            classes[d] = masses, bd
        harmonic = merged = F(0)
        for h in range(1, n):
            harmonic += F(1, h)
            if h in classes:
                merged += F(classes[h][1], h)
            assert n * merged <= harmonic * q
            j = energy(n, weights, h, False)
            assert j == sum(
                energy(n // d, masses, h // d, True)
                for d, (masses, bd) in classes.items()
                if d <= h
            )
            tests += 1
            if h > n // 2:
                continue
            jinv = energy(n, inv, h, False)
            for sign in (1, -1):
                values = [0] * n
                for r in range(1, n):
                    for u, w in weights.items():
                        t = r * u % n
                        if 2 * t > n:
                            t -= n
                        if 0 < sign * t <= h:
                            values[r] += w
                squared = sum(x * x for x in values)
                if 2 * h == n and sign < 0:
                    assert squared <= jinv
                else:
                    assert squared == jinv
                bands += 1
    return tests, nontrivial, bands


def shortest_vectors():
    tests = common = 0
    for n in range(2, 54):
        for k in range(1, n):
            if gcd(k, n) > 1:
                continue
            # Lattice a=k*b mod n. Choose d>0, c a nearest residue.
            size, c, d = min(
                (max(abs(c), d), c, d)
                for d in range(1, isqrt(n) + 1)
                for c in (k * d % n, k * d % n - n)
            )
            assert size * size <= n and c * d and gcd((c - k * d) // n, d) == 1
            common += gcd(c, d) > 1
            for start in range(n):
                points = [
                    (start + (k * (start + y) - start - 1) % n + 1, start + y)
                    for y in range(1, n + 1)
                ]
                lines = defaultdict(list)
                sizes = [0] * (n + 1)
                for a, b in points:
                    assert (d * a - c * b) % n == 0
                    lines[(d * a - c * b) // n].append((a, b))
                    sizes[max(a, b) - start] += 1
                for line in lines.values():
                    for (a, b), (aa, bb) in pairwise(line):
                        assert (aa - a, bb - b) == (c, d)
                count = 0
                for h in range(1, n):
                    count += sizes[h]
                    diff = abs(n * count - h * h)
                    if h >= size:
                        assert size * diff <= 5 * h * n
                    else:
                        assert diff <= n and count <= 1
                        if start == 0:
                            assert count == 0
                    tests += 1
    return tests, common


if __name__ == "__main__":
    print("Exponent reductions and completion comparisons", *exponent_grid(20))
    print("Gcd decompositions, mergers and signed bands", *common_factors())
    print(
        "Lattice squares and shortest vectors with common factors", *shortest_vectors()
    )
