"""Exact tests for the near-linear grid paper. Run with assertions enabled."""

from fractions import Fraction
from itertools import product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Enable assertions.")


def determinant(x, y):
    return x[0] * y[1] - x[1] * y[0]


def check_indices():
    # Geometry section 3 in the projected plane with unit covolume.
    # Use a signed rectangular set of lattice vectors for two local bases.
    vectors = [v for v in product(range(-3, 4), repeat=2) if v != (0, 0)]
    examples = 0
    for v, w in product(vectors, repeat=2):
        index = abs(determinant(v, w))
        if not index:
            continue
        cosets = set()
        for z in vectors + [(0, 0)]:
            r, s = determinant(z, w), determinant(v, z)
            for i in (0, 1):
                assert v[i] * r + w[i] * s == determinant(v, w) * z[i]
            den = lcm(Fraction(r, index).denominator, Fraction(s, index).denominator)
            assert den == index // gcd(index, r, s)
            assert index % den == 0
            cosets.add((r % index, s % index))
            examples += 1
        # Each coset has a representative in the centered fundamental domain.
        assert len(cosets) == index
    return examples


def check_shortened_phases():
    # Residual section 3, including a repeated prime in the conductor.
    examples = 0
    for r in range(1, 25):
        for m in range(1, r + 1):
            if r % m or gcd(m, r // m) != 1:
                continue
            for a in range(1, 7):
                if gcd(a, r) != 1:
                    continue
                ainv = pow(a, -1, r)
                minv = pow(m, -1, r // m)
                for b, k, t, e in product(range(1, 4), repeat=4):
                    d = a * e
                    c = k * d * r + 1
                    h, q, H, N = 9, 2, 41, 257
                    u = Fraction(5, 7)
                    theta = Fraction(c, k * d * r) + u / (N * H**2)
                    length = Fraction(H * a, q * d * b)
                    real = (h * u / (q * H)) / (length * N * Fraction(h, k))
                    s0 = Fraction(b * c * ainv, r) + real
                    s = Fraction(b * c * ainv * minv, r // m) + real
                    assert (a * m * (s - s0)).denominator == 1
                    assert (t * (a * m * s0 - b * d * m * k * theta)).denominator == 1
                    examples += 1
    return examples


def check_bins():
    # Residual section 3. At determinant zero the bin count is the size
    # of a subgroup times the number of inverse branches.
    examples = 0
    for g, k, a in product(range(1, 25), range(1, 17), range(1, 6)):
        values = {(k * i + g * j) % (g * a) for i, j in product(range(g), range(a))}
        assert len(values) == a * (g // gcd(g, k))
        examples += 1
    return examples


def check_grid_centers():
    # Central-grid section 4, after fixing the filter divisor.
    examples = 0
    for q, a, e in product(range(1, 33), range(1, 29), range(1, 21)):
        d = q // gcd(q, a)
        period = d // gcd(d, e)
        for n in range(1, 65):
            assert ((a * e * n) % q == 0) == (n % period == 0)
            examples += 1
        for b in range(1, 9):
            if q % b == 0:
                # Height of (q/b)/d is controlled by the height of b/a.
                assert max(b, gcd(q, a)) * gcd(a, b) <= max(a, b) * gcd(b, gcd(q, a))
    return examples


def check_restoration():
    # Aggregation section 5. Work in units of s^(-1), multiplying by s^3.
    s = 5
    parts = [(m, r) for m in range(2 * s + 1) for r in range(2 * s + 1 - m)]
    examples = 0
    for data in product(parts, repeat=3):
        M, R = map(sum, zip(*data))
        if M < s or M + R > 2 * s:
            continue
        correction = 0
        for m, r in data:
            contribution = (m + r) ** 3 - m**3 - 6 * s * max(0, m - s) * r
            upper = r * (3 * s * s + 3 * max(0, m - s) ** 2 + 3 * m * r + r * r)
            assert contribution <= upper
            if m >= s:
                assert contribution == upper
            correction += contribution
        assert M**3 + correction <= (M + R) ** 3 - 6 * s * (M - s) * R
        examples += 1
    return examples


if __name__ == "__main__":
    for check in (
        check_indices,
        check_shortened_phases,
        check_bins,
        check_grid_centers,
        check_restoration,
    ):
        print(check.__name__, check())
