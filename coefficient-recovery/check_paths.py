"""Finite residual identities for a path with one tagged vertex."""

from collections import defaultdict
from itertools import product
from math import gcd
from random import Random

assert __debug__


def graph(z):
    right = defaultdict(list)
    h = {x: 1 + x % 4 for x in range(1, z)}
    for x, k, s in product(h, range(-10, 11), range(1, 11)):
        if not k or gcd(k * x, s) > 1 or gcd(k * s, z) > 1:
            continue
        u, remainder = divmod(k * x + h[x] * z, s)
        if remainder or not (1 <= u < z):
            continue
        for d in (1, 2, 3, 5):
            if k % d == 0:
                right[u, d].append((x, k, s))
    left = defaultdict(list)
    rows = defaultdict(list)
    guesses = 0
    for (u, d), entries in right.items():
        t = gcd(*(k for _, k, _ in entries))
        f = gcd(*(s for _, _, s in entries))
        if d == 1:
            t = 1
            # Set t above one on a subset and test the congruence without
            # assuming its solution is unique in small examples.
            if u % 2:
                t = gcd(*(k for _, k, _ in entries))
        assert t % d == 0
        for x, k, s in entries:
            r, b = k // t, s // f
            assert (r * t * x - b * f * u) % z == 0
            assert u * s == r * t * x + h[x] * z
            assert (b * f * u * pow(r * t, -1, z)) % z == x
            if d == 1:
                candidates = [
                    t1 for t1 in range(1, 11) if (r * t1 * x + h[x] * z) % b == 0
                ]
                assert t in candidates and len(candidates) <= 1 + 10 // b
                guesses += 1
            edge = x, u, d, r, b, t, f
            rows[u, d].append(edge)
            left[x].append(edge)
    return h, rows, left, guesses


def run():
    rng = Random(613)
    total = recoded = singular = guesses = reduced = 0
    for z in (13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
        h, rows, left, n = graph(z)
        guesses += n
        tagged = [edge for (u, d) in rows if d > 1 for edge in rows[u, d]]
        plain = {x: [e for e in edges if e[2] == 1] for x, edges in left.items()}
        products = defaultdict(set)
        for length in (2, 3, 4, 5):
            for _ in range(1100):
                e1 = rng.choice(tagged)
                x0, u, d, r1, _, t, _ = e1
                e2 = rng.choice(rows[u, d])
                x2, _, _, r2, _, _, _ = e2
                determinant = r2 * x2 * h[x0] - r1 * x0 * h[x2]
                assert (z * determinant) % u == 0
                if not determinant:
                    assert (e1[3] * t * x0) % (x2 // gcd(x2, h[x2])) == 0
                    singular += 1
                else:
                    recoded += 1
                path = [e1, e2]
                for i in range(2, length):
                    x, u0 = path[-1][:2]
                    path.append(rng.choice(plain[x] if i % 2 == 0 else rows[u0, 1]))
                p = q = 1
                for i, (_, _, di, r, b, _, _) in enumerate(path):
                    assert di == (d if i < 2 else 1)
                    p *= b if i % 2 else r
                    q *= r if i % 2 else b
                x_end, u_end, _, _, _, t_end, f_end = path[-1]
                endpoint = (
                    x_end if length % 2 == 0 else u_end * f_end * pow(t_end, -1, z)
                )
                assert (p * x0 - q * endpoint) % z == 0
                assert abs(p * q) * d**2 <= 10 ** (2 * length)
                total += 1
                if gcd(p, q) == 1:
                    reduced += 1
                    key = length, x0, endpoint % z
                    products[key].add((p, q))
        for pairs in products.values():
            p, q = next(iter(pairs))
            assert all((p * b - q * a) % z == 0 for a, b in pairs)
    assert min(guesses, recoded, singular, reduced) > 100
    print("paths", total, "coprime", reduced, "ordinary edges", guesses)
    print("nonzero determinants", recoded, "exceptional determinants", singular)


if __name__ == "__main__":
    run()
