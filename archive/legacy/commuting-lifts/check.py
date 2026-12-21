"""Exact finite checks for the affine action and the unequal-center bound."""

from itertools import product
from math import gcd


def check_action():
    count = 0
    for d in range(2, 22):
        for a in range(d):
            T = [t for t in range(d) if gcd(1 + a * t, d) == 1]
            for s, t in product(T, repeat=2):
                z = (s + t + a * s * t) % d
                assert z in T
                for ell in range(4):
                    for j in range(d):
                        k = j + s * (a * j + ell)
                        value = (k + t * (a * k + ell)) % d
                        assert value == (j + z * (a * j + ell)) % d
                        count += 1
    return count


def check_phase():
    count = 0
    for p, k in [(3, 1), (3, 2), (5, 1), (7, 1)]:
        q = p ** (2 * k + 1)
        half = pow(2, -1, q)
        for n, a in product(range(p**k), repeat=2):
            if gcd(n * (n + a), q) != 1:
                continue
            t = pow(n, -1, q)
            ti = (-t * pow(1 + a * t, -1, q)) % q
            b = pow(n * (n + a), -1, q)
            for z in range(p ** (k + 1)):
                delta = z * p**k
                u = pow(n + delta, -1, q)
                h = (u + ti + a * u * ti) % q
                assert h == (-delta * pow((n + delta) * (n + a), -1, q)) % q
                log = (h - a * half * h**2) % q
                rhs = -delta * b + delta**2 * (2 * n + a) * b**2 * half
                assert log == rhs % q
                count += 1
    return count


def check_subgroup():
    count = 0
    for d in range(2, 161):
        D = max(t for t in range(1, d) if d % t**2 == 0)
        if D == 1:
            continue
        kappa = d // D
        for j0 in range(kappa):
            for z, s in product(range(D), repeat=2):
                for a, ell in [(1, 0), (2, 3), (-3, -5), (kappa, D)]:
                    j = j0 + kappa * z
                    k = (j + kappa * s * (a * j + ell)) % d
                    assert k % kappa == j0
                    assert k // kappa == (z + s * (a * j0 + ell)) % D
                    count += 1
    return count


def check_roots():
    count = 0
    for p, k in [(2, 5), (3, 3), (5, 2), (7, 2)]:
        q = p**k
        r = p ** ((k + 1) // 2)
        for a, b in product(range(q), repeat=2):
            residues = [set() for _ in range(q)]
            for x in range(q):
                residues[(-a * x**2 - b * x) % q].add(x % r)
            for c in range(q):
                if gcd(a, b, c, p) == 1:
                    assert len(residues[c]) <= (8 if p == 2 else 2)
                    count += 1
    return count


def check_content():
    count = 0
    for c in range(2, 27):
        for u, v in product(range(-5, 6), repeat=2):
            if gcd(u, v) != 1:
                continue
            for r in range(1, c + 1):
                for j, h in [(0, 0), (1, 3), (2, 4), (7, 1), (-1, -1)]:
                    a = r * u**2
                    b = 2 * r * u * h + 4 * (u * j + v)
                    assert gcd(c, a, b) <= 4 * gcd(c, r)
                    count += 1
    return count


def check_unequal():
    count = 0
    for d, e in product(range(1, 55), repeat=2):
        q = d * e
        distances = [0] * q
        for i, j in product(range(d), range(e)):
            t = (i * e - j * d) % q
            if t:
                distances[min(t, q - t)] += 1
        total = 0
        for r in range(q // 2 + 1):
            total += distances[r]
            assert total <= 2 * r
            count += 1
    return count


if __name__ == "__main__":
    for test in [
        check_action,
        check_phase,
        check_subgroup,
        check_roots,
        check_content,
        check_unequal,
    ]:
        print(test.__name__, test())
