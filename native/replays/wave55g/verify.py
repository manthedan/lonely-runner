"""Exact companion checks for Wave 55G."""
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

ORIGINAL = Path(__file__).resolve().parent.with_name("wave52a")


def check(ok, label):
    if not ok:
        raise ValueError(label)


def integrity():
    manifest = ORIGINAL.joinpath("manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "5027d703da5a38b8d6a21752b43fe0f8698e2e8d633857fd1335a449cb32dcd1", "manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(ORIGINAL.joinpath(name).read_bytes()).hexdigest() == digest, name)


if __name__ == "__main__":
    integrity()
    sys.path.insert(0, str(ORIGINAL))
    import verify as proof

    q = Fraction(5, 2)
    dual = Fraction(5, 3)
    theta = Fraction(9, 10)
    check(Fraction(1, q)+Fraction(1, dual) == 1, "Hölder conjugacy")
    check(theta*Fraction(1, q) == Fraction(9, 25), "prime power")
    check(Fraction(5, 4)**25 <= 2**9, "kernel bound")
    check(9**5 < 1000**2, "small prime penalty")
    check(1-Fraction(dual, 2) == Fraction(1, 6) and 6*dual == 10,
          "diagonal and tail exponents")
    check(q*Fraction(1, dual) == Fraction(3, 2), "tail norm")
    check(theta*(2*q-2)*Fraction(1, q) == Fraction(27, 25), "summability")
    for t in (Fraction(4, 5), Fraction(1, 6250)):
        check((1+t)*Fraction(1, 1-t) <= 9, "kernel sum")
    check(Fraction(5**5*10**3, 6250**5) <= Fraction(1, 6250)**2,
          "small-kernel deficit")
    check(Fraction(211, 400) > Fraction(51, 100), "uniform clearance")

    # The frozen verifier emits these summaries as structured print arguments.
    records = []
    def collect(*args, **kwargs):
        records.append(args)

    proof.print = collect
    proof.finite_grids()
    exceptional = [r for r in records if r[0] == "exceptional"]
    halves = [r for r in records if r[0] == "single half"]
    check(tuple(r[6] for r in exceptional) == (2, 7, 4, 7), "direction groups")
    check([r[8] for r in exceptional] == [0, 4, 0, 0], "second digits")
    check([r[10] for r in exceptional] ==
          [[(1, 2, 3, 4, 5)], [(1, 3, 4, 5, 10)], [], []], "exact directions")
    check([r[4] for r in halves] == [
        [], [(1, 2, 3, 4, 5, 3), (1, 3, 4, 5, 9, 3)],
        [], [(1, 2, 3, 4, 5, 6, 7, 4), (1, 2, 4, 5, 6, 7, 13, 4)]
    ], "half-grid templates")
    print("Scale-mass constants and Wave 52A direction counts OK")
