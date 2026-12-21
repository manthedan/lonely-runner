"""Finite identities for the planar and ternary sieve estimates. Run with assertions enabled."""

from itertools import product
from math import gcd, isqrt, prod


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def cross(a, b):
    x, y, z = a
    X, Y, Z = b
    return (y * Z - z * Y, z * X - x * Z, x * Y - y * X)


def direction(x, p):
    pivot = next((v for v in x if v % p), None)
    if pivot is None:
        return None
    return tuple(v * pow(pivot, -1, p) % p for v in x)


def classes(p, d):
    return [
        x
        for i in range(d)
        for y in product(range(p), repeat=d - 1 - i)
        for x in [(0,) * i + (1,) + y]
    ]


def weights(dirs):
    f = [(3 * i * i + 2 * i + i // 2 + 1) % 17 for i in range(len(dirs))]
    total = sum(f)
    return {v: len(f) * c - total for v, c in zip(dirs, f, strict=True)}


def check_plane(p):
    dirs = classes(p, 2)
    f = weights(dirs)
    assert len(dirs) == p + 1 and not sum(f.values())
    # DFT at a nonzero frequency, grouped by the dot product modulo p.
    # Each residue except zero must have the same coefficient.
    vals = list(product(range(p), repeat=2))
    for y in vals:
        bins = [0] * p
        for x in vals:
            bins[dot(x, y) % p] += f.get(direction(x, p), 0)
        assert len(set(bins[1:])) == 1
        z = direction((y[1], -y[0]), p)
        assert bins[0] - bins[1] == p * f.get(z, 0)
    return len(vals)


def check_ternary(p):
    dirs = classes(p, 3)
    f = weights(dirs)
    assert len(dirs) == p * p + p + 1 and not sum(f.values())
    transform = {v: sum(a for x, a in f.items() if dot(x, v) % p == 0) for v in dirs}
    assert sum(w * w for w in transform.values()) == p * sum(c * c for c in f.values())
    for x in dirs:
        assert sum(transform[v] for v in dirs if dot(v, x) % p == 0) == p * f[x]

    # Noncentered test. Keep the numerator of f_p, omitting 1/p^2.
    gamma = {v: (7 * i + 3 * i * i + i // 4) % 23 - 9 for i, v in enumerate(dirs)}
    table = {
        x: sum(c * (p * int(dot(x, v) % p == 0) - 1) for v, c in gamma.items())
        for x in dirs
    }
    assert sum(table.values()) == -sum(gamma.values())
    for n in dirs:
        plane = [x for x in dirs if dot(n, x) % p == 0]
        assert len(plane) == p + 1
        assert sum(table[x] for x in plane) == p * p * gamma[n] - sum(gamma.values())
    for y in classes(p, 2):
        axis_removed = sum(table[direction((i,) + y, p)] for i in range(p))
        claimed = p * sum(
            c * (p * int(dot(y, v[1:]) % p == 0) - 1)
            for v, c in gamma.items()
            if v[0] == 0
        )
        assert axis_removed == claimed
    return len(dirs), p + 1


def primitive_box(A):
    for x in product(*(range(-a, a + 1) for a in A)):
        if gcd(*x) == 1:
            yield x


def check_normals(A):
    z = isqrt(prod(A))
    assert z * z == prod(A)
    C = [2 * z // a for a in A]
    normals = [v for v in primitive_box(C) if v.count(0) <= 1]
    assigned = 0
    for x in primitive_box(A):
        if 0 in x:
            continue
        n = next(n for n in normals if not dot(x, n))
        assert max(abs(k) * a for k, a in zip(n, A, strict=True)) <= 2 * z
        g = gcd(x[1], x[2])
        assert gcd(g, x[0]) == 1
        assert gcd(x[1] // g, x[2] // g) == 1
        assigned += 1
    return assigned


def check_reductions(p):
    # Sample rank two normals with equal or unequal modular reductions.
    normals = list(primitive_box([2, 2, 2]))
    split = collapsed = 0
    for i, n in enumerate(normals):
        for m in normals[:i]:
            c = cross(n, m)
            g = gcd(*c)
            if not g:
                continue
            x = tuple(v // g for v in c)
            assert not dot(x, m) and not dot(x, n)
            if g % p == 0:
                assert direction(m, p) == direction(n, p)
                collapsed += 1
            else:
                assert direction(m, p) != direction(n, p)
                assert direction(c, p) == direction(x, p)
                split += 1
    return split, collapsed


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    primes = (2, 3, 5, 7, 11, 13)
    frequencies = sum(check_plane(p) for p in primes)
    incidences, axes = map(sum, zip(*(check_ternary(p) for p in primes), strict=True))
    boxes = [(8, 4, 2), (12, 6, 2), (9, 4, 4), (16, 4, 1), (6, 6, 4)]
    assigned = sum(check_normals(A) for A in boxes)
    split, collapsed = map(
        sum, zip(*(check_reductions(p) for p in primes), strict=True)
    )
    assert split and collapsed and assigned
    print(f"{frequencies} frequencies, {incidences} plane tests, {axes} axis means")
    print(
        f"{assigned} normals assigned, {split} independent and {collapsed} dependent reductions"
    )


if __name__ == "__main__":
    main()
