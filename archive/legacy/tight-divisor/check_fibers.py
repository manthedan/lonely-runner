"""Finite coordinate and conditional probability checks using integers."""

from fractions import Fraction
from itertools import combinations
from math import gcd, prod


def divisors(n):
    return [k for k in range(1, n + 1) if n % k == 0]


def projection():
    checked = centers = 0
    for G, N, scale in [(60, 13, 17), (72, 23, 11), (105, 17, 5)]:
        for S in divisors(G):
            U = G // S
            if gcd(S, U) != 1:
                continue
            for v in range(1, 2 * G + 1):
                d = G // gcd(G, v)
                a, b = v // gcd(v, U), U // gcd(v, U)
                assert b == d // gcd(d, S)

                for i in range(scale):
                    for y in range(G):
                        w, y0 = divmod(y, S)
                        z = i + scale * y0
                        denom = scale * S
                        j0 = a * z // denom
                        width = b // N + 2
                        hits = 0
                        for h in range(j0 - width, j0 + width + 1):
                            if N * abs(a * z - h * denom) > b * denom:
                                continue
                            common = gcd(a, h)
                            c, q = h // common, a // common
                            assert gcd(q, b) == 1
                            ok = (a * w + h) % b == 0
                            assert ok == ((q * w + c) % b == 0)
                            centers += 1
                            hits += ok
                        r = v * (i + scale * y) % (G * scale)
                        exact = N * min(r, G * scale - r) <= G * scale
                        assert hits == int(exact)
                        checked += 1
    print("Projected hits", checked, "active reduced centers", centers)


def conditioning():
    factors = [25, 7, 11]
    G = prod(factors)
    # Two projected centers, with different subsets of active moduli.
    tests = [
        (0, 1, 5),
        (0, 1, 25 * 7),
        (0, 1, 5 * 11),
        (2, 3, 7),
        (2, 3, 25 * 11),
        (2, 3, 7 * 11),
    ]
    checked = 0
    for j in range(len(factors) + 1):
        for exposed in combinations(factors, j):
            S = prod(exposed)
            U = G // S
            for y0 in range(S):
                survivors = [
                    w
                    for w in range(U)
                    if all((q * (y0 + S * w) + c) % d for c, q, d in tests)
                ]
                if not survivors:
                    continue
                for b in divisors(U):
                    loss = 2 * sum(Fraction(1, p) for p in [5, 7, 11] if b % p == 0)
                    assert loss < 1
                    freq = [0] * b
                    for w in survivors:
                        freq[w % b] += 1
                    assert max(freq) * b * (1 - loss) <= len(survivors)
                    checked += b
    print("Individual residue bounds", checked)


if __name__ == "__main__":
    projection()
    conditioning()
