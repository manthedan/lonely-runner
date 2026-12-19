"""Finite diagnostics for prime-peaks, with assertions enabled."""

from fractions import Fraction
from itertools import product
from math import gcd


def average_tests():
    """Use integer numerators of averages over subgroups of Z/(2*3*5)."""
    n = 30
    units = [q for q in range(n) if gcd(q, n) == 1]
    sizes = [1, 2, 6, n]
    tests = words = 0

    def total(b, d):
        result = [sum(b[i :: n // d]) for i in range(n // d)]
        return result * d

    def dilation(b, q):
        return [b[(q * i) % n] for i in range(n)]

    for t in range(17):
        cells = [
            [((3 * i * i + (j + t) * i + 1) % (4 + t)) - 1 for i in range(n)]
            for j in range(3)
        ]
        for d, q, b in product(sizes, units, cells):
            assert dilation(total(b, d), q) == total(dilation(b, q), d)
            assert total(total(b, d), d) == [d * x for x in total(b, d)]
            tests += n

        # Alternating a multiplier and an unnormalized subgroup average
        # leaves the product of all subgroup sums, point by point.
        for d in sizes:
            sums = [total(b, d) for b in cells]
            for word in product(range(3), repeat=4):
                v = [1] * n
                expected = v
                for j in word:
                    v = total([x * y for x, y in zip(v, cells[j])], d)
                    expected = [x * y for x, y in zip(expected, sums[j])]
                assert v == expected
                words += n
    print("Projection cells and mixed words", tests, words)


def overlaps():
    """Nonnegative smoothing on a circle with arbitrary overlaps."""
    positive = tests = 0
    for n in range(3, 9):
        kernel = [1 + min(x, n - x) for x in range(n)]
        for peaks in product(range(3), repeat=n):
            for delta in (1, 2):
                c = n // 2
                lhs = max(0, sum(x * y for x, y in zip(peaks, kernel)) - c)
                rhs = sum(
                    max(0, k * delta - c) for k, x in zip(kernel, peaks) if x >= delta
                )
                assert lhs >= rhs
                positive += rhs > 0
                tests += 1
    print("Overlaps with positive lower bound", tests, positive)


def circuit_tests():
    """Minimal dependent triples of planes over F_2 with direct pairs."""
    planes = sorted(
        {
            frozenset((0, a, b, a ^ b))
            for a, b in product(range(1, 16), repeat=2)
            if a != b
        },
        key=lambda x: sorted(x),
    )
    assert len(planes) == 35
    triples = total = 0
    for i, a in enumerate(planes):
        for j, b in enumerate(planes[:i]):
            if len(a & b) > 1:
                continue
            for c in planes[:j]:
                if len(a & c) > 1 or len(b & c) > 1:
                    continue
                relations = [(x, y, x ^ y) for x in a for y in b if x ^ y in c]
                assert len(relations) == 4
                for d, plane in enumerate((a, b, c)):
                    assert {w[d] for w in relations} == plane
                total += len(relations)
                triples += 1
    print("Plane triples and relations", triples, total)


def scale_tests():
    """In R^2 test a proper rational line against rational drift examples."""
    count = 0
    for a, b, c, d in product(range(-3, 4), repeat=4):
        # L=(a,b), u=(c,d)/(ac+bd), ell=(1,0), ker L spanned by (b,-a).
        if not b or not c or a * c + b * d == 0:
            continue
        eval_u = Fraction(c, a * c + b * d)
        hidden_norm = abs(b)
        z = abs(eval_u) / hidden_norm
        for p in (2, 3, 5, 7, 11):
            assert abs(eval_u) / Fraction(hidden_norm, p) == p * z
            count += 1
    print("Real norm rescalings", count)


if __name__ == "__main__":
    average_tests()
    overlaps()
    circuit_tests()
    scale_tests()
