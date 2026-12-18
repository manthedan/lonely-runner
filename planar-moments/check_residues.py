"""Finite tests of congruence restrictions in the multiplier comparison."""

from collections import Counter
from itertools import product
from math import gcd
from random import Random


def dot(v, w):
    return sum(i * j for i, j in zip(v, w, strict=True))


def cross(x, y):
    return tuple(x[i - 2] * y[i - 1] - x[i - 1] * y[i - 2] for i in range(3))


def congruences(x, y, A, B, M, k, q):
    """Compare characters, determinant divisibility, and the short plane."""
    D = gcd(*cross(x, y))
    L = M * D
    chars = [
        (i, j)
        for i, j in product(range(L), repeat=2)
        if all((i * a + j * b) % D == 0 for a, b in zip(x, y, strict=True))
    ]
    assert len(chars) == M * L
    m = gcd(*x)
    z = [a // m for a in x]
    D0 = gcd(*cross(z, y))
    assert D == m * D0
    q0 = q // gcd(M, q)
    lifts = [
        b
        for b in range(q0)
        if all((j - b * i) % q0 == 0 for i, j in zip(z, y, strict=True))
    ]
    assert len(lifts) == int(D0 % q0 == 0)
    solutions = planes = projected = 0
    for t in product(range(M), repeat=3):
        U = k * B - dot(x, t)
        V = -k * A - dot(y, t)
        valid = U % M == V % M == 0 and all(
            (a * V - b * U) % L == 0 for a, b in zip(x, y, strict=True)
        )
        orbit = Counter((i * U + j * V) % L for i, j in chars)
        assert len(set(orbit.values())) == 1
        assert (set(orbit) == {0}) == valid
        solutions += valid

        if U % (m * M):
            assert not valid
            continue
        planes += 1
        s = U // (m * M)
        b0 = next(
            b
            for b in range(D0)
            if all((j - b * i) % D0 == 0 for i, j in zip(z, y, strict=True))
        )
        assert ((M * b0 * s - V) % (M * D0) == 0) == valid
        vals = Counter(
            (M * dot(y, n) - V) % q
            for n in product(range(q), repeat=3)
            if (dot(z, n) - s) % q == 0
        )
        assert sum(vals.values()) == q * q
        assert len(set(vals.values())) == 1
        if lifts:
            assert set(vals) == {(M * lifts[0] * s - V) % q}
            projected += 1
        else:
            assert len(vals) > 1
    return M**3, solutions, planes, projected


def critical(m, a2, d, a3, e, a0, c, M):
    """One fixed primitive direction, first coordinate congruent modulo mM."""
    D = gcd(d, e)
    if c % D:
        return 0
    index = gcd(m * D, a2 * e - a3 * d)
    t, z, C = d // D, e // D, c // D
    L = m * M
    total = 0
    for x, y, w in product(range(M), repeat=3):
        U = a0 - m * x - a2 * y - a3 * w
        V = c - d * y - e * w
        valid = U % M == V % M == 0 and all(
            n % (M * index) == 0 for n in (m * V, a2 * V - d * U, a3 * V - e * U)
        )
        found = set()
        for p, q in product(range(y, L, M), range(w, L, M)):
            if (a2 * p + a3 * q - a0 + m * x) % L or (p * t + q * z - C) % L:
                continue
            n = ((C - t * p - z * q) // L) * pow(t, -1, abs(z)) % abs(z)
            h2 = p + L * n
            h3 = (C - t * h2) // z
            h1 = (a0 - a2 * h2 - a3 * h3) // m
            assert d * h2 + e * h3 == c
            assert m * h1 + a2 * h2 + a3 * h3 == a0
            assert h1 % M == x and h2 % L == p and h3 % L == q
            assert h2 not in found
            found.add(h2)
        assert len(found) * D == index * valid
        if found:
            step = M * m * abs(e) // index
            assert len(found) * step == L * abs(z)
            assert len({h % step for h in found}) == 1
            total += len(found)
    return total


def lift(x, y, A, B, M):
    """Test residue fibers of m to h for all classes modulo M."""
    v = tuple(A * x[i] + B * y[i] for i in range(3))
    g = gcd(*v)
    d = cross(x, y)
    D = gcd(*d)
    assert D % g == 0
    u = [s // g for s in v]
    a = [s // D for s in d]
    levels = Counter()
    fibers = Counter()
    for r in product(range(M), repeat=3):
        h = cross(u, r)
        k = dot(a, r) * D // g
        assert (dot(x, h), dot(y, h)) == (B * k, -A * k)
        levels[dot(a, r) % M] += 1
        fibers[tuple(s % M for s in h)] += 1
    assert len(levels) == M and set(levels.values()) == {M**2}
    assert len(fibers) == M**2 and set(fibers.values()) == {M}
    return int(g > 1)


def main():
    rng = Random(19753)
    total = [0] * 4
    rows = axis = shared = progressions = 0
    choices = [a for a in range(-4, 5) if a]
    for i in range(700):
        A, B = rng.choice([(2, 5), (3, 4), (5, 7), (11, 3)])
        a, b, c, d, e, f = rng.choices(choices, k=6)
        x = (a, b, 0 if i % 2 == 0 else c)
        y = (d, e, f)
        if 0 in cross(x, y):
            continue
        M, k, q = rng.randint(1, 5), rng.choice(choices), rng.randint(1, 9)
        rows += 1
        axis += x[-1] == 0
        shared += lift(x, y, A, B, M)
        for j, v in enumerate(congruences(x, y, A, B, M, k, q)):
            total[j] += v
        if b * f != c * e:
            progressions += critical(abs(a), b, e, c, f, A * k, -B * k, M)
    print(f"{rows} triples, {axis} axis, {shared} nontrivial speed gcd")
    print(f"{total[0]} character sums, {total[1]} feasible")
    print(f"{total[2]} plane averages, {total[3]} constant phases")
    print(f"{progressions} shifted progressions at critical height")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    main()
