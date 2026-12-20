#!/usr/bin/env bash
# Wave 11B (Phase 1) + Wave 13B (Phase 2) exact replay. Exits 0 iff every check passes. Writes nothing outside this directory.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1

echo "== 1/4 native oracle (unmodified) =="
python3 -O -B ../native/oracle.py | tail -1

echo "== 2/4 Wave 11B exact checks (int/Fraction only) =="
python3 -O -B verify.py

echo "== 2b Wave 13B (Phase 2) exact checks (int/Fraction only) =="
python3 -O -B verify_phase2.py

echo "== 3/4 blueprint caps =="
lines=$(wc -l < blueprint.md | tr -d ' ')
[ "$lines" -le 150 ] || { echo "FAIL: blueprint.md has $lines lines (> 150)"; exit 1; }
echo "[PASS] blueprint.md has $lines lines (<= 150)"
lines2=$(wc -l < blueprint_phase2.md | tr -d ' ')
[ "$lines2" -le 120 ] || { echo "FAIL: blueprint_phase2.md has $lines2 lines (> 120)"; exit 1; }
echo "[PASS] blueprint_phase2.md has $lines2 lines (<= 120)"

echo "== 4/4 delta cards merge cleanly into the main DAG (in memory, nothing written) =="
python3 -B - <<'EOF'
import json, re, sys
sys.dont_write_bytecode = True
STATUS = {"theorem": {"LEAN_VERIFIED", "DRAFT_REPLAYED", "DRAFT_MAIN_REPO", "AUDITED", "DOUBLE_AUDITED",
                      "PROVED_UNAUDITED"},
          "barrier": {"AUDITED", "DOUBLE_AUDITED", "PROVED_UNAUDITED"},
          "falsified": {"FALSIFIED"}, "open_bridge": {"OPEN"}}
FIELDS = {"id", "kind", "status", "hypotheses", "conclusion", "source", "depends_on", "killed_by"}

def fail(msg):
    raise SystemExit("FAIL: " + msg)

def load(path):
    out = {}
    for line in open(path, encoding="utf-8"):
        if line.strip():
            c = json.loads(line)
            if c["id"] in out:
                fail("duplicate id " + c["id"])
            out[c["id"]] = c
    return out

main, delta = load("../native/claims.jsonl"), load("delta_claims.jsonl")
if main.keys() & delta.keys():
    fail("delta claim id collides with main DAG")
obj_text = open("../native/objects.yaml", encoding="utf-8").read() + open("delta_objects.yaml", encoding="utf-8").read()
obj_ids = re.findall(r"^\s*- id:\s*([A-Za-z][A-Za-z0-9_]*)\s*$", obj_text, re.M)
if len(obj_ids) != len(set(obj_ids)) or set(obj_ids) & (main.keys() | delta.keys()):
    fail("object id collision")
merged = {**main, **delta}
for cid, c in delta.items():
    if set(c) != FIELDS or c["status"] not in STATUS.get(c["kind"], ()):
        fail(cid + ": bad fields or kind/status")
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", cid):
        fail(cid + ": bad id")
    for d in c["depends_on"]:
        if d not in merged:
            fail(f"{cid}: dangling depends_on {d}")
    for k in c["killed_by"]:
        if k not in merged and k not in obj_ids:
            fail(f"{cid}: dangling killed_by {k}")
# acyclicity of the merged DAG (Kahn)
indeg = {c: len(merged[c]["depends_on"]) for c in merged}
adj = {c: [] for c in merged}
for c in merged:
    for d in merged[c]["depends_on"]:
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
            fail("object card fields")
    for card in groups["counterexamples"]:
        if set(card) != {"id", "kind", "definition", "properties"}:
            fail("counterexample card fields")
    note = "PyYAML schema check done"
except ImportError:
    note = "PyYAML not installed: YAML field schema not checked, ids and references checked by regex"
print(f"[PASS] merged DAG valid: {len(main)}+{len(delta)} claims, {len(obj_ids)} objects/examples, "
      f"0 dangling, 0 cycles ({note})")
EOF

echo "REPRODUCE OK"
