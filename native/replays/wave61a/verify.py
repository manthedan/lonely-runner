"""Exact companion checks for wave61a."""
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

source = HERE.with_name("wave60a")
manifest = (source / "manifest.json").read_bytes()
check(hashlib.sha256(manifest).hexdigest() ==
      "d288ba698ff96e0b2cb09619b0d221cbc1c7503341b6c7196405ea2ce5576a44", "source manifest")
for name, digest in json.loads(manifest)["files"].items():
    check(hashlib.sha256(source.joinpath(name).read_bytes()).hexdigest() == digest, name)
before = cards(source)
check(current.keys() == before.keys(), "audit scope")
for cid, card in current.items():
    status = "AUDITED"
    check(card["status"] == status, cid)
    for field in ("kind", "hypotheses", "conclusion", "depends_on"):
        check(card[field] == before[cid][field], field)

from math import prod

q, v = 3, 4  # representatives for parity and the ternary word only
check(q % 2 == 1 and v % 2 == 0 and q % 3 == 0 and v % 3 == 1, "primitive word")
w = prod(F(p-1, p) for p in (5, 7, 11, 13, 17, 19, 23))
means = [F(1, 4), F(1, 2), F(1+3*w, 4), 0]
check(sum(means) + max(means) == 2-F(37461, 2704156) < 2, "four rays")
check(F(1+2*w, 2) + F(1, 2) > F(4, 3), "ternary average")
print("PASS wave61a", len(current), "cards")
