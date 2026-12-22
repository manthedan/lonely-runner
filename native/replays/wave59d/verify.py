"""Exact companion checks for Wave 59D."""
import hashlib
import json
import sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check(ok, label):
    if not ok:
        raise ValueError(label)


def original():
    root = HERE.with_name("wave58d")
    manifest = (root / "manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "60a037361179c3def7565f126ebc519c7028bd1b6ba769349afcb614af5815fb", "source manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(root.joinpath(name).read_bytes()).hexdigest() == digest, name)
    sys.path.insert(0, str(root))
    import verify
    return verify


if __name__ == "__main__":
    cards = [json.loads(line) for line in (HERE / "delta_claims.jsonl").read_text().splitlines()]
    proof = original()
    source = (HERE.with_name("wave58d") / "delta_claims.jsonl").read_text()
    ids = {json.loads(line)["id"] for line in source.splitlines()}
    check({c["id"] for c in cards if c["status"] == "DOUBLE_AUDITED"}
          == ids, "audit scope")
    proof.acceleration()
    proof.grids()
    for j in range(2, 32):
        s = 2**j
        check(F(2, 3*s) > F(1, 2*s) > F(1, 3*s), "grid spacing")
        check(F(j+2, 2*s) <= F(2, 3)*F(j+1, s), "summable dyadic costs")
    print("PASS collision and grid checks")
