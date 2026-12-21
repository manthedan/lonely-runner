"""Finite checks for simultaneous lattice changes and repeated vectors."""

from collections import Counter
from itertools import permutations, product
from math import gcd


def lines(p):
    return [(1, t) for t in range(p)] + [(0, 1)]


def pair(a, v):
    return sum(x * y for x, y in zip(a, v, strict=True))


def cross(v, w):
    x, y = v
    a, b = w
    return x * b - a * y


def locally_valid(c, hp, tq, p, q):
    # c = q v, so both line conditions use c itself.
    return cross(c, hp) % p == 0 and cross(c, tq) % q == 0


def two_places():
    diagrams = primal = dual = classes = 0
    for p, q in permutations([2, 3, 5, 7], 2):
        modulus = p * q
        vectors = list(product(range(modulus), repeat=2))
        for hp, tq in product(lines(p), lines(q)):
            local = {v for v in vectors if locally_valid(v, hp, tq, p, q)}
            generated = {
                tuple(
                    (i * q * x + j * p * y) % modulus
                    for x, y in zip(hp, tq, strict=True)
                )
                for i, j in product(range(p), range(q))
            }
            assert local == generated
            assert len(local) == modulus
            dualset = set()
            for a in vectors:
                # a = p b.
                integral = all(pair(a, c) % modulus == 0 for c in local)
                predicted = pair(a, hp) % p == 0 and pair(a, tq) % q == 0
                assert predicted == integral
                if integral:
                    dualset.add(a)
            assert len(dualset) == modulus
            # The extension alone gives the same integral rows.
            old = {a for a in vectors if pair(a, tq) % q == 0}
            for a in old:
                assert tuple(p * x % modulus for x in a) in dualset
            assert len({a for a in dualset if all(x % p == 0 for x in a)}) == q
            assert len({c for c in local if all(x % q == 0 for x in c)}) == p
            for family, r in ((dualset, p), (local, q)):
                by_residue = Counter(tuple(x % r for x in a) for a in family)
                assert len(by_residue) == r
                assert set(by_residue.values()) == {modulus // r}
                classes += len(by_residue)
            diagrams += 1
            primal += len(vectors)
            dual += len(vectors)
    print("two-place diagrams, primal, dual, classes", diagrams, primal, dual, classes)


def multiple_places():
    # Dense subspace obstruction at rank one in three coordinates.
    examples = indices = 0
    q = 5 * 7
    for v in product(range(-2, 3), repeat=3):
        if gcd(*v) != 1:
            continue
        candidates = {
            p: [
                h for h in product(range(p), repeat=3) if any(h) and pair(v, h) % p == 0
            ]
            for p in (2, 3)
        }
        for hp in product(*candidates.values()):
            added = {
                tuple((i * 7 * x + j * 5 * x) % q for x in v)
                for i, j in product(range(5), range(7))
            }
            assert len(added) == q
            for i in range(q):
                numerator = tuple(i * x for x in v)
                assert tuple(x % q for x in numerator) in added
                for p, h in zip((2, 3), hp, strict=True):
                    assert pair(h, numerator) % p == 0
                for ell in (5, 7):
                    assert any(
                        all(
                            (a - j * b) % ell == 0
                            for a, b in zip(numerator, v, strict=True)
                        )
                        for j in range(ell)
                    )
                # The order in V/(V intersect Gamma) is read from the numerator.
                expected = q // gcd(q, i)
                actual = next(
                    k for k in range(1, q + 1) if all(k * x % q == 0 for x in numerator)
                )
                assert actual == expected
                indices += 1
            examples += 1
    print("simultaneous diagrams, added classes", examples, indices)


def mixed_radix():
    checks = 0
    primes = [2, 3, 5, 7]
    total = 2 * 3 * 5 * 7
    for p, q in permutations(primes, 2):
        base = total // q
        for residue in range(base):
            values = []
            for b in range(residue, total, base):
                e = (b - residue) // base
                for j in range(p):
                    val = e + q * j
                    assert val % q == e
                    assert residue + base * val == b + total * j
                    values.append(val)
                    checks += 1
            assert sorted(values) == list(range(p * q))
    print("mixed-radix lifts", checks)


def orthogonality():
    comparisons = nonzero = 0
    for p in (2, 3, 5, 7, 11):
        # Multiplication by any local unit preserves the orthogonality test.
        digits = list(product(range(p), repeat=2))
        for diff in digits:
            for unit in range(1, p):
                levels = Counter(unit * pair(diff, x) % p for x in digits)
                if any(diff):
                    assert len(levels) == p and set(levels.values()) == {p}
                    nonzero += 1
                else:
                    assert levels == {0: p * p}
                comparisons += 1
        for m in range(1, 21):
            keys = Counter((i * i + 3 * i + 1) % p for i in range(m))
            collisions = sum(n * n for n in keys.values())
            assert collisions <= max(keys.values()) * m
    print("character tests, orthogonal", comparisons, nonzero)


if __name__ == "__main__":
    two_places()
    multiple_places()
    mixed_radix()
    orthogonality()
