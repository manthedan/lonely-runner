"""Exact companion checks for Wave 55E."""
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

ORIGINAL = Path(__file__).resolve().parent.with_name("wave54e")


def check(ok, label):
    if not ok:
        raise ValueError(label)


def integrity():
    manifest = ORIGINAL.joinpath("manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "cfbe9f2d01976659c5553d28180525871e5c4e9b4f0f1fc58a07fc3381bbf0a1", "manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(ORIGINAL.joinpath(name).read_bytes()).hexdigest() == digest, name)


if __name__ == "__main__":
    integrity()
    sys.path.insert(0, str(ORIGINAL))
    import verify as proof

    from math import gcd

    proof.repair()
    proof.survivor()
    eta = Fraction(1, 2048)
    check(0 < eta < Fraction(1, 5), "switch threshold")
    for shift in (0, 1):
        units = {a for a in range(15) if gcd(a-shift, 15) == 1}
        check((1 in units) == (shift == 0), "omission")
        check(Fraction(446*15+len(units), 448*15) == Fraction(3349, 3360), "mass")
    print("Switch and LP scales OK")
