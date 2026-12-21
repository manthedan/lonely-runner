#!/bin/sh
# Wave 27B full replay (PROTOCOL v2.0): exact int/Fraction only, python3 -OB, PyYAML DAG validation.
set -eu
cd "$(dirname "$0")"

python3 -OB base_native/oracle.py >/dev/null

# 1. Replay Wave 26A unmodified against base_native (25e8ee98)
rm -rf _w26a_replay_run
mkdir -p _w26a_replay_run/w26a
ln -sfn ../base_native _w26a_replay_run/native
cp w26a_audit/verify.py w26a_audit/delta_claims.jsonl w26a_audit/delta_objects.yaml _w26a_replay_run/w26a/
python3 -OB _w26a_replay_run/w26a/verify.py
rm -rf _w26a_replay_run

# 2. Run Wave 27B exact verifier (0 floats, 0 asserts, oracle.verify_lp_dual_exact)
python3 -OB verify.py

# 3. Validate merged DAG (25e8ee98 + Wave 26A AUDITED upgrades + Wave 27B delta) with full PyYAML
rm -rf _dag_merge_check
mkdir -p _dag_merge_check
cp base_native/query_graph.py _dag_merge_check/query_graph.py
python3 -OB - <<'PY'
import json, pathlib, yaml

base_claims = [json.loads(x) for x in pathlib.Path("base_native/claims.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
delta_claims = [json.loads(x) for x in pathlib.Path("delta_claims.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
base_ids = {c["id"] for c in base_claims}
delta_ids = {c["id"] for c in delta_claims}
if len(delta_ids) != len(delta_claims):
    raise ValueError("Duplicate claim ID in delta_claims.jsonl")
if base_ids & delta_ids:
    raise ValueError(f"Claim ID collision against 25e8ee98: {sorted(base_ids & delta_ids)}")
pathlib.Path("_dag_merge_check/claims.jsonl").write_text(
    "\n".join(json.dumps(c) for c in base_claims + delta_claims) + "\n", encoding="utf-8"
)

base_obj = yaml.safe_load(pathlib.Path("base_native/objects.yaml").read_text(encoding="utf-8"))
delta_obj = yaml.safe_load(pathlib.Path("delta_objects.yaml").read_text(encoding="utf-8"))
bo_ids = {x["id"] for x in base_obj["objects"] + base_obj["counterexamples"]}
do_list = delta_obj["objects"] + delta_obj["counterexamples"]
do_ids = {x["id"] for x in do_list}
if len(do_ids) != len(do_list):
    raise ValueError("Duplicate object ID in delta_objects.yaml")
if bo_ids & do_ids:
    raise ValueError(f"Object ID collision against 25e8ee98: {sorted(bo_ids & do_ids)}")
merged_obj = {
    "objects": base_obj["objects"] + delta_obj["objects"],
    "counterexamples": base_obj["counterexamples"] + delta_obj["counterexamples"],
}
pathlib.Path("_dag_merge_check/objects.yaml").write_text(yaml.safe_dump(merged_obj, sort_keys=False), encoding="utf-8")
PY
python3 -OB _dag_merge_check/query_graph.py --validate
rm -rf _dag_merge_check
