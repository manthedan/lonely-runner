"""Finite arithmetic checks for prime multiples and a common truncation."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd


def counts():
    tests = active = crossings = grids = 0
    for X in (84, 90, 120, 168):
        for primes in ((2, 3), (3, 5), (5, 7)):
            D = min(primes)
            J = X // D
            for shift in range(4):
                target = {b for b in range(J) if (b**2 + 3 * b + shift) % 11 < 4}
                load = {
                    x: sum((p * x % X) * J // X in target for p in primes)
                    for x in range(X)
                }
                for B in range(1, len(primes) + 1):
                    rows = {x for x in range(X) if load[x] >= B}
                    image = Counter((p * x % X) * J // X for x in rows for p in primes)
                    total = sum(load[x] for x in rows)
                    assert B * len(rows) <= total == sum(image[b] for b in target)
                    assert total**2 <= len(target) * sum(t * t for t in image.values())
                    tests += 1
                    active += len(rows)
                    crossings += total

                # A covered point of a cell covers all its companions after
                # enlarging the numerator radius by one cell width.
                for q in range(1, 8):
                    for u in range(1, 4):
                        for x in range(0, 4 * X, 3):
                            n = (q * x + 2 * X) // (4 * X)
                            if abs(q * x - n * 4 * X) <= 4 * u * q:
                                for z in range(4 * (x // 4), 4 * (x // 4) + 4):
                                    assert abs(q * z - n * 4 * X) <= 4 * (u + 1) * q
                                    grids += 1
    print("bins, rows, incidences, covers", tests, active, crossings, grids)


def thinning():
    tests = survivors = 0
    for primes in ((2, 3, 5), (5, 7), (11, 13, 17, 19)):
        for p in primes:
            for v in range(1, 241):
                c = sum(v % r == 0 for r in primes)
                expected = 0
                for bits in product((0, 1), repeat=len(primes)):
                    keep = [r for flag, r in zip(bits, primes) if flag]
                    if p in keep and all(v % r for r in keep):
                        expected += 2 ** (c + 1)
                        survivors += 1
                assert expected == 2 ** len(primes) * bool(v % p)
                tests += 1
    print("prime exclusions, surviving terms", tests, survivors)


def coefficients():
    tests = restricted = different = 0
    for primes in ((2, 3), (3, 5), (5, 7, 11)):
        for block in (20, 41):
            for omit in (False, True):
                H = Counter()
                B = Counter()
                Hp = {p: Counter() for p in primes}
                Bp = {p: Counter() for p in primes}
                missed = {p: Counter() for p in primes}
                for m in range(-block, block + 1):
                    if not m:
                        continue
                    for v in range(1, 31):
                        k = m * v
                        b = (m + 4 * v) % 5 - 2
                        B[k] += b
                        for p in primes:
                            a = (5 * m + v + p) % 7 - 3
                            if not m % p and (not omit or v % p):
                                Hp[p][k] += a
                                H[k] += a
                                restricted += 1
                            if m % p and v % p:
                                Bp[p][k] += b
                            else:
                                missed[p][k] += b

                for k in B:
                    assert k != 0 and H[k] == sum(Hp[p][k] for p in primes)
                    for p in primes:
                        assert missed[p][k] == B[k] - Bp[p][k]
                        if k % p:
                            assert not Hp[p][k] and not missed[p][k]
                        else:
                            assert not Bp[p][k]
                        tests += 1
                        different += bool(missed[p][k])
    print("frequencies, restricted, nonzero misses", tests, restricted, different)


def clip_pair(z, radius):
    return tuple(min(radius, max(-radius, x)) for x in z)


def norm(z):
    return sum(x * x for x in z)


def clipping():
    tests = 0
    for x, y, a, b in product(range(-5, 6), repeat=4):
        for radius in (1, 2, 4):
            u, v = clip_pair((x, y), radius)
            r, s = clip_pair((a, b), radius)
            assert norm((u - r, v - s)) <= norm((x - a, y - b))
            assert norm((u, v)) <= min(norm((x, y)), 2 * radius * radius)
            tests += 1
    print("clipping comparisons", tests)


def centers():
    tests = nonempty = after = 0
    for P in (6, 9, 11):
        for Y in (48, 67):
            V = list(range(Y // 2 + 1, Y + 1))
            for j in range(Y * P):
                t = Fraction(j, Y * P)
                hits = {}
                for v in V:
                    n = round(v * t)
                    if abs(v * t - n) * P <= 1:
                        hits[v] = Fraction(n, v)
                if not hits:
                    continue
                nonempty += 1

                for z, count in Counter(hits.values()).items():
                    q = z.denominator
                    assert gcd(z.numerator, q) == 1
                    assert q * count <= Y
                    assert abs(t - z) * Y * P <= 2
                    kept = [v for v in hits if v % q]
                    assert all(hits[v] != z for v in kept)
                    tests += 1
                    after += len(kept)
    print("center groups, times, retained labels", tests, nonempty, after)


def split():
    frequency = mass = covers = 0
    for primes in ((2, 3), (3, 5), (5, 7, 11)):
        for P, T0 in ((19, 48), (27, 97)):
            W = range(T0 // 2 + 1, T0 + 1)
            G = Counter(m * v for m in range(-P, P + 1) if m for v in W)
            rho = 0
            for p in primes:
                J = [v for v in W if v % p]
                L = [v // p for v in W if v % p == 0]
                Bp = Counter(m * v for m in range(-P, P + 1) if m % p for v in J)
                projected1 = Counter(
                    p * m * v for m in range(-(P // p), P // p + 1) if m for v in J
                )
                projected2 = Counter(
                    p * m * v for m in range(-P, P + 1) if m for v in L
                )
                assert G == Bp + projected1 + projected2
                frequency += len(G)
                for V, T, M in ((J, T0, Fraction(P, p)), (L, Fraction(T0, p), P)):
                    rho += M * len(V)
                    assert all(T / 2 < v <= T for v in V)
                    assert p * T * M == P * T0
                    mass += len(V)
                    for q in range(1, int(T) + 1):
                        if not any(v % q == 0 for v in V):
                            continue
                        for a in range(q):
                            if gcd(a, q) > 1:
                                continue
                            for j in range(p):
                                b = Fraction(a + j * q, p * q)
                                assert p * b - j == Fraction(a, q)
                                assert (p * q) % b.denominator == 0
                                covers += 1

            assert rho <= len(W) * P * (
                2 + max(sum(v % p == 0 for p in primes) for v in W)
            )
    print("split coefficients, weighted rows, lifted centers", frequency, mass, covers)


if __name__ == "__main__":
    counts()
    thinning()
    coefficients()
    clipping()
    centers()
    split()
