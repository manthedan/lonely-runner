#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

python3 -O oracle.py

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
cp query_graph.py "$TMP/query_graph.py"
cat claims.jsonl delta_claims.jsonl > "$TMP/claims.jsonl"
python3 - <<'EOF' "$TMP/objects.yaml"
import sys, yaml
with open("objects.yaml", encoding="utf-8") as f:
    base = yaml.safe_load(f)
with open("delta_objects.yaml", encoding="utf-8") as f:
    delta = yaml.safe_load(f)
merged = {
    "objects": base["objects"] + delta.get("objects", []),
    "counterexamples": base["counterexamples"] + delta.get("counterexamples", []),
}
with open(sys.argv[1], "w", encoding="utf-8") as f:
    yaml.safe_dump(merged, f, sort_keys=False)
EOF
python3 "$TMP/query_graph.py" --validate

python3 -O verify_w12b.py
echo "REPRODUCE OK (Wave 12B)"
