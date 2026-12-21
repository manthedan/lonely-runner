#!/bin/bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
python3 -OB verify.py
python3 -OB base_native/query_graph.py --validate
work=$(mktemp -d "$PWD/.merge.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
python3 -OB - "$work" <<'PY'
import pathlib,sys,yaml,shutil
from base_native import query_graph as q
out=pathlib.Path(sys.argv[1])
if (len(q.load_claims()),len(q.load_object_ids()))!=(744,475):
    raise ValueError("unexpected baseline")
base=pathlib.Path("base_native")
shutil.copyfile(base/"query_graph.py",out/"query_graph.py")
(out/"claims.jsonl").write_text((base/"claims.jsonl").read_text().rstrip()+"\n"+pathlib.Path("delta_claims.jsonl").read_text())
a,b=[yaml.load(p.read_text(),Loader=q.CardLoader) for p in (base/"objects.yaml",pathlib.Path("delta_objects.yaml"))]
if set(a)!=set(b):
    raise ValueError("objects schema")
(out/"objects.yaml").write_text(yaml.safe_dump({k:a[k]+b[k] for k in a},allow_unicode=True))
PY
python3 -OB "$work/query_graph.py" --validate
