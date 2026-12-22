"""Exact companion checks for Wave 57D."""
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

ORIGINAL = Path(__file__).resolve().parent.with_name("wave56d")


def check(ok, label):
    if not ok:
        raise ValueError(label)


def integrity():
    manifest = ORIGINAL.joinpath("manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "4521fd901cea060e8bd03f7839a8e8748c2f3b548921b7a76725be1360a7bbf2", "manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(ORIGINAL.joinpath(name).read_bytes()).hexdigest() == digest, name)


if __name__ == "__main__":
    integrity()
    sys.path.insert(0, str(ORIGINAL))
    import verify as proof

    pairs = list(proof.pairs())
    check(len(pairs) == 953, "pair enumeration")
    active = 0
    for a, b in pairs:
        A, B, h = proof.dot(a, a), proof.dot(b, b), proof.dot(a, b)
        projected = B - Fraction(h*h, A)
        check(projected >= Fraction(3*A, 4), (a, b))
        active += proof.tbound(a, b) > Fraction(3*projected, 4)
    check(active == 223, "active pairs")
    for p in (5, 7, 11, 13):
        for row in ((4, 2, 1, 2, 2), (4, 1, 3, 1, 1),
                    (6, 1, 5, 1, 1), (6, 2, 1, 2, -1)):
            proof.barrier(p, row)
    print("Projected lengths and E1–E4 grid delays passed")
