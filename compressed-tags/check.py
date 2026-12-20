"""Finite checks for branch counts, prime sums and graph parameters."""

from collections import defaultdict
from fractions import Fraction
from math import gcd


def distance(u, v):
    return min(u % v, (-u) % v)


def replication():
    # Original x = n/Q, radius U/X. Use Q=X=1009 to keep tests integral.
    Q = 1009
    tests = collisions = families = branches = multicover = 0
    for r in range(1, 14):
        for n in range(0, Q, 7):
            groups = defaultdict(list)
            for q in range(1, 49):
                d = gcd(q, r)
                u = 1 + ((q + 5 * r + 7 * n) % 10)
                assert 2 * q * u < Q
                lifts = [
                    j for j in range(r) if distance(q * (n + j * Q), r * Q) <= q * u
                ]
                tests += 1
                assert len(lifts) in (0, d)
                if not lifts:
                    continue
                assert distance(n * (q // d), Q) <= (q // d) * u
                collisions += len(lifts)
                groups[d].append(lifts)
            for d, subsets in groups.items():
                covered = len(set().union(*subsets))
                count = len(subsets)
                assert covered <= min(r, d * count)
                # Independent probability d/r per compressed pair.
                assert covered * r**count <= 2 * r * (r**count - (r - d) ** count)
                branches += covered
                families += 1
                multicover += covered > d
    assert multicover
    print("replication", tests, collisions, families, branches, multicover)


def digits():
    primes = (5, 7, 11, 13, 17, 19)
    pairs = digits = neg = 0
    # z=n/Q, m z=I+w+delta/Q, w=a/Q.
    Q = 157
    for p in primes:
        for n in range(0, Q, 5):
            for m in range(-31, 32):
                if m % p == 0:
                    continue
                delta = (m * n + p) % 7 - 3
                I, a = divmod(m * n - delta, Q)
                seen = set()
                for j in range(p):
                    k = (m * j + I) % p
                    assert (m * (n + Q * j) - a - delta - Q * k) % (Q * p) == 0
                    seen.add(k)
                    digits += 1
                assert seen == set(range(p))
                pairs += 1
                neg += m < 0
    print("digits", pairs, digits, neg)

    # For a fixed pair v,v', the sum over k has exponents
    # k(v-v') modulo p. Count the coefficients of the cyclic polynomial
    # exactly modulo 1+x+...+x^(p-1).
    tests = nonzero = diagonal = 0
    speeds = [v for v in range(1, 131) if v % 4 != 3]
    for p in primes:
        for v in speeds:
            for w in speeds:
                coeff = [0] * p
                for k in range(p):
                    coeff[k * (v - w) % p] += 1

                assert coeff[0] - coeff[-1] == p * (v % p == w % p)
                assert all(c == coeff[-1] for c in coeff[1:])
                tests += 1
                nonzero += v % p == w % p
                diagonal += v == w
    print("orthogonality", tests, nonzero, diagonal)


def ranges():
    dense = terminal = 0
    for x in range(-12, 33):
        beta = Fraction(x, 99)
        for i in range(50):
            t = Fraction(i, 99)
            if t > 0 and 2 * t > beta:
                assert -2 * t < 0 and beta - 2 * t < 0
                terminal += 1
            else:
                zeta = max(beta, 0) - 2 * t
                rho = 1 - zeta
                j = 1 - 2 * t
                g = 2 * (j + rho) - 2
                threshold = Fraction(2, 3) + 2 * t
                assert g > max(0, 1 + beta)
                assert 8 - 2 * g - (5 - beta) < Fraction(2, 3)
                assert rho > threshold and threshold * 2 > 1 + t
                assert 2 * (1 + t - threshold) < 1 and 3 * t < 1
                dense += 1
    print("square graph", dense, terminal)

    small = large = base = 0
    for a in range(1, 36):  # exponents in units of 1/96
        for d in range(1, a + 1):
            for b in range(105):
                if b <= 2 * d:
                    assert 8 * a < 3 * (96 + d)
                    base += 1
                elif 3 * a < 96 + d:
                    large += 1
                else:
                    assert 2 * a + 2 * d <= 8 * a - 2 * 96 < 96
                    small += 1
    print("angular", base, large, small)


if __name__ == "__main__":
    replication()
    digits()
    ranges()
