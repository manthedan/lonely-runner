#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"

echo "=== 1. Validate base 674f37db ==="
python3 -OB base_native/query_graph.py --validate

echo "=== 2. Replay Wave 28B Phase 1 + Phase 2 (from ./w28b_audit/) ==="
(cd w28b_audit && python3 -OB verify.py && python3 -OB verify_phase2.py)

echo "=== 3. Run Wave 30B Phase 1 + Phase 2 exact verifiers & AST check ==="
python3 -OB verify.py
python3 -OB verify_phase2.py
python3 -OB - <<'PY'
import ast
from pathlib import Path

for p in (Path("w28b_audit/verify.py"), Path("w28b_audit/verify_phase2.py"),
          Path("verify.py"), Path("certs_w30b.py"),
          Path("verify_phase2.py"), Path("certs_w30b_p2.py")):
    tree = ast.parse(p.read_text(), filename=str(p))
    floats = [n.lineno for n in ast.walk(tree)
              if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    asserts = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Assert)]
    fcalls = [n.lineno for n in ast.walk(tree)
              if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"]
    if floats or asserts or fcalls:
        raise ValueError(f"{p}: floats={floats} asserts={asserts} float_calls={fcalls}")
print("AST checks passed: 0 binary floats, 0 asserts, 0 float() calls across all verifiers")
PY

echo "=== 4. Merge 674f37db + delta (upsert W28B audits, append W30B) and validate DAG ==="
merged=$(mktemp -d "$PWD/.w30b.XXXXXXXX")
trap 'rm -rf -- "$merged"' EXIT
python3 -OB - "$merged" <<'PY'
from collections import Counter
import json, sys, yaml
from pathlib import Path
from base_native import query_graph as graph

target = Path(sys.argv[1])
base = Path("base_native")
claims = graph.load_claims()
base_obj_ids = graph.load_object_ids()
counts = Counter(c["status"] for c in claims.values())
if (len(claims), counts["AUDITED"], counts["DOUBLE_AUDITED"]) != (649, 305, 185):
    raise ValueError(f"Unexpected 674f37db claim counts: {len(claims)}, {counts}")
if len(Path("blueprint.md").read_text().splitlines()) > 150:
    raise ValueError("blueprint.md exceeds 150 lines")
if len(Path("blueprint_phase2.md").read_text().splitlines()) > 100:
    raise ValueError("blueprint_phase2.md exceeds 100 lines")

merged_claims = dict(claims)
delta_txt = Path("delta_claims.jsonl").read_text()
w28_upgraded = 0
w30_added = 0
for line in delta_txt.splitlines():
    if not line.strip():
        continue
    card = json.loads(line, object_pairs_hook=graph.unique_mapping)
    cid = card["id"]
    if "_W28B_" in cid:
        if cid not in claims:
            raise ValueError(f"Expected existing W28B claim in 674f37db: {cid}")
        if card["status"] not in {"AUDITED", "OPEN"}:
            raise ValueError(f"Unexpected W28B status: {cid} {card['status']}")
        if claims[cid]["status"] == "PROVED_UNAUDITED" and card["status"] == "AUDITED":
            w28_upgraded += 1
        merged_claims[cid] = card
    elif "_W30B_" in cid:
        if cid in claims or cid in base_obj_ids:
            raise ValueError(f"ID collision against 674f37db: {cid}")
        if card["status"] not in {"PROVED_UNAUDITED", "FALSIFIED", "OPEN"}:
            raise ValueError(f"Unexpected W30B status: {cid} {card['status']}")
        merged_claims[cid] = card
        w30_added += 1
    else:
        raise ValueError(f"Unexpected delta claim ID: {cid}")

if w28_upgraded != 10:
    raise ValueError(f"Expected 10 W28B upgrades, got {w28_upgraded}")
(target / "claims.jsonl").write_text(
    "\n".join(json.dumps(c, ensure_ascii=False) for c in merged_claims.values()) + "\n"
)

objects = yaml.load((base / "objects.yaml").read_text(), Loader=graph.CardLoader)
extra = yaml.load(Path("delta_objects.yaml").read_text(), Loader=graph.CardLoader)
if objects.keys() != extra.keys():
    raise ValueError("Bad delta_objects sections")
for key, cards in extra.items():
    by_id = {c["id"]: i for i, c in enumerate(objects[key])}
    for card in cards:
        oid = card["id"]
        if oid.startswith(("OBJ_W28B_", "EX_W28B_")):
            if oid not in by_id:
                raise ValueError(f"Expected existing W28B object in 674f37db: {oid}")
            objects[key][by_id[oid]] = card
        elif oid.startswith(("OBJ_W30B_", "EX_W30B_")):
            if oid in base_obj_ids or oid in claims:
                raise ValueError(f"Object ID collision against 674f37db: {oid}")
            objects[key].append(card)
        else:
            raise ValueError(f"Bad delta object ID: {oid}")
(target / "objects.yaml").write_text(yaml.safe_dump(objects, allow_unicode=True, sort_keys=False))
print(f"Merged delta: {w28_upgraded} W28B upgraded to AUDITED, {w30_added} new W30B claims added")
PY
cp base_native/query_graph.py "$merged/query_graph.py"
python3 -OB "$merged/query_graph.py" --validate
echo "REPRODUCE OK"
