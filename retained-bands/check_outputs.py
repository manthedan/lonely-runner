"""Finite arithmetic behind the common denominator for popular outputs."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd


def valuation(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def check_list(W, G):
    N = len(W)
    primes = (2, 3, 5)
    denominators = [G // gcd(G, v) for v in W]
    totals = {
        p: sum(2 ** valuation(d, p) for d in denominators if d % p == 0) for p in primes
    }
    C = max([Fraction(1)] + [Fraction(p * s, N) for p, s in totals.items()])
    triples = Counter(y + w - x for x, y, w in product(W, repeat=3) if y + w > x)
    laws = outputs = 0
    for z, r in triples.items():
        b = G // gcd(z, G)
        for p in primes:
            k = valuation(b, p)
            if k:
                assert r * p * 2**k <= 3 * C * N * N
                laws += 1
    # Here exp(gamma)=2. Check all nonempty upper level sets of r.
    for threshold in set(triples.values()):
        F = Fraction(N * N, threshold)
        L = 1
        for p in primes:
            k = 0
            while p * 2 ** (k + 1) <= 3 * C * F:
                k += 1
            L *= p**k
        for z, r in triples.items():
            if r >= threshold:
                assert L % (G // gcd(G, z)) == 0
                outputs += 1
    return laws, outputs


def main():
    laws = outputs = 0
    base = (1, 2, 3, 4, 5, 6, 9, 10)
    tests = 0
    for k in range(1, len(base) + 1):
        for W in combinations(base, k):
            for G in (1, 6, 30, 120, 720):
                n, m = check_list(W, G)
                laws += n
                outputs += m
                tests += 1
    print(tests, "finite lists with divisors,", laws, "exponent bounds")
    print(outputs, "common denominator tests across popular outputs")


if __name__ == "__main__":
    main()
