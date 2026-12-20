#!/usr/bin/env bash
# Wave 11B (Phase 1) + Wave 13B (Phase 2) + Wave 14C (Phase 3) exact replay.
# Exits 0 iff every check passes. Writes nothing outside this directory.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1

echo "== 1/4 native oracle (unmodified) =="
python3 -O -B ../native/oracle.py | tail -1

echo "== 2/4 Wave 11B exact checks (int/Fraction only) =="
python3 -O -B verify.py

echo "== 2b Wave 13B (Phase 2) exact checks (int/Fraction only) =="
python3 -O -B verify_phase2.py

echo "== 2c Wave 14C (Phase 3) exact checks (int/Fraction only) =="
python3 -O -B verify_phase3.py

echo "== 3/4 blueprint caps =="
cap() {
  local n
  n=$(wc -l < "$1" | tr -d ' ')
  [ "$n" -le "$2" ] || { echo "FAIL: $1 has $n lines (> $2)"; exit 1; }
  echo "[PASS] $1 has $n lines (<= $2)"
}
cap blueprint.md 150
cap blueprint_phase2.md 120
cap blueprint_phase3.md 120

echo "== 4/4 delta cards merge cleanly into the main DAG (in memory, nothing written) =="
python3 -B - <<'PYEOF'
import json, re, sys
sys.dont_write_bytecode = True
STATUS = {"theorem": {"LEAN_VERIFIED", "DRAFT_REPLAYED", "DRAFT_MAIN_REPO", "AUDITED", "DOUBLE_AUDITED",
                      "PROVED_UNAUDITED"},
          "barrier": {"AUDITED", "DOUBLE_AUDITED", "PROVED_UNAUDITED"},
          "falsified": {"FALSIFIED"}, "open_bridge": {"OPEN"}}
FIELDS = {"id", "kind", "status", "hypotheses", "conclusion", "source", "depends_on", "killed_by"}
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

main = load("../native/claims.jsonl")
main_obj = obj_ids("../native/objects.yaml")
if len(main_obj) != len(set(main_obj)):
    fail("duplicate object id in the main DAG")
# The main DAG is live: cards of earlier phases may already have been merged upstream (possibly reworded).
# A delta id found upstream counts as merged and the upstream card wins; every other delta card must be new.
new, new_obj, report = {}, [], []
for cpath, opath in (("delta_claims.jsonl", "delta_objects.yaml"),
                     ("delta_phase3_claims.jsonl", "delta_phase3_objects.yaml")):
    cards, objs = load(cpath), obj_ids(opath)
    if len(objs) != len(set(objs)):
        fail(opath + ": duplicate object id")
    fresh = {i: c for i, c in cards.items() if i not in main}
    fresh_obj = [o for o in objs if o not in main_obj]
    if new.keys() & fresh.keys() or set(new_obj) & set(fresh_obj):
        fail("id used by two delta files")
    new.update(fresh)
    new_obj += fresh_obj
    report.append(f"{cpath}: {len(fresh)} new, {len(cards) - len(fresh)} already upstream; "
                  f"{opath}: {len(fresh_obj)} new, {len(objs) - len(fresh_obj)} already upstream")
merged = {**new, **main}
all_obj = set(main_obj) | set(new_obj)
if all_obj & merged.keys():
    fail("an id is used by both a claim and an object")
for cid, c in new.items():
    if set(c) != FIELDS or c["status"] not in STATUS.get(c["kind"], ()):
        fail(cid + ": bad fields or kind/status")
    if not re.fullmatch(ID, cid):
        fail(cid + ": bad id")
    for d in c["depends_on"]:
        if d not in merged:
            fail(f"{cid}: dangling depends_on {d}")
    for k in c["killed_by"]:
        if k not in merged and k not in all_obj:
            fail(f"{cid}: dangling killed_by {k}")
# acyclicity of the merged DAG (Kahn); dangling references inside the upstream file are upstream's business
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
    for opath in ("delta_objects.yaml", "delta_phase3_objects.yaml"):
        groups = yaml.safe_load(open(opath, encoding="utf-8"))
        if set(groups) != {"objects", "counterexamples"}:
            fail(opath + " sections")
        for card in groups["objects"]:
            if set(card) != {"id", "kind", "symbol", "definition", "invariants", "status", "source"}:
                fail(opath + ": object card fields")
        for card in groups["counterexamples"]:
            if set(card) != {"id", "kind", "definition", "properties"}:
                fail(opath + ": counterexample card fields")
    note = "PyYAML schema check done"
except ImportError:
    note = "PyYAML not installed: YAML field schema not checked, ids and references checked by regex"
for line in report:
    print("       " + line)
print(f"[PASS] merged DAG valid: {len(main)} upstream + {len(new)} new claims, {len(all_obj)} objects/examples, "
      f"0 dangling in new cards, 0 cycles ({note})")
PYEOF

echo "REPRODUCE OK"
