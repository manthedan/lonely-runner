#!/usr/bin/env bash
# Wave 16B exact replay. Exits 0 iff every check passes. Writes nothing.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1

echo "== 1/4 native oracle (unmodified) =="
python3 -O -B ../native/oracle.py | tail -1

echo "== 2/4 Wave 16B exact checks (int/Fraction only) =="
python3 -O -B verify.py

echo "== 3/4 blueprint cap =="
n=$(wc -l < blueprint.md | tr -d ' ')
[ "$n" -le 140 ] || { echo "FAIL: blueprint.md has $n lines (> 140)"; exit 1; }
echo "[PASS] blueprint.md has $n lines (<= 140)"

echo "== 4/4 delta cards merge cleanly into the main DAG (in memory, nothing written) =="
python3 -B - <<'PYEOF'
import json, re, sys
sys.dont_write_bytecode = True
STATUS = {"theorem": {"LEAN_VERIFIED", "DRAFT_REPLAYED", "DRAFT_MAIN_REPO", "AUDITED", "DOUBLE_AUDITED",
                      "PROVED_UNAUDITED"},
          "barrier": {"AUDITED", "DOUBLE_AUDITED", "PROVED_UNAUDITED"},
          "falsified": {"FALSIFIED"}, "open_bridge": {"OPEN"}}
STR = ("id", "kind", "status", "hypotheses", "conclusion", "source")
ARR = ("depends_on", "killed_by")
ID = r"[A-Za-z][A-Za-z0-9_]*"

def fail(msg):
    raise SystemExit("FAIL: " + msg)

def load(path):
    out = {}
    for line in open(path, encoding="utf-8"):
        if line.strip():
            c = json.loads(line)
            if c["id"] in out:
                fail(f"{path}: duplicate id " + c["id"])
            out[c["id"]] = c
    return out

def obj_ids(path):
    return re.findall(r"^\s*- id:\s*(" + ID + r")\s*$", open(path, encoding="utf-8").read(), re.M)

main, new = load("../native/claims.jsonl"), load("delta_claims.jsonl")
main_obj, new_obj = obj_ids("../native/objects.yaml"), obj_ids("delta_objects.yaml")
if len(new_obj) != len(set(new_obj)):
    fail("duplicate object id in delta_objects.yaml")
clash = (set(new) | set(new_obj)) & (set(main) | set(main_obj)) | (set(new) & set(new_obj))
if clash:
    fail("id collision: " + ", ".join(sorted(clash)))
merged, all_obj = {**main, **new}, set(main_obj) | set(new_obj)
for cid, c in new.items():
    if set(c) != set(STR) | set(ARR) or c["status"] not in STATUS.get(c["kind"], ()):
        fail(cid + ": bad fields or kind/status")
    if not re.fullmatch(ID, cid) or any(not isinstance(c[f], str) or not c[f].strip() for f in STR):
        fail(cid + ": bad id or empty string field")
    for f in ARR:
        if not isinstance(c[f], list) or len(set(c[f])) != len(c[f]):
            fail(f"{cid}: bad {f}")
    for d in c["depends_on"]:
        if d not in merged:
            fail(f"{cid}: dangling depends_on {d}")
    for k in c["killed_by"]:
        if k not in merged and k not in all_obj:
            fail(f"{cid}: dangling killed_by {k}")
    if c["kind"] == "falsified" and not c["killed_by"]:
        fail(cid + ": falsified card without a witness")
indeg = {c: sum(1 for d in merged[c]["depends_on"] if d in merged) for c in merged}
adj = {c: [] for c in merged}
for c in merged:
    for d in merged[c]["depends_on"]:
        if d in merged:
            adj[d].append(c)
queue, seen = [c for c in merged if indeg[c] == 0], 0
while queue:
    u = queue.pop()
    seen += 1
    for v in adj[u]:
        indeg[v] -= 1
        if indeg[v] == 0:
            queue.append(v)
if seen != len(merged):
    fail("cycle in merged DAG")
try:
    import yaml
    groups = yaml.safe_load(open("delta_objects.yaml", encoding="utf-8"))
    if set(groups) != {"objects", "counterexamples"}:
        fail("delta_objects.yaml sections")
    for card in groups["objects"]:
        if set(card) != {"id", "kind", "symbol", "definition", "invariants", "status", "source"}:
            fail("object card fields: " + str(card.get("id")))
        if (card["kind"], card["status"]) != ("proto_definition", "proved_unaudited"):
            fail("object kind/status: " + card["id"])
    for card in groups["counterexamples"]:
        if set(card) != {"id", "kind", "definition", "properties"}:
            fail("counterexample card fields: " + str(card.get("id")))
        if card["kind"] not in {"finite_set", "finite_tuple", "finite_family", "family",
                                "point_process", "profinite_function"}:
            fail("counterexample kind: " + card["id"])
    note = "PyYAML schema check done"
except ImportError:
    note = "PyYAML not installed: YAML field schema not checked, ids and references checked by regex"
print(f"[PASS] merged DAG valid: {len(main)} upstream + {len(new)} new claims, "
      f"{len(main_obj)} + {len(new_obj)} objects/examples, 0 id collisions, 0 dangling, 0 cycles ({note})")
PYEOF

echo "REPRODUCE OK"
