"""Exact diagnostics for the finite plane and the nilpotent shifts."""

from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("run with assertions enabled")


def plane(p):
    # Every configuration of at most p-1 directions can be normalized
    # to avoid the vertical kernel and two chosen slopes can be fixed.
    # For these examples just take the initial slopes in order.
    points = list(product(range(p), repeat=2))
    full = (1 << (p * p)) - 1
    rows = []
    for slope in range(p - 1):
        strips = []
        for mask in range(1 << p):
            if mask == (1 << p) - 1:
                continue
            union = sum(
                1 << index
                for index, (x, y) in enumerate(points)
                if mask & (1 << ((x + slope * y) % p))
            )
            strips.append((union, mask.bit_count()))
        rows.append(strips)

    for k in range(2, p):
        total = hits = 0
        minimum = None
        for candidate in product(*rows[:k]):
            total += 1
            covered = n = largest = 0
            for union, size in candidate:
                covered |= union
                n += size
                largest = max(largest, size)
            gap = max(0, min(2 * (p - largest), 2 * p + 2 - n - k))
            m = (gap + 1) // 2
            missed = p * p - covered.bit_count()
            assert missed >= (p - largest) * (p - n + largest)
            assert missed >= m * (2 * p - n - m) >= m * m
            if covered == full:
                hits += 1
                assert n >= 2 * p + 2 - k
                minimum = n if minimum is None else min(n, minimum)
        if k == 2:
            assert not hits
        if k == 3:
            assert minimum == 2 * p - 1
        print(
            "plane",
            p,
            "directions",
            k,
            "families",
            total,
            "covers",
            hits,
            "min",
            minimum,
        )


# Logarithm coordinates (a/p,b/p,c/p**2) on a Heisenberg group.
def multiply(z, w):
    a, b, c = z
    x, y, t = w
    return a + x, b + y, c + t + a * y - b * x


def reduce_cube(z, p):
    a, b, _ = z
    u, v, w = multiply(z, (-(a // p) * p, -(b // p) * p, 0))
    return u, v, w % (p * p)


def translate(g, d, j, p):
    x, y, z = d
    return reduce_cube(multiply(g, (j * x, j * y, j * p * z)), p)


def fibers(p):
    cube = set(product(range(p), range(p), range(p * p)))
    shifts = 0
    for d in product(range(p), repeat=3):
        assert {translate(g, d, 1, p) for g in cube} == cube
        shifts += len(cube)
        g = (p - 1, 2, 7)
        for j in range(-2 * p, 2 * p):
            assert translate(g, d, j + p, p) == translate(g, d, j, p)

    # W(X,Y) has constant first entries and final entry hX+kY.
    # For a primitive (a,b) this should have uniform last entry mod p.
    g = (2, 1, p * p - 1)
    plane_samples = 0
    for a, b in ((1, 0), (0, 1), (-2, 1), (1, 1)):
        hist = Counter()
        for h, k in product(range(p), repeat=2):
            w = a * h + b * k
            hist[w % p] += 1
            for s, t in product(range(p), repeat=2):
                j = a * s + b * t
                d = (h + 1, k - 1, w)
                assert translate(g, d, j, p) == translate(g, d, j % p, p)
                plane_samples += 1
        assert set(hist.values()) == {p}
        assert len(hist) == p

    pairs = 0
    for j, r in product(range(p), repeat=2):
        if j == r:
            continue
        # Conditional block, with arbitrary translations on the p mesh.
        image = {
            ((a + j * z + r * r) % p, (a + r * z - j * j) % p)
            for a, z in product(range(p), repeat=2)
        }
        assert len(image) == p * p
        pairs += len(image)
    print("fiber", p, "shifts", shifts, "plane samples", plane_samples, "pairs", pairs)


if __name__ == "__main__":
    for prime in (3, 5):
        plane(prime)
    for prime in (3, 5, 7):
        fibers(prime)
