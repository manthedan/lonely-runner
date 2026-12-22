"""Exact companion checks for Wave 52A."""
import hashlib
import json
from itertools import combinations, product
from math import lcm
from fractions import Fraction
from pathlib import Path

ORIGINAL = Path(__file__).resolve().parents[1].joinpath("wave52a")


def check(ok, label):
    if not ok:
        raise ValueError(label)


def integrity():
    manifest = ORIGINAL.joinpath("manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "5027d703da5a38b8d6a21752b43fe0f8698e2e8d633857fd1335a449cb32dcd1", "manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(ORIGINAL.joinpath(name).read_bytes()).hexdigest() == digest, name)


def fits(intervals, period, width):
    return any(all((x-start) % period + y-x <= width for x, y in intervals)
               for start, _ in intervals)


def covers(A, u, v, radius):
    # Slide a u arc to a stationary right endpoint. Project uncovered
    # elementary intervals onto the v circle, including both limiting ends.
    fixed = [(Fraction(i-radius, a), Fraction(i+radius, a))
             for a in A for i in range(a+1)]
    for _, right in fixed:
        offset = right % Fraction(1, u)
        arcs = fixed + [(offset+Fraction(i, u), offset+Fraction(i+2*radius, u))
                        for i in range(-1, u+1)]
        ends = sorted({t for arc in arcs for t in arc if 0 <= t <= 1} | {0, 1})
        gaps = [(v*x, v*y) for x, y in zip(ends, ends[1:])
                if not any(a <= x and y <= b for a, b in arcs)]
        if not gaps or fits(gaps, 1, 2*radius):
            return True
    return False


def directions():
    q = 6
    for A, u, v in [((2, 3, 4), 1, 5), ((3, 4, 5), 1, 10), ((1, 3, 4), 5, 10)]:
        R = lcm(*A, u, v)
        gap = Fraction(1, 16*q*R*R)
        check(Fraction(1, 6*q*R) >= gap, "dual gap")
        for length in (1, 2, 3):
            for speeds in product((*A, u, v), repeat=2*length):
                S = sum(R//x for x in speeds)
                n = (S-1)//q
                check(S <= 6*R and Fraction(1, q)-Fraction(n, S) >= gap, "LP")
        for r in (Fraction(1, q), Fraction(1, q)-gap):
            result = [covers(A, x, y, r) for x, y in ((u, v), (v, u))]
            check(any(result) == (r == Fraction(1, q)), (A, r))


def fibres():
    D = 108
    # On this grid all stationary boundaries are integers.
    runs = [(i, i+1) for i in range(D)
            if all(36 <= a*(2*i+1) % (2*D) <= 180 for a in (1, 3, 18))]
    width = 4*D//6
    good = {f for f in range(1, width)
            if fits([(f*a, f*b) for a, b in runs], D, width-1)}
    check(good == {1, 3}, good)
    for u, v in combinations(good, 2):
        check((v-u)//2 in good and (v+u)//2 not in good, "half-sum obstruction")


def windows():
    for sign in (-1, 1):
        target = 7 if sign == 1 else 6
        errors = [13*(Fraction(1, 2)+sign*x)-target
                  for x in (Fraction(1, 32), Fraction(3, 64))]
        check(errors == [-sign*Fraction(3, 32), sign*Fraction(7, 64)], errors)
    for v in (1, 2, 3, 4, 13, 6, 7):
        x = Fraction(v, 5) + Fraction(int(v in (2, 6)), 4)
        check(Fraction(1, 8) <= x % 1 <= Fraction(7, 8), v)


if __name__ == "__main__":
    integrity()
    directions()
    fibres()
    windows()
    print("53A passed: LP gap, three mover assignments, fibres and both windows")
