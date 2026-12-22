"""Exact companion checks for Wave 57C."""
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

ORIGINAL = Path(__file__).resolve().parent.with_name("wave56c")


def check(ok, label):
    if not ok:
        raise ValueError(label)


def integrity():
    manifest = ORIGINAL.joinpath("manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "39bbe019d59980ff705932b977e71f98a538ad8ec2044de23934382fc0f3a517", "manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(ORIGINAL.joinpath(name).read_bytes()).hexdigest() == digest, name)


if __name__ == "__main__":
    integrity()
    sys.path.insert(0, str(ORIGINAL))
    import verify as proof

    # Integrate the two-group void bound as a rational polynomial.
    for j in range(36, 65):
        m = Fraction(j, 72)
        bound = Fraction(1, 4*m) - Fraction(1-m, 12*m*m)
        check(bound >= Fraction(69, 256) > Fraction(1071, 4000), j)
    check(Fraction(142087, 530604) > Fraction(1071, 4000), "sparse margin")
    for k in range(2, 101):
        p = Fraction(1, k-1)
        joint = [p*p, Fraction(1-p*p, k), Fraction(1-p*p, k),
                 Fraction((k-2)*(1-p*p), k)]
        check(joint == [p*p, p*(1-p), (1-p)*p, (1-p)**2], k)
        mean = Fraction(k*p, 2)*(Fraction(p*p, k+1) + Fraction(1-p*p, 2))
        check(mean >= Fraction(1, 4), k)
    proof.check_blocks()
    print("Atlas margins, pair laws and block checks passed")
