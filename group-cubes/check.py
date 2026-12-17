"""Check the finite inequalities and all defect patterns in the cube counts."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Enable assertions.")


def thresholds():
    d = F(1, 1000)
    alpha = F(5, 8) - d
    c = F(7, 12) - 2 * d
    beta = F(1, 4) + 6 * d
    ell = 7 * alpha - 4
    assert 32 * d < 1
    assert 12 * beta * d + 6 * d * beta**2 < F(1, 256)
    assert (4 * 24 + 2 * 8) * d < 1
    assert F(1, 3) - 2 * d > F(1, 4) + 3 * d / 2
    assert 6 * 45 * d < 1 and 270 * d < 1
    assert F(1, 4) - 32 * d > F(21, 100)
    assert 1 / (3 * ell - 1) < 10
    assert [
        (q, r)
        for q in range(2, 10)
        if q % 3
        for r in range(1, q + 1)
        if q * ell <= r and r - 1 <= q * (1 - 2 * ell)
    ] == [(2, 1), (4, 2), (5, 2), (8, 3)]
    assert 5 * ell - 1 >= F(84, 100)
    assert 2 + 2 * (2 - 5 * ell) + F(3, 4) < 5 * alpha
    assert 2 * c - 1 > 3 - 8 * ell
    assert c > (1 + 3 - 8 * ell) / 2
    assert 2 * (alpha + c - 1) > 1 - alpha
    for q, r, expected in [(5, 2, {(1, 4), (2, 3)}), (8, 3, {(1, 4, 7), (3, 4, 5)})]:
        assert {
            s
            for s in combinations(range(q), r)
            if (q == 5 or any(i % 2 == 0 for i in s))
            and all((x + y) % q not in s for x, y in product(s, repeat=2))
        } == expected
    print("Link thresholds and quotient supports passed.")


def patterns(q):
    def add(x, y):
        return x ^ y if q == 4 else (x + y) % q

    good = {1, 3, 4, 5, 7} if q == 8 else set(range(1, q))
    counts = Counter()
    for x, y, z in product(range(q), repeat=3):
        sums = x, y, z, add(x, y), add(x, z), add(y, z), add(add(x, y), z)
        defect = tuple(i for i, v in enumerate(sums) if v not in good)
        values = tuple(sorted(sums[i] for i in defect))
        assert defect
        if len(defect) <= 2:
            counts[values] += 1
        elif q == 8 and 0 in values:
            counts["excluded"] += 1
        elif defect == (3, 4, 5):
            if q == 8:
                assert x % 4 == y % 4 == z % 4 and x % 2
            counts["pairs"] += 1
        elif q == 8:
            assert x == y == z and x in (2, 6)
            assert defect == (0, 1, 2, 6)
            counts["four"] += 1
        elif len(defect) == 7:
            counts["all"] += 1
        else:
            assert defect in {
                (0, 1, 3),
                (0, 2, 4),
                (1, 2, 5),
                (0, 5, 6),
                (1, 4, 6),
                (2, 3, 6),
            }
            counts["schur"] += 1
    return counts


def enumerate_quotients():
    assert patterns(8) == {
        (0,): 72,
        (2,): 6,
        (6,): 6,
        (2, 2): 24,
        (6, 6): 24,
        (2, 6): 96,
        (0, 2): 12,
        (0, 6): 12,
        "pairs": 16,
        "four": 2,
        "excluded": 242,
    }
    assert patterns(3) == {(0,): 8, (0, 0): 6, "schur": 12, "all": 1}
    assert patterns(4) == {(0,): 42, "schur": 18, "pairs": 3, "all": 1}
    print("All 603 quotient triples passed.")


if __name__ == "__main__":
    thresholds()
    enumerate_quotients()
