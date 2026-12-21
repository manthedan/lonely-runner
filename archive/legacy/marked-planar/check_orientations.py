"""Incidence-shift diagnostics for the primary finite orientation, standard library."""

from collections import Counter
from itertools import product


def sl2(p):
    for a, b, c, d in product(range(p), repeat=4):
        if (a * d - b * c) % p == 1:
            yield a, b, c, d


def uniform(counter, n):
    assert len(counter) == n and len(set(counter.values())) == 1


def homogeneous(p):
    # D=3 with old and new column e1. A is the lower block of a
    # stabilizer matrix. One free offset. Alpha=(0,1,0,1).
    rows, vectors = Counter(), Counter()
    for a, b, c, d in sl2(p):
        for r, s, w1, w2, w3 in product(range(p), repeat=5):
            v = (s, b, d)
            ell = (0, d, -b % p, (1 - d * w2 + b * w3) % p)
            assert (ell[1] * a + ell[2] * c) % p == 1
            assert (ell[1] * b + ell[2] * d) % p == 0
            assert (ell[1] * w2 + ell[2] * w3 + ell[3]) % p == 1
            rows[ell] += 1
            vectors[v] += 1
    uniform(rows, (p * p - 1) * p)
    uniform(vectors, p**3 - p)
    return sum(rows.values())


def affine(p):
    # D=2 with layer l e1 in two offsets. Force A q+l Y1=z.
    q = (2 % p, 1)
    z = (1, 1)
    l = p - 1
    inv = pow(l, -1, p)
    rows, vectors = Counter(), Counter()
    for a, b, c, d in sl2(p):
        t, u = (
            ((z[0] - a * q[0] - b * q[1]) * inv) % p,
            ((z[1] - c * q[0] - d * q[1]) * inv) % p,
        )
        for x, y in product(range(p), repeat=2):
            v = (b, d)
            ell = (
                d,
                -b % p,
                (-inv * q[0] - d * t + b * u) % p,
                (1 - d * x + b * y) % p,
            )
            assert (d * z[0] - b * z[1] + l * ell[2]) % p == 0
            rows[ell] += 1
            vectors[v] += 1
    uniform(rows, (p * p - 1) * p)
    uniform(vectors, p * p - 1)
    return sum(rows.values())


def exceptional(p):
    # D=2 and homogeneous. Stabilizer orbit of v is an affine line.
    count = 0
    for r, s in product(range(p), repeat=2):
        if not r:
            continue
        for x, y in product(range(p), repeat=2):
            if not (x or y):
                continue
            vectors = [
                (b, d)
                for a, b, c, d in sl2(p)
                if (a * r + b * s) % p == x and (c * r + d * s) % p == y
            ]
            assert len(set(vectors)) == len(vectors) == p
            assert all((x * d - y * b) % p == r for b, d in vectors)
            for u, w in product(range(p), repeat=2):
                if u or w:
                    phases = {(u * b + w * d) % p for b, d in vectors}
                    assert len(phases) == p or (len(phases) == 1 and 0 not in phases)
                    count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    for prime in (2, 3, 5):
        print(
            prime,
            "homogeneous, affine, exceptional:",
            homogeneous(prime),
            affine(prime),
            exceptional(prime),
        )
