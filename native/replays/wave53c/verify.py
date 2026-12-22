"""Exact companion checks for Wave 52C."""
import hashlib
import json
from itertools import combinations_with_replacement
from math import gcd
from fractions import Fraction
from pathlib import Path

ORIGINAL = Path(__file__).resolve().parents[1].joinpath("wave52c")


def check(ok, label):
    if not ok:
        raise ValueError(label)


def integrity():
    manifest = ORIGINAL.joinpath("manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "cf5b6d088e9bd083eb114c17efa94477ea4d4affe371b1a0c7cb0394d755a1e6", "manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(ORIGINAL.joinpath(name).read_bytes()).hexdigest() == digest, name)


def clearance(V, t):
    return min((s*v*t) % 1 for s in (-1, 1) for v in V)


def maximum(V):
    return max(clearance(V, Fraction(j, d))
               for d in {x+y for x in V for y in V} for j in range(d))


def cuts():
    bose = (1, 2)
    ruzsa = tuple(x for x in range(6) if x % 3 == pow(2, x, 3))
    hits = {(m, a, b) for m, S in ((3, bose), (6, ruzsa))
            for a in range(1, m) if gcd(a, m) == 1 for b in range(m)
            if {(a*x-b-1) % m+1 for x in S} == {1, 2}}
    check(hits == {(3, 1, 0), (3, 2, 0), (6, 1, 3), (6, 5, 0)}, hits)
    check(maximum(bose) == Fraction(1, 3), "tight")


def boundary():
    for sign in (-1, 1):
        check(clearance((1, 2), Fraction(2, 3)+Fraction(sign, 24)) < Fraction(1, 3),
              "opposed contacts")
    for M in (7, 9):
        V = (1, 3, 5, 6, M)
        t = Fraction(1, 2)+Fraction(1, 30)
        check(clearance(V, t) == Fraction(1, 5), M)
        check((clearance(V, t+Fraction(1, 120*M)) > Fraction(1, 5)) == (3*6 > 2*M), M)
    for V in ((6, 8, 9, 14, 26, 30), (2, 11, 15, 16, 18), (3, 14, 16, 17)):
        N = len(V)+1
        D = N*min(x for x in V if x % 2 == 0)
        t = Fraction(1, 2)+Fraction(1, D)
        check(clearance(V, t) == Fraction(1, N) <
              clearance(V, t+Fraction(1, 2*max(V)*D)), V)


def singer():
    V = (5, 8, 9, 23, 28, 30)
    for c, (t, target) in enumerate(((Fraction(43, 63), Fraction(1, 9)),
                                      (Fraction(16, 35), Fraction(4, 35)),
                                      (Fraction(24, 35), Fraction(6, 35))), 1):
        times = set()
        for q in range(2, 6):
            for H in V:
                if H % q:
                    continue
                times.update((Fraction(a, q)+Fraction(s*c, 7*H)) % 1
                             for s in (-1, 1) for a in range(q) if gcd(a, q) == 1)
        check(t in times and clearance(V, t) == target ==
              max(clearance(V, x) for x in times), c)
    check(maximum(V) == clearance(V, Fraction(2, 35)) == Fraction(2, 7), V)


def paired():
    N = 7
    T = 200*N*6**4
    x, y = T//4+20, T//4+6
    V = (T*T//4, T*T//4+1, x, T*x, y, T*y)
    check(len({a+b for a, b in combinations_with_replacement(V, 2)}) == 21, "Sidon")
    check(gcd(*V) == 1 and clearance(V, Fraction(1, T-1)) >= Fraction(1, 4), V)
    bound = Fraction(2, 3*N)
    check(Fraction((T//3)*(T//2), N*(T*T//4)) == bound, "envelope")
    for q in range(2, N):
        small = min(v for v in V if v % q == 0)
        check(small <= T//3, q)
        for H in V:
            if H % q == 0:
                if H <= T//3:
                    check(H*T in V and T % N == 0, H)
                else:
                    check(Fraction(small*T, 2*N*H) <= bound, H)


if __name__ == "__main__":
    integrity()
    cuts()
    boundary()
    singer()
    paired()
    print("53C passed: four pairs, directed boundaries, Singer maxima and paired envelope")
