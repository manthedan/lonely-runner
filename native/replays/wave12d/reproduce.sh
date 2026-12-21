#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

python3 -O verify_wave12d.py
python3 -O verify_phase2.py

# Validate delta_claims.jsonl + delta_objects.yaml merged on top of main/native/ @ 24246bd
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
cp query_graph.py "$TMP/query_graph.py"
cat claims.jsonl delta_claims.jsonl > "$TMP/claims.jsonl"
python3 - <<PY
import yaml
base = yaml.safe_load(open("objects.yaml", encoding="utf-8"))
delta = yaml.safe_load(open("delta_objects.yaml", encoding="utf-8"))
merged = {
    "objects": base["objects"] + delta.get("objects", []),
    "counterexamples": base["counterexamples"] + delta.get("counterexamples", []),
}
with open("$TMP/objects.yaml", "w", encoding="utf-8") as f:
    yaml.safe_dump(merged, f, sort_keys=False)
PY
python3 -O "$TMP/query_graph.py" --validate
echo "[PASS] Merged DAG validation succeeded."
