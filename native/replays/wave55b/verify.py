"""Exact companion checks for Wave 55B."""
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

ORIGINAL = Path(__file__).resolve().parent.with_name("wave54b")


def check(ok, label):
    if not ok:
        raise ValueError(label)


def integrity():
    manifest = ORIGINAL.joinpath("manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "065fdeb601375ad69bf80a77d6031e29c7e452628191d5c50fed3d38373a705b", "manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(ORIGINAL.joinpath(name).read_bytes()).hexdigest() == digest, name)


if __name__ == "__main__":
    integrity()
    sys.path.insert(0, str(ORIGINAL))
    import verify as proof

    from math import comb, isqrt

    proof.grids()
    primitive = {}
    for h in range(1, 91):
        primitive[h] = comb(h, 5)-sum(primitive[h//d] for d in range(2, h+1))
    check(primitive[90] == 42578721, "primitive five-sets by gcd")
    for a in range(3, 15):
        check(3*isqrt(a) < 2*a, "positive projection margin")
    print("Grid counts and height-90 population OK")
