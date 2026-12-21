"""Exact arithmetic behind the two-column incidence proof."""

from fractions import Fraction as F
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Use assertions.")


def simultaneous():
    count = 0
    labels = [i for i in range(-9, 10) if i]
    for m, p in [(1, 2), (2, 3), (2, 5), (3, 7), (4, 13)]:
        for a, b in product(labels, repeat=2):
            g = gcd(a, b)
            for u, v in product(range(p), repeat=2):
                got = [
                    s
                    for s in range(p)
                    if (u - s * m * a) % p == (v - s * m * b) % p == 0
                ]
                det = (a * v - b * u) // g
                predicted = int(det % p == 0) if g % p else p * int(u == v == 0)
                assert len(got) == predicted
                for s in got:
                    old1, old2 = (u - s * m * a) // p, (v - s * m * b) // p
                    assert a * old2 - b * old1 == g * det // p
                    assert (u - old1) % m == (v - old2) % m == 0
                count += 1
    return count


def lines(n, p):
    for i in range(n):
        for rest in product(range(p), repeat=n - i - 1):
            yield (0,) * i + (1,) + rest


def lifted_lines():
    total = 0
    for n in (1, 2, 3):
        for p, m in ((2, 1), (3, 2), (5, 2), (7, 3)):
            all_lines = set(lines(n + 2, p))
            bad = {a for a in all_lines if not any(a[2:])}
            expected = {
                (x, y) + z for z in lines(n, p) for x, y in product(range(p), repeat=2)
            }
            actual = set()
            for v in all_lines - bad:
                alpha = next(x for x in v[2:] if x)
                actual.add(tuple((a * pow(alpha, -1, p)) % p for a in v))
            assert actual == expected
            assert F(len(bad), len(all_lines)) == F(p * p - 1, p ** (n + 2) - 1)
            for z in lines(n, p):
                pivot = z.index(1)
                # The row selecting the pivot detects integrality of Cw.
                for w in product(range(p), repeat=n):
                    integral = all((a * w[pivot]) % p == 0 for a in z)
                    assert integral == (w[pivot] == 0)
                    images = {
                        (m * x * w[pivot] % p, m * y * w[pivot] % p)
                        for x, y in product(range(p), repeat=2)
                    }
                    assert len(images) == (1 if integral else p * p)
                    total += 1
    return total


def saturation():
    checked = 0
    for p in (2, 3, 5, 7):
        for a, b, c in product(range(1, 7), range(6), range(1, 7)):
            # A primitive pair E1,E2 times R with rows (a,b) and (0,c).
            for x, y, z in lines(3, p):
                # Choose basis for the enlargement by using v/p at its pivot.
                pivot = (x, y, z).index(1)

                def reindex(q, p=p, pivot=pivot, v=(x, y, z)):
                    return tuple(
                        p * q[i] if i == pivot else q[i] - q[pivot] * u
                        for i, u in enumerate(v)
                    )

                A = reindex((a, 0, 0))
                B = reindex((b, c, 0))
                minors = [
                    A[i] * B[j] - A[j] * B[i] for i, j in ((0, 1), (0, 2), (1, 2))
                ]
                assert gcd(*minors) == a * c * (1 if z else p)
                checked += 1
    return checked


def bessel():
    checks = 0
    for prime in (7, 13, 17):
        for n in range(1, prime):
            for p, q in product((2, 3, 5), repeat=2):
                residues = {(p - q) * n * j % prime for j in range(prime)}
                assert len(residues) == (1 if p == q else prime)
                checks += 1
    return checks


if __name__ == "__main__":
    print("lifts", simultaneous())
    print("line tests", lifted_lines())
    print("saturation", saturation())
    print("quotient frequencies", bessel())
