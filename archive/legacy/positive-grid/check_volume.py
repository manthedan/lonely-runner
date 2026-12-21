"""Small exact checks for the two-coefficient argument."""

from itertools import combinations, product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("This check requires assertions enabled.")


def slices():
    # Primitive speed vector (x,y,z), z largest, N=3, phase radii 1/N.
    n = 3
    triples = determinants = 0
    for x, y, z in combinations(range(1, 16), 3):
        if gcd(x, y, z) != 1 or z <= n * n:
            continue
        # Use any shortest relation in the tested square, with all entries
        # nonzero, skipping triples with no such minimizer.
        relations = []
        for a, b in product(range(-5, 6), repeat=2):
            c, r = divmod(-a * x - b * y, z)
            if not r and (a or b) and abs(c) <= 5:
                relations.append((max(abs(a), abs(b), abs(c)), a, b, c))
        if not relations:
            continue
        h, a, b, c = min(relations, key=lambda v: (v[0], 0 in v))
        if not a * b * c:
            continue
        assert gcd(a, b, c) == 1
        triples += 1
        speeds = (x, y, z)
        scale = prod(speeds)
        total = 0
        levels = {}
        for k in range(z):
            # s within 1/(Nz) of k/z forces the other nearest numerators
            # to be a floor or a ceiling of xk/z and yk/z.
            for i, j in product(
                (x * k // z, x * k // z + 1), (y * k // z, y * k // z + 1)
            ):
                numerators = (i, j, k)
                lo = max((n * u - 1) * scale // v for u, v in zip(numerators, speeds))
                hi = min((n * u + 1) * scale // v for u, v in zip(numerators, speeds))
                if hi <= lo:
                    continue
                assert (hi - lo) * z <= 2 * scale
                total += hi - lo
                level = a * i + b * j + c * k
                cross = (y * k - z * j, z * i - x * k, x * j - y * i)
                assert abs(level) * n <= 3 * h
                assert max(map(abs, cross)) * n <= 2 * z
                same = levels.setdefault(level, [])
                for other in same:
                    u, v, w = (s - t for s, t in zip(cross, other))
                    assert u and u % a == 0 and v == u // a * b and w == u // a * c
                same.append(cross)
                determinants += 1
        width = 1 + 4 * z // (n * h)
        assert all(len(points) <= width for points in levels.values())
        assert total * z <= (1 + 2 * (3 * h // n)) * width * 2 * scale
    print("Primitive speed triples", triples, "determinant vectors", determinants)


def ratios():
    tests = 0
    for x, y, p in product(range(1, 25), repeat=3):
        q = gcd(y, p) // gcd(x, y, p)
        assert (y // gcd(x, y)) % q == 0
        for t in range(1, 6):
            pp = p * t
            qq = gcd(y, pp) // gcd(x, y, pp)
            assert qq % q == 0
            tests += 1
    print("Divisor enlargements", tests)


def lattices():
    ranks = [0, 0, 0]
    progressions = 0
    for m in range(1, 25):
        for x, y in product(range(1, m + 1), repeat=2):
            q = m // gcd(m, x)
            index = m // gcd(m, x, y)
            assert index % q == 0
            for radius in (1, 2, 4):
                points = [
                    (a, b)
                    for a, b in product(range(-radius, radius + 1), repeat=2)
                    if (a or b) and (a * x + b * y) % m == 0
                ]
                if not points:
                    ranks[0] += 1
                    continue
                s, t = min(points, key=lambda z: max(map(abs, z)))
                if any(s * b != t * a for a, b in points):
                    ranks[2] += 1
                    assert (len(points) - 1) * index <= 8 * radius**2
                    continue
                ranks[1] += 1
                assert len(points) == 2 * (radius // max(abs(s), abs(t)))
                if not s * t:
                    continue
                u = gcd(m, x)
                period = m // gcd(m, s * u)
                assert period * abs(s) >= q
                for r in range(1, m + 1):
                    assert ((s * u * r + t * y) % m == 0) == (
                        (r - x // u) % period == 0
                    )
                progressions += 1
    print("Coefficient lattices by rank", *ranks, "residue progressions", progressions)


if __name__ == "__main__":
    slices()
    ratios()
    lattices()
