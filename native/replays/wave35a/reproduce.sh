#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"

# 1. Replay Wave 32A Phase 1 and Phase 2 under -OB
(cd w32a_audit && python3 -OB verify.py && python3 -OB verify_phase2.py)

# 2. AST check: 0 float literals, 0 float/eval/exec calls, 0 asserts in all verifiers
python3 -OB - <<'PY'
import ast, pathlib
for fn in ["w32a_audit/verify.py", "w32a_audit/verify_phase2.py", "verify.py", "verify_phase2.py"]:
    tree = ast.parse(pathlib.Path(fn).read_text(), fn)
    floats = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    bad_calls = [
        n for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in {"float", "eval", "exec"}
    ]
    asserts = [n for n in ast.walk(tree) if isinstance(n, ast.Assert)]
    if floats or bad_calls or asserts:
        raise ValueError(f"{fn}: floats={len(floats)} bad_calls={len(bad_calls)} asserts={len(asserts)}")
print("AST clean (0 floats, 0 float/eval/exec calls, 0 asserts) across all 4 verifiers")
PY

# 3. Run Wave 35A Phase 1 and Phase 2 exact rational verification under -OB
python3 -OB verify.py
python3 -OB verify_phase2.py

# 4. Validate baseline + merged d2b548e8 + Wave 35A delta under -OB
python3 -OB base_native/native/query_graph.py --validate
stage=$(mktemp -d "$PWD/.replay.XXXXXXXX")
trap 'rm -rf -- "$stage"' EXIT
cp base_native/native/query_graph.py "$stage/"

python3 -OB - "$stage" <<'PY'
import json
from pathlib import Path
import sys
import yaml

sys.path.insert(0, "base_native/native")
import query_graph as graph

out = Path(sys.argv[1])
base_dir = Path("base_native/native")

if len(Path("blueprint.md").read_text().splitlines()) > 150:
    raise ValueError("blueprint.md exceeds 150 lines")
if len(Path("blueprint_phase2.md").read_text().splitlines()) > 100:
    raise ValueError("blueprint_phase2.md exceeds 100 lines")

# Merge claims (replace upgraded W32A IDs, require zero collisions for new W35A IDs)
base_claims = {}
base_order = []
for line in (base_dir / "claims.jsonl").read_text().splitlines():
    if not line.strip():
        continue
    item = json.loads(line, object_pairs_hook=graph.unique_mapping)
    base_claims[item["id"]] = item
    base_order.append(item["id"])

if len(base_claims) != 744:
    raise ValueError(f"Expected 744 base claims, got {len(base_claims)}")

upgraded = 0
added = 0
for line in Path("delta_claims.jsonl").read_text().splitlines():
    if not line.strip():
        continue
    item = json.loads(line, object_pairs_hook=graph.unique_mapping)
    cid = item["id"]
    if "_W32A_" in cid:
        if cid not in base_claims:
            raise ValueError(f"Upgrade ID missing in base: {cid}")
        if base_claims[cid]["status"] != "PROVED_UNAUDITED" or item["status"] != "AUDITED":
            raise ValueError(f"Unexpected W32A transition for {cid}: {base_claims[cid]['status']} -> {item['status']}")
        base_claims[cid] = item
        upgraded += 1
    elif "_W35A_" in cid:
        if cid in base_claims:
            raise ValueError(f"ID collision with d2b548e8: {cid}")
        base_claims[cid] = item
        base_order.append(cid)
        added += 1
    else:
        raise ValueError(f"Unexpected claim ID prefix: {cid}")

if (upgraded, added) != (10, 10):
    raise ValueError(f"Expected 10 W32A upgrades and 10 W35A additions, got {(upgraded, added)}")

(out / "claims.jsonl").write_text("\n".join(json.dumps(base_claims[k], ensure_ascii=False) for k in base_order) + "\n")

# Merge objects & counterexamples (replace audited W32A objects / repaired EX_W32A_DYADIC_CELLS; reject W35A collisions)
base_obj = yaml.load((base_dir / "objects.yaml").read_text(), Loader=graph.CardLoader)
delta_obj = yaml.load(Path("delta_objects.yaml").read_text(), Loader=graph.CardLoader)
if base_obj.keys() != delta_obj.keys():
    raise ValueError("objects.yaml section mismatch")

base_all_ids = {c["id"] for sec in base_obj.values() for c in sec}
if len(base_all_ids) != 475:
    raise ValueError(f"Expected 475 base objects/counterexamples, got {len(base_all_ids)}")

obj_upgraded = 0
obj_added = 0
for sec, w35_prefix in [("objects", "OBJ_W35A_"), ("counterexamples", "EX_W35A_")]:
    idx = {c["id"]: i for i, c in enumerate(base_obj[sec])}
    for card in delta_obj[sec]:
        oid = card["id"]
        if "_W32A_" in oid:
            if oid not in idx:
                raise ValueError(f"Missing W32A object in base {sec}: {oid}")
            base_obj[sec][idx[oid]] = card
            obj_upgraded += 1
        elif oid.startswith(w35_prefix):
            if oid in base_all_ids:
                raise ValueError(f"Object ID collision: {oid}")
            base_obj[sec].append(card)
            base_all_ids.add(oid)
            obj_added += 1
        else:
            raise ValueError(f"Unexpected object ID in {sec}: {oid}")

if (obj_upgraded, obj_added) != (5, 7):
    raise ValueError(f"Expected 5 W32A object updates and 7 W35A additions, got {(obj_upgraded, obj_added)}")

(out / "objects.yaml").write_text(yaml.safe_dump(base_obj, allow_unicode=True, sort_keys=False))
print(f"Merged: {len(base_order)} claims ({upgraded} W32A upgraded, {added} W35A added), {len(base_all_ids)} objects/counterexamples ({obj_upgraded} W32A updated, {obj_added} W35A added)")
PY

python3 -OB "$stage/query_graph.py" --validate
