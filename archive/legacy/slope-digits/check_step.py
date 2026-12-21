"""Finite checks for the repeated sums, one progression and evaluation gcds."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Enable assertions for these checks.")


def repeated():
    tuples = collisions = 0
    for v, w in ((7, 11), (8, 12), (18, 15)):
        # One primitive relation per positive structural label.
        rows = {}
        for c in range(2, 10):
            for a, b in product(range(1, 8), repeat=2):
                z, rem = divmod(a * v + b * w, c)
                if rem == 0 and z <= 16 and gcd(a, b, c) == 1:
                    assert w % gcd(a, c) == v % gcd(b, c) == 0
                    rows[z] = (a, b, c)
        for k in (2, 3):
            seen = {}
            for labels in product(rows, repeat=k):
                coefficients = [rows[z] for z in labels]
                a, b, c = zip(*coefficients)
                C = prod(c)
                p = sum(a[i] * (C // c[i]) for i in range(k))
                q = sum(b[i] * (C // c[i]) for i in range(k))
                assert v * p + w * q == C * sum(labels)
                loss = prod(gcd(x, y) for x, y in zip(a, c))
                loss *= prod(gcd(c[i], c[j]) for i, j in permutations(range(k), 2))
                assert loss % gcd(C, p) == 0
                P, D = seen.setdefault(sum(labels), (p, C))
                gap = p * D - P * C
                assert gap % (w // gcd(v, w)) == 0
                collisions += gap != 0
                tuples += 1
    assert collisions
    print("repeated tuples, nontrivial same-sum comparisons", tuples, collisions)


def paths():
    counts = rank_two = factorizations = 0
    for s in (6, 11, 15, 16):
        labels = [n for n in range(20, 49) if gcd(n, s) == 1]
        graph = defaultdict(dict)
        for v, w in product(labels, repeat=2):
            for U, V in product(range(1, 7), range(1, 7)):
                L, rem = divmod(U * v - V * w, s)
                if rem or gcd(U, V, L) > 1:
                    continue
                d = gcd(U, V)
                assert s % d == 0
                assert gcd(U // d, s // d) == gcd(V // d, s // d) == 1
                graph[d, v].setdefault(w, (U // d, -V // d, L))
        for (d, v0), first in graph.items():
            for v1 in labels:
                second = graph.get((d, v1), {})
                slopes = set()
                for w in first.keys() & second.keys():
                    a, b, c = first[w]
                    u, h, ell = second[w]
                    m, n = a * h, u * b
                    assert m * v0 - n * v1 == (s // d) * (c * h - ell * b)
                    slopes.add((m, n))
                    rw, rv = Fraction(a, b), Fraction(m, n)
                    assert rw / rv == Fraction(u, h)
                    dn = gcd(rw.numerator, rv.numerator)
                    dd = gcd(rw.denominator, rv.denominator)
                    alpha, beta = abs(rw.numerator) // dn, rw.denominator // dd
                    x, y = abs(rv.numerator) // dn, rv.denominator // dd
                    assert alpha * y == abs(u) and x * beta == abs(h)
                    factorizations += 1
                full = False
                for (m, n), (p, q) in combinations(slopes, 2):
                    determinant = m * q - n * p
                    assert determinant % (s // d) == 0
                    if determinant:
                        full = True
                if full:
                    rank_two += 1
                    M = max(abs(m) for m, n in slopes)
                    U = max(abs(m * v0 - n * v1) for m, n in slopes)
                    # Triangulate with the origin and the reflected set.
                    assert len(slopes) * v1 * (s // d) <= 8 * M * U
                counts += 1
    assert rank_two
    print(
        "path families, rank two, ratio factorizations",
        counts,
        rank_two,
        factorizations,
    )


def determinant(a):
    if len(a) == 1:
        return a[0][0]
    return sum(
        (-1) ** j * x * determinant([r[:j] + r[j + 1 :] for r in a[1:]])
        for j, x in enumerate(a[0])
    )


def minors():
    tests = sharp = 0
    for v, w in ((7, 13), (8, 12), (13, 25), (15, 27)):
        g = gcd(v, w)
        rows = []
        for x in range(9):
            c = 2 * x + 3
            z = g * (2 + 3 * x)
            a = (c * (z // g) * pow(v // g, -1, w // g)) % (w // g)
            assert (v * a - c * z) % w == 0
            rows.append((c, c * x, c * x * x, a, a * x))
        for a in combinations(rows, 5):
            d = determinant(a)
            assert d % (w // g) ** 2 == 0
            sharp += d % (w // g) ** 3 != 0
            tests += 1
    assert sharp
    print("five-column minors, exact order two", tests, sharp)


def extending():
    total = forced = 0
    for v, w in ((3, 19), (6, 34), (7, 65)):
        g = gcd(v, w)
        for n in range(1, 6):
            for x in range(21):
                # v F + w G = H Z with common coefficient denominator n^2.
                H = n * (x + n)
                Z = (3 + x) * g
                F = H * Z * pow(v // g, -1, w // g) // g
                F += (w // g) * (x * x - n * n)
                G, rem = divmod(H * Z - v * F, w)
                assert not rem
                if x % n == 0:
                    assert H % (n * n) == F % (n * n) == G % (n * n) == 0
                for c in range(1, 11):
                    a = (Z // g * c * pow(v // g, -1, w // g)) % (w // g)
                    for u in (a, a + w // g, a - w // g):
                        delta = H * u - F * c
                        assert delta % (w // g) == 0
                        if abs(delta) < w // g:
                            assert Fraction(u, c) == Fraction(F, H)
                            forced += 1
                        total += 1
    assert forced
    print("extension divisibilities, forced equalities", total, forced)


def roots():
    tests = two = covers = 0
    for p, e in ((2, 1), (2, 2), (2, 3), (2, 4), (3, 2), (5, 1), (5, 2)):
        q = p**e
        for a, b, c in product(range(q), repeat=3):
            if gcd(p, a, b, c) > 1:
                continue
            zeros = {
                u % (p ** ((e + 1) // 2))
                for u in range(q)
                if (a * u * u + b * u + c) % q == 0
            }
            assert len(zeros) <= 2
            two += len(zeros) == 2
            tests += 1
    # F = a*x^2+b*y+c and H = h*x+y. Check the prefix resultant,
    # the congruence in the last variable, and the common modulus classes.
    for a, b, c, h in product(range(1, 5), repeat=4):
        for y in range(1, 10):
            R = a * y * y + h * h * (b * y + c)
            residues = {}
            for x in range(18):
                F = a * x * x + b * y + c
                H = h * x + y
                d = gcd(F, H)
                assert R % d == 0
                residue = x % (d // gcd(d, h))
                assert residues.setdefault(d, residue) == residue
                covers += 1
    assert two
    print("quadratic classes, two-class cases, resultant checks", tests, two, covers)


if __name__ == "__main__":
    repeated()
    paths()
    minors()
    extending()
    roots()
