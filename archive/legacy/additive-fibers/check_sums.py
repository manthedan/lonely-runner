"""Check within-row differences, distinct-prime sums and the exponent step."""

from itertools import combinations, product
from math import gcd, prod


def row(x, y, F, p, d):
    c = F * p
    assert gcd(y, c) == 1
    b0 = (-d * x * pow(y, -1, c)) % c
    labels = set()
    for i, j in ((1, 1), (2, 1), (1, 2), (3, 4)):
        a, b = -d - c * i, -b0 - c * j
        z = -(a * x + b * y) // c
        assert a * x + b * y + c * z == 0 and z > 0
        assert gcd(a, b, c) == 1 and (a * b * x * y) % p
        assert z not in labels
        labels.add(z)
        yield a, b, z


def check():
    differences = sums = zero = 0
    primes = (5, 7, 11, 13)
    for x, y in ((17, 23), (19, 29), (24, 31), (29, 37)):
        for F in (1, 3, 9):
            for p in primes:
                for d in (1, 2):
                    for (a1, b1, z1), (a2, b2, z2) in combinations(
                        row(x, y, F, p, d), 2
                    ):
                        assert (a1 - a2) % p == (b1 - b2) % p == 0
                        A, B = (a1 - a2) // p, (b1 - b2) // p
                        D = abs(z1 - z2)
                        assert A * x + B * y + F * (z1 - z2) == 0
                        if A * B == 0:
                            w = y if A == 0 else x
                            height = max(D, w) // gcd(D, w)
                            assert max(abs(A + B), F) == height * gcd(A + B, F)
                            zero += 1
                        differences += 1

            # Combine classes at three distinct primes.
            for ps in combinations(primes, 3):
                m = prod(ps)
                seen = {}
                for ds in product((1, 2), repeat=len(ps)):
                    choices = [row(x, y, F, p, d) for p, d in zip(ps, ds)]
                    for terms in product(*choices):
                        A = sum(m // p * r[0] for p, r in zip(ps, terms))
                        B = sum(m // p * r[1] for p, r in zip(ps, terms))
                        Z = sum(r[2] for r in terms)
                        assert A * x + B * y + F * m * Z == 0 and gcd(A * B, m) == 1
                        recovered = tuple((-A * pow(m // p, -1, p)) % p for p in ps)
                        assert recovered == ds
                        assert seen.setdefault((A, B, Z), ds) == ds
                        sums += 1
    print("differences", differences, "one coefficient zero", zero, "sums", sums)
    assert min(differences, sums, zero) > 0


def exponents():
    checked = 0
    for unit in (20, 32):
        for h in range(2, unit + 1):
            for lam in range(1, h):
                k = (unit - h) // lam + 2
                u = h + (k - 1) * lam
                assert unit < u <= unit + lam
                for R in range(lam + 1, unit + 1):
                    for t in range(R - lam, R + 1):
                        for ell in range(lam + 1):
                            long = h - R - ell + k * ell + k * (R - t) + t
                            short = h - R - ell + t
                            assert long > u or short >= h - lam
                            assert long - u == (k - 1) * (h - lam - short)
                            checked += 1
    print("exponent comparisons", checked)


check()
exponents()
