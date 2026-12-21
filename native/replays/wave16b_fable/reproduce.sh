#!/usr/bin/env bash
# Wave 16B Phase 1 + Phase 2 + Phase 3 exact replay. Exits 0 iff every check passes. Writes nothing.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1

echo "== 1/4 native oracle (unmodified) =="
python3 -O -B ../native/oracle.py | tail -1

echo "== 2/4 Wave 16B exact checks (int/Fraction only) =="
python3 -O -B verify.py

echo "== 2b Wave 16B Phase 2 exact checks (int/Fraction only) =="
python3 -O -B verify_phase2.py

echo "== 2c Wave 16B Phase 3 exact checks (int/Fraction only) =="
python3 -O -B verify_phase3.py

echo "== 3/4 blueprint caps =="
cap() {
  local n
  n=$(wc -l < "$1" | tr -d ' ')
  [ "$n" -le "$2" ] || { echo "FAIL: $1 has $n lines (> $2)"; exit 1; }
  echo "[PASS] $1 has $n lines (<= $2)"
}
cap blueprint.md 140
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

main, main_obj = load("../native/claims.jsonl"), obj_ids("../native/objects.yaml")
# The main DAG is live. A delta id already upstream counts as merged (upstream wins); the rest must be new.
new, new_obj, report = {}, [], []
PAIRS = (("delta_claims.jsonl", "delta_objects.yaml"), ("delta_phase2_claims.jsonl", "delta_phase2_objects.yaml"),
         ("delta_phase3_claims.jsonl", "delta_phase3_objects.yaml"))
for cpath, opath in PAIRS:
    cards, objs = load(cpath), obj_ids(opath)
    if len(objs) != len(set(objs)):
        fail(opath + ": duplicate object id")
    fresh = {i: c for i, c in cards.items() if i not in main}
    fresh_obj = [o for o in objs if o not in main_obj]
    if new.keys() & fresh.keys() or set(new_obj) & set(fresh_obj):
        fail("id used by two delta files")
    if (set(fresh) & set(main_obj)) or (set(fresh_obj) & set(main)):
        fail("claim/object id clash with upstream")
    new.update(fresh)
    new_obj += fresh_obj
    report.append(f"{cpath}: {len(fresh)} new, {len(cards) - len(fresh)} already upstream; "
                  f"{opath}: {len(fresh_obj)} new, {len(objs) - len(fresh_obj)} already upstream")
if set(new) & set(new_obj):
    fail("an id is used by both a claim and an object")
merged, all_obj = {**new, **main}, set(main_obj) | set(new_obj)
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
OBJ = r'(- )?(id|kind|status): [A-Za-z_][A-Za-z0-9_]*'
for _, opath in PAIRS:
    # Dependency-free check of the YAML subset used: plain id/kind/status, double-quoted text, no escapes.
    for n, line in enumerate(open(opath, encoding="utf-8"), 1):
        t = line.strip()
        if not t or t.startswith("#") or t in ("objects:", "counterexamples:", "invariants:", "properties:"):
            continue
        if not (re.fullmatch(OBJ, t) or re.fullmatch(r'(symbol|definition|source): "[^"\\]*"', t)
                or re.fullmatch(r'- "[^"\\]*"', t)):
            fail(f"{opath}:{n}: line outside the checked YAML subset")
try:
    import yaml
    for _, opath in PAIRS:
        groups = yaml.safe_load(open(opath, encoding="utf-8"))
        if set(groups) != {"objects", "counterexamples"}:
            fail(opath + " sections")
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
    note = "PyYAML not installed: YAML checked by line grammar and id regex only"
for line in report:
    print("       " + line)
print(f"[PASS] merged DAG valid: {len(main)} upstream + {len(new)} new claims, "
      f"{len(main_obj)} + {len(new_obj)} objects/examples, 0 dangling in new cards, 0 cycles ({note})")
PYEOF

echo "REPRODUCE OK"
