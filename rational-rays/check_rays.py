"""Exact diagnostics for rational-rays. Run with Python 3.10 or later."""

from fractions import Fraction as F
from itertools import permutations, product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def transvections():
    total = 0
    for p in (2, 3, 5, 7, 11):
        # The dummy case has an unrestricted primitive pair at the new prime.
        primitive = [(u, l) for u, l in product(range(p), repeat=2) if u or l]
        assert F(sum(l == 0 for _, l in primitive), len(primitive)) == F(1, p + 1)
        # For two horizontal coordinates, preserving the whole horizontal
        # orientation while shearing the last row gives a uniform residue.
        for u, v, l in product(range(p), repeat=3):
            if not (u or v):
                continue
            residues = [0] * p
            for a, b in product(range(p), repeat=2):
                residues[(l + a * u + b * v) % p] += 1
                total += 1
            assert residues == [p] * p
    return total


def harmonic():
    pools = ((2, 3, 5), (7, 11, 13), (17, 19, 23))
    count = 0
    for dummy in (0, 1):

        def summand(p, dummy=dummy):
            return F(1, p + dummy)

        H = [sum(F(1, p) for p in pool) for pool in pools]
        mean = second = F()
        for bits in product((0, 1), repeat=sum(map(len, pools))):

            def prob(p, bit):
                return summand(p) if bit else 1 - summand(p)

            weight = prod(
                prob(p, bits[3 * i + j])
                for i, pool in enumerate(pools)
                for j, p in enumerate(pool)
            )
            value = prod(
                sum(F(bits[3 * i + j], p) / summand(p) for j, p in enumerate(pool))
                / H[i]
                for i, pool in enumerate(pools)
            )
            mean += weight * value
            second += weight * value * value
            count += 1
        assert mean == 1
        assert second <= prod(1 + 2 / x for x in H)
    return count


def chosen_tuples():
    # A third class uses the sum of the hidden seeds of the other two.
    # Pairwise independence still holds, and full independence fails.
    q = 16
    rows = range(1, q)
    L = q - 1
    A = [[2 * ((i & x).bit_count() % 2) for x in range(q)] for i in range(q)]
    for i, j in product(rows, repeat=2):
        assert sum(A[i]) == q
        assert sum(A[i][x] * A[j][x] for x in range(q)) == q * (1 + (i == j))
    successes = 0
    for i, j, k in product(rows, repeat=3):
        w = sum(A[i][x] * A[j][y] * A[k][x ^ y] for x, y in product(range(q), repeat=2))
        assert w == (0 if i == j == k else q * q)
        successes += w
    # Missing all successes on the matching tuples has signed error 1/L^2.
    assert F(successes, L**3 * q * q) == 1 - F(1, L * L)
    assert F(1, L * L) ** 2 <= F((3 * 8) ** 2, L)
    return L**3 * q * q


def collisions():
    # y' follows y on a common source line at primes p' and p.
    # The rational ratio t is a/b. Horizontal coordinates and layers need
    # only be integral at the indicated primes. The two errors are not used.
    checked = [0, 0, 0]
    for p, q in permutations((2, 3, 5, 7), 2):
        for a, b in product(range(-9, 10), range(1, 10)):
            if not a or gcd(a, b) != 1:
                continue
            for l in range(-14, 15):
                if (a * p * l) % (b * q):
                    continue
                l2 = a * p * l // (b * q)
                for u, v, k in product(range(-2, 3), range(-2, 3), range(-1, 2)):
                    if not (u or v or k):
                        continue
                    values = ((a * u), (a * v), (a * k))
                    if any(gcd(b // gcd(b, n), p * q) != 1 for n in values):
                        continue
                    first = l % q == 0
                    second = all((n // gcd(b, n)) % q == 0 for n in values)
                    assert first or second
                    assert l2 % p == 0 or all(x % p == 0 for x in (u, v, k))
                    checked[0 if first and second else 1 if first else 2] += 1
    assert min(checked) > 0
    return tuple(checked)


if __name__ == "__main__":
    print("Last-row transvections", transvections())
    print("Harmonic weights", harmonic())
    print("Dependent class triples", chosen_tuples())
    print("Line collisions, both tests or only one", collisions())
