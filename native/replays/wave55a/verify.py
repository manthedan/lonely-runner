"""Exact companion checks for Wave 55A."""
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

ORIGINAL = Path(__file__).resolve().parent.with_name("wave54a")


def check(ok, label):
    if not ok:
        raise ValueError(label)


def integrity():
    manifest = ORIGINAL.joinpath("manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "eb24d0ebc7220b4a10c23cd3824536a43eacb482938afcc7f9d34f6f57075d94", "manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(ORIGINAL.joinpath(name).read_bytes()).hexdigest() == digest, name)


if __name__ == "__main__":
    integrity()
    sys.path.insert(0, str(ORIGINAL))
    import verify as proof

    from math import gcd, lcm

    proof.packets()
    # Generate every eligible odd column through the largest feasible Nx/2.
    # Accumulate incident multipliers by row to avoid a quadratic scan.
    for n in (720, 2310, 12870):
        x = 3
        while 2*x**4 <= 3*n:
            x += 2
        limit = n*(x-2)//2
        for broad in (False, True):
            step = 2 if broad else 4
            rows = [[] for _ in range(limit+1)]
            for q in range(step, 2*n+1, step):
                stride = q//gcd(q, 4)
                for v in range(stride, limit+1, stride):
                    if v % 2 and 4*v % q == 0:
                        rows[v].append((q, 4*v//q))
            for v in range(1, limit+1, 2):
                # Sweep closed h-intervals for each residue of the label.
                events = []
                for q, m in rows[v]:
                    for j in ((1, 3) if q % 4 == 0 else (0, 1)):
                        for center in (-m, m):
                            events.extend([(-m*j % 4, center-4, -1),
                                           (-m*j % 4, center+4, 1)])
                peak = active = 0
                for _, _, change in sorted(events):
                    active -= change
                    peak = max(peak, active)
                check(max(0, peak-4) == proof.formula(v, n, broad), (v, n, broad))
            for start in range(3, x, 2):
                period = lcm(*range(start, start+10, 2))
                for v in range(period, n*start//2+1, 2*period):
                    check(proof.formula(v, n, broad) == 1, (start, v))
    odd = Fraction(1, 240)+Fraction(3, 16*6*5*7*9)
    p3, p5 = 3*5*7, 5*7*9
    check(p5 == 3*p3, "nested progressions")
    even = Fraction(1, 24)+Fraction(1, 48)+Fraction(1, 960)-Fraction(1, 16*p5)
    check(odd+even == Fraction(1363, 20160), "standard")
    check(odd+2*even == Fraction(11, 84), "broad")
    print("Odd overloads, parity and nested progressions OK")
