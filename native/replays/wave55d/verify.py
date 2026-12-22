"""Exact companion checks for Wave 55D."""
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

ORIGINAL = Path(__file__).resolve().parent.with_name("wave54d")


def check(ok, label):
    if not ok:
        raise ValueError(label)


def integrity():
    manifest = ORIGINAL.joinpath("manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "9ea80a5c2c43d1167869445c4c8f6dc351a0484334c8652b1232266f19d75070", "manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(ORIGINAL.joinpath(name).read_bytes()).hexdigest() == digest, name)


if __name__ == "__main__":
    integrity()
    sys.path.insert(0, str(ORIGINAL))
    import verify as proof

    law = proof.law()
    check(all(len(w[0]) != 3 for w in law), "no intermediate count")
    crossing = Fraction(sum(weight for w, weight in law.items()
                            if len(w[0]) <= 2 and len(w[1]) >= 4), sum(law.values()))
    check(proof.M**2 * Fraction(1, 22) < Fraction(181, 1000) <= crossing,
          "eleventh-cell crossing")
    print("Refinement excluded at q=11, crossing", crossing)
