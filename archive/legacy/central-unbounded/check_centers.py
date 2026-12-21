"""Finite examples for projected.md, cuts.md and polynomial.md."""

from fractions import Fraction as F
from itertools import product
from math import ceil, comb, gcd, lcm

if not __debug__:
    raise RuntimeError("This check requires assertions")


def nonempty_subsets(values):
    for mask in range(1, 1 << len(values)):
        yield [x for i, x in enumerate(values) if mask >> i & 1]


def residue_tests():
    triples = nontrivial = 0
    for Q, divisors in [(30, (2, 3, 5, 6, 10)), (60, (2, 3, 4, 5, 12))]:
        # Each projected center c/q can have a number of competing labels.
        # A label with b=2 and one with b=4 use the same CRT coordinate.
        for centers in [((1, 7), (2, 7), (-2, 11)), ((0, 1), (1, 1), (2, 1))]:
            families = []
            for c, q in centers:
                rows = {}
                for b in divisors:
                    assert Q % b == 0 and gcd(q, b) == 1
                    rows[b] = sum(1 << j for j in range(Q) if (c + q * j) % b == 0)
                    assert rows[b].bit_count() == Q // b
                sets = []
                for subset in nonempty_subsets(divisors):
                    union = 0
                    for b in subset:
                        union |= rows[b]
                    sets.append(([(b, rows[b]) for b in subset], union.bit_count()))
                families.append(sets)
            for (xs, nx), (ys, ny), (zs, nz) in product(*families):
                choices = 0
                for (a, i), (b, j), (c, k) in product(xs, ys, zs):
                    if gcd(a, b) == gcd(a * b, c) == 1:
                        choices |= i & j & k
                assert choices.bit_count() * Q**2 <= nx * ny * nz
                nontrivial += bool(choices)
                triples += 1
    print("CRT families", triples, "with disjoint witnesses", nontrivial)


def projection_tests():
    # Finite projected interval pairs, allowing real widths beyond a period.
    tests = wraps = 0
    for Q in (6, 28, 60):
        for v, w in product(range(1, 26), repeat=2):
            a, b = F(v, Q).as_integer_ratio()
            c, d = F(w, Q).as_integer_ratio()
            for rv, rw in [(1, 1), (2, 1)]:
                N = 9
                L = lcm(a, c)
                # Work in units of 1/(N L).
                x = rv * b * (L // a)
                y = rw * d * (L // c)
                # Unfold by keeping the first center in one period.
                extent = c + ceil(F(c * (x + y), N * L))
                total = 0
                for i in range(a):
                    first = i * (N * L // a)
                    for j in range(-extent, extent + 1):
                        second = j * (N * L // c)
                        if first != second:
                            left = max(first - x, second - y)
                            right = min(first + x, second + y)
                            total += max(0, right - left)
                via_mesh = 0
                for k in range(1, (x + y) // N + 1):
                    overlap = max(0, min(x, k * N + y) - max(-x, k * N - y))
                    via_mesh += 2 * gcd(a, c) * overlap
                assert total == via_mesh
                assert F(total, N * L * b * d) <= F(4 * rv * rw, N**2)
                tests += 1
                wraps += 2 * max(x, y) > N * L
    print("projected interval pairs", tests, "wrapping", wraps)


def digit_tests():
    tests = 0
    for hi in range(1, 401):
        for lo in range((hi + 1) // 2):
            assert hi > 2 * lo
            levels = [i for i in range(lo + 1, hi + 1) if 3 * (hi - i + 1) >= i]
            assert 4 * len(levels) >= hi
            tests += 1
    print("rare digit ranges", tests)


def path_tests():
    # Exponents in units of 1/200. Use xi=1/20.
    steps = 0
    longest = 0
    for E, g in product(range(0, 201, 2), repeat=2):
        for R in range(1, 401 - 2 * g, 2):
            B = max(R, 2 * (E - g))
            k = (E + B) // B
            m = 210 + 2 * g + R
            assert k * B >= E + 1 > (k - 1) * B
            assert E + k * (2 * R - B) <= m - 8
            steps += 1
            longest = max(k, longest)
    print("endpoint exponents", steps, "longest path", 2 * longest)


def determinant_tests():
    degree = 16
    n = sum((-1) ** j * comb(10, j) * comb(89 - 17 * j, 9) for j in range(5))
    # Independent coefficient extraction.
    coefficients = [1]
    for _ in range(10):
        profile = [0] * (len(coefficients) + degree)
        for i, x in enumerate(coefficients):
            for j in range(degree + 1):
                profile[i + j] += x
        coefficients = profile
    assert coefficients[5 * degree] == n == 51125645317
    remaining = n
    w = 0
    for d in range(61):
        term = min(remaining, comb(d + 8, 8))
        w += term * d
        remaining -= term
    assert not remaining and term > 0
    assert w == 60 * n - comb(69, 10) == 2727506269692
    assert 3 * w > 10 * degree * n
    print("determinant monomials", n, "minimum total order", w)


if __name__ == "__main__":
    residue_tests()
    projection_tests()
    digit_tests()
    path_tests()
    determinant_tests()
