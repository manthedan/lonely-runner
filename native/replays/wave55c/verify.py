"""Exact companion checks for Wave 55C."""
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

ORIGINAL = Path(__file__).resolve().parent.with_name("wave54c")


def check(ok, label):
    if not ok:
        raise ValueError(label)


def integrity():
    manifest = ORIGINAL.joinpath("manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "b13e62b8930f6aca51c67d8539f8f57d683515bd72567cb475b4fe5172c001d6", "manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(ORIGINAL.joinpath(name).read_bytes()).hexdigest() == digest, name)


if __name__ == "__main__":
    integrity()
    sys.path.insert(0, str(ORIGINAL))
    import verify as proof

    from math import gcd

    for k in range(3, 32):
        m = k*k-k+1
        for d in range(2, k):
            check(sum(d*r % m == 0 for r in range(1, m)) == gcd(m, d)-1,
                  "nonprincipal zero phases")
    check(proof.canonical_lines() == 4044, "Ruzsa")
    for p, exponent in ((2, 1), (3, 1), (2, 2), (5, 1)):
        s = p**exponent
        field = proof.Field(p, 6*exponent)
        check(proof.complement(field, s) == s*s+s+1, "norm projection")
    print("Zero phases, canonical lines and norm projections OK")
