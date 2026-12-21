"""Finite checks for arbitrary-modulus matching and the entropy comparison."""

from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def force():
    compositions = unique = 0
    for base in ((2, 2, 3, 3), (2, 3, 5, 7), (3, 5, 5, 5)):
        for d in (1, 2, 3, 4, 5, 9, 12, 25, 37):
            for size in range(1, len(base) + 1):
                for packet in combinations(base, size):
                    D = prod(packet)
                    for x in (-40302, -3, 0, 1, 36, 997, 3748):
                        for e, f in ((d, D), (D, d)):
                            a = x % e
                            y = (x - a) // e
                            b = y % f
                            z = (y - b) // f
                            assert z == x // (d * D)
                            assert a + e * b == x % (d * D)
                            assert d * D * z + a + e * b == x
                            compositions += 1
                        for delta in [-d, -3, 0, 37, 36 * d, 12 * d * D, 77]:
                            good = (x + delta) % (d * D) == x % (d * D)
                            if good:
                                assert delta % d == 0
                                assert all(delta % q == 0 for q in packet)
                                unique += 1
    print("Compositions and forced matches", compositions, unique)


def disjoint():
    primes = (2, 3, 5, 7, 11, 13, 17, 19)
    cases = disjoint = 0
    for n in (4, 6, 8):
        for size in range(1, n):
            packets = list(combinations(range(n), size))
            for allowed in range(1 << n):
                bad = allowed.bit_count()
                attended = sum(
                    not any(allowed & (1 << idx) for idx in packet)
                    for packet in packets
                )
                assert F(attended, len(packets)) <= F(n - bad, n) ** size
                cases += 1
            if size > n - 2:
                continue
            for omission1, omission2 in product(combinations(range(n), 1), repeat=2):
                common = prod(
                    p
                    for i, p in enumerate(primes[:n])
                    if i not in omission1 + omission2
                )
                for x, y in product(range(25), repeat=2):
                    if x == y or abs(x - y) >= common:
                        continue
                    assert any(
                        (x - y) % p
                        for i, p in enumerate(primes[:n])
                        if i not in omission1 + omission2
                    )
                    disjoint += 1
    print("Avoidance and adjacent uniqueness cases", cases, disjoint)


def rounding():
    covered = additional = 0
    n = 16
    for d, D in product((1, 2, 3, 10, 25, 37), (32, 40, 64, 81)):
        m = d * D
        for x, y, t, ell, step in product(
            (F(1, 3), F(5, 6)),
            (1, -1),
            (0, F(-4, 3), F(2, 7)),
            (F(1, 3), F(9, 5)),
            (0, -1, 1, 2, 3, 4, 5, 6),
        ):
            at = x + m * (t + y * (ell / 2 + F(step, n)))
            test = abs(F(at // 1, m) - t) <= F((ell * n) // 1, 2 * n) + F(3, n)
            true = abs(F(at - x, m) - t)
            if true <= ell / 2:
                assert test
                covered += 1
            elif test:
                assert true <= ell / 2 + F(5, n)
                additional += 1
    print("Covered and extra contributors", covered, additional)


def code():
    comparisons = 0
    for span in range(1, 5):
        for word in product(range(3), repeat=span):
            for p in (2, 7, 25):
                for side in range(1, 5):
                    extra = tuple((i + p + side) % p for i in range(side))
                    choices = [(w + p * (i + 1)) for i, w in enumerate(word)] + list(
                        extra
                    )
                    alphabet = tuple(sorted(set(choices)))
                    mapping = [
                        next(i for i, r in enumerate(alphabet) if r % p == w % p)
                        for w in word
                    ]
                    number = sum(i * len(alphabet) ** j for j, i in enumerate(mapping))
                    assert number < len(alphabet) ** span
                    decoded = []
                    for i in range(span):
                        decoded.append(alphabet[number % len(alphabet)] % p)
                        number //= len(alphabet)
                    assert decoded == [w % p for w in word]
                    comparisons += 1
    print("Candidate list encodings", comparisons)


if __name__ == "__main__":
    force()
    disjoint()
    rounding()
    code()
