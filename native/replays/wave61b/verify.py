"""Exact companion checks for wave61b."""
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check(ok, label):
    if not ok:
        raise ValueError(label)


def cards(root):
    rows = (root / "delta_claims.jsonl").read_text().splitlines()
    result = {c["id"]: c for c in map(json.loads, rows)}
    check(len(result) == len(rows), "duplicate claim")
    return result


current = cards(HERE)

source = HERE.with_name("wave60b")
manifest = (source / "manifest.json").read_bytes()
check(hashlib.sha256(manifest).hexdigest() ==
      "522305cdda49a1f6c716ce6c12057da289f24d7728d9da8555ccc4840b29b6e1", "source manifest")
for name, digest in json.loads(manifest)["files"].items():
    check(hashlib.sha256(source.joinpath(name).read_bytes()).hexdigest() == digest, name)
before = cards(source)
check(current.keys() == before.keys(), "audit scope")
for cid, card in current.items():
    status = "AUDITED"
    check(card["status"] == status, cid)
    for field in ("kind", "hypotheses", "conclusion", "depends_on"):
        check(card[field] == before[cid][field], field)

from math import gcd

for s in (2, 3, 4, 5, 7, 8, 9, 11):
    q = s**5
    order = gcd(q*q+q+1, s**3-1)
    check(order % (s*s+s+1) == 0 and order <= 3*s*s, "sharp quotient")
    for r in range(1, 14, 2):
        q = s**r
        for j in range(1, 3*r):
            check(gcd(q*q+q+1, s**j-1)**5 <= 3**5*q**2, "odd rank quotient")
print("PASS wave61b", len(current), "cards")
