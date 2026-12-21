"""Exact checks of level transport, marked columns and prime lifts."""

from collections import Counter
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def scale(a, k):
    return tuple(k * x for x in a)


def basis(n, j):
    return tuple(int(i == j) for i in range(n))


def shear(v, row, d, sign):
    # Return d P v or d P^{-1} v for P=I+e row/d.
    n = len(v)
    assert row[-1] == 0
    return add(scale(v, d), scale(basis(n, n - 1), sign * dot(v, row)))


def levels():
    cases = changes = 0
    for n, d, m in product((2, 3, 4), range(1, 6), range(1, 6)):
        l = m * d * d
        for row in product((-2, 0, 3), repeat=n - 1):
            row = (*row, 0)
            # gamma = I+l*x*y^T, a unimodular principal change.
            for j in range(n):
                x = basis(n, j)
                y = tuple((2 * i - 3) if i != j else 0 for i in range(n))
                assert dot(x, y) == 0
                for i in range(n):
                    v = basis(n, i)
                    w = shear(v, row, d, 1)
                    new = add(w, scale(x, l * dot(y, w)))
                    out = shear(new, row, d, -1)
                    assert all(
                        (a - b) % l == 0
                        for a, b in zip(out, scale(v, d * d), strict=True)
                    )
                    # Changing the row by l leaves the target level.
                    alt = add(row, scale(basis(n, 0), l))
                    out = shear(shear(v, alt, d, 1), row, d, -1)
                    assert all(
                        (a - b) % l == 0
                        for a, b in zip(out, scale(v, d * d), strict=True)
                    )
                    cases += 1
                # An old offset shift by l*x, multiplied by c/d.
                for c in (-3, -1, 1, 4):
                    out = shear(scale(x, c * l // d), row, d, -1)
                    assert all(a % (d * m) == 0 for a in out)
                    changes += 1
    print("Level transports, offset changes", cases, changes)


def determinant():
    checks = 0
    for j, h, n, k in product(range(-6, 7), repeat=4):
        if j * k - h * n != 1:
            continue
        for m, q in product((1, 2, 3, 5), (2, 3, 7)):
            for r in range(-q, q + 1):
                # C has columns (j,n),(h,k). The two marks determine
                # C^{-1}(0,r/q) modulo m after rescaling by q.
                a, b = (-h * r) % (m * q), (j * r) % (m * q)
                assert (a * j + b * h) % (m * q) == 0
                assert (a * n + b * k - r) % (m * q) == 0
                checks += 1
    print("Vertical readings", checks)


def characters():
    modes = values = checks = 0
    for n, p in ((3, 2), (3, 3), (3, 5), (3, 7), (4, 2), (4, 3)):
        vectors = list(product(range(p), repeat=n))
        # In source coordinates L'/J_p L is the chosen line.
        lines = [l for l in vectors if next((x for x in l if x), 0) == 1]
        assert len(lines) * (p - 1) == p**n - 1
        for a in vectors:
            allowed = sum(dot(a, l) % p == 0 for l in lines)
            assert allowed * (p - 1) == p ** (n - int(any(a))) - 1
            # Character of all lifts W -> W+mv for this source residue.
            dist = Counter(dot(a, v) % p for v in vectors)
            if any(a):
                assert dist == {r: p ** (n - 1) for r in range(p)}
            else:
                assert dist == {0: p**n}
            modes += allowed
            values += len(vectors)

    for p, q in ((2, 3), (2, 5), (3, 5), (3, 7)):
        m = p * q
        # Use two simultaneous lifts with arbitrary dependence among
        # their frequencies. The common source lift has modulus p*q.
        for a in product(range(4), repeat=3):
            b = (a[0] + 2 * a[1], a[1] - a[2], a[0] - a[2])
            dist = Counter(
                (dot(a, v) % p, dot(b, v) % q) for v in product(range(m), repeat=3)
            )
            x = 1 if all(i % p == 0 for i in a) else p
            y = 1 if all(i % q == 0 for i in b) else q
            assert dist == {(i, j): m**3 // (x * y) for i in range(x) for j in range(y)}
            checks += 1
    print(
        "Line and frequency pairs, character values, CRT tables", modes, values, checks
    )


def classes():
    primes = (2, 3, 5, 7, 11)
    pairs = 0
    for u in product(range(-4, 5), repeat=2):
        if not any(u):
            continue
        for v in product(range(-4, 5), repeat=2):
            if not any(v):
                continue
            # Two distinct primes can give u/p=v/q for at most one pair.
            collisions = [
                (p, q)
                for p, q in product(primes, repeat=2)
                if p != q and scale(u, q) == scale(v, p)
            ]
            assert len(collisions) <= 1
            for p, q in collisions:
                assert gcd(*u) % p == 0 and gcd(*v) % q == 0
            pairs += 1
    print("Phase class pairs", pairs)


if __name__ == "__main__":
    levels()
    determinant()
    characters()
    classes()
