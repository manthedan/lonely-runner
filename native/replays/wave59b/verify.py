"""Exact companion checks for Wave 59B."""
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
    root = HERE.with_name("wave58b")
    manifest = (root / "manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "8bcde1d295c03e35f68550cbe7d537b52ce204d470fac4a8b832ad237b779711", "source manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(root.joinpath(name).read_bytes()).hexdigest() == digest, name)
    sys.path.insert(0, str(root))
    import verify
    return verify


if __name__ == "__main__":
    cards = [json.loads(line) for line in (HERE / "delta_claims.jsonl").read_text().splitlines()]
    proof = original()
    source = (HERE.with_name("wave58b") / "delta_claims.jsonl").read_text()
    ids = {json.loads(line)["id"] for line in source.splitlines()}
    check({c["id"] for c in cards if c["status"] == "AUDITED"}
          == ids | {"OPEN_W54C_RESIDUAL"}, "audit scope")
    residual = next(c for c in cards if c["id"] == "OPEN_W54C_RESIDUAL")
    check(residual["depends_on"] == ["THM_W58B_SQUARE"], "resolution")
    for m in range(2, 32):
        for b in range(m):
            for s in range(1, m+1):
                check(proof.lift(s-b, m) == s + m*(s <= b) - b, "moving cut")
    for s in range(2, 128):
        check(F(2, s*s+s+1) > F(1, s*s+1), "clearance for l >= 2")
    proof.truncation()
    print("PASS moving cuts and strict clearance")
