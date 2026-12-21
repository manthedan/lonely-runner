"""Small exact checks for the completion and the averaged trace bound."""

from fractions import Fraction as F
from itertools import product
from math import comb, prod


def subsets(mask):
    part = mask
    while True:
        yield part
        if not part:
            return
        part = (part - 1) & mask


def matrices(r, u):
    return ((1, u), (u, 2 * r * u - r * r)), ((1, r), (r, r * r))


def entry(x, i, b, c):
    return x[(b >> i) & 1][(c >> i) & 1]


def completion(n, r, u):
    x, y = matrices(r, u)
    full = (1 << n) - 1
    phases = (2, 3, -5, 7, -11, 13)
    count = 0
    for b, c in product(range(1 << n), repeat=2):
        forced = b | c
        actual = [0] * (n + 1)
        for ell in subsets(full ^ forced):
            a = full ^ ell
            for d in subsets(forced):
                assert (a & d) == d
                weight = prod(
                    entry(y if (d >> i) & 1 else x, i, b, c)
                    for i in range(n)
                    if (forced >> i) & 1
                )
                if not d and not b & c:
                    assert weight == u ** (b.bit_count() + c.bit_count())
                # Cancelling a prime phase on d implements the extra real dilation.
                actual[ell.bit_count() + d.bit_count()] += weight * prod(
                    phases[i] for i in range(n) if ((a ^ d) >> i) & 1
                )
        expected = [1]
        for i in range(n):
            new = [0] * (len(expected) + 1)
            for h, val in enumerate(expected):
                new[h] += val * phases[i] * entry(x, i, b, c)
                new[h + 1] += val * entry(y, i, b, c)
            expected = new
        assert actual == expected
        count += len(actual)
    return count


def multiply(a, b):
    return [[sum(row[j] * b[j][k] for j in range(2)) for k in range(2)] for row in a]


def trace_square(a):
    b = multiply(a, a)
    return b[0][0] + b[1][1]


def trace():
    count = 0
    for r, d, s, u in product((F(1, 7), F(1, 2), F(3, 2), F(7, 3)), repeat=4):
        x, y = matrices(r, u)
        base = ((1, r), (r, r * r + d))
        inverse = (((r * r + d) / d, -r / d), (-r / d, 1 / d))
        assert multiply(base, inverse) == [[1, 0], [0, 1]]
        a, b = trace_square(multiply(inverse, x)), trace_square(multiply(inverse, y))
        assert a == 1 + 2 * (u - r) ** 2 / d
        assert b == 1
        j = trace_square(base)
        assert j == 1 + 2 * r * r + (r * r + d) ** 2
        for n in range(1, 7):
            total = sum(
                comb(n, h) * j**n * a ** (n - h) * b**h * s ** (2 * h)
                for h in range(n + 1)
            )
            assert total == (j * (a + s * s * b)) ** n
            count += 1
    return count


def aliases():
    count = 0
    for b in range(50):
        for j in range(b + 1):
            for t in range(min(j, b - j) + 1):
                assert comb(b - 2 * t, j - t) * comb(2 * t, t) <= comb(b, j)
                assert comb(2 * t, t) * (b + 1) >= 2 ** (2 * t)
                count += 1
    return count


if __name__ == "__main__":
    print(
        sum(
            completion(n, r, u)
            for n in range(1, 7)
            for r, u in ((1, 2), (2, 1), (3, 1))
        ),
        "tensor coefficients",
    )
    print(trace(), "weighted trace identities")
    print(aliases(), "subset multiplicity bounds")
