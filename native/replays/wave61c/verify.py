"""Exact companion checks for wave61c."""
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

source = HERE.with_name("wave60c")
manifest = (source / "manifest.json").read_bytes()
check(hashlib.sha256(manifest).hexdigest() ==
      "8c2daf4b8d444fe916f6aaa5842a1d86a8bb107c5567c34122c9261efd686b3a", "source manifest")
for name, digest in json.loads(manifest)["files"].items():
    check(hashlib.sha256(source.joinpath(name).read_bytes()).hexdigest() == digest, name)
before = cards(source)
check(current.keys() == before.keys(), "audit scope")
for cid, card in current.items():
    status = "PROVED_UNAUDITED" if cid == "BARRIER_W60C_UNALIGNED" else "AUDITED"
    check(card["status"] == status, cid)
    for field in ("kind", "hypotheses", "conclusion", "depends_on"):
        check(card[field] == before[cid][field], field)

e = F(1, 300)
b = F(1, 3) - e
check(b*(b-2*e) == F(1067, 10000) > 9*e == F(3, 100), "corrected small grid")
check(3*(2*b-F(1, 2))**2 > 18*e, "second small grid")
objects = json.loads((HERE / "delta_objects.yaml").read_text())["objects"]
check({o["id"] for o in objects if o["status"] != "audited"} ==
      {"OBJ_W60C_LISTS"}, "pending review")
print("PASS wave61c", len(current), "cards")
