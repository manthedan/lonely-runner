"""Check the length rule, binomial defect and integer moment systems."""

from fractions import Fraction
from itertools import combinations
from math import comb, isqrt


def determinant(matrix):
    """Use exact row elimination for the small integer systems."""
    rows = [list(map(Fraction, row)) for row in matrix]
    n = len(rows)
    assert all(len(row) == n for row in rows)
    det = Fraction(1)
    for j in range(n):
        pivot = next((i for i in range(j, n) if rows[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            rows[j], rows[pivot] = rows[pivot], rows[j]
            det = -det
        det *= rows[j][j]
        for i in range(j + 1, n):
            if rows[i][j]:
                scale = rows[i][j] / rows[j][j]
                rows[i] = [x - scale * y for x, y in zip(rows[i], rows[j])]
    assert det.denominator == 1
    return int(det)


def check_system(h):
    # A mask is a squarefree monomial in the h indicators, or a subset J.
    monomials = [
        (mask, k) for mask in range(1 << h) for k in range(h - 1 - mask.bit_count())
    ]

    def row(j, r):
        return [int(j & mask == mask) * r**k for mask, k in monomials]

    equations = [
        row(j, -2 * ((j.bit_count() + 1) // 2)) + [int(j == 0)] for j in range(1 << h)
    ]
    defect = [
        sum(
            2 * (-1) ** j.bit_count() * row(j, -2)[i]
            for j in range(1 << h)
            if j.bit_count() >= 3
        )
        for i in range(len(monomials))
    ]
    equations.append(defect + [-1])
    if h < 4:
        # A full-column minor of the augmented system is a unit
        # at every odd prime, proving inconsistency.
        expected = 1 if h == 2 else 2
        assert any(
            abs(determinant(minor)) == expected
            for minor in combinations(equations, len(monomials) + 1)
        )
        return expected

    # Eight times the claimed quadratic in squarefree form. The indices
    # are degree in the indicators and exponent of r, respectively.
    scaled = {(0, 0): 8, (1, 0): 4, (2, 0): 4, (0, 1): 8, (1, 1): 4, (0, 2): 3}
    vector = [scaled[mask.bit_count(), k] for mask, k in monomials]
    assert len(vector) == len(equations) == 17
    assert all(
        sum(a * b for a, b in zip(eq[:-1], vector)) == 8 * eq[-1] for eq in equations
    )
    value = abs(determinant([eq[:-1] for eq in equations]))
    assert value == 512
    return value


def check_lengths(p):
    # Compute all required integer binomials by exact recurrence.
    binomials = [0] * p + [1]
    for n in range(p + 1, 3 * p):
        binomials.append(binomials[-1] * n // (n - p))
    assert binomials[-1] == comb(3 * p - 1, p)
    inv2 = (p + 1) // 2
    for length in range(p + 1, 3 * p - 1):
        s = length * inv2 % p
        if length % 2:
            assert length == p + 2 * s
        else:
            assert length == p + 1 + 2 * ((s + (p - 1) // 2) % p)
        for e in range(5):
            u = length - e
            if not u % 2:
                continue
            b = (e + 1) // 2
            assert 1 <= (u - p + 2 * b) // 2 <= p - 1
            argument = p + 2 * (u * inv2 % p)
            defect = binomials[u] - binomials[argument]
            assert (defect + 2 * (u == p - 2 and e >= 3)) % p == 0
    assert binomials[0] - binomials[p] == -1


if __name__ == "__main__":
    minors = [check_system(h) for h in (2, 3, 4)]
    print(f"Absolute augmented minors and quadratic determinant {minors}")
    primes = [p for p in range(5, 998) if all(p % k for k in range(2, isqrt(p) + 1))]
    assert len(primes) == 166
    for prime in primes:
        check_lengths(prime)
    print(f"Length rule and binomial defect passed for {len(primes)} primes.")
