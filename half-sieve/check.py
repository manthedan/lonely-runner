"""Finite identities in the half-integer and sieve calculations."""

from fractions import Fraction as Q
from itertools import pairwise, product
from math import comb, gcd, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def sieve_products():
    count = 0
    for sizes in product(range(11), repeat=4):
        for cutoff in [1, 2]:
            upper, errors = [], []
            for j, n in enumerate(sizes):
                k = 2 * (cutoff + j)
                upper.append(sum((-1) ** i * comb(n, i) for i in range(k + 1)))
                errors.append(comb(n, k + 1))
            exact = int(not any(sizes))
            difference = prod(upper) - exact
            assert (
                0
                <= difference
                <= sum(
                    e * prod(upper[:j] + upper[j + 1 :]) for j, e in enumerate(errors)
                )
            )
            count += 1
    return count


def geometry():
    checks = [0, 0]
    for bound in range(2, 22):
        farey = sorted({Q(i, j) for j in range(1, bound + 1) for i in range(j + 1)})
        pairs = {
            (x, y)
            for x, y in product(range(1, bound + 1), repeat=2)
            if x + y > bound and gcd(x, y) == 1
        }
        total = Q(0)
        for left, right in pairwise(farey):
            a, b = left.numerator, right.numerator
            x, y = left.denominator, right.denominator
            assert x * b - y * a == 1
            pairs.remove((x, y))
            total += Q(1, x * y)
            u = Q(3, 7)
            s = left + u / (x * y)
            rows = set()
            for bit in range(2):
                rows.add(((a + bit * x) % 2, (b + bit * y) % 2))
                for h, j in product(range(-3, 4), repeat=2):
                    v = h * x + j * y
                    if v <= 0:
                        continue
                    n = (a + bit * x) * h + (b + bit * y) * j
                    assert v * (s + bit) - n == h * u / y - j * (1 - u) / x
                    assert gcd(n, v) == gcd(h, j)
                    checks[1] += 1
            assert rows == {
                (l, r) for l, r in product(range(2), repeat=2) if (x * r - y * l) % 2
            }
            checks[0] += 1
        assert not pairs and total == 1
    return checks


def primitive_residues():
    total = 0
    for m in [2, 6, 30]:
        primitive = {
            (a, b) for a, b in product(range(m), repeat=2) if gcd(a, b, m) == 1
        }
        for x, y in primitive:
            for bit in range(2):
                l, r = next((l, r) for l, r in primitive if (x * r - y * l) % m == 1)
                l, r = l + bit * x, r + bit * y
                transformed = {
                    ((x * h + y * j) % m, (l * h + r * j) % m) for h, j in primitive
                }
                assert transformed == primitive
                total += len(primitive)
    return total


def two_rays():
    counts = [0, 0]
    for p in [5, 7, 11, 13]:
        samples = [(x, y) for x, y in product(range(p), repeat=2) if x or y]
        for v in [(1, 2), (1, p), (2, p), (p, 3), (2, 1)]:
            for w in [(1, 0), (3, 1), (1, p), (p, 2), (1, 2)]:
                if v == w:
                    continue
                for f, g in product([{0}, {1, 2}, {0, 3}], repeat=2):
                    x = [(v[0] * a + v[1] * b) % p in f for a, b in samples]
                    y = [(w[0] * a + w[1] * b) % p in g for a, b in samples]
                    assert sum(x) == p * len(f) - (0 in f)
                    assert sum(y) == p * len(g) - (0 in g)
                    error = abs(
                        Q(sum(a and b for a, b in zip(x, y)), len(samples))
                        - Q(sum(x) * sum(y), len(samples) ** 2)
                    )
                    singular = int((v[0] * w[1] - v[1] * w[0]) % p == 0)
                    assert error * p ** (2 - singular) <= 10
                    counts[singular] += 1
    return counts


def ray_moments():
    """A toy model with possible simultaneous ordinary and odd hits on each ray."""
    count = 0
    p = 5
    # Use probability weights for the scalar of a uniform nonzero pair.
    masses = [Q(p - int(u == 0), p**2 - 1) for u in range(p)]
    for num in range(1, 6):
        outcomes = []
        for i in range(num):
            row = []
            for u in range(p):
                forbidden = {0, (i + 2) % p}
                ordinary = int((2 * u) % p not in forbidden)
                odd = sum(k * u % p not in forbidden for k in [1, 3])
                row.append((ordinary, odd, masses[u]))
            outcomes.append(row)
        probs = [sum(j * m for j, z, m in row) for row in outcomes]
        selected = [sum((1 - j) * z * m for j, z, m in row) for row in outcomes]
        raw = weighted = Q(0)
        for values in product(*outcomes):
            labels, odds, weights = zip(*values)
            total = sum(labels)
            clean = sum(z * (1 - j) for z, j in zip(odds, labels))
            void = total == 0
            weight = prod(weights)
            raw += weight * void * sum(odds)
            weighted += weight * void * clean
            count += 1
        independent_sum = sum(
            val * prod(1 - x for j, x in enumerate(probs) if j != i)
            for i, val in enumerate(selected)
        )
        assert raw == weighted == independent_sum
    return count


print("sieve products", sieve_products())
print("Farey pairs and columns", *geometry())
print("primitive residues", primitive_residues())
print("independent and singular ray pairs", *two_rays())
print("weighted void outcomes", ray_moments())
