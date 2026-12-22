"""Exact companion checks for Wave 59F."""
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
    root = HERE.with_name("wave58f")
    manifest = (root / "manifest.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() ==
          "d57d14139f624db58402ab72c65d43661b4a952dd21f331f808454f6a181902f", "source manifest")
    for name, digest in json.loads(manifest)["files"].items():
        check(hashlib.sha256(root.joinpath(name).read_bytes()).hexdigest() == digest, name)
    sys.path.insert(0, str(root))
    import verify
    return verify


if __name__ == "__main__":
    cards = [json.loads(line) for line in (HERE / "delta_claims.jsonl").read_text().splitlines()]
    proof = original()
    source = (HERE.with_name("wave58f") / "delta_claims.jsonl").read_text()
    ids = {json.loads(line)["id"] for line in source.splitlines()}
    check({c["id"] for c in cards if c["status"] == "AUDITED"}
          == ids, "audit scope")
    for n in range(6):
        for m in range(6):
            pairs = n*(n-1) + 2*n*m + m*(m-1)
            check(pairs == (n+m)*(n+m-1), "factorial pairs under merging")
    check(F(1, 64) - F(1, 72) == F(1, 576), "positive crossing margin")
    proof.crossing()
    proof.circle()
    proof.channel()
