"""Finite identities for prime decoding and the block gap bound."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd


def test_denominators():
    lifts = nontrivial = 0
    for p in (3, 5, 7):
        for l in range(p):
            # Parent hyperplane x + l*y = 0. A row (a,b)/d has image on it
            # generated on the lattice by a*p/d and (b-a*l)/d.
            for d in range(1, 5 * p + 1):
                for a, b in product(range(8), repeat=2):
                    index = d // gcd(d, a * p, b - a * l)
                    assert (index * p * a) % d == (index * p * b) % d == 0
                    lifts += 1
                    if index % p and (index * a % d or index * b % d):
                        n = index * p * a // d
                        m = index * p * b // d
                        assert (m - l * n) % p == 0
                        assert n % p
                        assert {n * j % p for j in range(p)} == set(range(p))
                        nontrivial += 1
    print("rows and nontrivial characters", lifts, nontrivial)


def test_disclosure():
    tests = wins = 0
    for p in (2, 3, 5):
        k = 2
        freq = [F(0) for _ in range(p)]
        for word in product((0, 1), repeat=p * k):
            present = [j for j in range(p) if all(word[j * k : (j + 1) * k])]
            tests += 1
            if not present:
                continue
            wins += 1
            for j in present:
                freq[j] += F(1, len(present))
        assert len(set(freq)) == 1
        miss = F((2**k - 1) ** p, 2 ** (k * p))
        assert sum(freq) == (1 - miss) * 2 ** (k * p)
    print("padding tests and wins", tests, wins)


def test_word_choice():
    # Exact union bound with balanced sign targets and a sparse family
    # of decoder words giving distinct sign predictions.
    cases = 0
    for n in range(3, 10):
        space = list(product((-1, 1), repeat=n))
        for k in (1, 2, 4):
            words = space[:: 2**n // k]
            for errors in range(n // 2 + 1):
                count = sum(
                    min(sum(a != b for a, b in zip(x, y)) for y in words) <= errors
                    for x in space
                )
                assert count <= k * sum(comb(n, j) for j in range(errors + 1))
                cases += len(space)
    print("word and target tests", cases)


def test_variance():
    rows = 0
    for x in product(range(4), repeat=8):
        difference = 2 * sum(t * t for t in x) - sum(
            (a + b) ** 2 for a, b in zip(x[::2], x[1::2])
        )
        assert difference >= 0
        assert (difference == 0) == all(a == b for a, b in zip(x[::2], x[1::2]))
        rows += 1
    print("squared norm rows", rows)


def test_gaps():
    states = meshes = pairs = 0
    for left, common, right in product(range(32), repeat=3):
        x = left + common
        y = right + common
        assert left <= left * right + max(0, x - 1) + (y == 0)
        states += 1
    # Circle translations of short arcs, with a departure/arrival test.
    for m in range(6, 31):
        for length, s in product(range(m // 2 + 1), repeat=2):
            hits = set(range(length))
            shifted = {(j - s) % m for j in hits}
            assert len(hits - shifted) == len(shifted - hits) == min(length, s)
            assert (hits - shifted).isdisjoint(shifted - hits)
            meshes += 1
    for x, y in combinations(range(1, 31), 2):
        new = min(x + y, 31)
        assert (32 - new) * (32 - (x + y - new)) <= (32 - x) * (32 - y)
        pairs += 1
    first = F(1, 2) * F(1, 2) * (1 - F(1, 2))
    both = F(1, 2) * F(1, 32) * (first - F(1, 16))
    assert first == F(1, 8) and both == F(1, 1024)
    bounds = []
    for j, base in enumerate((1, first, both)):
        rest = 2 - j * F(31, 32)
        final = rest - (2 - j) * F(31, 32)
        assert final == F(1, 16)
        bounds.append(base * F(1, 32) ** (2 - j) * (1 - final))
    assert min(bounds) == F(15, 16384)
    print("integer states, interval tests, weight moves", states, meshes, pairs)
    print("conditional gap by number of heavy blocks", *bounds)


if __name__ == "__main__":
    test_denominators()
    test_disclosure()
    test_word_choice()
    test_variance()
    test_gaps()
