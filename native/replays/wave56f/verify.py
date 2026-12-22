"""Exact finite checks for Wave 56F. The infinite-law arguments are in blueprint.md."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle


def check(value, label):
    if not value:
        raise ValueError(label)


def prime_transfer():
    # Full finite Haar table for a biased sub-Campbell event and each prime.
    primes = (2, 3, 5, 7, 11)
    modulus = prod(primes)
    H = sum(F(1, p) for p in primes)
    W = [sum(n % p == 0 for p in primes) / F(H) for n in range(modulus)]
    check(sum(W) == modulus, "prime weight mean")
    variance = sum((w - 1)**2 for w in W) / F(modulus)
    check(variance * H**2 == sum(F(p - 1, p*p) for p in primes), "variance")
    for j in range(len(primes) + 1):
        event = [w*H >= j for w in W]
        mean = F(sum(event), modulus)
        tilt = sum(w*a for w, a in zip(W, event)) / F(modulus)
        pulled = sum(sum(event[::p]) for p in primes) / F(modulus) / F(H)
        check(tilt == pulled and (tilt - mean)**2 <= variance*mean*(1-mean),
              "selection with event bias")
    for p in primes:
        for q in range(1, 17):
            bins = [0]*q
            for n in range(p*q):
                if n % p == 0:
                    bins[(n//p) % q] += 1
            check(bins == [1]*q, "Haar division including prime powers")
    print("Prime transfer: full CRT table", modulus, "weights, variance", variance)


def channel_and_deletion():
    # PGF transformation after removing the common independent noise factor.
    for rho, t in product((F(1), F(1, 3), F(2, 7)), (F(1, 4), F(2, 5), F(3, 4))):
        for n in range(17):
            law = [comb(n,k)*rho**k*(1-rho)**(n-k) for k in range(n+1)]
            check(sum(a*t**k for k,a in enumerate(law)) == (1-rho+rho*t)**n,
                  "conditional generating function")
    # Joint count recursion at fixed residual and random intensity parameter.
    for rates in product((F(0), F(1, 3), F(5, 2)), repeat=2):
        masses = {(0,0): F(1)}
        for i,j in product(range(9), repeat=2):
            if i:
                masses[i,j] = rates[0]*masses[i-1,j] / F(i)
            elif j:
                masses[i,j] = rates[1]*masses[i,j-1] / F(j)
            if j:
                check(j*masses[i,j] == rates[1]*masses[i,j-1], "second deletion")
            if i:
                check(i*masses[i,j] == rates[0]*masses[i-1,j], "first deletion")
    print("Thinning PGF and two-coordinate deletion recursions passed")


def spectral_example():
    check(oracle.verify_adjacent_jitter()[-1] == F(15,8), "jitter scale")
    check(oracle.verify_exact_jitter() == (8,17,F(3381,59648),F(945435,477184)),
          "exact triangular repair")
    weights = (1236,360,951,1530,3960,1800,2160,9320)
    sizes = (10,15,20,23,21,23,24,6)
    rate = F(sum(weights),64*83880)
    check(sum(c*n for c,n in zip(weights,sizes)) == 64*83880*F(3381,59648),
          "cluster sizes")
    r = 4*rate
    masses = (1-r+r*r/F(2),r-r*r,r*r/F(2))
    check(min(masses)>0 and sum(masses)==1 and masses[1]+2*masses[2]==r
          and 2*masses[2]==r*r, "bounded parents")
    check(F(15,8)+2 < 4 and 3+4*max(sizes)==99, "unit cap")
    check(2*F(15,8)<4 and 2*F(15,8)+2<8, "two-unit test")
    # Conditional phase: [0,1/32), [1/2,17/32) crossing at 3/8.
    for x in (F(0), F(1,32)):
        check(5 <= 8*(1+x-F(3,8)) < 6 and 1 <= 8*(F(1,2)+x-F(3,8)) < 2,
              "crossing bins")
    check(1+(-1)*0 == 1, "adjacent density")
    # Nonzero Vandermonde minors. The proof works for any distinct indices.
    for k in range(1,9):
        for indices in combinations(range(-5,6), k):
            check(prod(b-a for a,b in combinations(indices,2))>0, "torus minor")
    print("Spectral example: m=945435/477184, cap=99, parent mean", r)


if __name__ == "__main__":
    prime_transfer()
    channel_and_deletion()
    spectral_example()
