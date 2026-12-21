#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
python3 -OB base_native/query_graph.py --validate
python3 -OB verify.py
python3 -OB verify_phase2.py
merged=$(mktemp -d "$PWD/.w28b.XXXXXXXX")
trap 'rm -rf -- "$merged"' EXIT
python3 -OB - "$merged" <<'PY'
from pathlib import Path
import json, sys, yaml
from collections import Counter
from base_native import query_graph as graph
target=Path(sys.argv[1])
base=Path("base_native")
claims=graph.load_claims()
ids=graph.load_object_ids()
counts=Counter(c["status"] for c in claims.values())
if (len(claims),counts["AUDITED"],counts["DOUBLE_AUDITED"])!=(394,253,32):
    raise ValueError("Unexpected 29cbb415 claim counts")
if len(Path("blueprint.md").read_text().splitlines())>150:
    raise ValueError("Blueprint too long")
if len(Path("blueprint_phase2.md").read_text().splitlines())>100:
    raise ValueError("Phase 2 blueprint too long")
delta=Path("delta_claims.jsonl").read_text()
for line in delta.splitlines():
    claim=json.loads(line,object_pairs_hook=graph.unique_mapping)
    if "_W28B_" not in claim["id"] or claim["status"] not in {"PROVED_UNAUDITED","FALSIFIED","OPEN"}:
        raise ValueError("Bad delta claim")
(target/"claims.jsonl").write_text((base/"claims.jsonl").read_text().rstrip()+"\n"+delta)
objects=yaml.load((base/"objects.yaml").read_text(),Loader=graph.CardLoader)
extra=yaml.load(Path("delta_objects.yaml").read_text(),Loader=graph.CardLoader)
if objects.keys()!=extra.keys():
    raise ValueError("Bad delta sections")
for key, cards in extra.items():
    for card in cards:
        if not card["id"].startswith(("OBJ_W28B_","EX_W28B_")):
            raise ValueError("Bad delta object")
    objects[key].extend(cards)
(target/"objects.yaml").write_text(yaml.safe_dump(objects,allow_unicode=True,sort_keys=False))
PY
# The pinned validator resolves data relative to __file__. Run its identical bytes beside the merged cards.
cp base_native/query_graph.py "$merged/query_graph.py"
python3 -OB "$merged/query_graph.py" --validate
