#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
python3 -OB verify.py
python3 -OB verify_phase2.py
python3 -OB base_native/query_graph.py --validate
stage=$(mktemp -d "$PWD/.replay.XXXXXXXX")
trap 'rm -rf -- "$stage"' EXIT
mkdir "$stage/base_native"
cp base_native/query_graph.py "$stage/base_native/"
python3 -OB - "$stage/base_native" <<'PY'
import json
from pathlib import Path
import sys
import yaml
from base_native import query_graph as graph

out = Path(sys.argv[1])
base = Path("base_native")
claims = Path("delta_claims.jsonl").read_text()
for line in claims.splitlines():
    item = json.loads(line, object_pairs_hook=graph.unique_mapping)
    if "_W32A_" not in item["id"] or item["status"] not in {"PROVED_UNAUDITED", "OPEN", "FALSIFIED"}:
        raise ValueError(item["id"])
(out / "claims.jsonl").write_text((base / "claims.jsonl").read_text().rstrip()+"\n"+claims)
obj = yaml.load((base/"objects.yaml").read_text(), Loader=graph.CardLoader)
delta = yaml.load(Path("delta_objects.yaml").read_text(), Loader=graph.CardLoader)
if obj.keys() != delta.keys():
    raise ValueError("delta groups")
for group, prefix in [("objects", "OBJ_W32A_"), ("counterexamples", "EX_W32A_")]:
    for card in delta[group]:
        if not card["id"].startswith(prefix):
            raise ValueError(card["id"])
    obj[group].extend(delta[group])
(out/"objects.yaml").write_text(yaml.safe_dump(obj, allow_unicode=True, sort_keys=False))
if len(Path("blueprint.md").read_text().splitlines()) > 150:
    raise ValueError("blueprint exceeds 150 lines")
PY
(cd "$stage" && python3 -OB base_native/query_graph.py --validate)
