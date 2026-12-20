"""Small exact checks for Repetitions of lifted paths."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd


def determinant(a, b, c):
    return sum(a[i] * (b[i - 2] * c[i - 1] - b[i - 1] * c[i - 2]) for i in range(3))


def transverse(a, b, p):
    return any((a[i] * b[j] - b[i] * a[j]) % p for i, j in combinations(range(3), 2))


def difference(a, b):
    return tuple(x - y for x, y in zip(a, b))


def translated():
    families = defaultdict(set)
    witnesses = defaultdict(set)
    points = [
        (x, y, z)
        for x in range(1, 5)
        for y in range(-2, 3)
        for z in range(-2, 3)
        if gcd(x, y, z) == 1
    ]
    total = shifts = lists = 0
    for p in (3, 5, 7):
        for i, j in product(range(p), repeat=2):
            local = [a for a in points if (a[2] + i * a[0] - j * a[1]) % p == 0]
            fibers = defaultdict(list)
            if not any(determinant(*abc) for abc in combinations(local, 3)):
                continue
            lists += 1
            for a, b, c in combinations(local, 3):
                det = determinant(a, b, c)
                assert det % p == 0
                if not det or not all(
                    transverse(x, y, p) for x, y in combinations((a, b, c), 2)
                ):
                    continue
                total += 1
                families[p, a, b, c].add((i, j))
                fibers[difference(a, b), difference(a, c)].append((a, b, c))
            recovered = Counter()
            for triples in fibers.values():
                for first, second in permutations(triples, 2):
                    shifts += 1
                    assert len({difference(a, b) for a, b in zip(first, second)}) == 1
                    for m, n in combinations(range(3), 2):
                        x, y, z, w = first[m], first[n], second[m], second[n]
                        if determinant(x, y, z):
                            assert transverse(x, y, p)
                            assert difference(x, y) == difference(z, w)
                            recovered[x, y, z, w] += 1
                            witnesses[p, x, y, z].add((i, j))
                            break
                    else:
                        raise AssertionError("No independent pair")
            assert max(recovered.values(), default=0) <= 3 * len(local)
    assert total and shifts and witnesses
    assert all(len(indices) == 1 for indices in families.values())
    assert all(len(indices) == 1 for indices in witnesses.values())
    print(
        "sections, independent triples, shifts, witnesses",
        lists,
        total,
        shifts,
        len(witnesses),
    )


def lift():
    m = 23
    primes = (2, 3, 5, 7)
    alternatives = (13, 17, 19)
    p = 11
    groups = defaultdict(set)
    records = defaultdict(set)
    total = nonzero = 0
    for u in range(m):
        for q, h, s, k in permutations(primes):
            a, b = s * h, q * k
            assert gcd(a, b) == 1
            v, w = q * u % m, s * u % m
            left, right = pow(h, -1, m) * v % m, pow(k, -1, m) * w % m
            c, rem = divmod(a * left - b * right, m)
            assert rem == 0
            dl, xl = divmod(p * left, m)
            dr, xr = divmod(p * right, m)
            du, xu = divmod(p * u, m)
            cp = p * c - a * dl + b * dr
            assert a * xl - b * xr == m * cp
            assert (cp + a * dl - b * dr) % p == 0
            assert (h * xl - q * xu) % m == (k * xr - s * xu) % m == 0
            for r in alternatives:
                for entry in (u, left, right):
                    t = r * entry % m
                    x = p * entry % m
                    assert t * p % m == x * r % m
                    common = x * r % m
                    assert ((entry * p * r - common) // m) % r == (x * r - common) // m
                    assert ((entry * p * r - common) // m) % p == (t * p - common) // m
                key = xl, xr, dl, dr, q, h, s, k
                records[key].add((xu, du))
                groups[key].add(r)
                total += 1
                nonzero += cp != c
    assert all(len(value) == 1 for value in records.values())
    assert all(len(rows) == len(alternatives) for rows in groups.values())
    print("lifts, changed records, classes", total, nonzero, len(groups))


def exponents():
    settings = denser = 0
    for b in range(25, 35):
        beta = Fraction(b, 100)
        for k in range(200, 335 - b):
            size = Fraction(k, 100)
            for t in range(1 + b // 2):
                t = Fraction(t, 100)
                eta = Fraction(55, 100) + t
                j, rho = 1 - 2 * t, 1 - beta + 2 * t
                degree = j + rho
                assert 2 * eta > 1 + t and rho > eta
                assert 4 - 2 * beta - size > 0
                assert size - 3 + 5 * beta <= Fraction(17, 10)
                a = degree - Fraction(7, 10)
                if a <= j:
                    denser += 1
                    gain = 2 * a + degree - size
                    assert gain >= Fraction(58, 100) and gain > 2 + beta - size
                    assert 4 - size + beta - 2 * gain <= Fraction(18, 100)
                assert 4 - 2 * beta + 4 * max(0, 3 * beta - 1) >= 3 + beta
                settings += 1
    print("parameter settings, second counts", settings, denser)


if __name__ == "__main__":
    translated()
    lift()
    exponents()
