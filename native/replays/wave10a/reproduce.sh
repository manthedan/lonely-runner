#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
unset PYTHONOPTIMIZE
# Phase 3 checks run under python3 -OB (zero asserts relied on, zero bytecode writes, zero binary floats)
python3 -OB base_native_cbe85a81/oracle.py
python3 -OB base_native_cbe85a81/query_graph.py --validate
python3 -OB verify_wave10a.py
python3 -OB verify_phase2.py
python3 -OB verify_phase3.py
# Validate additive merge of delta_claims.jsonl + delta_objects.yaml onto base_native_cbe85a81/
TMPMERGE="$(mktemp -d "${PWD}/.merge_check.XXXXXX")"
trap 'rm -rf "$TMPMERGE"' EXIT
python3 -OB - "$TMPMERGE" <<'PY'
import json, pathlib, re, shutil, sys

tmp = pathlib.Path(sys.argv[1])
base = pathlib.Path("base_native_cbe85a81")
shutil.copy2(base / "query_graph.py", tmp / "query_graph.py")
shutil.copy2(base / "oracle.py", tmp / "oracle.py")
shutil.copy2(base / "PROTOCOL.md", tmp / "PROTOCOL.md")

base_claims = [json.loads(l) for l in (base / "claims.jsonl").read_text().splitlines() if l.strip()]
delta_claims = [json.loads(l) for l in pathlib.Path("delta_claims.jsonl").read_text().splitlines() if l.strip()]
base_ids = {c["id"] for c in base_claims}
delta_ids = [c["id"] for c in delta_claims]
if len(set(delta_ids)) != len(delta_ids):
    raise ValueError("Duplicate id in delta_claims.jsonl")
overlap = base_ids & set(delta_ids)
if overlap:
    raise ValueError(f"Overlapping claim ids with base_native_cbe85a81: {sorted(overlap)}")
req_keys = {"id", "kind", "hypotheses", "conclusion", "status", "depends_on", "killed_by", "source"}
for c in delta_claims:
    if not (req_keys <= set(c.keys())):
        raise ValueError(f"Missing keys in {c.get('id')}: {req_keys - set(c.keys())}")
merged_claims = base_claims + delta_claims
(tmp / "claims.jsonl").write_text("\n".join(json.dumps(c) for c in merged_claims) + "\n")

base_obj_text = (base / "objects.yaml").read_text()
delta_obj_text = pathlib.Path("delta_objects.yaml").read_text()
base_objs = set(re.findall(r"^\s*-\s*id:\s*(\S+)", base_obj_text, re.M))
delta_objs = re.findall(r"^\s*-\s*id:\s*(\S+)", delta_obj_text, re.M)
if len(set(delta_objs)) != len(delta_objs):
    raise ValueError("Duplicate id in delta_objects.yaml")
obj_overlap = base_objs & set(delta_objs)
if obj_overlap:
    raise ValueError(f"Overlapping object ids with base_native_cbe85a81: {sorted(obj_overlap)}")
# Properly splice objects and counterexamples sections into merged objects.yaml
split_tok = "\ncounterexamples:\n"
bo, bc = base_obj_text.split(split_tok, 1)
do, dc = delta_obj_text.split(split_tok, 1)
do_body = do.split("\nobjects:\n", 1)[1]
(tmp / "objects.yaml").write_text(bo.rstrip() + "\n\n" + do_body.rstrip() + "\n" + split_tok + bc.rstrip() + "\n\n" + dc.rstrip() + "\n")
print(f"MERGED STAGING READY: {len(base_claims)} base + {len(delta_claims)} delta => {len(merged_claims)} claims, {len(base_objs)} + {len(delta_objs)} => {len(base_objs) + len(delta_objs)} objects")
PY
python3 -OB "$TMPMERGE/query_graph.py" --validate
lines_p2=$(wc -l < blueprint_phase2.md)
lines_p3=$(wc -l < blueprint_phase3.md)
if [ "$lines_p2" -gt 150 ]; then echo "blueprint_phase2.md exceeds 150 lines ($lines_p2)" >&2; exit 1; fi
if [ "$lines_p3" -gt 120 ]; then echo "blueprint_phase3.md exceeds 120 lines ($lines_p3)" >&2; exit 1; fi
echo "blueprint_phase2.md line count: $lines_p2 (<= 150)"
echo "blueprint_phase3.md line count: $lines_p3 (<= 120)"
printf '%s\n' 'Wave 10A + 14A (Phase 1 + Phase 2 + Phase 3) reproduce.sh PASSED.'
