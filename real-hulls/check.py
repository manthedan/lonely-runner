"""Finite diagnostics for Joint real lattices. No limit claims."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod


def multiply(a, b):
    r, s, t, u = a
    v, w, x, y = b
    return r * v + s * x, r * w + s * y, t * v + u * x, t * w + u * y


def scale(a, t):
    return tuple(t * x for x in a)


def det(a):
    r, s, t, u = a
    return r * u - s * t


def adj(a):
    r, s, t, u = a
    return u, -s, -t, r


def inverse(a):
    return scale(adj(a), F(1, det(a)))


def upper(n):
    return 1, n, 0, 1


def lower(n):
    return 1, 0, n, 1


def diagonal(s, t):
    return s, 0, 0, t


def integral(a):
    return all(x.denominator == 1 for x in a)


def modules():
    paths = turns = congruences = 0
    for p in [2, 3, 5]:
        steps = [(p, 0, j, 1) for j in range(p)] + [diagonal(1, p)]
        for path in product(steps, repeat=2):
            for f0 in (upper(2), lower(-1), (2, 1, 1, 1)):
                f1 = multiply(path[0], f0)
                f2 = multiply(path[1], f1)
                paths += 1
                for i, fi in enumerate((f0, f1, f2)):
                    a_i = multiply(f0, inverse(fi))
                    for j, fj in enumerate((f0, f1, f2)[i:], start=i):
                        a_j = multiply(f0, inverse(fj))
                        h = multiply(fi, inverse(fj))
                        assert multiply(inverse(a_i), a_j) == h
                        assert det(h) == F(1, p ** (j - i))
                        assert integral(inverse(h))
                        assert integral(scale(h, p ** (j - i)))
                        turns += 1
                        for b in (upper(1), lower(-1), (0, 1, 1, 1)):
                            depth = 2 + j - i
                            change = scale(b, p**depth)
                            error = multiply(inverse(h), multiply(change, h))
                            assert integral(scale(error, F(1, p**2)))
                            congruences += 1
    print("module paths, cocycles, congruences", paths, turns, congruences)


def costs():
    laws = posteriors = stopped = 0
    # The label z is uniform in [0,8). A tail set A is encoded by a mask.
    for mask in range(1, 255):
        members = mask.bit_count()

        def spin(z, mask=mask):
            return (mask >> z) & 1

        atoms = [
            (z, y)
            for z in range(8)
            for y in range(2)
            for _ in range(3 if spin(z) == y else 1)
        ]
        masses = Counter(
            (level, z % (2**level), y) for level in range(4) for z, y in atoms
        )
        # Exponentiate the logarithmic identity to test it over Q.
        for z, y in atoms:

            def posterior(j, masses=masses, z=z, y=y):
                return F(masses[j, z % (2**j), y], 32 // (2**j))

            assert posterior(3) / posterior(0) == prod(
                posterior(j) / posterior(j - 1) for j in [1, 2, 3]
            )
            posteriors += 1
        laws += 1
        for step in [F(1, 4), F(1, 2), F(3, 4), F(1)]:
            hits = 0
            for z in range(8):
                for j in range(4):
                    c = sum(spin(k) for k in range(z % (2**j), 8, 2**j))
                    if c >= step * (8 // (2**j)):
                        hits += 1
                        break
            assert step * hits <= members
            stopped += 1
    print("laws, prefix identities, maximal bounds", laws, posteriors, stopped)


def profiles():
    rays = translates = stabilizers = selections = 0
    for p in [2, 3]:
        group = [x for x in product(range(p), repeat=4) if det(x) % p]
        positions = {x: i for i, x in enumerate(group)}

        def mul(x, y, p=p):
            return tuple(a % p for a in multiply(x, y))

        def inv(x, p=p):
            return tuple(a % p for a in scale(adj(x), pow(det(x), -1, p)))

        for rank in [0, 1]:
            # Nonuniform measure with left or right shear symmetries.
            weights = {x: 1 + x[2 * rank] + 3 * x[2 * rank + 1] for x in group}
            profile = {x: tuple(weights[mul(x, t)] for t in group) for x in group}
            rays += len(profile)
            ht = {
                x: tuple(v for v in group if profile[mul(x, v)] == profile[x])
                for x in group
            }
            histogram = Counter()
            for x in group:
                assert len(ht[x]) == p * (p - 1)
                # Choice made using the subgroup only.
                destination = mul(x, min(ht[x]))
                histogram[destination] += weights[x]
                selections += 1
                for v in group:
                    xv = mul(x, v)
                    assert all(
                        profile[xv][k] == profile[x][positions[mul(v, t)]]
                        for k, t in enumerate(group)
                    )
                    translates += 1
                    assert set(ht[xv]) == {mul(inv(v), mul(h, v)) for h in ht[x]}
                    stabilizers += 1
            assert histogram == weights
    print(
        "profiles, translates, stabilizers, selections",
        rays,
        translates,
        stabilizers,
        selections,
    )


def collisions():
    ranks = matching = eigenlines = 0
    for p, q in product([2, 3, 5, 7], repeat=2):
        if p == q:
            continue
        for j, k, l in product(range(-3, 4), repeat=3):
            x = multiply(upper(j), diagonal(p, 1))
            y = multiply(lower(k), diagonal(1, q))
            t = multiply(lower(l), upper(j))
            a = multiply(t, x)
            b = multiply(t, y)
            m = multiply(a, adj(b))
            assert det(m) == p * q
            assert any(x % p for x in m)
            ranks += 1
            assert multiply(m, b) == scale(a, q)
            matching += 1
            # Any rational repeated eigenvalue would have square determinant.
            trace = m[0] + m[3]
            assert trace * trace != 4 * det(m)
            # In dimension two discriminant zero would be necessary for
            # a repeated root. Test reduction at the lost prime too.
            if trace % p:
                assert sum((i * i - trace * i + det(m)) % p == 0 for i in range(p)) == 2
                eigenlines += 1
    print("rank drops, identifications, simple reductions", ranks, matching, eigenlines)


def links():
    norms = transfers = 0
    for a, b, c, d in product(range(1, 7), repeat=4):
        # Coordinates for two commensurable lattices and the identity link.
        M = diagonal(F(a, c), F(b, d))
        denom = c * d
        entries = scale(M, denom)
        h = gcd(*(int(x) for x in entries))
        m = F(denom, h)
        reduced = scale(M, m)
        assert integral(reduced) and gcd(*(int(x) for x in reduced)) == 1
        index = det(reduced)
        assert index * c * d == m * m * a * b
        norms += 1
        for u, v in product(range(-2, 3), repeat=2):
            x0, x1 = reduced[0] * u, reduced[3] * v
            assert (x0 * c, x1 * d) == (m * u * a, m * v * b)
            transfers += 1

    print("normalizations, lattice transfers", norms, transfers)


if __name__ == "__main__":
    modules()
    costs()
    profiles()
    collisions()
    links()
