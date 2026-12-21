"""Exact finite tests of the lattice changes and pair weights."""

from fractions import Fraction
from itertools import permutations, product
from math import prod

PRIMES = (2, 3, 5, 7, 11)


def lines(p):
    return [(1, a) for a in range(p)] + [(0, 1)]


def on_line(v, w, p):
    return (v[0] * w[1] - w[0] * v[1]) % p == 0


def check_majority():
    cases = changes = 0
    for p in PRIMES[:3]:
        # Hyperplane label j means a*x+b*y = permutation[j].
        pts = list(product(range(p), repeat=2))
        for a, b in lines(p):
            direction = (-b, a)
            expected = {x for x in pts if on_line(x, direction, p)}
            for perm in permutations(range(p)):
                fibers = [
                    {x for x in pts if (a * x[0] + b * x[1]) % p == j} for j in perm
                ]
                for fiber in fibers:
                    anchor = min(fiber)
                    assert {
                        ((x - anchor[0]) % p, (y - anchor[1]) % p) for x, y in fiber
                    } == expected
                    assert len(fiber) == p
                    cases += 1
                for k in range((p - 1) // 2 + 1):
                    # Allow genuinely different modules at the bad residues.
                    for j in range(p):
                        changed = [
                            None if (z - j) % p < k else direction for z in range(p)
                        ]
                        assert changed.count(direction) * 2 > p
                        changes += 1
    return cases, changes


def basis(p, H, q, L):
    """Row basis of the numerator lattice, by its two leading projections."""
    a = prod(r for r, V in ((p, H), (q, L)) if V[0] == 0)
    d = p * q // a
    b = next(b for b in range(d) if on_line((a, b), H, p) and on_line((a, b), L, q))
    return a, b, d


def check_indices():
    cases = tests = retained = 0
    for p, q in permutations(PRIMES[:4], 2):
        for H, L in product(lines(p), lines(q)):
            a, b, d = basis(p, H, q, L)
            assert Fraction(a * d, q * q) == Fraction(p, q)
            # Target coordinates (i,j) map to (ai,bi+dj)/q.
            target = {
                (i, j)
                for i, j in product(range(q), repeat=2)
                if a * i % q == 0 and (b * i + d * j) % q == 0
            }
            assert len(target) == q
            nonzero = next(x for x in target if x != (0, 0))
            assert all(on_line(x, nonzero, q) for x in target)
            for x, y in product(range(-p, q + 1), repeat=2):
                for m in (1, q):
                    X, Y = x * m, y * m
                    member = X % a == 0 and (Y - b * (X // a)) % d == 0
                    assert member == (on_line((X, Y), H, p) and on_line((X, Y), L, q))
                    if m == q:
                        assert member == on_line((x, y), H, p)
                        if member:
                            i = X // a
                            j = (Y - b * i) // d
                            assert (i % q, j % q) in target
                            retained += 1
                    tests += 1
            cases += 1
    return cases, tests, retained


def check_weights():
    # Compare counting measure in the source and target children.
    counts = images = 0
    for p, q in permutations(PRIMES, 2):
        for n in (3, 5, 8):
            weight = Fraction(1, q)
            h = {}
            for i, j, x, y in product(range(p), range(q), range(n), range(n)):
                if x == y:
                    continue
                key = (j + q * x, j + q * y)
                h[key] = h.get(key, 0) + weight
                images += 1
            assert len(h) == q * n * (n - 1) and set(h.values()) == {Fraction(p, q)}
            counts += len(h)
    return counts, images


def check_agreements():
    # Check the local support requirement on the empirical number of agreements.
    m = prod(PRIMES)
    cases = 0
    for q in PRIMES:
        for c in range(q):
            ds = range(c, m, q)
            for p in PRIMES:
                ratio = Fraction(sum(d % p == 0 for d in ds), len(ds))
                if p == q:
                    assert ratio == int(c == 0)
                else:
                    assert ratio == Fraction(1, p)
                cases += 1
    weights = {p: Fraction(1, p + 1) for p in PRIMES}
    mean = sum(weights[p] / p for p in PRIMES)
    empirical = (
        sum(
            (sum(w for p, w in weights.items() if d % p == 0) - mean) ** 2
            for d in range(m)
        )
        / m
    )
    assert empirical == sum(w * w * Fraction(p - 1, p * p) for p, w in weights.items())
    return cases, m


if __name__ == "__main__":
    print("Label fibers and changes", *check_majority())
    print("Lattices, membership tests and surviving vectors", *check_indices())
    print("Target pairs and images", *check_weights())
    print("Residue tests and variance inputs", *check_agreements())
