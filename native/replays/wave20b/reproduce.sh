#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

python3 -OB verify_w20b.py

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT
cp base_native/claims.jsonl "$TMP_DIR/claims.jsonl"
cp base_native/objects.yaml "$TMP_DIR/objects.yaml"
cp base_native/query_graph.py "$TMP_DIR/query_graph.py"

python3 -OB - "$TMP_DIR" <<'PY'
import pathlib, sys, yaml

tmp = pathlib.Path(sys.argv[1])
with open(tmp / "claims.jsonl", "a", encoding="utf-8") as dst, open("delta_claims.jsonl", encoding="utf-8") as src:
    txt = src.read()
    dst.write("\n" + txt if not txt.startswith("\n") else txt)

base_obj = yaml.safe_load((tmp / "objects.yaml").read_text(encoding="utf-8"))
delta_obj = yaml.safe_load(pathlib.Path("delta_objects.yaml").read_text(encoding="utf-8"))
for sec in ("objects", "counterexamples"):
    base_obj[sec].extend(delta_obj.get(sec, []))
(tmp / "objects.yaml").write_text(yaml.safe_dump(base_obj, sort_keys=False), encoding="utf-8")
PY

python3 -OB "$TMP_DIR/query_graph.py" --validate
echo "WAVE 20B REPRODUCE OK (exit 0)."
