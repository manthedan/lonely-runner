"""Exact companion checks for Wave 55F."""
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

ORIGINAL = Path(__file__).resolve().parent.with_name("wave54f")


def check(ok, label):
    if not ok:
        raise ValueError(label)


def integrity():
    manifest = ORIGINAL.joinpath("manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "3d002185fde2d2df565df2532c863f471b96712476299718f67184c81484e8b1", "manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(ORIGINAL.joinpath(name).read_bytes()).hexdigest() == digest, name)


if __name__ == "__main__":
    integrity()
    sys.path.insert(0, str(ORIGINAL))
    import verify as proof

    proof.check_radix()
    # Midpoints of the m-adic cells avoid all boundary ambiguities.
    for m in range(3, 9):
        for k in range(2, 7):
            cells = m**(k-1)
            count = 0
            for a in range(1, 2*cells, 2):
                residues = (a*m**j % (2*cells) for j in range(k-1))
                if all(m*min(r, 2*cells-r) <= 2*cells for r in residues):
                    count += 1
            check(Fraction(count, cells) == Fraction(2, m)**(k-1), "Bohr mass")
    print("Radix examples and Bohr masses OK")
