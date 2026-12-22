"""Exact companion checks for Wave 57E."""
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

ORIGINAL = Path(__file__).resolve().parent.with_name("wave56e")


def check(ok, label):
    if not ok:
        raise ValueError(label)


def integrity():
    manifest = ORIGINAL.joinpath("manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "4343f3a3255b2bda6285335a3b5125d54bceb609e26a999f8d0d9c86defab4d4", "manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(ORIGINAL.joinpath(name).read_bytes()).hexdigest() == digest, name)


if __name__ == "__main__":
    integrity()
    sys.path.insert(0, str(ORIGINAL))
    import verify as proof

    from math import gcd, lcm

    cost = Fraction(1, 64) + Fraction(15, 32)*(Fraction(1, 8)+Fraction(1, 240))
    for d in range(3, 512):
        phi = proof.phi(d)
        if phi >= 16:
            continue
        count = Fraction(1, 2*256**2)
        if d % 4 == 0:
            count += Fraction(2, 256*d)
        for x in range(1-d, 321):
            if gcd(x, d) != 1:
                continue
            window = [abs(j) for j in range(x, x+2*d+1) if gcd(j, d) == 1]
            L, u = lcm(*window), min(window)
            if x <= 256:
                count += Fraction(min(d, u), 2*d*L)
            if d % 4:
                continue
            check(L % 2 == 1, "odd period")
            if x <= 256:
                count += Fraction(u, d*L)
            else:
                check(2*L >= x*(x+d)*(x+2*d), "tail growth")
            # Probe both sides of the first five odd-multiple thresholds.
            for j in range(1, 10, 2):
                first = (j*d*L+2*u-1)//(2*u)
                for N in (first-1, first):
                    actual = sum(d*v <= 2*N*u for v in range(L, 2*N*u//d+1, 2*L))
                    check(actual == (j-1)//2 + (N == first), "threshold")
                    bound = Fraction(N*u, d*L) + Fraction(int(d*L <= 2*N*u), 2)
                    check(actual <= bound, (N, d, x))
        cost += (Fraction(1, 2*phi)-Fraction(1, 32))*count
    print("Saving coefficient scaled by 10^10, rounded down", int(cost*10**10))
    check(cost < Fraction(9699716, 100000000) < Fraction(1, 10), "saving coefficient")
