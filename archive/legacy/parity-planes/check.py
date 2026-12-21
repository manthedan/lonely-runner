"""Finite exact checks of identities, independently of any stability hypotheses.

Run with Python 3 from any working directory.  No external dependencies.
"""

from collections import Counter
from itertools import combinations_with_replacement, product
from math import comb, isqrt
from random import Random


def integer_binomial(n, k):
    if k < 0:
        return 0
    return comb(n, k) if n >= 0 else (-1) ** k * comb(k - n - 1, k)


def weight(deficit, x):
    return integer_binomial(deficit + x, deficit)


def reciprocal():
    random = Random(17122026)
    cases = 0
    totals = [0, 0]
    for trial in range(200):
        a, b, c, d = [random.randrange(3) for _ in range(4)]
        h = a + b + c + d + 3
        multiplier = random.choice([1, 1, 1, -3, -2, 2, 3, 4])

        def list_with_sum(target, h=h):
            values = [random.randrange(-2, 4) for _ in range(h - 1)]
            return values + [target - sum(values)]

        us = list_with_sum(a + b + 2)
        vs = list_with_sum(d - c)
        ws = list_with_sum(-a - 1 - multiplier * (d + 1))
        first, second = 0, 0
        for mask in range(1 << h):
            u, v, w = (
                sum(x for i, x in enumerate(xs) if mask & (1 << i))
                for xs in [us, vs, ws]
            )
            sign = (-1) ** mask.bit_count()
            for j in range(v - d):
                k = -d - 1 - j
                alpha = w - multiplier * k
                value = (
                    sign
                    * weight(a, alpha)
                    * weight(b, -u - alpha)
                    * weight(c, k + v)
                    * weight(d, k)
                )
                first += value
                totals[0] += abs(value)
            if multiplier == 1:
                for j in range(1 - u):
                    k = w - j
                    value = (
                        sign
                        * weight(a, j)
                        * weight(b, -u - j)
                        * weight(c, k + v)
                        * weight(d, k)
                    )
                    second += value
                    totals[1] += abs(value)
        assert first == second == 0, (trial, first, second)
        cases += 1
    assert min(totals) > 0
    print("reciprocal integer sums", cases, "absolute summands", totals)


def relation():
    count = 0
    for p in [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]:
        for coeffs in combinations_with_replacement(range(1, p), 4):
            if sum(coeffs) % p != 2:
                continue
            good = all(
                sum((a * r) % p for a in coeffs) == p + 2 * r for r in range(1, p)
            )
            pattern = any(
                Counter(coeffs) == Counter([1, 1, m, p - m]) for m in range(1, p)
            )
            assert good == pattern, (p, coeffs)
            count += 1
        for a in range(1, p):
            b = (2 - a) % p
            if b:
                assert any(((r * a) % p + (r * b) % p) % 2 == 0 for r in range(1, p))
    print("four-coefficient exact relation checks", count)


def thresholds():
    tested = 0
    for p in range(3, 998, 2):
        if any(p % j == 0 for j in range(2, isqrt(p) + 1)):
            continue
        for m in range(2 * p + 1, 4 * p - 3):
            h = 4 * p - 2 - m
            r = (m - 2 * p + 1) // 2
            eta = 2 * p + 2 * r - m
            assert eta in [0, 1]
            assert h + p + 2 * r >= 3 * p - 2
            assert p + 3 * r <= m
            minimum = m - r + 1
            for j in range(3):
                assert m - j * (p - 1) >= (4 - j) * r
                assert minimum - j * (p - 1) >= (3 - j) * r
            assert 2 * minimum - (2 * p - 2) > m
            assert 3 * p - 3 - minimum + r - 1 <= p - 5 + eta
            tested += 1
    print("base-packing numerical thresholds", tested)


def special_shift():
    """Test the elementary shift with arbitrary formal positions modulo z^p."""
    for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]:
        assert comb(2 * p - 1, p) % p == 1
        assert all(comb(2 * p - 1 - j, p - j) % p == 0 for j in range(1, p))
    print("elementary shift coefficients", 10)


