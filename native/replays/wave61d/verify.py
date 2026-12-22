"""Exact companion checks for wave61d."""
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

source = HERE.with_name("wave60d")
manifest = (source / "manifest.json").read_bytes()
check(hashlib.sha256(manifest).hexdigest() ==
      "f4765055bc1a55cf99256649d11b96f8b4d9c87f872b69be2b9c56139427e712", "source manifest")
for name, digest in json.loads(manifest)["files"].items():
    check(hashlib.sha256(source.joinpath(name).read_bytes()).hexdigest() == digest, name)
before = cards(source)
check(current.keys() == before.keys(), "audit scope")
for cid, card in current.items():
    status = "AUDITED"
    check(card["status"] == status, cid)
    for field in ("kind", "hypotheses", "conclusion", "depends_on"):
        check(card[field] == before[cid][field], field)

objects = json.loads((HERE / "delta_objects.yaml").read_text())["objects"]
window = next(o for o in objects if o["id"] == "OBJ_W60D_WINDOW")
check("1≤x≤H−mη" in window["invariants"][0], "range")
for m in (4, 6):
    B = m-1
    for d in (31, 37, 41, 43, 47):
        H, j = max((F(m*(j*d//B)+1, j), j) for j in range(1, B))
        for eta in (F(1, 100*m*m), F(1, 10000)):
            x = H-m*eta
            check(1 <= x < H < H+2*eta, "window separation")
            check(0 < j*x-m*(j*d//B) == 1-j*m*eta < 1, "endpoint")
print("PASS wave61d", len(current), "cards")
