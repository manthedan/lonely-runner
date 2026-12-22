"""Exact companion checks for Wave 57F."""
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

ORIGINAL = Path(__file__).resolve().parent.with_name("wave56f")


def check(ok, label):
    if not ok:
        raise ValueError(label)


def integrity():
    manifest = ORIGINAL.joinpath("manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "bc07a9f3b6895a44b2276f66e97ef19be80026ac6dcd40ce3de7bf0608f8e7b7", "manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(ORIGINAL.joinpath(name).read_bytes()).hexdigest() == digest, name)


if __name__ == "__main__":
    integrity()
    sys.path.insert(0, str(ORIGINAL))
    import verify as proof

    from itertools import product
    from math import factorial, prod

    A = (1, 1, 1, 0, 0, -1, -1, -1)
    B = (1, 0, -1, 1, -1, 0, 1, -1)

    def density(j, left, right):
        return (1+right*A[j])*(1+left*B[j])

    for j, k in product(range(8), repeat=2):
        joint = Fraction(sum(density(j, a, b)*density(k, b, c)
                             for a, b, c in product((-1, 1), repeat=3)), 8)
        check(joint == 1+A[j]*B[k], (j, k))
        if (j, k) == (5, 1):
            check(joint == 1, "phase crossing")
    primes = (2, 3, 5, 7, 11)
    H = sum(Fraction(1, p) for p in primes)
    weights = [Fraction(sum(n % p == 0 for p in primes), H) for n in range(prod(primes))]
    variance = Fraction(sum((w-1)**2 for w in weights), len(weights))
    check(variance <= Fraction(1, H), "Haar variance")
    # Exact normalization as formal series. Degree n only uses counts <= n.
    for a, b in product((Fraction(0), Fraction(1, 3), Fraction(5, 2)), repeat=2):
        totals = []
        for n in range(17):
            totals.append(sum(Fraction(a**i*b**(n-i), factorial(i)*factorial(n-i))
                              for i in range(n+1)))
            coefficient = sum(totals[n-i]*Fraction((-a-b)**i, factorial(i)) for i in range(n+1))
            check(coefficient == int(n == 0), ("Poisson normalization", a, b, n))
    proof.channel_and_deletion()
    print("Adjacent density, variance and Poisson normalization passed")