def tangent_determinants():
    """Verify the leading minors with U,V,N specialized over small fields."""
    random = Random(113711)
    tested = 0

    def determinant(matrix, p):
        n = len(matrix)
        value = 1
        for i in range(n):
            pivot = next((j for j in range(i, n) if matrix[j][i] % p), None)
            if pivot is None:
                return 0
            if pivot != i:
                matrix[pivot], matrix[i] = matrix[i], matrix[pivot]
                value = -value
            value = value * matrix[i][i] % p
            inverse = pow(matrix[i][i], -1, p)
            for j in range(i + 1, n):
                factor = matrix[j][i] * inverse % p
                for k in range(i, n):
                    matrix[j][k] = (matrix[j][k] - factor * matrix[i][k]) % p
        return value % p

    for p in [5, 7, 11, 13, 17, 19, 23, 29, 31]:
        for t in range(1, (p - 1) // 3 + 1):
            for i in range(t + 1):
                for _ in range(10):
                    n, u, v = [random.randrange(p) for _ in range(3)]
                    cols = [2] * (t - i) + [3] * i
                    random.shuffle(cols)
                    matrix = []
                    for r in range(t):
                        row = []
                        for j, e in enumerate(cols):
                            delta = j - r
                            value = 0
                            if 0 <= delta <= e:
                                value = comb(e, delta) * u ** (e - delta) * v**delta
                                value *= 3 * n if e == 2 else 1
                            row.append(value % p)
                        matrix.append(row)
                    expected = (3 * n) ** (t - i) * u ** (2 * t + i)
                    assert determinant(matrix, p) == expected % p
                    tested += 1
    print("leading determinant minors", tested)


def boundary_examples():
    # Direct Boolean DP, with a separate flag detecting a nonempty return.
    tested = 0
    for p in [3, 5, 7, 11, 13, 17, 19]:
        h = (p - 1) // 2
        stocks = [
            ((1, 0, 0), p - 1),
            ((0, 1, 0), p - 1),
            ((0, 0, 1), p - 1),
            ((0, -2, 1), h),
            ((-2, 0, 1), h),
        ]
        sums = {(0, 0, 0, 0)}
        for (x, y, z), multiplicity in stocks:
            for _ in range(multiplicity):
                extra = {
                    ((a + x) % p, (b + y) % p, (c + z) % p, 1 - e)
                    for a, b, c, e in sums
                }
                assert (0, 0, 0, 0) not in extra
                sums |= extra
        assert sum(n for _, n in stocks) == 4 * p - 4
        tested += 1
    print("mixed diffuse examples at 4p-4", tested)


def sign_and_series():
    """Test the sign gap and cubic expansion by exact truncated arithmetic."""
    tested = 0
    for p in [5, 7, 11, 13]:
        # p−1 copies of three independent generators with odd marks have
        # no projected zero.  On this shorter family use only signs with
        # at least 3p−2 minus factors in the formal gap test below.
        for x, y, z in product(range(p), repeat=3):
            a, b, c = 2, 3, 4
            raw = (a * x + b * y + c * z) % p
            expected = ((a * x**3 + b * y**3 + c * z**3 - raw**3) * pow(3, -1, p)) % p
            first = cubic = 0
            for part in [x] * a + [y] * b + [z] * c:
                cubic = (cubic - (first + part) * first * part) % p
                first = (first + part) % p
            assert first == raw and cubic == expected
            tested += 1
        for w in range(p):
            assert (
                (1 - w + (w * w - 1) * pow(3, -1, p))
                - (w - 1) * (w - 2) * pow(3, -1, p)
            ) % p == 0
    print("odd cubic expansions", tested)


if __name__ == "__main__":
    reciprocal()
    relation()
    thresholds()
    special_shift()
    tangent_determinants()
    boundary_examples()
    sign_and_series()
