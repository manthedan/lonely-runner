"""Exact checks of the character and congruence reductions. Python 3.9+."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, lcm, prod


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def totient(n):
    return sum(gcd(n, i) == 1 for i in range(n))


def weights():
    ratios = [
        (1, 2, -1, -2),
        (Fraction(1, 2), Fraction(1, 3), Fraction(-2, 3), -1),
        (Fraction(2, 3), Fraction(-4, 5), 6, -8),
        (Fraction(1, 5), Fraction(3, 5), Fraction(-5, 7), -1),
        (Fraction(3, 4), Fraction(-9, 8), Fraction(9, 2), 3),
    ]
    tested = 0
    for C in range(2, 10):
        theta = {D: Fraction(totient(C // D), C // D) for D in divisors(C)}
        weight = [sum(t for d, t in theta.items() if x % d == 0) for x in range(C)]
        assert sum(weight) == C
        for t in ratios:
            a = [u.numerator for u in t]
            c = [u.denominator for u in t]
            A, M = gcd(*a), lcm(*c)
            assert gcd(A, M) == 1
            z = [r * M // (A * s) for r, s in zip(a, c)]
            assert gcd(*z) == 1

            left = right = 0
            counts = Counter()
            for u in product(range(C), repeat=4):
                eta = tuple((l * b) % C for l, b in zip(u, c))
                aligned = sum(zj * x for zj, x in zip(z, eta)) % C == 0
                combined = sum(aj * x for aj, x in zip(a, u))
                primitive = (combined // A) % C == 0
                assert primitive == (aligned and combined % C == 0)
                if aligned and combined % C == 0:
                    counts[eta] += prod(weight[x] for x in u)
                if primitive:
                    right += prod(weight[x] for x in u)
                tested += 1
            for eta in product(range(C), repeat=4):
                if sum(zj * x for zj, x in zip(z, eta)) % C == 0:
                    left += counts[eta]
            assert left == right
    return tested


def lifts():
    tested = indices = 0
    for b0, v, w in product((1, 2, 3, 4, 6, 12, 30), range(2, 20), range(2, 20)):
        if v == w:
            continue
        gamma = gcd(v, b0)
        C = v // gamma
        gv = b0 // gamma
        beta = gcd(C, w // gcd(w, b0))
        delta = gamma // gcd(gamma, w)
        G = gcd(v, w)
        A, W = v // G, w // G
        assert delta * G == gamma * beta and gcd(W, A) == 1
        assert gcd(gv, C) == gcd(delta, beta * W) == 1
        for i in range(1, 5):
            m0 = (i * pow(W, -1, A)) % A
            for m in range(m0, v, A):
                n = (m * W - i) // A
                assert m * w - n * v == i * G

                D = gcd(m, C)
                R = C // D
                alpha = gcd(D, A)
                astar = D // alpha
                bstar = beta // astar
                j = i // alpha
                x = m // D
                r = pow(x, -1, R)
                assert i % alpha == beta % astar == R % bstar == 0
                assert astar * W * x - (A // alpha) * n == j
                assert gcd(j, R // bstar) == 1
                assert beta * i == D * bstar * j
                assert (r * j - astar * W) % (R // bstar) == 0
                for u in (-2, 1, 3):
                    for eta in range(R):
                        a, c = Fraction(u, bstar * j).as_integer_ratio()
                        period = R // bstar
                        ell = u * eta * r * pow(W, -1, period) % period
                        assert (j * ell - astar * u * eta) % period == 0
                        assert (c * ell - beta * a * eta) % period == 0
                        indices += 1
                tested += 1
    return tested, indices


def transverse():
    tested = nonzero = 0
    for b0, v, w in product((1, 2, 3, 6, 10, 12), range(2, 17), range(2, 17)):
        if v == w:
            continue
        gamma = gcd(v, b0)
        C, gv = v // gamma, b0 // gamma
        G = gcd(v, w)
        A, W = v // G, w // G
        delta = gamma // gcd(gamma, G)
        beta = delta * G // gamma
        z = beta * W
        zp = z * pow(gv, -1, C) % C
        lam = (gv * zp - z) // C

        for p, a, c in product((1, -2), (-3, 1, 2), (1, 2, 3)):
            if gcd(a, c) != 1:
                continue
            r, s = Fraction(a * zp - c * p, a * C).as_integer_ratio()
            y0 = s * zp - r * C
            j1 = gcd(a, s)
            sp = s // j1
            assert y0 % (c * sp) == 0
            assert s * c * p == a * y0
            b2 = s * delta * W - (gv * r - s * lam) * A
            assert b2 * G == b0 * y0
            count = 0
            for i in range(-4, 5):
                if not i:
                    continue
                m0 = (i * pow(W, -1, A)) % A
                for m in range(m0, v, A):
                    n = (m * W - i) // A
                    lifted = (c * m * gv * p - a * beta * i) % (c * C) == 0
                    reduced = (s * delta * n - (gv * r - s * lam) * m) % (sp * c) == 0
                    assert lifted == reduced
                    if lifted:
                        D = gcd(m, C)
                        assert D * a % s == 0
                        assert a * beta * i % (D * c) == 0
                        count += 1
                    tested += 1
            assert count * sp * c <= 8 * G * s * delta
            nonzero += int(count != 0)
    return tested, nonzero


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("character tuples", weights())
    print("lift systems and phases", *lifts())
    print("transverse tests and occupied systems", *transverse())
