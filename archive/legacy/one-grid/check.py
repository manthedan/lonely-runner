"""Exact finite checks of the one-grid estimate and proof."""

from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import gcd


@cache
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


@cache
def units(n):
    return tuple(j for j in range(n) if gcd(j, n) == 1)


@cache
def mobius(n):
    if n == 1:
        return 1
    return -sum(mobius(d) for d in divisors(n) if d < n)


def check_lifts():
    lifts = gcd_cases = 0
    for b, q in product(range(1, 25), repeat=2):
        for g in divisors(b):
            B = b // g
            points = []
            for a in units(q):
                for j in range(b):
                    if gcd(a + j * q, b) == g:
                        w = (a + j * q) // g
                        assert (w * g - a) % q == 0
                        points.append(w)
            assert sorted(points) == (list(units(B * q)) if gcd(g, q) == 1 else [])
            lifts += len(points)
            for d in divisors(B * q):
                delta = gcd(d, q)
                r, s = q // delta, d // delta
                A = B * q // d
                assert B % s == 0 and A == (B // s) * r
                assert gcd(A, q) == r * gcd(B // s, delta)
                assert gcd(A, q) <= r * gcd(d, b)
                fiber = {w % A for w in units(B * q) if (w - 1) % q == 0}
                assert fiber == {w for w in units(A) if (w - 1) % gcd(A, q) == 0}
                gcd_cases += 1
    print("rational lifts", lifts, "kernel images", gcd_cases)


def division(coeffs, monic):
    assert monic[-1] == 1
    rem = list(coeffs)
    quotient = []
    while len(rem) >= len(monic):
        leading = rem.pop()
        quotient.append(leading)
        if leading:
            start = len(rem) - len(monic) + 1
            for j, value in enumerate(monic[:-1]):
                rem[start + j] -= leading * value
    return tuple(reversed(quotient)), tuple(rem)


@cache
def cyclotomic(n):
    poly = [-1] + [0] * (n - 1) + [1]
    for d in divisors(n):
        if d < n:
            poly, rem = division(poly, cyclotomic(d))
            assert not any(rem)
    return tuple(poly)


def check_fibers():
    total = 0
    for M in range(1, 51):
        for d in divisors(M):
            A = M // d
            for a0 in units(A):
                for k in range(M):
                    diff = [0] * M
                    for a in units(M):
                        if a % A == a0:
                            diff[k * a % M] += 1
                    for ell in divisors(d):
                        h = d // ell
                        if gcd(ell, A) == 1 and k % h == 0:
                            inv = pow(ell, -1, A)
                            exponent = (k // h) * inv * a0 * d
                            diff[exponent % M] -= mobius(ell) * h
                    # Vanishing at a primitive M-th root of unity.
                    assert not any(division(diff, cyclotomic(M))[1])
                    total += 1
    print("unit-fiber sums", total)


def check_multipliers():
    count = 0
    for T, m, a, b, z in product(
        range(1, 5), range(1, 41), range(1, 5), range(1, 12), range(1, 16)
    ):
        w = b * z
        total = 0
        if gcd(m, b) <= T:
            for d in divisors(a * m):
                assert m % (d // gcd(d, a)) == 0
                assert (w % d == 0) == (z % (d // gcd(d, b)) == 0)
                assert gcd(d, b) <= a * T
                if w % d == 0:
                    total += sum(mobius(d // h) for h in divisors(d) if h <= T)
        assert total == int(gcd(a * m, w) <= T)
        count += 1
    print("divisor cutoffs", count)


def cross(v, w):
    a, b, c = v
    x, y, z = w
    return b * z - c * y, c * x - a * z, a * y - b * x


def check_changes():
    count = 0
    for h, b, x, y, z in product(
        range(1, 4), range(1, 7), range(1, 7), range(1, 7), range(1, 7)
    ):
        v = (h * x, h * y, h * b * z)
        g = gcd(*v)
        primitive = tuple(t // g for t in v)
        b0 = h * b // gcd(h * b, g)
        assert primitive[2] % b0 == 0
        for ds in product(*(divisors(t) for t in v)):
            d1, d2, d3 = ds
            vp = tuple(t // d for t, d in zip(v, ds))
            gp = gcd(*vp)
            wp = tuple(t // gp for t in vp)
            L = g // gp
            assert gp * L == g
            bp = h * b // gcd(h * b, d3 * gp)

            assert (L * b0) % bp == 0 and wp[2] % bp == 0
            assert b % (bp // gcd(h, bp)) == 0
            rp = (d1 - y, -d2 - z, d3 + x)
            r = tuple(t * d for t, d in zip(rp, ds))
            A = cross(primitive, r)
            m = cross(wp, rp)
            assert tuple(L * t for t in A) == (
                d2 * d3 * m[0],
                d1 * d3 * m[1],
                d1 * d2 * m[2],
            )
            assert L * gcd(A[0], primitive[2]) == d3 * gcd(d2 * m[0], wp[2])
            assert L * gcd(A[1], b0) == gcd(d1 * d3 * m[1], L * b0)
            count += 1
    print("signed cutoff changes", count)


def check_bits():
    count = 0
    for dim in (2, 3):
        options = [
            bits for bits in product((0, 1), repeat=dim) if sum(bits) % 2 != dim % 2
        ]
        for pattern in product((0, 1), repeat=dim):
            total = 0
            for bits in options:
                score = 1
                for bit, active in zip(bits, pattern):
                    if active:
                        score *= 2 * bit
                if all(pattern):
                    assert score == 0
                total += score
            assert total == len(options) * int(not all(pattern))
            count += 1
    print("independent-bit tests", count)


def intersection(rows):
    n = len(rows)
    table = [list(map(F, row)) for row in rows]
    for j in range(n):
        pivot = next((i for i in range(j, n) if table[i][j]), None)
        if pivot is None:
            return None
        table[j], table[pivot] = table[pivot], table[j]
        scale = table[j][j]
        table[j] = [v / scale for v in table[j]]
        for i in range(n):
            if i != j:
                factor = table[i][j]
                if factor:
                    table[i] = [x - factor * y for x, y in zip(table[i], table[j])]
    return tuple(row[n] for row in table)


def vertices(rows):
    out = set()
    for active in combinations(rows, 5):
        v = intersection(active)
        if v is None:
            continue
        if all(sum(x * y for x, y in zip(v, row)) <= row[-1] for row in rows):
            out.add(v)
    return out


def check_exponents():
    # Columns p, nu, beta, beta_Z, k and the upper bound.
    common = [
        (0, -5, 0, 0, 0, -14),
        (1, 0, 0, 0, 0, 2),
        (0, 0, -1, 0, 0, 0),
        (0, 0, 0, -1, 0, 0),
        (0, 0, 0, 1, 0, 1),
        (0, 0, 0, 0, 1, 2),
        (-2, 1, 2, 0, 0, 0),
        (-19, 8, 11, 0, 0, -5),
        (2, 1, 0, 0, -3, 0),
    ]
    high = vertices(common + [(-2, 1, 0, 2, 0, 0), (-19, 8, 0, 11, 8, 8)])
    assert high and all(nu == F(14, 5) for _, nu, *_ in high)

    low_rows = common + [(2, -1, 0, -2, 0, 0), (-3, 0, 0, -5, 8, 8)]
    low = vertices(low_rows)
    hard = vertices(low_rows + [(-1, 0, -2, 0, 0, -2)])
    assert low and hard
    for p, nu, beta, beta_z, k in low:
        length = 1 - beta
        assert p + beta_z > 2
        assert p + beta_z - beta < nu
        assert p - beta <= 2 * length
        assert length < p < 3 * length
        assert 17 * (2 - k) < 2 * length
    for p, nu, beta, beta_z, k in hard:
        assert 20 * (2 - k) < 2 * (1 - beta)
    print("rational exponent vertices", len(high), len(low), len(hard))


if __name__ == "__main__":
    check_lifts()
    check_fibers()
    check_multipliers()
    check_changes()
    check_bits()
    check_exponents()
