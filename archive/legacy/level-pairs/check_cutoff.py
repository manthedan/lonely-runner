"""Exact finite tests for the character cutoff on numerator levels."""

from collections import Counter, defaultdict
from itertools import product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Enable assertions.")


def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def cross(x, y):
    a, b, c = x
    i, j, k = y
    return (b * k - c * j, c * i - a * k, a * j - b * i)


def bezout(v):
    r = max(map(abs, v))
    return next(u for u in product(range(-r, r + 1), repeat=3) if dot(v, u) == 1)


def run():
    # The two row generators are (1/R,0) and (0,1/S).  The third row
    # (a/R,b/S) gives speed a+b on applying the speed functional (R,S).
    systems = (
        (2, 3, 1, 1),
        (3, 4, -1, 3),
        (4, 6, 1, 2),
        (4, 6, 2, 4),
        (5, 3, 2, 3),
        (6, 6, 3, -1),
        (8, 4, 2, 2),
        (9, 6, 1, 2),
        (10, 6, -2, 5),
        (12, 6, 6, 0),
    )
    levels = lines = fibers = changes = unequal = 0
    for R, S, a, b in systems:
        m = lcm(R, S)
        v = (R, S, a + b)
        assert m % v[2] == 0
        c = lcm(R // gcd(R, a), S // gcd(S, b))
        relation = (-c * a // R, -c * b // S, c)
        g = gcd(*v)
        v0 = tuple(x // g for x in v)
        w = cross(relation, bezout(v0))
        assert dot(v, relation) == 0 and cross(v0, w) == relation
        origin = bezout(relation)

        def character(n, R=R, S=S):
            return n[0] % R, n[1] % S

        def value(chi, i, j, R=R, S=S, m=m):
            return (chi[0] * i * (m // R) + chi[1] * j * (m // S)) % m

        classes = list(product(range(R), range(S)))
        kernels = {
            h: {(i, j) for i, j in classes if not value(h, i, j)} for h in classes
        }

        def point(level, j, s, origin=origin, w=w, v0=v0):
            return tuple(level * x + j * y + s * z for x, y, z in zip(origin, w, v0))

        solutions = defaultdict(list)
        for n in product(range(m), repeat=3):
            solutions[dot(n, relation) % m].append(n)

        for ell in range(m):
            words = solutions[ell]
            assert len(words) == m**2
            observed = {character(n) for n in words}
            assert len(observed) * c == R * S
            for h in observed:
                assert (value(h, a, b) + ell * (m // c)) % m == 0
                assert len(kernels[h]) * c <= R * S * gcd(c, ell)
            levels += 1

            # Compare the uniform congruence law with the periodic line count
            # for each choice of character and three divisor restrictions.
            for d in product(*(divisors(t) for t in v)):

                def accepts(n, d=d):
                    return all(x % q == 0 for x, q in zip(n, d))

                full = Counter(character(n) for n in words if accepts(n))
                count = defaultdict(Counter)
                for j, s in product(range(m), range(g)):
                    n = point(ell, j, s)
                    if accepts(n):
                        count[character(n)][j] += 1
                assert full.keys() == count.keys()
                for chi, row in count.items():
                    assert sum(row.values()) * m == full[chi] * g
                    assert len(set(row.values())) == 1
                    assert m % len(row) == 0
                    assert sorted(row) == list(range(min(row), m, m // len(row)))
                    lines += 1

        # Keep all other prime parts fixed. The extra p in the modulus
        # allows division by p on the distinguished source solutions.
        for p, q in ((2, 3), (3, 2), (2, 5), (5, 2)):
            mod = m * p
            away = mod
            while away % p == 0:
                away //= p
            for ell in (-1, 1, 6):
                total = Counter()
                divisible = Counter()
                for j, s in product(range(mod), repeat=2):
                    n = point(p * ell, j, s)
                    key = tuple(x % away for x in n)
                    total[key] += 1
                    if any(x % p for x in n):
                        continue
                    divisible[key] += 1
                    target = tuple(q * (x // p) for x in n)
                    assert dot(target, relation) == q * ell
                    source_kernel = kernels[character(n)]
                    target_kernel = kernels[character(target)]
                    for i, k in target_kernel:
                        assert (q * i % R, q * k % S) in source_kernel
                    for i, k in source_kernel:
                        assert (p * i % R, p * k % S) in target_kernel
                    changes += 1
                    unequal += int(source_kernel != target_kernel)
                assert len(total) == away**2
                for key, size in total.items():
                    assert divisible[key] * p**2 == size
                    fibers += 1

    assert unequal > 0
    print("Character level tests", levels)
    print("Nonempty divisor and character line tests", lines)
    print("Conditional prime fibers", fibers)
    print("Prime changes", changes, "with unequal kernels", unequal)


if __name__ == "__main__":
    run()
